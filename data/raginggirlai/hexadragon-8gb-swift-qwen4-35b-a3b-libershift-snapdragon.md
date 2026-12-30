# RagingGirlAI/HexaDragon-8GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon

## Resumen

HexaDragon-8GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon es una compresion de un modelo MoE derivado de Swift-Qwen4-35B-A3B (UkisAI), en su variante sin censura LiberShift de akumaburn. La publica RagingGirlAI dentro de la familia HexaDragon, cuyo objetivo declarado es ejecutar modelos grandes en equipos Snapdragon X con 8 GB de memoria, empleando CPU y NPU (Hexagon) de forma conjunta.

El paquete no principal no es un GGUF al uso para llama.cpp: el peso principal es un archivo propietario `.hd16` de 13,5 GB que solo lee el motor propio HexaDragon-8GB v1.1 (Rust, Linux/ARM64, probado en Omarchy). La longitud de contexto, el numero exacto de parametros activos y los datos de entrenamiento no constan en la informacion disponible.

Su relevancia es experimental: documenta una receta de cuantizacion generada por un agente de "recursive self-improvement" y un esquema de descarga de expertos desde SSD (con una tabla de n-gramas de 11,5 GB que permanece en disco) para reducir la huella en RAM. El repositorio pesa 26,1 GB, pero solo una parte reside en memoria durante la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, etiquetas `qwen4_moe`, `moe`) con MTP y decodificacion especulativa |
| Parametros totales | 20.480.458.752 segun metadatos del Hub (la nomenclatura del repo indica 35B-A3B); discrepancia no aclarada en la documentacion |
| Parametros activos | No disponible (la nomenclatura "A3B" sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Receta propietaria "RSI8-52", formato `.hd16`; componentes auxiliares en IQ4_NL y Q8_0; borrador de 1.0 bits |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hd16` (principal), GGUF (tabla de n-gramas, proyector de vision y draft), motor propio en `engine-omarchy-v1` |

## Arquitectura y entrenamiento

La arquitectura base es un MoE de tipo Qwen4 con Mixture-of-Transformers? No: con Multi-Token Prediction (`mtp`) y decodificacion especulativa, mas un modulo de vision (`image-text-to-text`) que se distribuye como proyector aparte (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`, 0,6 GB). El modelo parte de Swift-Qwen4-35B-A3B-LiberShift, una variante "abliterated"/uncensored de Swift-Qwen4-35B-A3B. No hay informacion sobre volumen de tokens, composicion del dataset ni alineamiento (RLHF/DPO) en la ficha.

La innovacion declarada es la compresion: la receta `RSI8-52` proviene de una version anterior del linaje (Qwen4-35B-A3B Chiseled) en la que un agente automatizado itera construyendo, midiendo y modificando el proceso. Segun la model card, los pesos se derivan de su original de 8 bits; solo la tabla de n-gramas y el proyector de vision se toman del modelo base. El motor HexaDragon-8GB reparte el trabajo entre expertos en SSD (en RAM solo en torno a la decima parte de ellos) con lectura bajo demanda, utiliza el draft de 0,4 GB para especulacion y ejecuta en CPU y NPU Snapdragon. Advertencia del propio autor: la tabla de n-gramas no debe cargarse en RAM.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Entrada multimodal de imagen y texto mediante proyector de vision (`mmproj` Q8_0).
- Decodificacion especulativa con modelo borrador MTP de 1,0 bits.
- Ejecucion en dispositivo sobre Snapdragon X (CPU + NPU Hexagon) en Linux ARM64.
- Variante sin censura ("abliterated", "uncensored"), es decir, sin mecanismos de rechazo incorporados.
- Codigo y capacidades de agente: la model card incluye un prompt orientado a conectarse con agentes de programacion (OpenCode, Claude Code, Codex), pero no documenta tool calling ni razonamiento multi-paso.
- Se mencionan etiquetas `recursive-self-improvement` como parte del proceso de construccion, no como una funcion de inferencia documentada.

## Casos de uso

