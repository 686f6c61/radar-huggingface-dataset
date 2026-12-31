# primotion-ai/Paidex

## Resumen

Paidex es una familia de modelos vision-language-action (VLA) para manipulacion diestra desarrollada por Primotion AI. Aprende a partir de videos en primera persona de demostraciones humanas emparejados con trayectorias de mano, y utiliza "dense interaction captions" (descripciones densas de la interaccion) que detallan la escena, lo que hace cada mano y el objetivo de cada accion. Al alinear esas descripciones con el movimiento, el modelo distingue acciones distintas en una misma escena y reconoce habilidades similares entre escenas diferentes.

El repositorio en Hugging Face ocupa 169,3 GB e incluye codigo, tres modelos base, un tokenizador RVQ y checkpoints para cinco benchmarks de simulacion (HandsOn, DexJoCo-X, DexJoCo2, RoboCasa-GR1 y Bench2Dex). El proyecto es reciente: creado el 24 de diciembre de 2026 y actualizado el 31 de diciembre de 2026, con articulo asociado en arXiv (2612.44304) y publicacion de codigo de pre-entrenamiento, post-entrenamiento y RL para robots reales.

Su relevancia actual radica en que combina aprendizaje de trayectorias manuales desde video egocentrico con evaluacion en cinco entornos simulados y soporte declarado para post-entrenamiento en robot real (fine-tuning de demostraciones y RL guiado por Yuheng) mediante un lanzador unificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (existe THIRD_PARTY.md en el repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de la categoria vision-language-action orientado a manipulacion diestra. El entrenamiento combina videos egocentricos de demostraciones humanas con trayectorias de mano, y un tokenizador RVQ incluido en el repositorio. La innovacion metologica principal declarada es el uso de "dense interaction captions": descripciones densas de la escena, de la accion de cada mano y del objetivo de cada accion, alineadas con el movimiento del brazo/mano. Esa alineacion permite separar acciones diferentes en una misma escena y transferir habilidades entre escenas distintas.

El repositorio publica codigo de pre-entrenamiento (`pretrain/README.md`) y de post-entrenamiento (`posttrain/README.md`), asi como adaptadores y checkpoints especificos por benchmark: HandsOn, DexJoCo-X, DexJoCo2, RoboCasa-GR1 y Bench2Dex. Tambien se documenta post-entrenamiento en robot real con fine-tuning por demostracion y refuerzo (RL) guiado por Yuheng a traves del lanzador de Paidex, y un prior articular aprendido para cinematica inversa de cuerpo completo en RoboCasa-GR1. No se proporcionan en la informacion disponible el numero de tokens, la composicion del dataset de pre-entrenamiento ni detalles del bloque vision ni del transformer interno.

## Capacidades

- Generacion de acciones motoras para manipulacion diestra a partir de observaciones visuales y, cuando aplica, instrucciones (el benchmark Paidex-Instruction Following evalua el seguimiento de instrucciones sobre observaciones de EgoDex).
- Control bimanual y de cuerpo completo: RoboCasa-GR1 incluye dos manos diestras y cintura movil; DexJoCo-X mide exito en siete disenos de mano distintos.
- Inferencia multi-entorno: un unico formato de entrada/salida sirve a los cinco checkpoints publicados (HandsOn, DexJoCo-X, DexJoCo2, RoboCasa-GR1, Bench2Dex).
- Soporte para RL en robot real mediante el adaptador `posttrain/adapters/robot` y el lanzador de Paidex.
- Cinematica inversa de cuerpo completo asistida por un prior articular aprendido (RoboCasa-GR1).
- Tokenizacion de trayectorias/acciones mediante RVQ (vector quantization residual) incluida en el repo.
- No se dispone de informacion sobre capacidades multilingues, tool calling, agentes o modo "thinking".

## Casos de uso

- Manipulacion diestra en simulacion: usar Paidex-RoboCasa-GR1 para entrenar y evaluar politicas de manipulacion de sobremesa con dos manos diestras y cintura movil; el checkpoint publicado y su guia de evaluacion permiten reproducir el resultado de 86,17% de exito medio en 24 tareas.
- Adaptacion a diferentes morfologias de mano: emplear Paidex-DexJoCo-X como base para politicas capaces de transferirse entre siete disenos de mano distintos (70,67% de exito medio reportado en training v1), util en lineas de robotica con hardware heterogeneo.
- Generacion de codigo/pipeline de post-entrenamiento en robot real: usar el adaptador `posttrain/adapters/robot` y el lanzador de Paidex para hacer fine-tuning con demostraciones propias y RL guiado por Yuheng sobre un brazo/movil real.
- Benchmarking de seguimiento de instrucciones: emplear Paidex-Instruction Following (1.000 observaciones de EgoDex y 2.000 instrucciones emparejadas que cambian mano actuante u objeto manteniendo imagen y pose inicial fijas) para medir robustez ante cambios de instruccion.
- Investigacion en aprendizaje desde video humano: reproducir el pipeline de pre-entrenamiento publicado con Paidex-Human100K-Dense (videos egocentricos + trayectorias de mano + dense interaction captions) para experimentar con nuevos dominios.
- Evaluacion comparativa de algoritmos de accion: usar los cinco checkpoints con interfaz unificada para comparar variantes de politica (p. ej. HandsOn Core-50, DexJoCo2 Full sincronizado con vision o Bench2Dex compuesto).

## Benchmarks y rendimiento

| Benchmark | Metrica | Paidex |
| :--- | :--- | ---: |
| HandsOn Core-50 | Tasa de exito | 50,3 % |
| DexJoCo-X Training v1 | Tasa de exito media en siete manos | 70,67 % |
| DexJoCo2 Full (Sync, Vision) | Tasa de exito global | 45,52 % |
| RoboCasa-GR1 Tabletop | Tasa de exito media en 24 tareas | 86,17 % |
| Bench2Dex (Composite) | Puntuacion compuesta | 72,32 |
| Bench2Dex (Full) | Tasa de exito | 61,62 % |

No se dispone en la informacion proporcionada de resultados comparativos frente a otros modelos VLA en estos mismos benchmarks.

## Requisitos de hardware

- El repositorio ocupa 169,3 GB e incluye tres modelos base, tokenizador RVQ y cinco checkpoints; cada checkpoint se usa de forma independiente, por lo que el peso a cargar en inferencia sera una fraccion del total (el desglose por checkpoint no esta disponible).
- VRAM por checkpoint, GPU recomendadas y si el modelo cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el repositorio publica codigo de pre-entrenamiento, post-entrenamiento, lanzador propio para robot real y adaptadores; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan modelos comparables de la misma categoria (VLA para manipulacion diestra) ni resultados cruzados frente a ellos.

## Limitaciones y advertencias

- Licencia no declarada en la ficha del repositorio; solo se enlaza un `THIRD_PARTY.md`. Antes de uso comercial o redistribucion, revisar ese archivo y contactar con Primotion AI.
- Idioma y soporte multilingue: no disponible; el model card no describe capacidades linguisticas generales.
- No se han publicado detalles de parametros, arquitectura interna ni alineacion (RLHF/DPO); la reproducibilidad queda limitada al codigo liberado.
- Los resultados publicados proceden de entornos simulados; el rendimiento en robot real no se aporta numericamente.
- El modelo esta orientado a acciones motoras: no es un modelo de chat general ni un LLM; usarlo fuera de robotica requiere validacion especifica.
- Metrica HandsOn Core-50 en 50,3 % y DexJoCo2 Full en 45,52 %: tasas de exito por debajo del 50 % en manipulacion abierta, con margen claro de mejora.
- Riesgo de alucinacion en la interpretacion visual de escenas no evaluado o no documentado en la informacion disponible.
- Repositorio reciente (creado 24 de diciembre de 2026) con 3 likes y 0 descargas: ecosistema de terceros y soporte aun por consolidar.

## Enlaces

- Hugging Face: https://huggingface.co/primotion-ai/Paidex
- Proyecto: https://primotion-ai.github.io/Paidex/
- Articulo (PDF): https://primotion-ai.github.io/Paidex/Paidex.pdf
- arXiv: https://arxiv.org/abs/2612.44304
- HF Paper: https://huggingface.co/papers/2612.44304
- GitHub: https://github.com/primotion-ai/Paidex
- Licencias de terceros: https://huggingface.co/primotion-ai/Paidex/blob/main/THIRD_PARTY.md
- Dataset Paidex-Human100K-Dense: https://huggingface.co/primotion-ai/Paidex/tree/main/datasets/Paidex-Human100K-Dense
- Dataset Paidex-Instruction-Following: https://huggingface.co/primotion-ai/Paidex/tree/main/datasets/Paidex-Instruction-Following
- Pesos: https://huggingface.co/primotion-ai/Paidex/tree/main/weights
- HandsOn: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/handson
- DexJoCo-X: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/dexjoco-x
- DexJoCo2: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/dexjoco2
- RoboCasa-GR1: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/robocasa-gr1
- Bench2Dex: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/bench2dex
- Guia de post-entrenamiento: https://huggingface.co/primotion-ai/Paidex/blob/main/posttrain/README.md
- Adaptador DexJoCo2: https://huggingface.co/primotion-ai/Paidex/tree/main/posttrain/adapters/dexjoco2
- Adaptador robot real: https://huggingface.co/primotion-ai/Paidex/blob/main/posttrain/adapters/robot/README.md
- EgoDex (dataset base): https://github.com/apple-aiml-research/ml-egodex
