# sanggusti/dev-gsm8k-ban-rft-s01c-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-ban-rft-s01c-qwen35-2b-sft-r1` es un checkpoint experimental de ajuste fino (LoRA) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`). El ajuste se ha realizado con el método RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) y está orientado a mejorar el razonamiento aritmético de problemas GSM8K en lengua balinesa (`ban`), un idioma de bajos recursos.

El modelo resuelve un problema concreto de investigación: evaluar hasta qué punto el ajuste fino con preferencias nativas sobre un modelo multilingüe de 2B parámetros puede transferir capacidades de razonamiento matemático a un idioma de bajos recursos sin degradar el rendimiento en inglés. Los resultados publicados por el autor muestran una precisión del 26,69 % en balinés y del 77,63 % en inglés sobre el conjunto de desarrollo de GSM8K.

Es relevante ahora porque documenta de forma transparente un caso de estudio reproducible (con hiperparámetros LoRA, intervalos de confianza Wilson y referencias a los conjuntos de evaluación) sobre modelos pequeños ajustados para idiomas minoritarios, un área poco cubierta en la literatura de modelos open source. Se trata de un checkpoint de desarrollo (pilot/smoke run), no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), ajuste fino con adaptadores LoRA |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Balinés (`ban`) como idioma de entrenamiento; el modelo base Qwen3.5-2B es multilingüe, pero no se detallan los idiomas soportados |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

Hiperparámetros del adaptador LoRA:

| Parametro | Valor |
|---|---|
| lora_r | 16 |
| lora_alpha | 32 |
| lora_dropout | 0.05 |
| target_modules | `k_proj`, `v_proj`, `o_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `gate_proj`, `up_proj`, `out_proj`, `down_proj`, `q_proj`, `in_proj_z` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). Sobre él se aplica un ajuste fino con LoRA de rango 16 y alpha 32, con dropout 0,05, dirigido a doce módulos de proyección y atención, incluyendo módulos específicos de la arquitectura Qwen3.5 (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`).

El método de entrenamiento es RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning), enmarcado en un estudio de "native-preference-tuning" con la configuración `s01c_language_medium`. El autor no registra en el repositorio los datos de entrenamiento utilizados en esta ejecución ("Training data not recorded in the repo for this run"), ni hiperparámetros más allá de la configuración del adaptador. El conjunto de evaluación es `sanggusti/gsm8k-ban` (revisión `6ae1b537`) para balinés y `sanggusti/gsm8k-en` (revisión `7b1298ef`) para inglés.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Razonamiento aritmético sobre problemas de tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Capacidad multilingüe limitada al par balinés-inglés en la evaluación publicada; el modelo base Qwen3.5-2B es multilingüe, pero no se documenta el alcance completo.
- Ajuste orientado a preferencias nativas en un idioma de bajos recursos (`ban`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en transferencia cross-lingual: el checkpoint sirve como punto de partida para estudiar cómo el ajuste fino con preferencias en balinés afecta al rendimiento en inglés (77,63 % en `gsm8k-en` frente al 26,69 % en `gsm8k-ban`), útil para diseñar experimentos de alineación multilingüe.
- Evaluación de métodos RFT-SFT en modelos de 2B: permite reproducir y comparar la técnica de Rejection Fine-Tuning combinada con SFT frente a otros métodos de ajuste en un modelo pequeño y con licencia MIT.
- Desarrollo de asistentes educativos en balinés: el modelo puede emplearse como base para prototipos de resolución de problemas matemáticos en escuelas o comunidades que usan el balinés, siempre que se valide la calidad de las respuestas.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede fusionarse o combinarse con otros adaptadores para experimentos de composición de LoRA en idiomas de bajos recursos.
- Benchmarking de infraestructura de inferencia: el tamaño del repo (3,9 GB) permite desplegar el modelo en GPUs de consumo para medir latencia y throughput en tareas de generación corta.
- Estudio de calibración de intervalos de confianza: los resultados incluyen intervalos Wilson al 95 % (n = 1319), lo que facilita análisis estadísticos de comparación entre condiciones de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (scorer `numeric_match_locale`, intervalos Wilson al 95 %):

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| ban | dev eval (fuera de la matriz) | 0,2669 [0,244; 0,291] | 1319 | ? | ? | `sanggusti/gsm8k-ban@6ae1b537` |
| en | dev eval (fuera de la matriz) | 0,7763 [0,753; 0,798] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se dispone de referencia del modelo base ("No base reference available") ni de resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamaño del repositorio es de 3,9 GB y el modelo base es de 2B parámetros; el recuento de parámetros del repo no está verificado y no se infiere el tamaño de pesos a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; con un modelo base de 2B parámetros y adaptadores LoRA es plausible en GPUs de consumo, pero no hay datos verificados en la ficha.
- Opciones de despliegue: el modelo declara compatibilidad con `transformers` y `endpoints_compatible`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría (ajustes LoRA RFT-SFT de Qwen3.5-2B para idiomas de bajos recursos). La información proporcionada no incluye resultados de modelos comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-ban-rft-s01c-qwen35-2b-sft-r1 | No disponible (base 2B) | No disponible | ban 26,69 %; en 77,63 % (GSM8K dev) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el autor advierte explícitamente de que es un checkpoint de desarrollo y que los hiperparámetros más allá de la configuración del adaptador no están registrados en el repositorio.
- Datos de entrenamiento no registrados: no se documenta el conjunto de datos ni la composición del entrenamiento, lo que limita la reproducibilidad.
- Rendimiento bajo en balinés: 26,69 % de precisión en `gsm8k-ban` frente al 77,63 % en inglés, una brecha de más de 50 puntos porcentuales.
- Sin referencia del modelo base: no hay delta frente a Qwen3.5-2B sin ajustar, por lo que no se puede cuantificar la mejora atribuible al ajuste.
- Riesgo de alucinación: inherente a los modelos de generación de texto de 2B parámetros; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que deben verificarse por separado.
- Idiomas: solo se documenta el balinés como idioma de entrenamiento; el alcance multilingüe real no está verificado.
- Uso en producción: no recomendado sin validación adicional, dado el carácter experimental del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-ban-rft-s01c-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluación en balinés: `sanggusti/gsm8k-ban` (revisión `6ae1b537`)
- Conjunto de evaluación en inglés: `sanggusti/gsm8k-en` (revisión `7b1298ef`)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
