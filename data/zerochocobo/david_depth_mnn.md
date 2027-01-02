# zerochocobo/DAViD_Depth_MNN

## Resumen

DAViD_Depth_MNN es una conversion no oficial del modelo DAViD Depth Base de Microsoft al formato MNN (creado por Alibaba), destinada a estimacion de profundidad monocular en imagenes de personas. El artefacto consiste en un unico fichero `david-base-ae3fc2900b52.mnn` de 114.637.484 bytes que almacena los pesos en 8 bits, derivado del original `depth-model-vitb16_384.onnx`.

El modelo original se basa en una arquitectura ViT-B/16 con resolucion de entrada de 384x384 y se distribuye bajo licencia MIT de Microsoft Corporation. Esta version concreta esta publicada por el usuario zerochocobo como conversion independiente, no respaldada por Microsoft, y esta orientada principalmente a inferencia en dispositivo o entornos con MNN.

Su relevancia practica es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye documentacion de rendimiento ni evaluacion exhaustiva de metricas de profundidad. Resulta util si se necesita un checkpoint de estimacion de profundidad para personas en formato MNN con pesos de 8 bits y despliegue ligero, pero debe tratarse con cautela por ser una conversion comunitaria y no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DAViD Depth Base basado en ViT-B/16 con resolucion de entrada 384x384 (inferido del nombre del ONNX original) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision, no generativo de texto) |
| Tipos de cuantizacion | pesos almacenados en 8 bits en formato MNN; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) Microsoft Corporation) |
| Formato de pesos | MNN (`david-base-ae3fc2900b52.mnn`) |

## Arquitectura y entrenamiento

La informacion proporcionada solo permite afirmar que el modelo deriva de `depth-model-vitb16_384.onnx`, lo que sugiere una arquitectura de Vision Transformer de tipo ViT-B/16 con entrada de 384x384 para prediccion de profundidad. El checkpoint publicado en este repositorio ha sido convertido al formato MNN con pesos en 8 bits; no se detalla la metologia de cuantizacion, los datos de calibracion ni si la cuantizacion fue simetrica o asimetrica.

No hay mas informacion sobre datos de entrenamiento, numero de tokens o pares imagen-profundidad, composicion del dataset, tecnicas de refinamiento o procesos de alineacion. Tampoco se indica si el modelo original de Microsoft fue entrenado con perdidas supervisadas o auto-supervisadas. La unica innovacion tecnica documentada es la conversion de formato y el almacenamiento de pesos en 8 bits para reducir el tamano del artefacto a aproximadamente 0,1 GB.

## Capacidades

- Estimacion de profundidad monocular en imagenes o fotogramas de video.
- Orientado especificamente a imagenes de personas, segun la etiqueta `human` de la model card.
- Entrada de imagen con resolucion esperada de 384x384 y salida de mapa de profundidad.
- Ejecucion mediante el runtime MNN, lo que permite despliegue en entornos moviles, embebidos o de bajo consumo.
- No es un modelo generativo de texto: no soporta generacion de lenguaje, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica ni se documentan.
- Modo de pensamiento, vision general, audio u otras modalidades: no disponibles.

## Casos de uso

