# tiagotmaia/nexusgeo-qwen3-4b-v2-GGUF

## Resumen

NexusGeo Qwen3-4B v2 es un ajuste fino mediante QLoRA del modelo base Qwen/Qwen3-4B, desarrollado por Tiago Felipe Arruda Maia (profesor del Departamento de Geología de la Universidad Federal de Amazonas, UFAM) dentro del proyecto NexusGeo IA. El modelo está diseñado como asistente de geociencias con salida estructurada en JSON, pensado para ejecutarse localmente en una estación de trabajo y resolver tareas de enrutamiento de flujos de trabajo geocientíficos y extracción de etiquetas con conformidad estricta de esquema.

Se distribuye exclusivamente en formato GGUF con cuantización Q4_K_M (2.497.280.608 bytes, aproximadamente 2,33 GiB), lo que lo hace desplegable en hardware de consumo mediante Ollama o llama.cpp. El modelo conserva la arquitectura transformer densa del Qwen3-4B original, con 4.022.468.096 parámetros totales, y está entrenado sobre un dataset conductual bilingüe (portugués de Brasil e inglés) orientado a flujos geocientíficos.

Su relevancia radica en el enfoque: no busca competir en conocimiento geológico general, sino garantizar salida JSON válida y enrutamiento determinista de intenciones dentro de una aplicación concreta (NexusGeo IA), con temperatura 0 y semilla fija como configuración recomendada. La licencia Apache-2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada `num_ctx=32000`; contexto nativo del Qwen3-4B base) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | Ingles y portugues de Brasil |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`nexusgeo-qwen3-4b-v2-Q4_K_M.gguf`, 2.497.280.608 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parametros con soporte de contexto largo y modo de razonamiento (etiquetas think) en su version original. Sobre esa base se aplico un ajuste QLoRA con cuantizacion 4-bit NF4 y doble cuantizacion, seguido de la fusion del adaptador LoRA en los pesos base y una conversion posterior a GGUF con cuantizacion Q4_K_M (k-quant de 4 bits, variante media).

El entrenamiento se realizo sobre un dataset conductual bilingue (portugues de Brasil e ingles) especifico para flujos de trabajo geocientificos, denominado internamente nexusgeoia_behavior_v2. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La innovacion principal no es arquitectonica sino de comportamiento: el modelo esta condicionado para emitir exclusivamente un objeto JSON valido, sin markdown, sin bloques de codigo y sin razonamiento fuera del JSON, lo que lo convierte en un componente de enrutamiento y extraccion dentro de un pipeline mayor.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y portugues de Brasil.
- Salida estructurada en JSON con conformidad estricta de esquema (declarada al 100 % en el benchmark del autor).
- Enrutamiento de flujos de trabajo geocientificos: clasificacion en codigos como `consulta_direta`, `triagem_area`, `hidrogeologia` y `sondagem`.
- Clasificacion de intencion de fuente: `LOCAL_ONLY`, `RIGEO_ONLY`, `HIBRIDO`, `ANA_ONLY`.
- Etiquetado de gobernanza de datos: formato (`contrato` / `texto_livre`), clasificaciones (`OBSERVED` / `INFERRED`) y veredicto (`PASS` / `HOLD` / `FAIL`).
- Extraccion de entidades y campos estructurados en contextos de geologia y prospeccion.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible; el modelo esta orientado a tareas de un solo paso con salida JSON.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento: heredado del Qwen3-4B base, aunque el entrenamiento conductual penaliza la salida de razonamiento fuera del JSON.

## Casos de uso

