# sanggusti/dev-gsm8k-en-lr5e5-r1

## Resumen

`sanggusti/dev-gsm8k-en-lr5e5-r1` es un checkpoint de desarrollo (adaptador LoRA fusionado o empaquetado junto al modelo base) obtenido a partir de `Qwen/Qwen3.5-2B` mediante un ajuste fino de preferencia en inglés sobre la tarea de razonamiento matemático GSM8K. Lo publica el usuario `sanggusti` como parte de un estudio de *native preference tuning* y está etiquetado explícitamente como ejecución de desarrollo no registrada en la matriz de evaluación del proyecto.

El modelo no introduce arquitectura nueva: hereda la del Qwen3.5-2B (transformer denso de aproximadamente 2.000 millones de parámetros, según el nombre del checkpoint base) y añade un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 aplicado sobre módulos de atención y MLP. Su relevancia es acotada: sirve como artefacto de investigación reproducible para comparar configuraciones de ajuste por preferencias en tareas de matemáticas, no como modelo listo para producción.

La información disponible es escasa: la model card no registra el método de entrenamiento, los datos de entrenamiento ni la configuración de decodificación, y solo reporta una evaluación parcial en inglés con una precisión de 0,6255 sobre 1.319 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-2B); adaptador LoRA sobre módulos de atención y MLP |
| Parametros totales | No disponible (el recuento de parámetros del repo es de 3,9 GB en safetensors; el modelo base se denomina Qwen3.5-2B, pero el tamaño exacto no se declara) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`); la model card declara `language: [en]` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer denso de la familia Qwen3.5. Sobre él se aplicó un adaptador LoRA con los siguientes hiperparámetros declarados: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y módulos objetivo `in_proj_qkv`, `k_proj`, `in_proj_a`, `in_proj_z`, `down_proj`, `o_proj`, `in_proj_b`, `v_proj`, `q_proj`, `up_proj`, `out_proj` y `gate_proj`. La presencia de `in_proj_qkv`, `in_proj_a`, `in_proj_z` y `in_proj_b` indica que el modelo base incorpora proyecciones de estado asociadas a mecanismos de atención lineal o híbrida, aunque la model card no detalla la arquitectura interna.

El método de entrenamiento aparece como "method not recorded" y los datos de entrenamiento no están registrados en el repositorio. El nombre del checkpoint (`lr5e5`) sugiere una tasa de aprendizaje de 5e-5, pero no se confirma en la documentación. No se documenta RLHF, DPO ni ningún esquema de preferencias más allá de la etiqueta `preference-tuning` del repositorio. Tampoco se registra la configuración de decodificación empleada en la evaluación.

## Capacidades

- Generación de texto en inglés con el pipeline `text-generation` de `transformers`.
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos), evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a respuestas numéricas correctas en inglés.
- Soporte conversacional básico (etiqueta `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidades multilingües: no disponibles; solo se declara inglés.
- Tool calling, function calling, agentes, visión, audio y modo de razonamiento extendido: no disponibles en la documentación.

## Casos de uso

- Evaluación de configuraciones de LoRA en investigación: el checkpoint permite reproducir y comparar el efecto de distintos rangos, alphas y tasas de aprendizaje sobre GSM8K en inglés, usando el scorer `numeric_match_locale` y los intervalos de Wilson reportados.
- Línea base para estudios de preferencias: sirve como punto de partida en experimentos de *native preference tuning* con el modelo base Qwen3.5-2B como referencia.
- Pruebas de regresión de pipelines de evaluación: al estar fijados los datos de evaluación (`sanggusti/gsm8k-en@7b1298ef`) y el tamaño de muestra (n = 1319), es útil para validar que un harness de evaluación numérica produce resultados estables.
- Prototipado de asistentes de resolución de problemas aritméticos en inglés: el modelo puede generar cadenas de razonamiento y una respuesta numérica final en entornos de baja exigencia.
- Fine-tuning posterior como punto de partida: al estar bajo licencia MIT y en safetensors, puede cargarse con `transformers` y seguir ajustándose con PEFT sobre otros dominios.
- Docencia y demostraciones: ejemplo práctico de cómo se documenta un adaptador LoRA (hiperparámetros, módulos objetivo, datos de evaluación) en un repositorio de Hugging Face.
- Integración en endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegarlo en infraestructuras de inferencia gestionadas para pruebas internas.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,6255 [0,599; 0,651] (Wilson 95 %) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. El scorer empleado es `numeric_match_locale` y la configuración de decodificación no está registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo base de ~2B parámetros en safetensors, la inferencia en fp16 requiere del orden de 4-5 GB de VRAM, y en cuantización de 4 bits del orden de 1,5-2 GB; estos valores son estimaciones basadas en el tamaño del modelo base, no en datos declarados por el autor.
- GPU recomendadas: no disponibles en la documentación. Para el tamaño indicado, una RTX 4090 o una A100/H100 permitirían inferencia con holgura; una GPU consumer de 8 GB sería suficiente en cuantización de 4 bits.
- Cabe en GPU consumer: previsiblemente sí en tarjetas de 8 GB o más con cuantización, aunque no hay confirmación oficial ni artefactos GGUF publicados.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-en-lr5e5-r1 | Base Qwen3.5-2B + LoRA (r=16) | No disponible | 0,6255 (n=1319, inglés) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B (denominación) | No disponible | No disponible (referencia base no publicada) | No disponible en esta ficha | Hugging Face |
| Alternativas de ~2B para matemáticas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría; la model card indica explícitamente que no hay referencia base disponible en la matriz de evaluación.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no es un modelo validado para producción.
- Método de entrenamiento no registrado; los hiperparámetros más allá de la configuración del adaptador no aparecen en el repositorio.
- Datos de entrenamiento no registrados, lo que impide auditar composición, sesgos o posibles contaminaciones con el conjunto de evaluación.
- Evaluación limitada a una única condición en inglés (dev eval fuera de la matriz), sin referencia base ni delta calculable.
- Riesgo de alucinación en razonamiento matemático: la precisión reportada (0,6255) implica que aproximadamente un 37 % de las respuestas numéricas no coinciden con la referencia.
- Cobertura lingüística restringida al inglés; no hay evidencia de rendimiento en otros idiomas pese a las etiquetas `low-resource` e `indonesian-languages` del repositorio.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones propias que deben verificarse antes de redistribuir.
- Longitud de contexto y configuración de decodificación no documentadas, lo que dificulta reproducir los resultados.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-lr5e5-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluación: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card; URL directa no disponible)
- Repositorio de datos y ledger del estudio (`data/dataset_revisions.json`, `docs/experiments.md`): referenciados en la model card, sin URL directa disponible
