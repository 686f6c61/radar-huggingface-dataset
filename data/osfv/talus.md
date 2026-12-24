# osfv/talus

## Resumen

Talus 4 es un modelo de difusion condicional especializado en la generacion de terreno (heightmaps) para videojuegos, desarrollado por el proyecto osfv / Tersa Labs. A diferencia de un modelo de lenguaje, su dominio es la generacion procedural de superficies de elevacion: a partir de una semilla y un tipo de terreno (costa, montanas, colinas, meseta o llanuras) produce mapas de altura de 64 x 64 celdas, donde cada celda representa 64 m, cubriendo 4.096 km por lado.

El modelo se entrena sobre 42.143 mapas de elevacion superficial derivados de Copernicus GLO-30 y permite condicionar la generacion con propiedades medibles del terreno como la fraccion de agua, el relieve (diferencia entre percentiles 2 y 98), la elevacion media, la pendiente media o la rugosidad espectral. Su relevancia practica reside en que expone controles numericos interpretables en lugar de prompts textuales, se distribuye en formatos ligeros (checkpoint PyTorch de 93 MB y ONNX de 93 MB en FP32 o 47 MB en FP16) y puede ejecutarse tanto en local con Python/PyTorch como en navegador mediante WebGPU o CPU.

La version documentada es Talus 4 (checkpoint de diciembre, EMA del paso 20.000), con licencia Apache 2.0 y un paquete Python completo (`talus-4.0.0.zip`, 90 MB) que incluye el sampler, ejemplos y un visor 3D offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion condicional (denoiser convolucional; arquitectura interna no detallada) |
| Parametros totales | No disponible (el checkpoint `talus-4.pt` ocupa 93 MB; el ONNX FP16 ocupa 47 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; resolucion de salida de 64 x 64 celdas (4.096 km por lado, 4.096 celdas) |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); checkpoint PyTorch en precision nativa |
| Idiomas soportados | No aplica (modelo de generacion de terreno, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), ONNX (`.onnx` FP32 y FP16), datos auxiliares JSON y binarios (`.json`, `.prior.bin`) |

## Arquitectura y entrenamiento

Talus 4 es un modelo de difusion condicional cuyo denoiser opera sobre rejillas de 64 x 64. El proceso de muestreo parte de ruido y aplica un numero configurable de pasos de denoising (los ejemplos de la model card usan 25 pasos) condicionado por un arquetipo de terreno y, opcionalmente, por propiedades numericas objetivo. Tras el denoising, el sampler aplica un postprocesado que restaura crestas montanosas cortas y favorece la conectividad de las tierras costeras bajas; la model card advierte que samplers antiguos pueden producir resultados distintos con los mismos pesos.

El entrenamiento se realizo sobre 42.143 mapas de elevacion superficial extraidos de Copernicus GLO-30. El checkpoint publicado corresponde a los pesos EMA del paso 20.000 de entrenamiento. El modelo incluye una tabla de colocacion (`talus-4.prior.bin`, 210 KB) que rellena los controles no especificados por el usuario, de modo que basta indicar el arquetipo y las propiedades que interesan. No se documentan en la informacion disponible detalles sobre el numero total de tokens/pasos, la composicion exacta del dataset ni el uso de tecnicas de ajuste como RLHF o DPO (no aplicables a este dominio).

La escala fisica esta fijada en los metadatos: el ancho y largo del terreno son 4.032 m, los centros de muestra estan separados 64 m, la conversion de altura normalizada `h` a elevacion en metros es `9500 * h - 500`, y la linea de agua se situa en 0,5 m (500,5 m sobre la base del terreno).

## Capacidades

- Generacion de heightmaps de 64 x 64 celdas (4.096 km por lado) a partir de una semilla y un arquetipo de terreno: `coastal`, `mountains`, `hills`, `plateau`, `plains`.
- Control condicional por propiedades medibles: `water_fraction` (fraccion de celdas bajo la linea de agua), `relief` (metros entre percentiles 2 y 98), `mean_elevation`, `mean_slope_deg` y `spectral_beta` (rugosidad superficial).
- Combinacion de multiples controles en una misma peticion; los controles no especificados se rellenan automaticamente con los datos de colocacion del modelo.
- Generacion de regiones grandes mediante `stitch`, que aplica denoising conjunto a teselas solapadas (los ejemplos van de 2 x 4 teselas hasta 1.984 teselas para un mapa de 2.048 x 1.024).
- Exportacion a formatos de motor: PNG de 16 bits, `.npy` float32, RAW little-endian de 65 x 65 para Unity (`--formats r16 --unity`) y malla OBJ.
- Ejecucion en navegador con WebGPU o CPU, y en local con Python 3.12+ y PyTorch 2.7+ (tambien con `--device cpu`).
- No dispone de capacidades de texto, vision, audio, tool calling ni razonamiento multi-paso: es un modelo generativo de mapas de altura.

## Casos de uso