- Enrutamiento de consultas en un asistente geocientifico: el modelo recibe la pregunta del usuario y los metadatos de disponibilidad de documentos locales, y devuelve un JSON con el flujo de trabajo y la intencion de fuente, permitiendo que la aplicacion decida si consultar indices locales, servicios externos o bases de datos hidrogeologicas.
- Extraccion estructurada de fichas de prospeccion: a partir de texto libre sobre anomalias geoquimicas o campanas de sondeo, el modelo emite un objeto JSON con campos normalizados listos para insertar en una base de datos relacional.
- Validacion de gobernanza de datos: clasificacion de afirmaciones como observadas o inferidas y emision de veredictos PASS/HOLD/FAIL, util en flujos de auditoria de informes geologicos donde se exige trazabilidad de la evidencia.
- Asistente local sin conexion en campo: al ejecutarse con Ollama o llama.cpp en un portatil con GPU de consumo, permite usar el modelo en entornos sin acceso a internet, habitual en campanas de campo geologicas.
- Preprocesamiento en pipelines de datos geocientificos: normalizacion de texto libre a JSON para alimentar etapas posteriores (ETL, indexacion, busqueda semantica) con bajo coste computacional.
- Clasificacion de documentos tecnicos en portugues e ingles: identificacion del tipo de documento y de la fuente de datos implicada, aprovechando el entrenamiento bilingue y el contexto de 32.000 tokens para documentos extensos.
- Componente de evaluacion de comportamiento en tests automatizados: el propio modelo se usa como evaluador de conformidad de esquema dentro del proyecto NexusGeo IA, con temperatura 0 y semilla fija para reproducibilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Tarea | Metrica | Valor |
|---|---|---|---|
| NexusGeoIA Behavior Benchmark v2 (`nexusgeoia_behavior_v2`) | Geoscientific Workflow Routing & Structured Extraction | JSON Schema Conformance (%) | 100 |
| NexusGeoIA Behavior Benchmark v2 (`nexusgeoia_behavior_v2`) | Geoscientific Workflow Routing & Structured Extraction | Label / Schema Accuracy (%) | 62 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con la cuantizacion Q4_K_M, mas el espacio de cache KV correspondiente al contexto configurado.
- Con contexto de 32.000 tokens, el cache KV incrementa notablemente el consumo; se recomienda al menos 8 GB de VRAM para `num_ctx=32000` y 4-6 GB para contextos reducidos (4.000-8.000 tokens).
- GPU recomendadas: cualquier GPU con 6-8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100). El modelo es sobradamente pequeno para GPUs de centro de datos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna con 6 GB o mas; tambien puede ejecutarse en CPU con llama.cpp a velocidad reducida.
- Opciones de despliegue: Ollama (`ollama pull hf.co/tiagotmaia/nexusgeo-qwen3-4b-v2-GGUF:Q4_K_M`), llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI), llama-cpp-python, y cualquier runtime que acepte GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| nexusgeo-qwen3-4b-v2 | 4.022 M | 32.768 | GGUF Q4_K_M | Apache-2.0 | Asistente geocientifico con salida JSON estricta |
| Qwen/Qwen3-4B (base) | 4.022 M | 32.768 | safetensors, GGUF | Apache-2.0 | Modelo generalista con modo de razonamiento |
| Qwen2.5-3B-Instruct | ~3.000 M | 32.768 | safetensors, GGUF | Apache-2.0 | Modelo generalista instruct |
| Llama-3.2-3B-Instruct | ~3.200 M | 131.072 | safetensors, GGUF | Llama 3.2 Community | Modelo generalista instruct |

La comparativa con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct es orientativa por tamano y categoria; no se dispone de datos de rendimiento comparativo directo en la informacion proporcionada. El valor diferencial de NexusGeo frente a los generalistas es la conformidad de esquema JSON en tareas de enrutamiento geocientifico, a costa de una precision de etiqueta del 62 % declarada por el autor.

## Limitaciones y advertencias

- Precision de etiqueta del 62 % en el benchmark propio del autor: un 38 % de las clasificaciones de etiqueta o esquema son incorrectas, lo que exige validacion posterior en produccion.
- Los resultados de benchmark no estan verificados de forma independiente (`verified: false` en el model-index); proceden exclusivamente del autor.
- El modelo esta especializado en un dominio muy concreto (flujos geocientificos NexusGeo IA); su rendimiento en tareas generales puede degradarse respecto al Qwen3-4B original.
- Solo se distribuye en cuantizacion Q4_K_M; no hay versiones en safetensors ni otras cuantizaciones en el repositorio, lo que limita el ajuste fino posterior sobre los pesos publicados.
- Idiomas limitados a ingles y portugues de Brasil; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en campos JSON no cubiertos por el esquema de entrenamiento; se recomienda validacion estricta del esquema en el consumidor.
- El modelo esta entrenado para no emitir razonamiento fuera del JSON; forzar modo thinking puede romper la conformidad de esquema.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B y citar adecuadamente al autor.
- El repositorio tiene un numero reducido de descargas (274) y un solo like, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiagotmaia/nexusgeo-qwen3-4b-v2-GGUF
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del proyecto NexusGeo IA: https://github.com/Prof-Tiago-Maia/NexusGeoIA
