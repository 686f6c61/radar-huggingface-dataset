# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti`. Forma parte de un estudio de ajuste de preferencias nativo (denominado `s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el sundanés (`su`), y se ha entrenado sobre el conjunto de datos `sanggusti/gsm8k-su-rft` (390 filas), una versión en sundanés del benchmark GSM8K de problemas matemáticos de primaria.

El modelo resuelve una tarea muy acotada: mejorar el razonamiento aritmético en sundanés de un modelo de 3.000 millones de parámetros mediante SFT con adaptadores LoRA de rango 16 sobre todos los módulos lineales. Su relevancia es fundamentalmente investigadora: sirve como artefacto reproducible de un estudio comparativo de métodos de ajuste (RFT-SFT frente a otras variantes) en un idioma con escasos recursos, con semilla fija (44) y trazabilidad completa de datos y configuración.

No se trata de un modelo de propósito general ni de un lanzamiento de producción: es un checkpoint de investigación con 74 descargas y sin métricas de referencia del modelo base publicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado con LoRA |
| Parametros totales | No disponible (modelo base Llama-3.2-3B-Instruct, ~3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Llama 3.2: 128K tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior a la conversion) |
| Idiomas soportados | Sundanés (`su`) como idioma de entrenamiento; el base soporta multilingue |
| Licencia | MIT (segun la model card); el modelo base Llama 3.2 tiene su propia licencia comunitaria |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de aproximadamente 3.000 millones de parámetros con atención por ventanas deslizantes y RoPE, preentrenado y ajustado con instrucciones por Meta. El ajuste se realiza con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos los lineales). El entrenamiento usa `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, 3 épocas, `max_grad_norm=1.0` y `weight_decay=0.0`, con `train_on_inputs=True`.

Los datos de entrenamiento son `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0.390. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de SFT) dentro del estudio de ajuste de preferencias nativo. No se documenta en la model card el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del RFT-SFT descrito.

## Capacidades

- Generación de texto en sundanés y, por herencia del base, en otros idiomas.
- Razonamiento aritmético y resolución de problemas matemáticos de primaria (GSM8K) en sundanés.
- Ajuste de instrucciones heredado de Llama-3.2-3B-Instruct (seguimiento de instrucciones básico).
- No se documenta soporte explícito de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del propio razonamiento matemático.
- No se documentan capacidades de visión, audio ni modo de pensamiento extendido.
- Capacidad multilingüe: limitada al sundanés como idioma de entrenamiento; el resto de idiomas depende del base.

## Casos de uso

- Investigación reproducible en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación dentro del estudio `s01c_language_medium`, con semilla y revisión de datos fijadas, para replicar experimentos de RFT-SFT frente a otras variantes.
- Evaluación de razonamiento matemático en sundanés: permite medir la precisión de un modelo de 3B en GSM8K traducido (`sanggusti/gsm8k-su`) con el scorer `numeric_match_locale` y comparar contra el base.
- Generación de tutores educativos en sundanés: el modelo puede resolver problemas aritméticos paso a paso para estudiantes de primaria, aprovechando el ajuste específico sobre GSM8K.
- Prototipado de asistentes conversacionales en sundanés: al heredar el formato de chat de Llama-3.2-3B-Instruct, puede integrarse en demos de chat multi-turno para validar calidad lingüística antes de escalar a modelos mayores.
- Línea base para estudios de destilación o cuantización: al ser un adaptador LoRA pequeño sobre un base conocido, es útil para medir el efecto de cuantizar el base (4-bit, 8-bit) sobre el rendimiento en el idioma objetivo.
- Generación de datos sintéticos en sundanés: puede producir soluciones razonadas a problemas matemáticos que luego se filtren y se usen para ampliar el dataset de entrenamiento de modelos mayores.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0.3108 [0.286, 0.336] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

La precisión reportada es 0.3108 con intervalo de confianza Wilson al 95 % de [0.286, 0.336] sobre 1319 ejemplos, con decodificación a temperatura 0.0 y máximo de 2048 tokens. Los valores del modelo base y el delta no están publicados en la model card (aparecen como `?`). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del base Llama-3.2-3B-Instruct, en fp16 requiere aproximadamente 6-7 GB de VRAM; en cuantización 4-bit, en torno a 2-3 GB.
- GPU recomendadas: no disponibles en la model card. Para el base de 3B son suficientes GPU consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090; en entornos de servidor, A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más en fp16 y con 4 GB o más en 4-bit, aunque no se documenta en la model card.
- Opciones de despliegue: transformers (librería declarada); al estar en safetensors y basarse en Llama 3.2, es convertible a GGUF para llama.cpp u Ollama, y compatible con vLLM y TGI, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sundanés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4` | ~3B (base) + LoRA r16 | No disponible (base: 128K) | 0.3108 en GSM8K-su (n=1319) | MIT (model card) | Hugging Face, 74 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | ~3B | 128K | No publicado en la model card | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | ~3B + LoRA | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados frente a otros modelos ajustados en sundanés en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precisión moderada: 0.3108 en GSM8K-su implica que aproximadamente 7 de cada 10 problemas se responden incorrectamente; no es apto para uso educativo sin supervisión.
- Riesgo de alucinación: al ser un modelo de 3B ajustado con solo 390 filas, es propenso a inventar pasos intermedios o resultados numéricos.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 390 filas (cobertura 0.390), lo que restringe la generalización más allá de GSM8K.
- Idioma: el ajuste se limita al sundanés; el rendimiento en otros idiomas depende del base y no está evaluado.
- Licencia: la model card declara MIT, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria que puede imponer restricciones adicionales al uso comercial; conviene verificar la compatibilidad antes de desplegar.
- Sin métricas del base publicadas: el delta frente al modelo base no está disponible, por lo que no se puede confirmar la mejora atribuible al ajuste.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse su uso en pipelines que requieran esas capacidades sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
