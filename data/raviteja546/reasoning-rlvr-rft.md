# Raviteja546/reasoning-rlvr-rft

## Resumen

reasoning-rlvr-rft es un checkpoint de ajuste fino completo (full fine-tune) derivado de Raviteja546/reasoning-rlvr-sft, que a su vez parte de la familia Qwen3. Lo desarrolla Raviteja546 en el marco de un estudio reproducible sobre RLVR (RL con verificación de recompensa) y RFT (rejection fine-tuning) aplicado a razonamiento matemático. El modelo resuelve el problema de mejorar la precisión en aritmética de varios pasos y problemas de competición mediante selección de trazas correctas generadas por el propio modelo base.

Con 1.720.574.976 parámetros, es un transformer denso de aproximadamente 1,7 mil millones de parámetros, entrenado en bf16 con packing y flash-attention-2 sobre un dataset de 11.145 ejemplos (13.448.983 tokens por época) construido a partir de GSM8K-train y MATH-train niveles 1-3. El entrenamiento requirió solo 0,20 GPU-horas en una NVIDIA H100 80GB, con un pico de memoria de 32,88 GB, lo que lo convierte en un caso de estudio útil sobre la eficiencia del RFT frente al SFT puro.

Su relevancia actual reside en que cuantifica con intervalos de confianza bootstrap pareados la ganancia real del RFT sobre el SFT en GSM8K (+3,3 puntos), MATH-500 (+5,8) y Countdown (+3,2), con un formato de prompt específico de etiquetas think y un contexto de evaluación de 4.096 tokens. Es un modelo pequeño, con licencia Apache 2.0, pensado para investigación y evaluación controlada más que para producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), fine-tune completo |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en evaluación (entrenamiento con secuencias de 4.096 tokens, muestras limitadas a 2.048) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 1,72 mil millones de parámetros, sometido a un fine-tune completo (no LoRA) partiendo de Raviteja546/reasoning-rlvr-sft. El entrenamiento usa bf16, packing de secuencias y flash-attention-2, con AdamW (betas 0,9 y 0,95), learning rate de 5e-06 con decaimiento coseno hasta 0,1 del pico, warmup del 3 %, weight decay de 0,1, grad clipping de 1,0, batch efectivo de 64 secuencias de 4.096 tokens, una época (53 pasos) y semilla 0. La pérdida es entropía cruzada solo sobre los tokens de completación, con un valor final de 0,4274690218691556.

Los datos de entrenamiento se construyeron por rejection sampling sobre el propio checkpoint de partida: 8 muestras por problema con temperatura 1,0 sobre GSM8K-train y MATH-train niveles 1-3, conservando las dos trazas correctas distintas más cortas por problema. El manifiesto resultante (hash f44edf33a26c55fc) contiene 11.145 ejemplos y 13.448.983 tokens por época. Se eliminaron 133 trazas de 36 problemas de MATH-500 con solapamiento train/test, 73 trazas de 21 problemas de MATH-dev y 2 de un problema de GSM8K. El formato de prompt es la plantilla de etiquetas think con bloque de respuesta, la misma que usan todas las evaluaciones y las fases de RL del estudio.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con trazas de razonamiento explícitas en el bloque think.
- Resolución de problemas aritméticos de enunciado (GSM8K) y de competición (MATH-500, niveles 1 a 5).
- Razonamiento con verificación de respuesta mediante bloque de respuesta y fallback a la última expresión en caja.
- Soporte de plantillas de prompt múltiples: think-tag, few-shot chain-of-thought y zero-shot, con rendimiento distinto en cada una.
- Capacidad de parada forzada en decodificación: al alcanzar B tokens dentro del bloque think se inyecta el cierre y se deja escribir hasta 128 tokens más de respuesta.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües: no documentadas; el entrenamiento se limita a datasets matemáticos en inglés.

## Casos de uso

