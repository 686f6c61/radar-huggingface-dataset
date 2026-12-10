# qualcomm-ai-hub-community/Qwen3.5-4B-NPU-fraQtl

## Resumen

Qwen3.5-4B-NPU-fraQtl es una cuantizacion Q4_0 en formato GGUF del modelo Qwen3.5-4B de Alibaba Qwen, optimizada especificamente para ejecucion en la NPU Hexagon de los SoC Snapdragon mediante llama.cpp. La publica el espacio de comunidad qualcomm-ai-hub-community, con la conversion atribuida al colaborador fraQtl, y esta pensada para inferencia en dispositivo (edge/on-device) en telefonos y portatiles ARM con aceleracion NPU.

El modelo base Qwen3.5-4B es un transformer denso de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a generacion de texto, razonamiento, codigo y uso de herramientas. Esta ficha se centra en la variante cuantizada, cuyo interes principal no es el modelo en si sino la metodologia de cuantizacion: el autor publica mediciones de divergencia KL frente al modelo original en bf16 y resultados en benchmarks de tool calling (BFCL v4), con el objetivo de demostrar que su Q4_0 preserva mejor el comportamiento del original que otras cuantizaciones de referencia como la de unsloth o AutoRound de Intel.

La relevancia actual es doble: por un lado, permite ejecutar un modelo de 4B con capacidades de function calling en hardware movil sin conexion; por otro, documenta de forma inusualmente rigurosa el impacto de la cuantizacion en tareas de agente (saber cuando no invocar una herramienta), un aspecto habitualmente ignorado en las fichas de modelos cuantizados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-4B); pesos en GGUF para llama.cpp con backend NPU Hexagon |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 (fichero principal v2 de 2.583.180.384 bytes); variante Q4_0 "decline" (v1 con correccion de escala); referencias a IQ4_NL y AutoRound Q4_0 como comparativas |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); tamano del repo 7,8 GB |
| Backend de inferencia | NPU Hexagon (Snapdragon), todas las operaciones en NPU segun el autor |
| Metodo de cuantizacion | Q4_0 con imatrix, ajuste propio del autor (fraQtl) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 4,2 mil millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del Qwen3.5-4B original; esos datos corresponden a la ficha del modelo base Qwen/Qwen3.5-4B y no se reproducen aqui.

La innovacion tecnica de esta variante esta en el proceso de cuantizacion. El autor parte de una cuantizacion Q4_0 con matriz de importancia (imatrix) y aplica un ajuste propio que reduce la divergencia KL respecto al modelo en bf16 sin aumentar el tamano del fichero (de hecho, 41.024 bytes menos que el Q4_0 de unsloth). Segun las mediciones publicadas, la version v2 reduce la KL de tarea un 38,1 % (intervalo del 95 %: -42,1 a -33,9) y la KL general un 27,2 % (-33,7 a -20,2) frente a unsloth Q4_0, con KL absolutas de 0,02874 (tarea) y 0,02092 (general). La KL se mide sobre 144 ventanas de texto congeladas con bootstrap pareado. El objetivo declarado es preservar el comportamiento del original, en particular la capacidad de decidir cuando no llamar a una herramienta, manteniendo todas las operaciones en la NPU del Snapdragon.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, categoria conversational).
- Razonamiento y conocimiento general, evaluado en MMLU-Pro (45,55 en la variante cuantizada).
- Razonamiento matematico, evaluado en GSM8K (93,10).
- Generacion de codigo, evaluado en HumanEval+ (75,61) y MBPP+ (62,91).
- Seguimiento de instrucciones, evaluado en IFEval prompt strict (80,96).
- Tool calling / function calling: soporta llamadas simples, multiples y paralelas, evaluado en BFCL v4 live.
- Capacidad de decidir cuando no invocar una herramienta (irrelevance), con 654 aciertos sobre 884 prompts en la version v2.
- Ejecucion en dispositivo con todas las operaciones en la NPU Hexagon de Snapdragon, sin conexion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: los benchmarks se ejecutan con thinking desactivado; no se documenta el comportamiento con thinking activo en esta variante.

## Casos de uso

- Asistentes de voz y chat en movil sin conexion: el modelo cabe en 2,58 GB y se ejecuta integramente en la NPU del Snapdragon, lo que permite un asistente conversacional local con consumo de bateria reducido y sin enviar datos a la nube.
- Agentes de automatizacion en el dispositivo: gracias al soporte de tool calling simple, multiple y paralelo, puede orquestar funciones locales (calendario, contactos, ajustes del sistema) en un telefono o portatil ARM.
- Enrutamiento de intenciones en aplicaciones moviles: su capacidad de decidir cuando no llamar a una herramienta (654/884 en BFCL v4 irrelevance) lo hace util como clasificador de si una peticion requiere accion o es solo conversacion.
- Asistencia a la programacion offline: con 75,61 en HumanEval+ y 62,91 en MBPP+, puede integrarse en editores o IDEs moviles para autocompletado y explicacion de codigo sin conexion.
- Procesamiento de documentos y extraccion de datos en campo: en escenarios sin cobertura (inspeccion, logistica, sanidad rural) el modelo puede resumir y estructurar texto localmente.
- Prototipado y evaluacion de cuantizaciones: el repositorio incluye metodologia reproducible (KL, BFCL, MMLU-Pro) que sirve como referencia para equipos que necesiten evaluar el impacto de la cuantizacion en tareas de agente antes de desplegar.
- Educacion y tutoria personalizada en dispositivo: respuestas de matematicas y explicaciones paso a paso (GSM8K 93,10) en tablets o portatiles sin dependencia de red.

