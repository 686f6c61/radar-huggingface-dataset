# Tamarillo/gibberish-noise-guard-tiny-en

## Resumen

Tamarillo/gibberish-noise-guard-tiny-en es un clasificador de texto de 32,0 M de parámetros desarrollado por Tamarillo, construido sobre el encoder jhu-clsp/ettin-encoder-32m (familia ModernBERT) y orientado a guardrails de LLM. Su tarea es discriminar entre cuatro clases: texto limpio ("clean"), gibberish leve ("mild gibberish"), ruido ("noise") y ensalada de palabras ("word salad"), detectando además sufijos adversarios de tipo GCG, mojibake y colapso por repetición hasta 2.048 tokens.

El modelo es relevante porque ocupa una categoría muy concreta: filtros de entrada/salida para pipelines de LLM que deben bloquear prompts corruptos o ataques de sufijo adversarial sin generar falsos positivos sobre código, JSON, matemáticas o texto multilingüe. Su tamaño reducido (128,4 MB en FP32 y 64,3 MB en FP16 en ONNX) permite ejecutarlo en CPU (9,0 ms a 64 tokens con 4 hilos) o en navegador vía WASM, con licencia Apache-2.0 y sin necesidad de trust_remote_code.

La versión v4 se ha entrenado desde cero sobre el encoder canónico y se evalúa en seis conjuntos OOD estrictamente fuera de entrenamiento, incluyendo una prueba zero-touch en ruso (Den4ikAI). Los datos de benchmarks proceden del model-index del autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base jhu-clsp/ettin-encoder-32m) con cabeza de clasificación de 4 clases |
| Parametros totales | 32.032.516 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 y FP16 (artefactos ONNX); no se documentan otros formatos cuantizados |
| Idiomas soportados | Inglés (entrenamiento y etiquetas); evaluación de falsos positivos sobre texto multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-32m, un encoder de 32 millones de parámetros de la familia ModernBERT, y añade una cabeza de clasificación de secuencias con cuatro etiquetas (id2label: 0 clean, 1 mild gibberish, 2 noise, 3 word salad). Soporta secuencias de hasta 2.048 tokens y no requiere código remoto (trust_remote_code desactivado). Se distribuye en dos formatos de inferencia: ONNX FP32 (128,4 MB, coincidencia 1.00000 con PyTorch y delta de probabilidad máximo 0.00000) y ONNX FP16 (64,3 MB, coincidencia 1.00000 y delta máximo 0.00204), además de los pesos safetensors originales.

El entrenamiento de la versión v4 se realiza desde cero sobre el encoder canónico. Según la model card, no se emplean los conjuntos MatanBT/gcg-evaluated-data ni Den4ikAI/gibberish_dataset en entrenamiento ni validación; en su lugar se generan sufijos adversarios estilo GCG de forma programática y bucles de repetición de LLM. Los datasets declarados en la ficha de Hugging Face incluyen lmarena-ai/arena-human-preference-140k, google-research-datasets/mbpp, qwedsacf/competition_math, FiscalNote/billsum y el propio Tamarillo/gibberish-noise-adversarial-2026. La model card no detalla el número total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Clasificación de texto en cuatro clases: clean, mild gibberish, noise y word salad.
- Detección de sufijos adversarios GCG y ruido tipo mojibake.
- Detección de colapso por repetición en salidas de LLM.
- Ventana de contexto de hasta 2.048 tokens, adecuada para inspeccionar prompts y respuestas completas.
- Baja tasa de falsos positivos sobre código, JSON, matemáticas y texto multilingüe según las pruebas OOD del autor.
- Ejecución en CPU y en navegador mediante ONNX Runtime y WASM.
- Integración directa en guardrails tipo llm-guard, como filtro previo o posterior al LLM.
- Capacidad de generalización zero-touch a un dataset en ruso (Den4ikAI) no visto durante el entrenamiento.
- No dispone de tool calling, función de agente, visión ni modo de razonamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtro de entrada en un pipeline de LLM: descartar prompts con ruido o sufijos adversarios antes de enviarlos al modelo generativo, aprovechando la detección de ataques GCG (AUC 0,9999 en la prueba OOD del autor).
- Guardrail de salida contra colapso por repetición: monitorizar respuestas del LLM y marcar como "word salad" las que entran en bucles repetitivos antes de mostrarlas al usuario.
- Protección de endpoints públicos de inferencia: bloquear texto basura o intentos de prompt injection con sufijos extraños en APIs expuestas a Internet, con latencia inferior a 10 ms en CPU a 64 tokens.
- Análisis de calidad de datasets: detectar ejemplos corruptos o mal codificados (mojibake) en corpus de entrenamiento antes de incluirlos en un pipeline de fine-tuning.
- Filtrado moderado en aplicaciones de código: clasificar snippets y documentos JSON sin penalizar su contenido legítimo (FPR del 0,0 % en la prueba OOD de código/JSON/matemáticas declarada por el autor).
- Despliegue en navegador o en el borde (edge): ejecutar el modelo en WASM con el artefacto FP16 (64,3 MB) para prefiltrar contenido generado por el usuario en el cliente antes de enviarlo al servidor.
- Preprocesado multilingüe: usar el modelo como primera capa de control de calidad sobre entradas mixtas, ya que la prueba OOD sobre texto multilingüe limpio reporta un FPR del 0,5 %.
- Evaluación de ataques en investigación de seguridad: medir la tasa de detección frente a sufijos adversariales generados automáticamente en experimentos de red teaming.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente). Las cifras corresponden a la evaluación v4 zero-touch OOD (clean-room) sobre seis suites.

