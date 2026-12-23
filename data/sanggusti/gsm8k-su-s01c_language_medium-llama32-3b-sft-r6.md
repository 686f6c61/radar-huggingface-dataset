# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de fine-tuning con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti dentro de un estudio de preference tuning nativo centrado en idiomas de bajos recursos. El modelo se entrena con datos del dataset `sanggusti/gsm8k-su-rft`, una variante en lengua su (sondanes) de GSM8K orientada a razonamiento matemático de nivel escolar.

Su relevancia es acotada pero clara: sirve como artefacto de investigación reproducible (seed 66, configuración `s01c_language_medium`, método RFT-SFT con LoRA) para medir hasta qué punto un modelo de 3B parámetros puede adaptarse a una lengua de bajos recursos sin perder la base instructiva de Llama 3.2. El checkpoint se distribuye en formato safetensors con licencia MIT y está pensado para evaluación experimental, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tuning con LoRA |
| Parametros totales | No disponible (recuento de parámetros sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sondanes) según la model card; etiqueta `indonesian-languages` |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 6,5 GB) |

Otros datos relevantes: librería `transformers`, pipeline `text-generation`, tags `lora`, `sft`, `preference-tuning`, `low-resource`, `research`. Compatible con text-generation-inference y endpoints.

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de la familia Llama 3.2. Sobre él se aplica un fine-tuning con LoRA (r=16, alpha=32, dropout=0,05) en todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa el dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0,390.

Hiperparámetros: batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, 3 épocas, weight decay 0,0, max grad norm 1,0, `train_on_inputs=True`. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) dentro de un estudio de preference tuning nativo con configuración `s01c_language_medium` y semilla 66. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto conversacional en lengua su (sondanes), heredando la naturaleza instructiva del base.
- Razonamiento matemático de nivel escolar (GSM8K) en el idioma objetivo, evaluado con scorer `numeric_match_locale`.
- Fine-tuning específico para tareas de resolución de problemas numéricos con formato de respuesta localizado.
- Capacidad multilingüe residual del base Llama 3.2 3B Instruct (no verificada en la evaluación proporcionada).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en adaptación de LLM a lenguas de bajos recursos: el checkpoint permite reproducir el experimento `s01c_language_medium` con semilla 66 y comparar contra el base y otras semillas del mismo estudio.
- Evaluación comparativa de RFT-SFT frente a otros métodos de preference tuning: sirve como punto de referencia para medir deltas de precisión en GSM8K-su (0,3275 en la condición evaluada).
- Generación de respuestas matemáticas en sondanes para prototipos educativos: el modelo puede resolver problemas aritméticos de primaria en su, útil para validar pipelines de tutoría en esa lengua.
- Benchmarking de cuantización sobre modelos LoRA de 3B: al estar en safetensors y ser compatible con transformers y TGI, permite medir degradación de precisión tras cuantizar.
- Estudio de olvido catastrófico: comparar el rendimiento del modelo en inglés (base) frente a su para analizar cuánto retiene tras el SFT en un idioma de bajos recursos.
- Base para experimentos de fusión de adaptadores LoRA: el checkpoint puede servir como punto de partida para combinar adaptadores de distintos idiomas o dominios en el mismo base.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3275 [0,303, 0,353] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

Scorer `numeric_match_locale` (primario), temperatura de decodificación 0,0, max tokens 2048, intervalos Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación, por lo que no se reporta delta.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo ocupa 6,5 GB, pero el recuento de parámetros no está verificado y no se debe inferir tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI) y endpoints compatibles, según los tags del repo. No se confirma soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6` | No disponible (base 3B) | No disponible | 0,3275 (n=1319) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | No disponible | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (presumible) | No disponible en la información |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas fuera del estudio.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precisión limitada: 0,3275 en GSM8K-su, lo que deja un margen amplio de error para uso educativo o de producción.
- No hay referencia del modelo base en la evaluación, por lo que no se puede atribuir la mejora o el empeoramiento al fine-tuning.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del base Llama 3.2 3B Instruct.
- Riesgo de alucinación: no evaluado explícitamente; el scorer `numeric_match_locale` solo mide coincidencia numérica.
- Cobertura de datos reducida: 390 filas de entrenamiento con cobertura 0,390, lo que limita la generalización.
- Licencia MIT, pero el modelo base subyacente está sujeto a la Llama 3.2 Community License; verificar compatibilidad para uso comercial.
- Idiomas: solo se declara `su`; no hay evaluación multilingüe publicada.
- No se documentan capacidades de tool calling, agentes ni contexto extendido.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de evaluación (referenciado en la model card): `sanggusti/gsm8k-su@f1708e79`