## Benchmarks y rendimiento

Resultados publicados por el autor, decodificacion greedy y thinking desactivado. La columna fraQtl corresponde al fichero v2 (tool calling) y al fichero v1 con correccion de escala (respuestas); el autor indica que v2 da respuestas identicas salvo +/-1 en IFEval.

| Benchmark | fraQtl Q4_0 | unsloth Q4_0 | Original bf16 |
|---|---|---|---|
| BFCL v4 live, total (2.251) | 1.729 | 1.681 | 1.751 |
| BFCL v4 live, tool calls (1.351) | 1.063 | 1.063 | 1.048 |
| BFCL v4 live, no llamar (884) | 654 | 606 | 691 |
| MMLU-Pro (12.032) | 45,55 | 45,23 | 46,82 |
| GSM8K (1.319) | 93,10 | 92,95 | 92,95 |
| IFEval prompt strict (541) | 80,96 | 80,59 | 83,18 |
| HumanEval+ (164) | 75,61 | 73,78 | 78,66 |
| MBPP+ (399) | 62,91 | 60,65 | 61,90 |

Datos adicionales de fidelidad (KL frente a bf16, menor es mejor):

| Fichero | Bytes | KL tarea | KL general |
|---|---|---|---|
| unsloth Q4_0 | 2.583.221.408 | 0,04641 | 0,02874 |
| AutoRound Q4_0 (Intel) | 2.611.782.976 | 0,03634 | 0,02130 |
| fraQtl Q4_0 v1 | 2.583.180.384 | 0,02888 | 0,02058 |
| fraQtl Q4_0 v2 | 2.583.180.384 | 0,02874 | 0,02092 |

El autor senala que las diferencias de precision frente a unsloth no son estadisticamente significativas (p > 0,28 en MMLU-Pro, GSM8K, IFEval, HumanEval+ y MBPP+); la ventaja significativa esta en la reduccion de respuestas correctas del original que se rompen (89 frente a 148) y en la tasa de rechazo correcto de llamadas (+48, cota inferior del 95 %: +31,8). No se han publicado datos de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_0 ocupa 2,58 GB; se necesita al menos esa cantidad de memoria accesible por la NPU o GPU, mas overhead de contexto y runtime de llama.cpp.
- Hardware objetivo: SoC Snapdragon con NPU Hexagon; el autor reporta pruebas en Snapdragon 8 Elite Gen 5 con todas las operaciones en NPU y la misma velocidad que el Q4_0 de unsloth.
- GPU de escritorio: no se documenta compatibilidad especifica; al ser GGUF puede ejecutarse en CPU y en GPUs consumer (RTX 3060 12 GB, RTX 4060, RTX 4090) mediante llama.cpp, aunque la optimizacion NPU no aplica.
- Cabe en GPU consumer: si, con 2,58 GB de pesos cualquier GPU con 4 GB o mas de VRAM puede alojarlo en cuantizacion Q4_0.
- Opciones de despliegue: llama.cpp con backend NPU Hexagon (objetivo principal), llama.cpp en CPU/GPU; Ollama y vLLM no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se indica paridad de velocidad con unsloth Q4_0 en Snapdragon 8 Elite Gen 5.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | BFCL v4 live | MMLU-Pro | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-NPU-fraQtl (v2) | 4,2 B | GGUF Q4_0, 2,58 GB | no disponible | 1.729 | 45,55 | Apache 2.0 |
| Qwen3.5-4B-GGUF (unsloth) | 4,2 B | GGUF Q4_0, 2,58 GB | no disponible | 1.681 | 45,23 | Apache 2.0 |
| Qwen3.5-4B (original) | 4,2 B | bf16 | no disponible | 1.751 | 46,82 | Apache 2.0 |
| Qwen3.5-4B AutoRound Q4_0 (Intel) | 4,2 B | Q4_0, 2,61 GB | no disponible | no disponible | no disponible | Apache 2.0 |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de fidelidad respecto al bf16: en MMLU-Pro el modelo cuantizado obtiene 45,55 frente a 46,82 del original, y en IFEval 80,96 frente a 83,18.
- El autor reporta que la variante rompe 89 respuestas correctas del original en BFCL v4 (frente a 148 de unsloth), por lo que persiste una degradacion medible en tool calling.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue en la documentacion proporcionada; no debe asumirse cobertura mas alla del ingles sin verificacion.
- Riesgo de alucinacion inherente a un modelo de 4B: no se han publicado evaluaciones especificas de factualidad ni de tasa de alucinacion.
- La optimizacion esta ligada a la NPU Hexagon de Snapdragon; fuera de ese hardware se pierde la ventaja de rendimiento y se depende de llama.cpp en CPU/GPU.
- No se documenta la longitud de contexto efectiva tras la cuantizacion; conviene validarla antes de desplegar en produccion con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener terminos adicionales que deben revisarse en su ficha original.
- El repositorio contiene varios ficheros (v1, v2 y variante "decline") con comportamientos ligeramente distintos; es necesario fijar el sha256 del fichero elegido para garantizar reproducibilidad.
- La model card incluye afirmaciones del autor sobre mejoras; las diferencias de precision frente a unsloth no son estadisticamente significativas, por lo que la ventaja principal es la fidelidad KL y la tasa de rechazo correcto, no la precision bruta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.5-4B-NPU-fraQtl
- Repositorio canonico del autor: https://huggingface.co/fraQtl/Qwen3.5-4B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizacion de referencia unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