- Investigación reproducible sobre RFT y RLVR: el checkpoint sirve como referencia para replicar el estudio reasoning-rlvr y comparar la ganancia del rejection fine-tuning frente al SFT con intervalos de confianza pareados.
- Evaluación de pipelines de razonamiento matemático: permite validar extractores de respuesta, fallbacks y tasas de truncamiento en GSM8K, MATH-500, Countdown y AIME 2024 con protocolo greedy y vLLM batch-invariant.
- Tutoría automática de problemas de aritmética de primaria y secundaria: con 78,2 % en GSM8K bajo plantilla think-tag, es adecuado para generar explicaciones paso a paso en entornos controlados donde se pueda verificar la respuesta final.
- Generación de trazas de entrenamiento para modelos mayores: al producir cadenas de razonamiento con formato estructurado y respuesta verificable, puede alimentar pipelines de destilación o de data augmentation matemática.
- Estudio de robustez numérica: el conjunto gsm8k_perturbed (números y nombres remuestreados) permite medir cuánto depende el modelo de la memorización superficial, con una caída de 78,2 % a 69,0 %.
- Análisis de eficiencia de decodificación: la regla de parada forzada a B tokens permite estudiar el compromiso entre longitud de razonamiento, truncamiento y precisión en modelos pequeños.
- Prototipado de asistentes de resolución de ecuaciones en entornos de investigación con presupuesto de GPU reducido: el modelo entrena en 0,20 GPU-horas en H100 y cabe en una sola GPU consumer para inferencia en bf16.

## Benchmarks y rendimiento

Precisión (%) con decodificación greedy, vLLM batch-invariant, una completación por problema e intervalos bootstrap del 95 % sobre problemas:

| Plantilla | GSM8K | GSM8K perturbado | MATH-500 | Countdown | AIME 2024 |
|---|---|---|---|---|---|
| think_tag | 78,2 [75,9; 80,4] | 69,0 [65,8; 72,3] | 56,4 [52,2; 60,6] | 7,0 [4,8; 9,4] | 0,0 [0,0; 0,0] |
| few_shot_cot | 79,2 [77,0; 81,3] | 71,4 [68,3; 74,6] | 55,6 [51,4; 60,0] | - | 0,0 [0,0; 0,0] |
| zero_shot | 81,1 [78,9; 83,2] | 74,7 [71,7; 77,8] | 64,8 [60,6; 69,0] | - | 6,7 [0,0; 16,7] |

Comparación pareada contra el checkpoint SFT de partida, ambos bajo plantilla think-tag y contexto de 4.096 tokens:

| Evaluación | Pares | SFT | RFT | Diferencia RFT - SFT [IC pareado] |
|---|---|---|---|---|
| GSM8K | 1.319 | 74,8 | 78,2 | +3,3 [1,0; 5,8] |
| GSM8K perturbado | 830 | 66,0 | 69,0 | +3,0 [0,0; 5,9] |
| MATH-500 | 500 | 50,6 | 56,4 | +5,8 [1,6; 10,2] |
| Countdown | 500 | 3,8 | 7,0 | +3,2 [0,6; 6,0] |
| AIME 2024 | 30 | 3,3 | 0,0 | -3,3 [-10,0; 0,0] |

MATH-500 por nivel, RFT frente a SFT:

| Nivel | n | SFT | RFT | Diferencia [IC pareado] |
|---|---|---|---|---|
| 1 | 43 | 74,4 | 81,4 | +7,0 [-7,0; 18,6] |
| 2 | 90 | 76,7 | 75,6 | -1,1 [-11,1; 8,9] |
| 3 | 105 | 56,2 | 59,0 | +2,9 [-8,6; 14,3] |
| 4 | 128 | 48,4 | 60,2 | +11,7 [2,3; 21,1] |
| 5 | 134 | 23,1 | 29,9 | +6,7 [0,0; 13,4] |

Tasas de truncamiento y fallo de extracción (% de completaciones del conjunto):