- Asistente de programacion en portatil Snapdragon X con 8 GB: el motor HexaDragon-8GB expone un servidor local en `http://127.0.0.1:8080` al que se puede conectar un agente de codigo via HTTP; el reparto SSD/RAM permite sostener un MoE grande donde un modelo denso equivalente no cabria.
- Descripcion y analisis de imagenes en el borde: el proyector de vision de 0,6 GB permite consultas image-text-to-text sin enviar datos a la nube.
- Investigacion sobre inferencia de MoE fuera del chip: util para medir latencia de lectura de expertos desde SSD y el impacto de la tabla de n-gramas como cache de especulacion.
- Evaluacion de cuantizaciones agresivas: comparar la salida del `.hd16` de 13,5 GB con el original de 8 bits del modelo base para cuantificar perdida de calidad.
- Testing de seguridad y red-teaming: al ser un modelo sin salvaguardas, sirve para auditar respuestas perjudiciales en entornos controlados de investigacion (uso declarado por el autor: solo investigacion).
- Prototipado de pipelines especulativos: reutilizar el draft de 1,0 bits para medir tasas de aceptacion de tokens sobre un MoE con decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las mediciones completas se hicieron sobre Qwen4-35B-A3B Chiseled, pero no se incluyen cifras.

## Requisitos de hardware

- RAM objetivo: 8 GB (version HexaDragon-8GB); existe una version de 16 GB y otra de 32 GB publicadas por el mismo autor.
- VRAM: no aplica, el motor usa CPU + NPU; no hay version CUDA documentada.
- Descarga necesaria: 26,1 GB entre `.hd16` (13,5 GB), tabla de n-gramas (11,5 GB), proyector (0,6 GB) y draft (0,4 GB), mas el directorio del motor.
- GPU recomendadas: no disponible; el hardware objetivo son portatiles con Snapdragon X (NPU Hexagon) y 8 GB o mas de memoria, sobre Linux ARM64.
- No cabe en GPU de consumo en su forma actual (no hay backend CUDA ni GGUF ejecutable para llama.cpp).
- Despliegue: motor propietario `engine-omarchy-v1` (HexaDragon-8GB v1.1, Rust, probado en Omarchy Linux), con el motor alternativo ToRc recomendado por el autor como opcion amigable; el autor desaconseja HexaDragon para produccion y pide voluntarios para portar el motor a Windows.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware objetivo | Contexto | Licencia | Motor |
|---|---|---|---|---|---|---|
| HexaDragon-8GB Swift-Qwen4-35B-A3B-LiberShift | 20,48B en metadatos (nomenclatura 35B-A3B) | `.hd16` + GGUF auxiliares | Snapdragon X 8 GB, Linux ARM64 | No disponible | Apache 2.0 | HexaDragon-8GB (propio) |
| Swift-Qwen4-35B-A3B-LiberShift (akumaburn) | 35B-A3B (sin confirmar) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Swift-Qwen4-35B-A3B (UkisAI) | 35B-A3B (sin confirmar) | No disponible | No disponible | No disponible | No disponible | No disponible |
| HexaDragon-16GB / 32GB (mismo autor) | Mismo linaje | `.hd16` | Snapdragon 16/32 GB | No disponible | Apache 2.0 | HexaDragon |

No se dispone de benchmarks que permitan comparar el rendimiento con otra familia como referencia.

## Limitaciones y advertencias

- Modelo sin censura ("uncensored", "abliterated"): puede generar contenido falso, ofensivo o perjudicial; el propio autor lo indica para uso exclusivo de investigacion.
- No es compatible con llama.cpp ni herramientas GGUF convencionales: el peso principal es `.hd16` y requiere el motor propio.
- El motor y su documentacion estan probados unicamente en Linux ARM64 con Snapdragon; no hay soporte Windows publicado.
- La tabla de n-gramas de 11,5 GB debe permanecer en SSD: cargarla en RAM excede el presupuesto de 8 GB.
- Contexto, parametros activos y datos de entrenamiento no estan documentados, lo que impide dimensionar pliegues de memoria para prompts largos.
- Discrepancia entre los 20,48B de parametros del Hub y la nomenclatura 35B-A3B, sin explicacion en la ficha.
- Idiomas limitados a ingles y chino; el castellano no esta declarado.
- Riesgo alto de alucinacion al tratarse de una cuantizacion agresiva de un modelo ya modificado, sin evaluaciones publicadas.
- Aunque la licencia es Apache 2.0, el modelo hereda base de terceros; revisar `NOTICE` antes de uso comercial.
- Cero descargas y cero "likes" en el momento de la consulta: sin validacion externa de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Linaje Swift-Qwen4-35B-A3B (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante previa con la receta RSI: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Version 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon
- Motor alternativo ToRc: https://github.com/Rendeverance/ToRc
- Proyecto Omarchy: https://omarchy.org
- Motor propio: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/tree/main/engine-omarchy-v1
- Guia de arranque: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/engine-omarchy-v1/README.md
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/LICENSE
- Creditos: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/NOTICE
- Comunidad: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/discussions
