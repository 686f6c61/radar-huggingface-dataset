# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como artefacto de investigacion. El modelo se entrena sobre pares de preferencia generados a partir de `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revision fijada) para mejorar el razonamiento aritmetico en javanes (`jv`), un idioma de bajos recursos, sin degradar el rendimiento en ingles.

La relevancia practica es metodologica: documenta un experimento reproducible de ajuste por preferencias con LoRA sobre un modelo base de 2B, con evaluacion en dos condiciones (regresion en ingles y evaluacion nativa en javanes) y deltas frente al modelo base. El checkpoint mejora la exactitud numerica en javanes en +3,26 puntos (de 0,2350 a 0,2676) y en ingles en +1,82 puntos (de 0,7908 a 0,8089), medido con el scorer `numeric_match_locale` sobre 1319 ejemplos por condicion.

El modelo no esta pensado como producto final sino como evidencia experimental dentro de un estudio de ajuste de preferencias nativo; su utilidad principal es servir de referencia para quienes investigan alineamiento en idiomas de bajos recursos con presupuestos de computo reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); el detalle de capas y atencion no esta disponible |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT (segun el frontmatter de la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se obtiene mediante DPO con perdida sigmoide (`loss_types: ['sigmoid']`) aplicado con LoRA. La configuracion de LoRA usa rango 16, alpha 32, dropout 0,05 y modulos lineales completos (`all-linear`), con una lista explicita de modulos objetivo que incluye proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y proyecciones de estado del bloque lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que sugiere que el modelo base incorpora componentes de atencion lineal o hibridos.

El entrenamiento usa 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (cobertura 0,325), con `batch_size` 4, `per_device_batch_size` 1, acumulacion de gradientes 4, tasa de aprendizaje 5e-06, scheduler coseno con `warmup_ratio` 0,03 y `scheduler_num_cycles` 0,5, `beta` 0,1, `weight_decay` 0,0, `max_grad_norm` 1,0, 3 epocas, `max_length` 3072, `truncation_mode` `keep_end` y `train_on_inputs` activado. La semilla es 11 y la configuracion de serie es `s01c_language_medium`.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K, con evaluacion especifica en javanes e ingles.
- Razonamiento numerico con evaluacion automatica mediante `numeric_match_locale` (comparacion numerica consciente de la configuracion regional).
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en un idioma de bajos recursos (javanes) manteniendo el rendimiento en ingles.
- Capacidad multilingue limitada a los idiomas presentes en el modelo base y en los datos de ajuste; no se documentan otros idiomas.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- No se mencionan etiquetas think ni modos de pensamiento en la model card.

## Casos de uso

- Investigacion en alineamiento de idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 11, hiperparametros y revisiones de dataset fijadas) para medir el efecto de DPO sigmoide con LoRA sobre un modelo de 2B en javanes.
- Evaluacion de regresion multilingue: permite comprobar que el ajuste en javanes no degrada el rendimiento en ingles, con un delta medido de +1,82 puntos sobre 1319 ejemplos, util en pipelines de validacion de modelos antes de publicar variantes regionales.
- Generacion de respuestas aritmeticas en javanes para prototipos educativos: el modelo puede resolver problemas de matematica elemental en javanes con una exactitud del 26,76 %, adecuado para experimentos de tutoria automatica con supervision humana.
- Banco de pruebas para metodos de preferencia: al estar entrenado con perdida sigmoide y LoRA `all-linear`, sirve para comparar frente a otras variantes de la misma serie (`s01c_language_medium`) y aislar el efecto de la configuracion.
- Fine-tuning posterior sobre dominios especificos en javanes: al ser un checkpoint pequeno (repo de 3,9 GB) y con licencia MIT, se puede reutilizar como base para ajustes adicionales en tareas concretas.
- Analisis de truncamiento y longitud de contexto: con `max_length` 3072 y `truncation_mode` `keep_end`, el checkpoint es util para estudiar como afecta el truncamiento por la cola a problemas de razonamiento largo en idiomas de bajos recursos.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo 2048 tokens, intervalos de Wilson al 95 %, 1319 ejemplos por condicion.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8089 [0,787; 0,829] | 1319 | 0,7908 | +1,82 |
| jv | Checkpoint DPO sigmoide nativo | 0,2676 [0,244; 0,292] | 1319 | 0,2350 | +3,26 |

Los deltas se expresan en puntos de exactitud (checkpoint menos base). No se publican resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta confirmado y no se debe inferir del tamano del repositorio (3,9 GB, que incluye pesos y posibles artefactos de entrenamiento).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el modelo base es de la familia 2B, pero no se aportan mediciones de VRAM ni de cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1`) | No disponible (base Qwen3.5-2B) | No disponible (max entrenamiento 3072) | GSM8K jv 0,2676; en 0,8089 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | GSM8K jv 0,2350; en 0,7908 | No disponible | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que es un "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Exactitud baja en javanes: 0,2676 sobre 1319 ejemplos, con un intervalo de confianza amplio [0,244; 0,292]; el modelo falla en la mayoria de problemas GSM8K en ese idioma.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion ni evaluacion de veracidad; al ser un modelo pequeno ajustado con DPO sobre 325 filas, el riesgo de respuestas plausibles pero incorrectas es relevante.
- Datos de entrenamiento muy reducidos: 325 filas con cobertura 0,325, lo que limita la generalizacion fuera de la distribucion de `gsm8k-jv-rft-pairs`.
- Licencia: el frontmatter declara MIT, pero el campo de licencia de Hugging Face aparece como no disponible; conviene verificar la coherencia antes de un uso comercial.
- Idiomas: solo se documenta javanes como idioma de entrenamiento y evaluacion en ingles; no hay garantias para otros idiomas.
- Contexto: no se publica la longitud de contexto nativa; el entrenamiento uso `max_length` 3072, por lo que secuencias mas largas pueden degradar el rendimiento.
- Sin cuantizaciones publicadas: no hay variantes GGUF ni cuantizadas, lo que complica el despliegue en entornos con recursos limitados.
- Sesgos: no se documentan analisis de sesgo; el modelo hereda los sesgos del modelo base y de los datos de preferencia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
