# sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1

## Resumen

El modelo `sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion sigmoid) derivado del modelo base Qwen/Qwen3.5-2B. Lo publica el usuario sanggusti como parte de un estudio de ajuste fino nativo por preferencias ("native-preference-tuning study"), en concreto la configuracion de serie `s01a_language_medium`, con semilla 11 y tres epocas de entrenamiento. El objetivo del experimento es mejorar el rendimiento en razonamiento aritmetico sobre el idioma min (minangkabau, una lengua regional de Indonesia) usando el conjunto `sanggusti/gsm8k-min-rft-pairs`, una version traducida al min del benchmark GSM8K.

Se trata de un checkpoint de desarrollo (pilot/smoke run), no de un modelo de produccion. La model card lo declara explicitamente como dev checkpoint y advierte de que parte de los hiperparametros solo se registran en el nombre del run. Aun asi, publica una evaluacion con intervalos de confianza Wilson al 95 % sobre 1319 ejemplos, lo que permite valorar el efecto del ajuste frente al modelo base. Su relevancia actual es metodologica: documenta un flujo reproducible de DPO con LoRA sobre un modelo de 2B para un idioma de bajos recursos, con datos, revisiones de dataset y ledger de experimentos enlazados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (transformer decoder-only, segun tag `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento de parametros esta sin verificar; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | min (minangkabau) segun la model card; `language: [min]` en el frontmatter |
| Licencia | MIT (segun frontmatter de la model card); el campo de licencia en la ficha de HF aparece como no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.9 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 de aproximadamente 2B parametros con arquitectura transformer decoder-only. Sobre esa base se aplica un ajuste fino con LoRA (r=16, alpha=32, dropout=0.05, modulos `all-linear`) entrenando todos los modulos lineales del bloque de atencion y del MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`, `gate_proj`, `up_proj`, `down_proj` y los proyectores `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, lo que sugiere mecanismos de atencion con proyecciones adicionales propias de Qwen3.5.

El metodo es DPO (Direct Preference Optimization) con funcion de perdida sigmoid, segun el nombre del run (`dpo-sigmoid`). Los datos son 329 filas de `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188...`), un conjunto de pares de preferencia generados por rejection fine-tuning sobre GSM8K traducido al min. Hiperparametros registrados: batch size 4, learning rate 2e-4, cosine scheduler con 0.5 ciclos, warmup ratio 0.03, 3 epocas, weight decay 0.0, max grad norm 1.0 y `train_on_inputs=True`. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las 329 filas citadas.

## Capacidades

- Generacion de texto en min (minangkabau) y, segun la evaluacion publicada, tambien en ingles (`en`).
- Razonamiento aritmetico de tipo GSM8K: el ajuste se orienta a problemas de matematicas de primaria.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas frente a pares rechazados.
- Soporte de tool calling / function calling: no documentado en la model card; depende de las capacidades heredadas de Qwen3.5-2B, que no se detallan aqui.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multilingues: limitadas al idioma `min` y a ingles segun la evaluacion; no se declaran otros idiomas.
- Capacidades especiales (thinking mode, vision, audio): no documentado.

## Casos de uso

- Investigacion en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar DPO sigmoid frente a otras funciones de perdida sobre el mismo dataset (`gsm8k-min-rft-pairs`), con evaluacion ya publicada en min e ingles.
- Evaluacion de transferencia cross-lingue: la tabla de evaluacion muestra precision en `min` (0.2722) y en `en` (0.7998) sobre 1319 ejemplos, lo que permite medir cuanto del rendimiento aritmetico se transfiere del ingles al min tras el ajuste.
- Prototipado de tutoria matematica en min: para un asistente educativo en minangkabau que resuelva problemas de aritmetica elemental, el modelo puede desplegarse como base experimental y compararse contra el modelo base Qwen3.5-2B.
- Generacion de pares de preferencia sinteticos: un modelo ajustado con DPO sobre GSM8K-min puede usarse para muestrear respuestas candidatas que alimenten iteraciones posteriores de rejection fine-tuning o DPO.
- Banco de pruebas de pipelines de entrenamiento: los hiperparametros, revisiones de dataset y ledger de experimentos permiten reproducir el run y validar herramientas de entrenamiento (LoRA all-linear, cosine scheduler, Wilson intervals) antes de escalar a modelos mayores.
- Analisis de sesgo y calidad linguistica en min: al ser un checkpoint de desarrollo con evaluacion acotada, es util para auditar errores tipicos de traduccion y de razonamiento numerico en min antes de invertir en un modelo de produccion.

## Benchmarks y rendimiento

Evaluacion publicada en la model card con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048 e intervalos de confianza Wilson al 95 %. La referencia base aparece como `?` en la model card, por lo que no se dispone de delta frente al modelo base.

| Eval | Condicion | Precision | n | Base | Delta | Dataset de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0.2722 [0.249, 0.297] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0.7998 [0.777, 0.821] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros esta sin verificar y la model card no documenta cuantizaciones ni requisitos de memoria; no se infiere a partir del tamano del repo (3.9 GB).
- GPU recomendadas: no disponible en la documentacion del autor. Al derivar de Qwen/Qwen3.5-2B, el despliegue en GPUs de gama media es plausible, pero no hay dato verificado que lo confirme.
- Cabeza en consumer GPU: no disponible.
- Opciones de despliegue: el modelo se publica para la libreria `transformers` con pesos safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. El checkpoint se puede contrastar, al menos estructuralmente, con su base y con otros ajustes de la misma serie:

| Modelo | Base | Metodo | Idioma principal | Licencia | Precision min (dev) |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1` | Qwen/Qwen3.5-2B | DPO sigmoid, LoRA r=16, 3 epocas | min | MIT | 0.2722 [0.249, 0.297] |
| Qwen/Qwen3.5-2B (base) | - | - | multilingue (no detallado) | no disponible en esta ficha | no disponible (`?` en la model card) |
| Otros runs de la serie `s01a_language_medium` | Qwen/Qwen3.5-2B | variantes de preference method | min | MIT (segun frontmatter) | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la propia model card advierte de que es un dev checkpoint y que los hiperparametros mas alla del nombre del run no estan registrados en el repositorio.
- Precisión baja en min: 0.2722 sobre 1319 ejemplos, con intervalo Wilson [0.249, 0.297]. No es adecuado como sistema de produccion para matematicas en min sin evaluacion adicional.
- Brecha idiomatica marcada: 0.7998 en ingles frente a 0.2722 en min, lo que sugiere que el ajuste no cierra la diferencia de rendimiento entre idiomas.
- Sin delta frente al modelo base publicado: la columna `Base` y `Delta` aparecen como `?`, por lo que no se puede atribuir la mejora (o el deterioro) al ajuste DPO.
- Dataset de entrenamiento pequeno: 329 filas, lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los pares de preferencia concretos.
- Licencia: el frontmatter declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia efectiva antes de uso comercial.
- Idiomas: solo se declara `min`; no hay evidencia de soporte para castellano ni para otros idiomas distintos de los evaluados.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad ni de tasas de alucinacion; en tareas aritmeticas de bajos recursos el riesgo es relevante.
- Sesgos conocidos: no documentados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