- Generacion de terrenos para niveles de videojuego en fase de prototipado: con `--archetype mountains --prop relief=0.1` se obtiene en segundos un mapa con 950 m de desnivel utilizable como bloqueo de nivel antes de pasar a modelado manual.
- Creacion de costas controladas para diseno de gameplay: fijando `water_fraction=0.3`, `0.5` o `0.7` con la misma semilla se generan variantes de una misma linea de costa, lo que permite comparar escenarios de navegacion, defensa costera o exploracion.
- Generacion de mundos abiertos por teselado: el comando `stitch` con teselas solapadas (por ejemplo 2 x 4 para una rejilla de 160 x 96) produce regiones continuas sin costuras visibles, aptas para mapas de mundo de mayor escala.
- Integracion en pipelines de Unity, Unreal o Godot: la exportacion a RAW de 65 x 65 little-endian para Unity o a PNG de 16 bits para Unreal/Godot permite importar el heightmap directamente como terrain data, respetando la escala de 4.032 m por lado.
- Generacion de mallas para previsualizacion o render offline: con `--formats png16,npy,obj` se obtiene una malla OBJ junto al heightmap, util para validar siluetas y pendientes antes de aplicar materiales.
- Herramientas web de generacion interactiva: al ejecutarse con WebGPU o CPU en el navegador, el modelo puede integrarse en editores o demos que generen terreno en cliente sin backend, como el ejemplo publico de talus.tersalabs.com.
- Generacion de datos sinteticos para investigacion en geomorfologia o vision por computador: los controles numericos (pendiente media, relieve, rugosidad espectral) permiten muestrear terrenos con propiedades estadisticas conocidas y etiquetadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas comparativas (FID, error de reconstruccion, correlacion de propiedades medidas frente a objetivo) ni tablas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint PyTorch ocupa 93 MB y el ONNX FP16 47 MB, por lo que el modelo es muy ligero y cabe en cualquier GPU consumer actual.
- GPU recomendadas: no se especifican modelos concretos. Al ejecutarse via WebGPU o PyTorch, es compatible con GPU de escritorio e integradas con soporte WebGPU; tambien funciona en CPU (`--device cpu`).
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de pesos inferior a 100 MB.
- Opciones de despliegue: paquete Python con PyTorch 2.7+ (sampler `nullscape.cli`), ONNX Runtime (denoiser FP32/FP16), WebGPU en navegador y CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que los ejemplos usan 25 pasos de muestreo y que el modelo "se ejecuta en el navegador con WebGPU o CPU", sin cifras de tiempo.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de generacion de heightmaps por difusion condicional con controles numericos interpretables. Como referencia cualitativa del mismo dominio (generacion procedural de terreno) podrian citarse los generadores de ruido clasicos (Perlin, Simplex, ruido fractal) y los modelos de difusion de imagen condicionados por prompt, pero ninguno de ellos ofrece en la documentacion disponible el mismo esquema de control por propiedades fisicas medibles. Por tanto, la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo genera heightmaps de terreno; no produce texturas, materiales, vegetacion, agua renderizada ni iluminacion (la model card indica que un renderer separado anade materiales, nubes e iluminacion).
- Resolucion fija de 64 x 64 celdas por tesela; las regiones mayores requieren `stitch` con teselas solapadas, lo que incrementa el coste de computo.
- Los archivos ONNX contienen unicamente el denoiser: para un muestreo completo es necesario usar el ZIP o la web, ya que el postprocesado del sampler (restauracion de crestas y conectividad costera) no esta incluido en el ONNX.
- Sensibilidad al sampler: la model card advierte que samplers antiguos pueden dar resultados distintos con los mismos pesos.
- Colision de nombres entre checkpoints: los checkpoints de octubre y diciembre comparten nombre de archivo (`talus-4.pt`); se recomienda verificar el SHA-256 (`SHA256SUMS.txt`) para asegurar que se usa el checkpoint de diciembre.
- Escala fija: el modelo asume 4.032 m de lado y la conversion `9500 * h - 500`; usar otra escala requiere ajustar la configuracion del motor segun la guia de exportacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales de uso.
- No se documentan sesgos ni tasas de alucinacion en el sentido habitual de modelos de lenguaje; el riesgo analogo es la generacion de terrenos fisicamente inverosimiles (por ejemplo, pendientes o relieves fuera de rango) cuando los controles solicitados son incompatibles entre si.
- El repositorio registra 0 descargas y 2 likes en el momento de la consulta, lo que sugiere una adopcion muy limitada y poca validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/osfv/talus
- Paquete Python (ZIP, 90 MB): https://huggingface.co/osfv/talus/resolve/main/talus-4.0.0.zip?download=true
- Checkpoint PyTorch: https://huggingface.co/osfv/talus/resolve/main/talus-4.pt?download=true
- ONNX FP32: https://huggingface.co/osfv/talus/resolve/main/onnx/talus-4.onnx?download=true
- ONNX FP16: https://huggingface.co/osfv/talus/resolve/main/onnx/talus-4.fp16.onnx?download=true
- Metadatos ONNX: https://huggingface.co/osfv/talus/resolve/main/onnx/talus-4.json
- Datos de colocacion: https://huggingface.co/osfv/talus/resolve/main/onnx/talus-4.prior.bin?download=true
- Sumas SHA-256: https://huggingface.co/osfv/talus/resolve/main/SHA256SUMS.txt
- Repositorio GitHub: https://github.com/osfv/talus
- Guia de exportacion a motores: https://github.com/osfv/talus/blob/master/docs/ENGINE_EXPORT.md
- Web oficial y demo: https://talus.tersalabs.com/#generate
- Trailer: https://talus.tersalabs.com/#film
- Ejemplos con semilla 42: https://talus.tersalabs.com/?model=4&type=coastal&seed=42&steps=25&water=0.3#generate
