# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste de preferencias nativo para lenguas con pocos recursos (en este caso, indonesio), orientado a mejorar el razonamiento aritmetico medido con el benchmark GSM8K en indonesio y en ingles.

El entrenamiento se realizo con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los modulos lineales, con 3 epocas, learning rate 5e-06, beta 0,1 y una longitud maxima de 3072 tokens, usando el dataset `sanggusti/gsm8k-id-rft-pairs` (388 filas, cobertura 0,388). El resultado es un checkpoint de investigacion que mejora la precision del modelo base en GSM8K en indonesio (+3,71 puntos) y tambien ligeramente en ingles (+1,52 puntos).

Su relevancia radica en que documenta de forma reproducible (semilla 55, hiperparametros completos, revisiones de dataset fijadas) como el DPO aplicado a un modelo pequeno de 2B puede mejorar el razonamiento matematico en un idioma de bajos recursos sin degradar el rendimiento en ingles. El repositorio ocupa 3,9 GB y se distribuye en formato safetensors para la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, segun el campo `qwen3_5_text`; detalles internos no disponibles) |
| Parametros totales | 2B (segun el nombre del modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como limite oficial; el entrenamiento uso max_length de 3072 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | indonesio (id) segun la model card; evaluado tambien en ingles |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. Sobre el se aplico un ajuste fino por preferencias con DPO de perdida sigmoide (`loss_types: ['sigmoid']`), usando adaptadores LoRA de rango 16 y alpha 32 con dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que sugiere que el modelo base incorpora mecanismos de atencion lineal o hibrida con proyecciones de estado.

Los hiperparametros del entrenamiento fueron: batch size 4, acumulacion de gradientes 4 (batch efectivo 16), learning rate 5e-06 con scheduler coseno, warmup ratio 0,03, weight decay 0,0, max_grad_norm 1,0, 3 epocas, beta 0,1, truncation_mode `keep_end` y `train_on_inputs: True`. Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` en la revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y una cobertura de 0,388. La evaluacion se realizo con el scorer `numeric_match_locale`, temperatura 0,0 y maximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto y razonamiento aritmetico en indonesio e ingles, orientado a problemas de tipo GSM8K.
- Razonamiento matematico de varios pasos (el dataset de entrenamiento se basa en pares de preferencias de GSM8K).
- Capacidad multilingue limitada: el estudio se centra en indonesio (`id`) con evaluacion de regresion en ingles (`en`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito en la informacion disponible.
- Al ser un ajuste DPO sobre un modelo base de 2B, hereda las capacidades generales de generacion de texto del modelo base, aunque la model card solo documenta el comportamiento en GSM8K.

## Casos de uso

- Evaluacion de investigacion en ajuste de preferencias: el checkpoint sirve como referencia reproducible (semilla 55, hiperparametros y revisiones fijadas) para estudiar el efecto de DPO sigmoide en lenguas de bajos recursos.
- Razonamiento aritmetico en indonesio: puede usarse para resolver problemas de matematicas escolares en indonesio, donde el modelo mejora la precision del base en +3,71 puntos (0,6990 frente a 0,6619).
- Linea base para comparativas de experimentos: al pertenecer a una serie (`s01c_language_medium`) con ledger de experimentos, permite comparar variantes de metodo, idioma y semilla sobre el mismo split de evaluacion.
- Generacion de respuestas educativas en indonesio: util para prototipos de tutoria de matematicas con problemas de tipo GSM8K, siempre que se valide la salida con un scorer numerico.
- Investigacion sobre regresion multilingue: su evaluacion en ingles (+1,52 puntos) permite estudiar si el ajuste en un idioma de bajos recursos degrada o mejora el rendimiento en otro idioma.
- Prototipado de pipelines de evaluacion con `numeric_match_locale`: el checkpoint y sus exportaciones de evaluacion sirven para probar harness de evaluacion con decodificacion determinista (temperatura 0,0) y intervalos de Wilson.
- Despliegue experimental en entornos con recursos limitados: al partir de un modelo de 2B, es viable para pruebas de inferencia en una unica GPU consumer, aunque no se publican requisitos oficiales.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8059 [0,784, 0,826] | 1319 | 0,7908 | +1,52 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DPO-sigmoid nativo | 0,6990 [0,674, 0,723] | 1319 | 0,6619 | +3,71 | `sanggusti/gsm8k-id@4123fdb5` |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale` con temperatura 0,0 y maximo de 2048 tokens. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 2B en safetensors, la inferencia en fp16 requeriria del orden de 4-5 GB de VRAM, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. El autor no publica requisitos de hardware.
- Cabe en GPU consumer: previsiblemente si, al tratarse de un modelo de 2B, pero no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: el modelo se publica para la libreria transformers (pipeline text-generation). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K id | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5 | 2B | no disponible (entrenado con max_length 3072) | 0,6990 | 0,8059 | MIT | Hugging Face (sanggusti) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,6619 | 0,7908 | no disponible en la informacion | Hugging Face (Qwen) |
| Otras variantes de la serie s01c_language_medium | 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Qwen/Qwen3.5-2B evaluado en el mismo split, con una mejora de +3,71 puntos en indonesio y +1,52 puntos en ingles. No se proporcionan datos de otros modelos comparables.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Riesgo de alucinacion: no se documenta evaluacion de alucinacion; al ser un modelo de 2B ajustado con DPO sobre un dataset pequeno (388 filas), la fiabilidad fuera de GSM8K no esta garantizada.
- Datos de entrenamiento limitados: 388 filas con cobertura 0,388, lo que restringe la generalizacion a dominios distintos del aritmetico.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: el entrenamiento uso max_length 3072; el soporte multilingue documentado se limita a indonesio e ingles.
- Restricciones de licencia: la model card declara MIT, aunque el campo de licencia de la ficha de Hugging Face aparece como "no disponible"; conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de uso comercial.
- Caveat para produccion: no se documentan requisitos de hardware, cuantizaciones ni integraciones de despliegue; el checkpoint no incluye pesos cuantizados y no hay garantias de rendimiento fuera de las tareas evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
