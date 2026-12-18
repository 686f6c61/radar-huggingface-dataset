# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r2

## Resumen

Checkpoint de ajuste fino supervisado y por preferencias publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un adaptador LoRA entrenado con el metodo DiscOpop (una combinacion de DPO con perdida SFT sobre la respuesta elegida) dentro de un estudio de ajuste fino por preferencias nativo sobre datos en indonesio. El objetivo concreto es mejorar el rendimiento en razonamiento aritmetico de nivel escolar en indonesio (GSM8K-id) sin degradar el rendimiento en ingles.

El modelo pertenece a la serie experimental `s01c_language_medium`, con semilla 22, y se ha entrenado sobre el conjunto `sanggusti/gsm8k-id-rft-pairs` (388 filas). Su relevancia es acotada: es un artefacto de investigacion que documenta una receta reproducible de ajuste fino con LoRA sobre un modelo de 2B en un idioma de bajos recursos, con evaluaciones comparadas frente al modelo base en ambos idiomas.

El repo ocupa 3,9 GB e incluye pesos en formato safetensors para la libreria transformers. No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de la etiqueta `qwen3_5_text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5_text`; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) declarado en la model card; el modelo base es multilingue pero no se detallan los idiomas soportados |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) sobre todos los modulos lineales (`all-linear`), incluyendo proyecciones de atencion y MLP, asi como modulos especificos `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`. El metodo de entrenamiento es DiscOpop, que combina una perdida DPO (`beta: 0.1`, `discopop_tau: 0.05`) con una perdida SFT sobre la respuesta elegida, ambas con peso 1.0.

Los hiperparametros documentados incluyen `learning_rate: 5e-06`, `n_epochs: 3`, `batch_size: 4` con `gradient_accumulation_steps: 4`, `per_device_batch_size: 1`, scheduler coseno con `scheduler_num_cycles: 0.5`, `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0`, `truncation_mode: keep_end`, `train_on_inputs: True` y semilla 22. El conjunto de entrenamiento es `sanggusti/gsm8k-id-rft-pairs` en la revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y cobertura 0.388.

## Capacidades

- Generacion de texto conversacional en indonesio, orientada a la resolucion de problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de nivel escolar en indonesio, evaluado con el scorer `numeric_match_locale`.
- Capacidad multilingue heredada del modelo base Qwen/Qwen3.5-2B (la evaluacion incluye una prueba de regresion en ingles).
- Ajuste por preferencias documentado, con datos de pares elegidos/rechazados.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion en ajuste fino por preferencias: el checkpoint sirve como punto de comparacion reproducible (semilla 22, configuracion `s01c_language_medium`) para medir el efecto de DiscOpop frente a DPO puro o SFT en un modelo de 2B.
- Razonamiento aritmetico en indonesio: el modelo puede resolver problemas de matematicas de primaria y secundaria en indonesio, con una precision de 0,6725 en GSM8K-id segun la evaluacion del autor.
- Generacion de datos sinteticos en indonesio: al estar ajustado sobre pares de preferencia en `id`, puede usarse para generar respuestas candidatas que alimenten pipelines de anotacion o filtrado.
- Prototipado de asistentes conversacionales en indonesio: su naturaleza conversacional y su licencia MIT permiten desplegarlo en entornos de prueba sin restricciones comerciales.
- Regresion multilingue: la evaluacion en ingles (0,7976 de precision) permite usarlo como referencia para estudiar el olvido catastrofico al ajustar en un idioma de bajos recursos.
- Fine-tuning posterior: al ser un adaptador LoRA sobre Qwen/Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores en estudios de transferencia entre idiomas.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048 e intervalos de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta es la diferencia en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7976 [0,775; 0,818] | 1319 | 0,7908 | +0,68 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint nativo DiscOpop | 0,6725 [0,647; 0,697] | 1319 | 0,6619 | +1,06 | `sanggusti/gsm8k-id@4123fdb5` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica estimaciones y el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repo declara compatibilidad con `transformers` y `endpoints_compatible`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa con alternativas. El modelo base declarado es Qwen/Qwen3.5-2B; el checkpoint se evalua contra ese mismo base en GSM8K-en y GSM8K-id, con las deltas indicadas en la seccion de benchmarks. No se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- El conjunto de entrenamiento tiene solo 388 filas y una cobertura de 0.388, por lo que el ajuste es limitado y puede no generalizar fuera del dominio GSM8K-id.
- La evaluacion se limita a GSM8K en indonesio e ingles; no hay datos sobre otros idiomas ni sobre tareas fuera de aritmetica escolar.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo de 2B ajustado sobre un dominio estrecho, la generacion fuera de dominio no esta evaluada.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: licencia MIT, sin restricciones comerciales declaradas; el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El recuento de parametros del repo no esta verificado; no debe usarse para estimar requisitos de memoria.
- No se detallan los idiomas soportados mas alla de `id` en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
