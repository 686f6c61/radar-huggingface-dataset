# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de ajuste por preferencias nativo para lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en tareas aritmeticas del conjunto GSM8K traducido al balines (codigo de idioma `ban`), un idioma con muy pocos recursos y escasa cobertura en los modelos multilingues actuales.

El modelo se entrena con LoRA (r=16, alpha=32, todas las capas lineales) sobre un conjunto de 364 pares de preferencia derivados de `sanggusti/gsm8k-ban-rft-pairs`, con 3 epocas y una longitud maxima de 3072 tokens. Es un artefacto de investigacion, con licencia MIT, orientado a validar metodologias de preference tuning en idiomas infrarrepresentados y a medir el posible efecto de regresion en ingles.

Su relevancia radica en que documenta de forma reproducible una mejora de +3,34 puntos de exactitud en balines (0,1827 a 0,2161) sin degradar el ingles (0,7908 a 0,7968), lo que lo convierte en una referencia util para quienes investigan adaptacion linguistica de bajo coste en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) con adaptador LoRA fusionado o aplicado sobre el modelo base |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere a partir del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como spec del modelo; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Balines (`ban`) como idioma objetivo de entrenamiento; capacidad multilingue heredada del modelo base Qwen/Qwen3.5-2B |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). Sobre el modelo base se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05, con modulos objetivo que incluyen proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) y proyecciones especificas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que sugiere componentes de atencion lineal o hibrida en el modelo base.

El entrenamiento es DPO con funcion de perdida sigmoid (`beta=0.1`), learning rate 5e-6, scheduler coseno con warmup del 3 %, 3 epocas, batch efectivo de 16 (batch 4 x acumulacion 4), `max_grad_norm` 1.0, `weight_decay` 0.0 y truncado `keep_end`. El conjunto de datos es `sanggusti/gsm8k-ban-rft-pairs` (revision `c8727510c990e33585e938b9f9c8461d2ec12a66`), con 364 filas y cobertura 0,364. La evaluacion se realiza con el scorer `numeric_match_locale`, decodificacion greedy (temperatura 0,0) y 2048 tokens maximos.

## Capacidades

- Generacion de texto conversacional en balines y en los idiomas cubiertos por el modelo base.
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K, con evaluacion especifica en balines e ingles.
- Ajuste por preferencias para alinear respuestas en el idioma objetivo.
- Capacidad multilingue heredada del modelo base Qwen/Qwen3.5-2B (no se documenta la lista completa de idiomas).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo base puede tener capacidades generales, pero no se detallan.
- Modo de razonamiento extendido (etiquetas think): no documentado en la model card.
- Vision y audio: no disponibles (modelo de texto).

## Casos de uso

- Evaluacion academica de preference tuning en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para medir el efecto de DPO sigmoid sobre un modelo de 2B en balines, con intervalos de Wilson al 95 % y datos de evaluacion fijados por revision.
- Investigacion sobre regresion multilingue: permite analizar si el ajuste en un idioma de bajos recursos degrada el rendimiento en ingles, usando la metrica de regresion documentada (0,7908 base frente a 0,7968 tras DPO).
- Generacion de respuestas aritmeticas en balines para prototipos educativos: el modelo puede resolver problemas de suma, resta, multiplicacion y division en formato GSM8K con exactitud aproximada del 21,6 %, adecuado para experimentos de ensenanza asistida en ese idioma.
- Base para experimentos de destilacion o ajuste adicional: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede reutilizarse como punto de partida en estudios de alineacion con otros conjuntos de preferencias.
- Validacion de pipelines de evaluacion locales: el scorer `numeric_match_locale` y los datos de evaluacion versionados permiten reproducir el flujo completo en entornos de investigacion sin depender de servicios externos.
- Comparacion de metodos de DPO: el checkpoint forma parte de una serie (`s01c_language_medium`) con configuracion documentada, util para contrastar DPO sigmoid frente a otras variantes de perdida o hiperparametros en el mismo modelo base.
- Despliegue experimental en entornos con recursos limitados: al derivar de un modelo de 2B, es viable ejecutarlo en GPU de consumo para pruebas de investigacion, aunque no se documentan requisitos exactos.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| ban | Checkpoint DPO-sigmoid nativo | 0,2161 [0,195; 0,239] | 1319 | 0,1827 | +3,34 | `sanggusti/gsm8k-ban@cfd6043c` |
| en | Regresion en ingles, checkpoint DPO | 0,7968 [0,774; 0,818] | 1319 | 0,7908 | +0,61 | `sanggusti/gsm8k-en@675872dd` |

Los intervalos son Wilson al 95 %. La evaluacion usa decodificacion con temperatura 0,0 y un maximo de 2048 tokens. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 3,9 GB, pero el recuento de parametros no esta verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponibles. Al derivar de un modelo base de 2B, es razonable esperar que quepa en GPU de consumo (por ejemplo, RTX 3090 o RTX 4090) en cuantizacion de 16 bits, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no confirmado en la documentacion; depende del formato de pesos y de la cuantizacion aplicada.
- Opciones de despliegue: transformers (libreria declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r7` | No disponible (base 2B) | No disponible | GSM8K ban 0,2161; GSM8K en 0,7968 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | 2B (segun denominacion) | No disponible en esta ficha | GSM8K ban 0,1827; GSM8K en 0,7908 (referencia del estudio) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (segun la serie) | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (modelos de 2B ajustados para balines o para GSM8K multilingue).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Exactitud baja en balines: 0,2161 sobre 1319 ejemplos, lejos de un uso fiable en aplicaciones reales de resolucion de problemas matematicos.
- Riesgo de alucinacion: como todo modelo generativo de 2B, puede producir respuestas plausibles pero incorrectas, especialmente en contextos fuera del dominio GSM8K.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: el entrenamiento uso `max_length` de 3072 tokens; no se documenta la ventana de contexto efectiva del modelo base. El unico idioma objetivo es el balines (`ban`), con capacidad multilingue heredada no detallada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de cualquier despliegue.
- Caveat para produccion: el recuento de parametros no esta verificado y el tamano del repositorio (3,9 GB) no debe usarse para estimar VRAM. No se documentan formatos cuantizados ni soporte de servidores de inferencia.
- Dependencia de datos de evaluacion versionados: los resultados solo son comparables con las revisiones concretas de los conjuntos `sanggusti/gsm8k-ban@cfd6043c` y `sanggusti/gsm8k-en@675872dd`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Conjunto de evaluacion en balines: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Conjunto de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