- Efecto retrato o desenfoque selectivo en aplicaciones moviles: el modelo estima una mapa de profundidad sobre imagenes de personas y permite aplicar un desenfoque de fondo en tiempo de ejecucion con MNN, reduciendo el coste de un modelo de segmentacion personalizado.
- Integracion en apps de videollamada con procesado local: al ejecutarse con MNN y pesos de 8 bits, puede incorporarse a clientes de videoconferencia para separar al hablante del fondo sin enviar video a la nube.
- Pruebas de integracion en pipelines MNN: sirve como checkpoint de referencia para validar el soporte de operaciones de estimacion de profundidad en un runtime MNN antes de sustituirlo por un modelo propio.
- Generacion de mapas de profundidad en imagen de producto o archivo historico de retratos: util para retroiluminar, reencuadrar o aplicar efectos 3D ligeros a fotografias de personas ya existentes.
- Prototipado academico de estimacion de profundidad en entornos de recursos limitados: permite reproducir el comportamiento base de DAViD Depth con un fichero de 114 MB, sin depender de PyTorch ni de ONNX Runtime.
- Validacion comparativa de cuantizacion: el repositorio puede usarse para medir la degradacion de precision de un ViT-B/16 de profundidad al pasar de ONNX a MNN con pesos de 8 bits frente al modelo original de Microsoft.
- Control de calidad en aplicaciones de edicion capilar o belleza digital: el mapa de profundidad del rostro y el cuerpo puede guiar mascaras de retoque localizadas en apps de fotografia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de error absoluto medio (MAE), delta thresholds, latencia ni throughput para esta conversion MNN ni para el modelo original en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 114.637.484 bytes (aproximadamente 109 MiB) en 8 bits; el consumo total depende de las activaciones del ViT-B/16 a 384x384 y del runtime MNN, pero no se proporciona una cifra oficial.
- GPU recomendadas: no disponible; MNN esta orientado principalmente a backend CPU, Vulkan y aceleradores moviles.
- Compatibilidad con GPU de consumo: el peso reducido sugiere que puede ejecutarse en GPU integradas o moviles, pero no hay confirmacion oficial de latencia ni de soporte CUDA.
- Opciones de despliegue: MNN (runtime y CLI propios de Alibaba); vLLM, llama.cpp, Ollama y TGI no son aplicables a este formato y tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos alternativos en la informacion proporcionada; no hay comparativas publicadas con MiDaS, ZoeDepth, Depth Anything ni con el DAViD original en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAViD_Depth_MNN | no disponible | no aplica | no disponible | MIT | Hugging Face, 0 descargas |
| Alternativas de profundidad monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversion no oficial: el autor declara explicitamente que no es una version de Microsoft y solo se han modificado el formato de fichero y la precision de los pesos.
- Degradacion potencial por cuantizacion a 8 bits: no se documenta la perdida de precision frente al ONNX original, por lo que el rendimiento real en produccion es incierto.
- Especializacion en personas: la etiqueta `human` indica que el modelo esta pensado para imagenes de personas; su comportamiento en escenas generales o sin humanos no esta validado.
- Sesgos conocidos: no disponible; al no documentarse el dataset de entrenamiento no pueden evaluarse sesgos de genero, edad, tono de piel ni sesgos geograficos.
- Riesgo de alucinacion geometrica: los modelos de profundidad monoculares pueden producir bordes imprecisos, profundidades invertidas o artefactos en oclusiones y superficies reflectantes; no hay evaluacion publicada para este checkpoint.
- Licencia MIT heredadad del modelo original: permite uso comercial con atribucion a Microsoft Corporation; no obstante, al ser una conversion comunitaria sin revision oficial, el usuario asume el riesgo de la integridad de los pesos y de los ficheros.
- Repositorio sin traccion: 0 descargas y 0 likes, creado el 2027-01-02 y actualizado en la misma fecha; no hay senales de mantenimiento ni soporte.
- SHA-256 del fichero publicado: `ae3fc2900b5227cd2b26110bf5ca8013988cde9a6ab0a8553e8caefe76abd832`; conviene verificarlo al desplegar.
- Idiomas y texto no aplican: cualquier uso fuera de vision requiere un modelo distinto.

## Enlaces

- Hugging Face: https://huggingface.co/zerochocobo/DAViD_Depth_MNN
- Repositorio DAViD de Microsoft: https://github.com/microsoft/DAViD
- Model card original de DAViD Depth: https://github.com/microsoft/DAViD/blob/main/model_cards/depth_model.md
- Runtime MNN de Alibaba: https://github.com/alibaba/MNN
