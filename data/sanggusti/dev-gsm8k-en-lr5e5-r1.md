# sanggusti/dev-gsm8k-en-lr5e5-r1

## Resumen

`sanggusti/dev-gsm8k-en-lr5e5-r1` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio de *preference tuning* nativo. Se trata de un experimento de desarrollo (pilot/smoke run) orientado a la tarea de razonamiento aritmetico de GSM8K en ingles, no de un modelo listo para produccion.

El modelo hereda la arquitectura y el tamano del base Qwen3.5-2B (familia Qwen3.5, modulo de texto), pero el autor no documenta ni el metodo de entrenamiento ni los datos utilizados. El unico resultado publicado es una exactitud de 0,6255 (IC Wilson 95 %: [0,599, 0,651]) sobre 1319 ejemplos del split de evaluacion `sanggusti/gsm8k-en@7b1298ef`, sin referencia al modelo base para calcular el delta.

Su relevancia es limitada y de caracter investigador: sirve como artefacto trazable de un barrido de hiperparametros (learning rate 5e-5, rango LoRA 16) en un estudio de ajuste por preferencias, pero carece de documentacion suficiente para uso comercial o despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (modulo de texto `qwen3_5_text`), con adaptadores LoRA fusionados o anexados |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`), segun la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`). Sobre el se aplico un ajuste fino con LoRA cuyos hiperparametros si estan registrados: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y modulos objetivo `['in_proj_qkv', 'k_proj', 'in_proj_a', 'in_proj_z', 'down_proj', 'o_proj', 'in_proj_b', 'v_proj', 'q_proj', 'up_proj', 'out_proj', 'gate_proj']`. La presencia de `in_proj_qkv`, `in_proj_a`, `in_proj_b` y `in_proj_z` sugiere modulos de proyeccion de estado/compuerta propios de la arquitectura del base, aunque el autor no describe la arquitectura interna.

El metodo de entrenamiento aparece como "method not recorded" y los datos de entrenamiento no estan documentados en el repositorio. El nombre del checkpoint (`lr5e5`) indica una tasa de aprendizaje de 5e-5, pero no se registran epocas, tamano de lote, composicion del dataset ni si hubo etapas de RLHF/DPO. La model card lo etiqueta como *preference-tuning* y *dev run*, sin mas detalle. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmetico orientado a problemas de tipo GSM8K (el checkpoint fue ajustado para esta tarea).
- Formato conversacional (`conversational` en los tags), compatible con `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades multilingues: solo se declara ingles; los tags mencionan `indonesian-languages` como etiqueta del estudio, pero no se especifica soporte efectivo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de preference tuning: el checkpoint sirve como punto de comparacion dentro de un barrido de hiperparametros (learning rate, rango LoRA) sobre Qwen3.5-2B para medir el efecto en GSM8K.
- Reproduccion de experimentos academicos: al estar publicados los hiperparametros LoRA y el dataset de evaluacion (`sanggusti/gsm8k-en@7b1298ef`), permite reproducir la exactitud reportada de 0,6255.
- Analisis de sensibilidad al learning rate: el sufijo `lr5e5` lo identifica como una configuracion concreta que puede compararse frente a otros checkpoints de la misma serie.
- Prototipado de pipelines de evaluacion: util para validar el scorer `numeric_match_locale` y el calculo de intervalos de Wilson en tareas de respuesta numerica.
- Estudio de adaptadores LoRA sobre modelos de 2B: los modulos objetivo documentados permiten analizar que capas del base son mas sensibles al ajuste en tareas aritmeticas.
- Base para experimentos de destilacion o comparacion de metodos: al ser un dev run, puede emplearse como linea base negativa o de control en estudios posteriores.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,6255 [0,599, 0,651] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Scorer: `numeric_match_locale` (primario). Intervalos de confianza de Wilson al 95 %. No hay referencia del modelo base disponible, por lo que no se puede calcular la mejora atribuible al ajuste. La decodificacion empleada no esta registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parametros del repo no esta verificado y el autor no publica el tamano efectivo del modelo; no se infiere a partir del tamano del repo (3,9 GB, que incluye adaptadores y posiblemente artefactos adicionales).
- GPU recomendadas: no disponible. Al derivar de un modelo de 2B, cabria esperar que quepa en GPUs de consumo (por ejemplo, RTX 3060 12 GB o superiores) en cuantizacion de 16 bits, pero esto no esta confirmado por el autor.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; no se publican pesos GGUF, por lo que llama.cpp u Ollama no estan soportados de forma directa sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-en-lr5e5-r1` | No disponible (base Qwen3.5-2B) | No disponible | 0,6255 (n=1319) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (nominal) | No disponible | No disponible | No disponible en la info | Hugging Face |
| Otros checkpoints de la serie `sanggusti/dev-gsm8k-*` | No disponible | No disponible | No disponible | MIT (previsible) | No confirmado |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; el autor no publica resultados del base ni de otros metodos.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no es un modelo validado para produccion.
- Metodo de entrenamiento y datos no registrados en el repositorio, lo que impide auditar sesgos o composicion del dataset.
- Sin referencia del modelo base ni delta de mejora: no se puede afirmar que el ajuste aporte ganancia sobre Qwen3.5-2B.
- Decodificacion no registrada, lo que dificulta la reproducibilidad exacta de la exactitud reportada.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion y sesgos: no evaluados por el autor.
- Licencia MIT: permite uso comercial, pero al ser un dev run sin garantias de calidad, su uso en produccion no esta recomendado.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-lr5e5-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card; no se proporciona URL directa)
