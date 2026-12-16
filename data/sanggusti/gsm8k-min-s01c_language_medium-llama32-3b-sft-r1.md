# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino (SFT mediante LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`. Lo publica el usuario `sanggusti` como artefacto de investigación dentro de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 11), orientado a mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en el idioma min, una lengua de Indonesia de bajos recursos.

El modelo se entrenó sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas, revisión fijada) con un método RFT-SFT (rejection fine-tuning + supervisión) aplicado con adaptadores LoRA de rango 16 sobre todos los módulos lineales. El checkpoint resultante se evalúa con el scorer `numeric_match_locale` sobre el split `sanggusti/gsm8k-min`, obteniendo una precisión de 0,3935 (intervalo de Wilson 95 %: 0,367–0,420; n = 1319).

Su relevancia es acotada pero clara: sirve como evidencia reproducible de que el ajuste fino con LoRA sobre un modelo de 3B parámetros puede adaptarse a una lengua de bajos recursos y a una tarea numérica concreta, y se publica con hiperparámetros, revisión del dataset y configuración de evaluación completamente trazables. No es un modelo de propósito general ni un producto listo para producción, sino un artefacto de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajustado con LoRA |
| Parámetros totales | No disponible en la información proporcionada (el modelo base es Llama-3.2-3B-Instruct, ~3,2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base Llama-3.2-3B-Instruct soporta 128k tokens) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | `min` (según la model card); el modelo base soporta multilingüe, pero el ajuste se centra en min |
| Licencia | MIT (según la model card; el modelo base Llama 3.2 tiene su propia licencia comunitaria) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atención causal estándar y RoPE. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con adaptadores LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

Los hiperparámetros registrados son: `batch_size=4`, `learning_rate=2e-4`, `n_epochs=3`, `lr_scheduler_type=cosine` con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True`. El dataset de entrenamiento es `sanggusti/gsm8k-min-rft` (revisión `96d00c7c…`), con 427 filas y cobertura 0,427. El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT), dentro de un estudio de "native-preference-tuning" con configuración `s01c_language_medium` y semilla 11.

No se documentan innovaciones arquitectónicas propias (no hay decodificación especulativa, atención lineal ni mezcla de expertos). La contribución es metodológica y de reproducibilidad: se fijan revisión del dataset, hiperparámetros, semilla y configuración de evaluación, y se exportan los logs por benchmark/idioma/condición.

## Capacidades

- Generación de texto en el idioma `min` (lengua de Indonesia de bajos recursos), con foco en respuestas numéricas y razonamiento matemático tipo GSM8K.
- Razonamiento aritmético de varios pasos sobre problemas de primaria (GSM8K), evaluado con `numeric_match_locale`.
- Hereda del base Llama-3.2-3B-Instruct capacidades generales de chat e instrucciones, aunque el ajuste está orientado a la tarea y al idioma del estudio.
- Soporte de tool calling / function calling: no documentado específicamente para este checkpoint (el base Llama-3.2-3B-Instruct sí lo soporta).
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Capacidades multilingües: el ajuste se centra en `min`; el resto de idiomas no se evalúa en la información disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Evaluación reproducible de ajuste fino en lenguas de bajos recursos: el checkpoint sirve como referencia para comparar métodos (SFT, RFT, preferencia) sobre el mismo split `sanggusti/gsm8k-min`, con precisión base de 0,3935 y n = 1319.
- Investigación en razonamiento matemático multilingüe: permite medir cómo un modelo de 3B ajustado con LoRA sobre 427 ejemplos se comporta en GSM8K en `min`, y comparar con el base sin ajuste.
- Línea base para experimentos de preference tuning: al formar parte de la serie `s01c_language_medium`, se usa como punto de partida para estudiar el efecto de RFT-SFT frente a otras condiciones del estudio.
- Prototipado de asistentes educativos en `min`: el modelo puede resolver problemas aritméticos de primaria en ese idioma, aunque con precisión moderada (~39 %), por lo que requiere validación humana.
- Generación de datos sintéticos para aumento de corpus en `min`: sus respuestas numéricas y explicaciones pueden filtrarse y reutilizarse para construir datasets adicionales de entrenamiento.
- Benchmarking de infraestructura de inferencia: al ser un modelo de ~3B en safetensors, es útil para medir latencia y throughput en configuraciones de bajo coste (GPU consumer, vLLM, llama.cpp) antes de escalar a modelos mayores.
- Estudio de sesgos y errores en lenguas minoritarias: permite analizar patrones de fallo (alucinación numérica, cambio de idioma) en un modelo ajustado con pocos datos.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3935 [0,367, 0,420] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

El scorer empleado es `numeric_match_locale` (primario), con temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La model card indica que la referencia base es el modelo base fijado evaluado en el mismo split, pero los valores de base y delta aparecen como `?` en la información disponible, por lo que no se pueden reportar. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del modelo base Llama-3.2-3B-Instruct (no confirmada para este checkpoint), en fp16 rondaría los 6–7 GB de pesos, y en cuantización de 4 bits alrededor de 2–3 GB; estas cifras son estimaciones del base y no datos publicados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del base, cabría en GPU consumer como RTX 4090, RTX 3090 o RTX 4070 Ti en cuantizaciones bajas; en A100/H100 para mayor throughput. No confirmado por el autor.
- Cabe en GPU consumer: probablemente sí en cuantización de 4–8 bits, pero no está documentado para este checkpoint.
- Opciones de despliegue: `transformers` (librería declarada en la model card). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al estar en safetensors, sería necesario convertirlo a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1`) | Base ~3B (LoRA) | No disponible | 0,3935 (n=1319) | MIT (model card) | Hugging Face, 62 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | ~3,2B | 128k | No disponible en la información | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base ~3B | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y licencia. No se han identificado alternativas equivalentes publicadas para GSM8K en `min` en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión moderada: 0,3935 en GSM8K-min implica que aproximadamente 6 de cada 10 problemas se resuelven incorrectamente; no es fiable sin validación humana.
- Riesgo de alucinación numérica: en tareas aritméticas, el modelo puede producir resultados plausibles pero incorrectos, especialmente fuera del dominio de entrenamiento.
- Cobertura de datos limitada: solo 427 filas de entrenamiento (cobertura 0,427), lo que restringe la generalización a otros dominios o estilos de problema.
- Idioma: el ajuste se centra en `min`; el comportamiento en otros idiomas no está evaluado y puede degradarse respecto al base.
- Licencia: la model card declara MIT, pero el modelo base Llama 3.2 está sujeto a la Llama 3.2 Community License; el uso comercial debe verificar el cumplimiento de ambas.
- Sin datos de sesgos: no se documentan análisis de sesgo, toxicidad ni evaluación de seguridad.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ oficiales, lo que complica el despliegue en entornos de bajos recursos.
- Los valores de base y delta en la evaluación aparecen como `?`, lo que impide cuantificar la mejora atribuible al ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Repositorio de configuración del estudio (`configs/series/s01c_language_medium.yaml`): no disponible como URL en la información proporcionada
- Informes del estudio (`docs/experiments.md`, sección 3): no disponible como URL en la información proporcionada
