# Tbs4y/DDColor

## Resumen

DDColor es un modelo de colorizacion automatica de imagenes que transforma fotografias en escala de grises en imagenes a color realistas. Fue desarrollado por Xiaoyang Kang, Tao Yang, Wenqi Ouyang, Peiran Ren, Lingzhi Li y Xuansong Xie, y presentado en ICCV 2023 bajo el titulo "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders". La version aqui documentada es una conversion a ONNX (opset 17) realizada por el usuario Tbs4y, pensada para su ejecucion en el navegador mediante ONNX Runtime Web.

El modelo emplea una arquitectura de doble decodificador (dual decoder) que combina un codificador ConvNeXt con un decodificador basado en consultas (queries) para predecir los canales cromaticos a* y b* en el espacio de color CIE L*a*b*. Se ofrecen dos variantes: DDColor Tiny (codificador ConvNeXt-T, unos 110 MB en ONNX) y DDColor Large (codificador ConvNeXt-L, unos 457 MB), siendo esta ultima el modelo por defecto de los autores.

La relevancia de esta ficha radica en que la conversion a ONNX con pesos en float16 y computo en float32 permite desplegar el modelo en entornos web y de borde sin necesidad de PyTorch, manteniendo una fidelidad numerica verificada frente al modelo original (diferencias medias en a*/b* de 0,003 a 0,027 y PSNR final de 61,9 a 71,7 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual decoder con codificador ConvNeXt (Tiny: ConvNeXt-T; Large: ConvNeXt-L), 100 queries, 3 escalas, 9 capas de decodificador, normalizacion espectral |
| Parametros totales | No disponible (el repositorio indica 110.830.813 bytes para Tiny y 456.805.932 bytes para Large en ONNX fp16w) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Pesos en float16 con computo en float32 (fp16w); exportacion original en float32 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) y PyTorch (.pth originales en `original/`) |

## Arquitectura y entrenamiento

DDColor utiliza un esquema de doble decodificador sobre un codificador ConvNeXt. La red recibe como entrada la luminancia de la imagen (canal L* del espacio CIE L*a*b*) representada como una imagen RGB en grises con valores entre 0 y 1, y predice los canales cromaticos a* y b*. El decodificador emplea 100 consultas (queries), 3 escalas y 9 capas, con normalizacion espectral en la capa final. La normalizacion ImageNet esta integrada dentro del grafo ONNX.

El entrenamiento original se describe en el articulo de ICCV 2023, pero la model card no proporciona detalles sobre el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision). La conversion a ONNX pliega la normalizacion espectral en pesos planos y reescribe dos operaciones (LayerNorm por canales y el einsum final como MatMul) para compatibilidad con ONNX Runtime Web. Los pesos de al menos 1024 valores se almacenan en float16 con un Cast a float32 antes de cada uso, de modo que el computo se realiza en float32 a partir de pesos redondeados.

## Capacidades

- Colorizacion automatica de fotografias en escala de grises a color realista.
- Prediccion de los canales cromaticos a* y b* en espacio CIE L*a*b* (D65, gamma sRGB).
- Procesamiento de imagenes de cualquier resolucion cuyas dimensiones H y W sean multiplos de 32 (entrenado a 512x512).
- Ejecucion en navegador mediante ONNX Runtime Web (WebAssembly) con resultados identicos a la ejecucion nativa.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio o vision mas alla de la colorizacion.

## Casos de uso

- Restauracion de fotografias historicas en archivos y museos: el modelo permite colorizar imagenes en blanco y negro de forma automatica, y su version ONNX puede integrarse en visores web para que los usuarios previsualicen la colorizacion sin instalar software.
- Edicion fotografica en el navegador: al ejecutarse con ONNX Runtime Web, el modelo puede incorporarse a aplicaciones web de retoque que ofrezcan colorizacion instantanea en el cliente, sin enviar imagenes a un servidor.
- Digitalizacion de material audiovisual antiguo: la variante Large (ConvNeXt-L) ofrece mayor fidelidad cromatica (PSNR de 65,4 a 71,7 dB) y es adecuada para pipelines de restauracion por lotes en servidor.
- Aplicaciones moviles y de borde: la variante Tiny (110 MB en ONNX fp16w) reduce el coste de almacenamiento y computo, lo que facilita su despliegue en dispositivos con recursos limitados.
- Prototipado rapido en investigacion: la exportacion ONNX con dimensiones H y W dinamicas permite integrar el modelo en cuadernos y scripts de analisis de imagen sin dependencias de PyTorch.
- Demostraciones interactivas en linea: el modelo puede servirse como demo web para comparar colorizaciones entre las variantes Tiny y Large sobre una misma fotografia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta verificaciones numericas de la conversion:

| Verificacion | Resultado |
|---|---|
| Diferencia maxima en a*/b* entre exportacion float32 y PyTorch oficial (256, 384 y 512 px) | Inferior a 1,1e-3 (sobre valores hasta ±260) |
| Diferencia media en a*/b* entre fp16w y float32 (5 fotos a 512 px) | 0,003 a 0,027 |
| PSNR RGB final (Tiny) | 61,9 a 71,7 dB |
| PSNR RGB final (Large) | 65,4 a 71,7 dB |
| ONNX Runtime Web 1.31.1 (WebAssembly) frente a nativo | Salida identica |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los archivos ONNX, la variante Tiny requiere aproximadamente 110 MB de pesos y la Large unos 457 MB, a lo que se suman las activaciones intermedias.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo puede ejecutarse en CPU (las verificaciones se realizaron en CPU con ONNX Runtime 1.23) y en navegador via WebAssembly.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM para la variante Tiny y 2-4 GB para la Large, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: ONNX Runtime (nativo y Web), con soporte para WebAssembly; el modelo original puede ejecutarse con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con otros modelos de colorizacion en la informacion proporcionada. Como referencia estructural, el modelo original DDColor (piddnad/DDColor-models) es la fuente de los pesos aqui convertidos, con licencia Apache 2.0 y las mismas dos variantes (Tiny y Large). No se han encontrado en la informacion disponible otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo de colorizacion, puede producir resultados cromaticos poco realistas en escenas con iluminacion atipica o dominantes cromaticas inusuales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede inventar colores plausibles que no correspondan a la realidad de la escena original.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin capacidades linguisticas). Las dimensiones de entrada deben ser multiplos de 32.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribucion y sin garantias. La licencia se mantiene sin cambios respecto al repositorio DDColor original.
- Caveats para produccion: el modelo se distribuye con 0 descargas y 0 likes en el momento de la consulta, y su fecha de creacion es 2026-12-20, lo que sugiere que es una conversion reciente sin validacion comunitaria. La fidelidad de la conversion esta verificada numericamente, pero no se han publicado evaluaciones de calidad perceptual (por ejemplo, FID) en la informacion disponible. El computo se realiza en float32 aunque los pesos esten en float16, por lo que el ahorro de memoria es de almacenamiento, no de precision de calculo.

## Enlaces

- Hugging Face: https://huggingface.co/Tbs4y/DDColor
- Repositorio de codigo DDColor: https://github.com/piddnad/DDColor
- Pesos originales: https://huggingface.co/piddnad/DDColor-models
- Articulo (ICCV 2023): DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders (Kang, Yang, Ouyang, Ren, Li, Xie)
