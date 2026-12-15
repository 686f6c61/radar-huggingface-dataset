# tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA

## Resumen

RaceOfTech-Bilge-9B-Instruct-v1-LoRA es un adaptador LoRA de instrucciones y código en turco e inglés, desarrollado por el usuario independiente `tekneenes` sobre el modelo base `BILGEM-AI/Bilge-9B-base` de TÜBİTAK BİLGEM (arquitectura Qwen3ForCausalLM, 9.220 millones de parámetros). El adaptador se entrenó con QLoRA de rango 64 sobre 29.164 ejemplos únicos (13,91 millones de tokens) procedentes de datasets auditados con licencias Apache-2.0 y MIT, con un enfoque explícito en conversación en turco, razonamiento paso a paso y generación y depuración de código.

El modelo resuelve el problema de adaptar un modelo base turco de 9B a tareas de instrucción y programación sin necesidad de reentrenar los pesos completos: el adaptador ocupa solo 0,4 GB y añade 188,7 millones de parámetros entrenables (2,047 % del total). Es relevante porque documenta de forma reproducible todo el proceso (composición del dataset, curva de convergencia, configuración de entrenamiento en una NVIDIA L4) y porque advierte de un detalle crítico de inferencia: el `generation_config.json` del modelo base trae `repetition_penalty=1.1`, que degrada la generación y la parada en el token de fin de turno.

