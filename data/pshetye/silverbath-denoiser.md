# pshetye/silverbath-denoiser

## Resumen

Silverbath denoiser (silver1) es un modelo de eliminación de ruido y demosaicado conjunto para fotografías RAW con patrón Bayer RGGB, desarrollado por el usuario pshetye. Toma el mosaico del sensor y devuelve RGB lineal de cámara a resolución completa en un solo paso, evitando el pipeline clásico de demosaicado seguido de reducción de ruido. Está entrenado desde cero con 46,7 millones de parámetros en bloques al estilo NAFNet (Chen et al., 2022) y se distribuye en ONNX y safetensors bajo licencia Apache 2.0.

El modelo opera en el dominio de la raíz cuadrada del señal y recibe como entrada no solo los canales de color sino también mapas de ruido dependientes del ISO, lo que le permite adaptar la reducción de ruido a distintos niveles de sensibilidad. Es relevante para desarrolladores de pipelines fotográficos que quieran sustituir etapas separadas de demosaicado y denoising por una única red, con despliegue sencillo vía ONNX Runtime (incluido Core ML) o PyTorch.

El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta. La información disponible se limita a la model card del autor; no hay datos de benchmarks comparativos con otros denoisers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de imagen a imagen con bloques NAFNet (Chen et al., 2022) |
| Parametros totales | 46,7 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | Pesos en 16-bit float (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`denoise.onnx`) y safetensors (`silver1.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una red de restauracion de imagen con bloques NAFNet, entrenada desde cero con 46,7 millones de parametros. La entrada es un tensor `planes` de dimensiones 1 x 12 x 256 x 256: los canales 0 a 3 contienen los planos rojo, verde (fila roja), verde (fila azul) y azul tras restar el nivel de negro, normalizar por blanco menos negro, aplicar balance de blancos y transformar con `f(x) = sign(x) * (sqrt(|x| + 0,001) - sqrt(0,001))`; los canales 4 a 7 y 8 a 11 contienen mapas constantes de ruido derivados de los parametros `a` y `b` del modelo de varianza del sensor (`a * senal + b`), escalados por la ganancia. La salida `rgb` es de 1 x 3 x 512 x 512 en el mismo dominio, con un factor de superresolucion 2x respecto a la entrada, y se invierte con `sign(y) * ((|y| + sqrt(0,001))^2 - 0,001)`.

El entrenamiento uso 11.980 recortes procedentes de unas 3.000 fotos RAW Sony de bajo ISO tomadas por un mismo fotografo, reducidas a la mitad de tamano para ocultar su propio ruido. El ruido sintetico aplicado combina componentes Poisson, gaussiana y de ruido de fila, con niveles medidos en las mismas camaras entre aproximadamente ISO 100 y 80.000. No se emplearon pesos de terceros ni salidas de otros denoisers. El archivo `noise.json` incluye los parametros de ruido medidos para siete camaras Sony.

## Capacidades

- Eliminacion de ruido en RAW Bayer y demosaicado en una sola pasada, devolviendo RGB lineal de camara a resolucion completa.
- Entrada fija de 256 x 256 en el grafo ONNX, con salida de 512 x 512 (factor 2x).
- Adaptacion al nivel de ISO mediante mapas de ruido derivados de los parametros del sensor.
- Soporte de despliegue via ONNX Runtime, incluido el backend Core ML.
- Pesos equivalentes en safetensors para ejecucion en PyTorch con `model.py`.
- Incluye `denoise.py` como ejemplo completo de uso (`python denoise.py photo.ARW out.tif`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues por ser un modelo de vision puro.

## Casos de uso

- Pipeline de revelado RAW propio: el modelo sustituye las etapas separadas de demosaicado y reduccion de ruido en una aplicacion de revelado, devolviendo RGB lineal listo para aplicar la matriz de color de la camara.
- Procesado por lotes de archivos ARW de Sony: el script de ejemplo `denoise.py` permite convertir fotos RAW a TIFF de forma automatizada en un flujo de trabajo fotografico.
- Aplicaciones moviles o de escritorio en macOS: el grafo ONNX es compatible con Core ML, lo que permite integrar el denoiser en apps nativas con aceleracion en Neural Engine.
- Reduccion de ruido en fotografia de alto ISO: los niveles de ruido medidos hasta ISO 80.000 permiten usar el modelo en escenas con poca luz donde los denoisers genericos degradan el detalle.
- Prototipado de investigacion en restauracion de imagen: la arquitectura NAFNet con pesos safetensors y `model.py` sirve como base para experimentar con nuevas funciones de perdida o datos de entrenamiento.
- Evaluacion de calidad de sensores: al conocer los parametros de ruido por camara en `noise.json`, se puede comparar el rendimiento del denoiser entre distintos modelos de camara Sony bajo condiciones controladas.

## Benchmarks y rendimiento

| Nivel de ruido (ISO) | 400 | 1600 | 6400 | 25600 |
|---|---|---|---|---|
| PSNR en fotos reservadas (dB) | 47,6 | 45,8 | 43,6 | 40,9 |

Las cifras se midieron sobre 120 recortes de jornadas de disparo excluidas del entrenamiento, con ruido sintetico y en el dominio de la raiz cuadrada en el que trabaja la red. El propio autor advierte de que el ruido real es mas dificil que el sintetico, por lo que estos valores deben tomarse como cota optimista. No se han publicado comparativas con otros denoisers.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 46,7 millones de parametros en 16-bit float, los pesos ocupan aproximadamente 93 MB, mas las activaciones de una entrada de 256 x 256.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta unos 5 segundos para 50 megapixeles en un M5 Max.
- Cabe en GPU de consumo: si, dado el tamano reducido de los pesos, aunque no se documentan pruebas en tarjetas concretas.
- Opciones de despliegue: ONNX Runtime (incluido Core ML) y PyTorch mediante safetensors.
- Latencia y throughput: aproximadamente 5 segundos por 50 megapixeles en un M5 Max; no hay datos para otras plataformas.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros denoisers RAW en la informacion proporcionada. Como referencia de arquitectura, el modelo sigue NAFNet (Chen et al., 2022, arXiv:2204.04676), pero no se han publicado tablas que lo comparen con alternativas como Restormer o modelos de denoising RAW de otros autores.

## Limitaciones y advertencias

- Solo se ha probado con camaras Sony con sensor Bayer; otras marcas podrian funcionar si se aportan sus propios valores de ruido.
- Los sensores X-Trans no son compatibles con el modelo.
- El patron de entrada debe ser RGGB; otros layouts deben reflejarse antes de la inferencia.
- A ISOs muy altos, las texturas de grano grueso pueden conservar manchas de color tenues.
- No corrige pixeles calientes.
- El ruido de entrenamiento es sintetico; el rendimiento con ruido real puede ser inferior a los PSNR reportados.
- La entrada del grafo ONNX es fija de 256 x 256, lo que obliga a trocear imagenes grandes en parches.
- La salida es RGB lineal con balance de blancos aplicado; es necesario aplicar despues la matriz de color de la camara.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales relevantes, pero el modelo no incluye garantias de calidad.
- El repositorio no tiene descargas ni likes registrados, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pshetye/silverbath-denoiser
- Paper de NAFNet (Chen et al., 2022): https://arxiv.org/abs/2204.04676
