# odyn-network/workercomp-8b-lora-rank8-v1

## Resumen

`odyn-network/workercomp-8b-lora-rank8-v1` es un adaptador LoRA de rango 8 desarrollado por Odyn Network para la auditoría de primas de seguros de compensación laboral (workers' compensation) en Estados Unidos. Se construye sobre el modelo base `mistralai/Ministral-8B-Instruct-2410`, un transformer denso de aproximadamente 8.000 millones de parámetros con una ventana de contexto de 32.000 tokens. El adaptador no modifica la arquitectura del modelo base: añade matrices de bajo rango sobre las proyecciones de atención y MLP para especializar al modelo en una tarea muy concreta de extracción, cálculo y citación normativa.

El problema que aborda es la falta de fiabilidad del modelo base en una tarea de alta precisión: según la model card, Ministral-8B-Instruct solo superaba el 46,9% de auditorías no vistas, con errores de redondeo en cálculos monetarios y citas legales vagas. El adaptador se entrena mediante SFT y GRPO sobre un dataset sintético verificado (`odyn-network/workercomp-audit-synthetic-v1`) para producir informes estructurados en JSON donde cada cifra sea exacta al céntimo y cada ajuste cite el artículo estatutario concreto de California, Nueva York o Florida.

La relevancia del modelo es acotada pero clara: demuestra que un adaptador de rango bajo y bajo coste puede llevar una tarea de dominio estrecho desde un 46,9% hasta un 100% de acierto en un holdout bloqueado de 32 auditorías, con una reducción del 30% en latencia de inferencia. Es un caso de estudio de especialización vertical más que un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral-8B-Instruct-2410) con adaptador LoRA de rango 8 |
| Parámetros totales | Aproximadamente 8.000 millones (modelo base); adaptador LoRA de rango 8 (número exacto de parámetros del adaptador no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens en el modelo base; la configuración de servicio del autor fija `--max-model-len 8192` |
| Tipos de cuantización | No disponible (el adaptador se distribuye en precisión de entrenamiento; el modelo base admite cuantización estándar de Mistral, no documentada en la ficha) |
| Idiomas soportados | No disponible (la tarea está orientada a documentación legal en inglés de EE. UU.) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.pt` (PEFT), con `adapter_config.json`; no se distribuyen pesos completos ni GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con `lora_alpha=8` que actúa sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Ministral-8B-Instruct-2410. El entrenamiento combina una fase de SFT, configurada con LLaMA-Factory (`llamafactory_sft.yaml`), y una fase de RL con GRPO mediante NeMo-RL (`nemo_rl_grpo.yaml`). La función de recompensa del GRPO es determinista y pondera tres componentes: un 0,30 por la validez del esquema JSON, un 0,45 por la exactitud matemática al céntimo y un 0,25 por la corrección de la cita estatutaria.

El entrenamiento se ejecutó durante 400 pasos sobre una NVIDIA GB10, con una pérdida de validación que pasó de 11,3053 a 1,4730 (−87,0%). El dataset sintético de auditoría incluye metadatos de póliza, nómina directa por código de clase, certificados de subcontratistas y hallazgos de discrepancia, con salidas etiquetadas que contienen el informe de auditoría estructurado. No se documenta el volumen total de tokens de entrenamiento ni la composición detallada del dataset más allá de su nombre y propósito.

## Capacidades

- Generación de informes de auditoría de compensación laboral en JSON estructurado conforme a un esquema (`record_schema.json`).
- Cálculo de primas y ajustes con precisión al céntimo, incluyendo sumas de subcontratistas y reclasificaciones por código de clase.
- Citación de normativa estatutaria concreta para California (`Labor Code §2750.5`), Nueva York (`NYCIRB Code 8871`) y Florida (`FL §440 / DWC-250`).
- Interpretación de metadatos de póliza, nómina directa por código de clase y certificados de subcontratistas.
- Razonamiento multi-paso acotado al flujo de auditoría (detección de discrepancia, cálculo de ajuste, citación).
- Salida determinista con `temperature=0.0`, adecuada para pipelines automatizados.
- No se documentan capacidades de tool calling, agentes generales, visión, audio ni modo de razonamiento extendido más allá del flujo de auditoría.

## Casos de uso

- Auditoría de primas automatizada: el modelo recibe los metadatos de póliza, la nómina por código de clase y los certificados de subcontratistas, y devuelve un informe JSON con cada ajuste calculado al céntimo y citado a la normativa estatal correspondiente. Es su función principal y la que justifica el adaptador.
- Revisión de discrepancias en cartera: integrado en un pipeline por lotes, procesa los hallazgos de discrepancia de cada póliza y genera el ajuste con la referencia legal exacta, reduciendo la revisión manual a los casos marcados como dudosos.
- Servicio de API compatible con OpenAI: desplegado con vLLM y `--enable-lora`, expone el adaptador como un modelo más (`workercomp-lora`) sobre el servidor del modelo base, de modo que la aplicación puede enrutar solo las consultas de auditoría al adaptador.
- Asistencia a auditores humanos: el modelo produce un borrador estructurado que el auditor valida; la salida en JSON con campos separados (cálculo, cita, justificación) facilita la revisión campo a campo.
- Verificación de cálculos de subcontratistas: dado un certificado de subcontratista y la nómina declarada, el modelo calcula la inclusión o exclusión en la prima y documenta el fundamento normativo, un punto donde el modelo base fallaba por deriva de coma flotante.
- Generación de borradores de informe para tres jurisdicciones: al cubrir CA, NY y FL con citas específicas, permite estandarizar el formato de auditoría entre estados sin mantener tres prompts distintos.
- Evaluación comparativa interna: sirve como referencia de especialización vertical para medir cuánto mejora un LoRA de rango 8 frente al modelo base en una tarea de dominio con métricas objetivas (esquema, exactitud al céntimo, cita).

## Benchmarks y rendimiento

Datos de la model card sobre un holdout bloqueado de 32 auditorías:

| Dimensión | Modelo base | Adaptador LoRA | Variación |
|---|---|---|---|
| Tasa de aprobación global | 15/32 (46,9%) | 32/32 (100,0%) | +53,1 pp |
| Exactitud matemática (≤ 0,01 USD) | 24/32 (75,0%) | 32/32 (100,0%) | +25,0 pp |
| Citas estatutarias CA/NY/FL | 23/32 (71,9%) | 32/32 (100,0%) | +28,1 pp |
| Latencia media de inferencia | 450,8 ms | 313,7 ms | −30,4% |
| TTFT medio | 108,2 ms | 69,0 ms | −36,2% |
| Pérdida de validación (400 pasos) | 11,3053 (inicial) | 1,4730 (final) | −87,0% |

Trazas de Langfuse: 32 ejecuciones por grupo, 20.480 tokens de entrada y 16.384 de salida en cada uno, con puntuación de calidad media de 1,0000 para el adaptador y 0,4688 para el modelo base. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B en bfloat16 requiere aproximadamente 16 GB de pesos; con cuantización de 8 bits baja a unos 8-9 GB y con 4 bits a unos 5-6 GB. El adaptador LoRA añade una sobrecarga mínima (rango 8). Cifras estimadas a partir del tamaño del modelo base, no publicadas por el autor.
- GPU recomendadas: el autor entrenó en una NVIDIA GB10; para servicio con vLLM se recomienda A100 40 GB, H100 o L40S si se sirve el modelo base completo en bfloat16 con contexto de 8.192 tokens.
- GPU de consumo: un modelo de 8B en bfloat16 no cabe en GPUs de 8-12 GB; en cuantización de 4 bits puede ejecutarse en una RTX 3090, RTX 4090 o RTX 4080 de 16 GB o más, siempre que el backend soporte el adaptador.
- Opciones de despliegue: vLLM con `--enable-lora` y `--lora-modules` (recomendado por el autor), descarga y verificación local con `huggingface_hub`; llama.cpp, Ollama y TGI no están documentados para este adaptador y requerirían conversión a GGUF.
- Latencia y throughput: 313,7 ms de latencia media y 69,0 ms de TTFT según las trazas de Langfuse del autor; el throughput no está publicado. Estas cifras corresponden al entorno de evaluación del autor y no son extrapolables a otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `odyn-network/workercomp-8b-lora-rank8-v1` | ~8B + LoRA r8 | 32K (servicio a 8K) | Auditoría de compensación laboral CA/NY/FL | Apache 2.0 | Hugging Face (0 descargas) |
| `mistralai/Ministral-8B-Instruct-2410` | ~8B | 32K | Propósito general, instruct | Apache 2.0 | Hugging Face, ampliamente desplegado |
| `mistralai/Mistral-7B-Instruct-v0.3` | ~7B | 32K | Propósito general, instruct | Apache 2.0 | Hugging Face, ecosistema maduro |
| `meta-llama/Llama-3.1-8B-Instruct` | ~8B | 128K | Propósito general, instruct | Llama 3.1 Community | Hugging Face, muy extendido |

La comparación directa con alternativas de propósito general no es del todo justa: el adaptador está especializado en una tarea de dominio y solo es superior en ella. Frente al modelo base, la mejora medida es de +53,1 puntos en tasa de aprobación de auditoría. No se dispone de comparación con otros adaptadores de auditoría de seguros en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado para auditoría de compensación laboral en CA, NY y FL; su uso fuera de ese dominio puede degradar el comportamiento del modelo base.
- El holdout de evaluación es de solo 32 auditorías, lo que limita la significación estadística del 100% reportado; no se documenta validación cruzada ni un conjunto de prueba independiente adicional.
- El dataset de entrenamiento es sintético; el rendimiento sobre datos reales de aseguradoras no está verificado y puede diferir.
- Riesgo de alucinación en citas normativas: aunque el entrenamiento con GRPO penaliza citas incorrectas, no hay garantía de que toda referencia legal generada sea válida en producción; se recomienda verificación humana o contra una base normativa.
- No se documentan sesgos conocidos ni evaluación de sesgo; al operar sobre datos de nómina y códigos de clase, puede heredar sesgos del modelo base y del dataset sintético.
- Idiomas soportados no documentados; la tarea está orientada a documentación legal en inglés de EE. UU.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud legal de las salidas; el uso en producción con efectos legales o financieros requiere supervisión.
- El repositorio tiene 0 descargas y 0 likes, y los pesos se distribuyen como `adapter_model.pt` (no safetensors), lo que exige confianza en el origen y verificación del SHA-256 publicado.
- La configuración de servicio del autor limita el contexto a 8.192 tokens aunque el modelo base soporte 32K; auditar documentos más largos requeriría ajustar `--max-model-len` y validar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/odyn-network/workercomp-8b-lora-rank8-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/odyn-network/workercomp-audit-synthetic-v1
- Modelo base: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
- NeMo-RL (framework de RL usado): https://github.com/NVIDIA/NeMo-RL
- LLaMA-Factory (framework de SFT usado): https://github.com/hiyouga/LLaMA-Factory
- PEFT (librería del adaptador): https://github.com/huggingface/peft
- vLLM (servicio con soporte LoRA): https://github.com/vllm-project/vllm
- Langfuse (trazado de evaluación): https://langfuse.com