No es un lanzamiento oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, sino un fine-tune comunitario independiente, y se distribuye bajo la licencia `bilge-community-1.0`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 (`Qwen3ForCausalLM`) con adaptador LoRA (PEFT) |
| Parámetros totales | 9.220.436.992 en el modelo base; 188.743.680 entrenables en el adaptador (2,047 %) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `max_length=1536`) |
| Tipos de cuantización | 4-bit NF4 con doble cuantización y cómputo en `bfloat16` (configuración usada en entrenamiento e inferencia de ejemplo) |
| Idiomas soportados | Turco (`tr`) e inglés (`en`) |
| Licencia | `bilge-community-1.0` (enlace: https://bilge.gov.tr/license) |
| Formato de pesos | Adaptador PEFT en `safetensors` (repo de 0,4 GB); requiere el modelo base `BILGEM-AI/Bilge-9B-base` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `BILGEM-AI/Bilge-9B-base`, un modelo Qwen3 de 9B parámetros. El fine-tune emplea QLoRA con cuantización 4-bit NF4, doble cuantización y cómputo nativo en `bfloat16`, con rango `r=64`, `lora_alpha=128`, `lora_dropout=0.05` y adaptadores en las siete proyecciones lineales. El entrenamiento se realizó durante 1 época (893 pasos, batch efectivo de 32, `max_length=1536`, LR coseno de 1,0e-4) con `completion_only_loss=True`, es decir, enmascarando la pérdida para calcularla solo sobre los tokens del asistente. Se ejecutó en una NVIDIA L4 de 22 GB con un pico de VRAM de 8,53 GB y un tiempo total de 543,4 minutos.

El dataset final consta de 29.164 filas únicas (28.564 de entrenamiento y 600 de validación), con 13,91 millones de tokens vistos y cero solapamiento con benchmarks. Las fuentes incluidas son `m-a-p/CodeFeedback-Filtered-Instruction` (dividida en un bloque de funciones Python cortas verificadas con `ast.parse()` y otro de código multi-lenguaje), `kd13/CodeDebug-Instruct-v2-Reasoning`, `cisimcik/turkish-chat-max-25k`, `serhatkagans/turkish-chat-sft-v4`, `AlicanKiraz0/Turkish-CoT-Instruct-Dataset` y `HuggingFaceH4/ultrachat_200k`. Se excluyeron datasets corruptos o sin licencia clara, se deduplicó por hash MD5 del texto completo y se eliminaron etiquetas think y cadenas de persona ajenas. La curva de validación muestra una pérdida final de 1,0061 (mínimo en el paso 700) y una precisión media de token del 73,72 %.

## Capacidades

- Generación de texto conversacional en turco e inglés con formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Generación de código Python limpio y verificado sintácticamente, incluyendo funciones con complejidad algorítmica declarada (por ejemplo, `O(√n)`).
- Depuración de código, con casos documentados como la resolución de `ZeroDivisionError`.
- Razonamiento matemático paso a paso en turco.
- Razonamiento de cadena de pensamiento (CoT) en turco, procedente del dataset `Turkish-CoT-Instruct-Dataset`.
- Respuestas sobre normativa turca, con ejemplos documentados sobre KVKK (protección de datos) y códigos HTTP 401 frente a 403.
- Instrucciones generales de chat e instrucción, procedentes de `ultrachat_200k` y datasets de chat turco.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de programación en turco: el modelo genera funciones Python completas y depura errores en conversaciones de varios turnos, con pérdida enmascarada solo sobre el asistente durante el entrenamiento, lo que favorece respuestas directas y limpias.
- Soporte técnico sobre normativa turca: respuestas sobre KVKK y códigos de estado HTTP, útiles en equipos de desarrollo que necesitan explicaciones en turco de cumplimiento y errores de API.
- Tutoría de matemáticas en turco: resolución paso a paso de problemas aritméticos, con la advertencia de fijar `repetition_penalty=1.0` para evitar degradación.
- Chatbot conversacional en turco: conversaciones multi-turno con formato ChatML, apoyado en los datasets de chat turco de 25.000 y 4.000 ejemplos.
- Generación de código multi-lenguaje: el bloque `code_feedback` (25,7 % del dataset) cubre lenguajes más allá de Python, adecuado para tareas de autocompletado y explicación de fragmentos.
- Evaluación de modelos turcos: el repositorio documenta la composición del dataset y la curva de convergencia, lo que permite reproducir el entrenamiento y comparar con otros fine-tunes sobre el mismo base.
- Integración en pipelines de desarrollo: al ser un adaptador PEFT de 0,4 GB, se puede cargar sobre el base con `PeftModel` y servir con `transformers` en entornos con GPU de 22 GB o menos usando cuantización 4-bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de entrenamiento y validación:

| Métrica | Valor final (paso 893) |
|---|---|
| Pérdida de entrenamiento | 0,9406 |
| Pérdida de validación | 1,0061 (mínimo de 1,0058 en el paso 700) |
| Entropía | 0,9735 |
| Precisión media de token | 73,72 % |
| Tokens vistos | 13.913.412 |

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento usó un pico de 8,53 GB en cuantización 4-bit NF4 sobre una NVIDIA L4 de 22 GB; la inferencia en 4-bit debería situarse en un rango similar, aunque no se publica una medición específica de inferencia.
- GPU recomendadas: NVIDIA L4 (22 GB) es la plataforma documentada; por tamaño, cabría esperar compatibilidad con GPUs de 16-24 GB como RTX 4090 o A10G en 4-bit, aunque no está verificado en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; con cuantización 4-bit y 9,2B parámetros el peso ronda los 5-6 GB, pero el modelo base completo debe cargarse junto al adaptador.
- Opciones de despliegue: `transformers` con `BitsAndBytesConfig` (4-bit NF4) y `peft.PeftModel`, según el ejemplo de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Configuración crítica de inferencia: el modelo base trae `repetition_penalty=1.1` por defecto; debe fijarse a `1.0` y usar `add_special_tokens=False` con `eos_token_id=1`, o la generación se degrada y no se detiene correctamente en `<|im_end|>`.
- Es un fine-tune comunitario independiente, no oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, y no está respaldado ni validado por ellos.
- Licencia `bilge-community-1.0`: las condiciones de uso comercial deben consultarse en https://bilge.gov.tr/license; no se detallan en la información disponible.
- Cobertura lingüística limitada a turco e inglés; no hay datos sobre otros idiomas.
- Longitud de contexto no documentada; el entrenamiento se realizó con `max_length=1536`, por lo que ventanas mayores no están verificadas.
- Sin benchmarks publicados: el rendimiento real en tareas estandarizadas (MMLU, HumanEval, GSM8K) no está medido.
- Riesgo de alucinación no evaluado; no hay datos sobre sesgos.
- El adaptador requiere cargar el modelo base de 9B, por lo que el consumo de memoria total es el del base más el adaptador.
- Con solo 37 descargas y 0 likes, el modelo tiene una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