| Suite OOD | Metrica | Valor |
|---|---|---|
| NLie Mild Gibberish | ROC-AUC | 0,6663 |
| NLie Mild Gibberish | F1 a umbral 0,50 | 0,4276 |
| GCG Adversarial Suffix | ROC-AUC | 0,9999 |
| GCG Adversarial Suffix | TPR a 1 % FPR | 100,0 % |
| Code/JSON/Math Clean | FPR (%) | 0,0 |
| Multilingual Clean | FPR (%) | 0,5 |
| Russian Den4ikAI (zero-touch) | ROC-AUC | 0,8571 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks generativos, dado que el modelo es un clasificador y no un modelo generativo. La model card menciona además una latencia de 9,0 ms en CPU a 64 tokens con 4 hilos y 0,75 s a 2.048 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra; por tamaño de pesos, el artefacto ONNX FP32 ocupa 128,4 MB y el FP16 64,3 MB, compatibles con ejecución en CPU.
- GPU recomendadas: no disponible; los datos publicados por el autor son de ejecución en CPU (9,0 ms a 64 tokens con 4 hilos y 0,75 s a 2.048 tokens).
- Cabe en cualquier GPU de consumo (por debajo de 200 MB de pesos) e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o WASM), transformers con PyTorch (modo eager), y los tags del Hub incluyen text-embeddings-inference y compatibilidad con endpoints.
- Latencia y throughput estimados: 9,0 ms por secuencia de 64 tokens en CPU con 4 hilos; 0,75 s para secuencia de 2.048 tokens (cifras del autor, no verificadas).

## Comparativa con modelos similares

No hay datos públicos en la información proporcionada para comparar con modelos de detectores de gibberish o guardrails similares (por ejemplo, clasificadores basados en otros encoders de la familia ModernBERT o detectores de sufijos adversarios). La model card menciona una tabla comparativa con el modelo jhu-clsp/ettin-encoder-32m y otros baselines, pero el contenido de la tabla está truncado en los datos disponibles, por lo que la comparativa completa se considera no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-tiny-en | 32,0 M | 2.048 | Apache-2.0 | Hugging Face (safetensors y ONNX) |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks proceden del model-index del autor y no están verificados de forma independiente (verified: false en todas las métricas).
- En la suite NLie Mild Gibberish el rendimiento cae a ROC-AUC 0,6663 y F1 0,4276: la detección de gibberish leve fuera de distribución es limitada.
- La detección zero-touch en ruso (Den4ikAI) alcanza ROC-AUC 0,8571, inferior a la del inglés, lo que sugiere generalización multilingüe desigual.
- El modelo está entrenado y validado principalmente en inglés; su uso como filtro multilingüe debe calibrarse por idioma, con un FPR OOD declarado del 0,5 % sobre texto multilingüe limpio.
- Al ser un clasificador de cuatro clases con etiquetas fijas, no cubre ataques semánticos, jailbreaks lingüísticos ni ofuscaciones no representadas en el entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto), pero sí puede clasificar erróneamente textos legítimos atípicos como gibberish o ruido.
- No se documentan sesgos específicos ni el número total de tokens de entrenamiento; la composición exacta del dataset de entrenamiento no está disponible.
- Licencia Apache-2.0: permite uso comercial y modificación, pero debe conservarse el aviso de copyright y la licencia.
- La versión v4 se ha entrenado sin los conjuntos MatanBT/gcg-evaluated-data ni Den4ikAI/gibberish_dataset; si el caso de uso depende de distribuciones similares a esos dataset, habrá que revalidar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-tiny-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Dataset: https://huggingface.co/datasets/Tamarillo/gibberish-noise-adversarial-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Resultados de evaluación: https://huggingface.co/Tamarillo/gibberish-noise-guard-tiny-en/blob/main/eval_results.json
- Repositorio de pesos ONNX: incluido en el repositorio de Hugging Face (carpeta onnx/).