| Plantilla | GSM8K | GSM8K perturbado | MATH-500 | Countdown | AIME 2024 |
|---|---|---|---|---|---|
| think_tag | 15,2 / 0,0 | 16,9 / 0,0 | 39,6 / 26,8 | 87,8 / 87,8 | 93,3 / 0,0 |
| few_shot_cot | 10,2 / 0,0 | 10,2 / 0,0 | 20,0 / 8,6 | - | 46,7 / 0,0 |
| zero_shot | 19,8 / 0,0 | 21,1 / 0,0 | 61,8 / 10,4 | - | 63,3 / 0,0 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,4 GB solo para pesos (1,72 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; el entrenamiento completo registró un pico de 32,88 GB en H100 80GB.
- GPU recomendadas para entrenamiento: NVIDIA H100 80GB HBM3 (0,20 GPU-horas registradas). Para inferencia basta una GPU con 8-16 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 en bf16 o cuantización de 8 bits.
- Opciones de despliegue: vLLM (usado en la evaluación del estudio con modo batch-invariant), llama.cpp y Ollama si se generan pesos GGUF (no se publican en el repo), TGI. El pipeline de Hugging Face no está declarado en la model card.
- Latencia y throughput: no disponibles de forma explícita; la evaluación usó una completación greedy por problema con contexto de 4.096 tokens y decodificación limitada por la regla de parada forzada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| reasoning-rlvr-rft | 1,72 B | 4.096 | 78,2 % (think-tag) | 56,4 % (think-tag) | Apache 2.0 | Hugging Face |
| reasoning-rlvr-sft (base) | 1,72 B | 4.096 | 74,8 % | 50,6 % | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (modelo de partida de la familia) | 1,72 B | no disponible en la información | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación con otras alternativas de la misma categoría (modelos matemáticos pequeños como DeepSeek-R1-Distill-Qwen-1.5B o Qwen2.5-Math-1.5B) no está disponible en la información proporcionada. Los únicos datos comparables con rigor son los del checkpoint SFT del que deriva, medidos en el mismo protocolo y con intervalos pareados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el entrenamiento se limita a datasets matemáticos en inglés, por lo que el comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinación: alto en problemas fuera de distribución; el modelo obtiene 0,0 % en AIME 2024 bajo plantilla think-tag y 7,0 % en Countdown, con tasas de truncamiento del 93,3 % y 87,8 % respectivamente.
- Limitación de contexto: las muestras de entrenamiento se generaron con un tope de 2.048 tokens por un bug de flag (el plan era 4.096), mientras que la evaluación usa 4.096; esto produce truncamientos del 15,2 % en GSM8K y del 39,6 % en MATH-500 bajo plantilla think-tag.
- Fallo de extracción de respuesta: el 26,8 % de las completaciones de MATH-500 y el 87,8 % de Countdown no permiten extraer respuesta con las reglas de fallback, y se puntúan como incorrectas.
- Solapamiento train/test: 36 problemas de MATH-500 (7,2 %) tienen casi duplicados en MATH-train; sus trazas se eliminaron del entrenamiento, pero la evaluación se hace sobre el conjunto completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint de investigación sin garantías de calidad en producción.
- Caveat de producción: el formato de prompt es obligatorio (plantilla de etiquetas think con bloque de respuesta); usarlo con otras plantillas degrada la precisión de forma medible (zero-shot sube en GSM8K pero cae en Countdown y AIME).
- El modelo no declara soporte de tool calling, agentes, visión ni audio, por lo que no es adecuado para pipelines de agentes generalistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raviteja546/reasoning-rlvr-rft
- Checkpoint base SFT: https://huggingface.co/Raviteja546/reasoning-rlvr-sft
- Repositorio del estudio: https://github.com/rrtchaganti/reasoning-rlvr
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH (Hendrycks): https://huggingface.co/datasets/EleutherAI/hendrycks_math
