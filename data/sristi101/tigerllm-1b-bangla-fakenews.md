# sristi101/TigerLLM-1B-Bangla-FakeNews

## Resumen

TigerLLM-1B-Bangla-FakeNews es un ajuste fino del modelo TigerLLM-1B-it (arquitectura Gemma 3 de 1B parametros) especializado en la deteccion de noticias falsas en bengali. Lo desarrolla el usuario sristi101 y se distribuye con licencia CC BY 4.0. El modelo resuelve un problema concreto: clasificar articulos periodisticos en bengali como reales o falsos mediante una unica pasada forward y el scoring de los logits del primer token generado ("Real" frente a "Fake").

El modelo parte de la arquitectura Gemma3ForCausalLM (999.885.952 parametros) y se entrena mediante rsLoRA con perdida solo en la completacion (completion-only loss) usando Unsloth, para despues fusionar los adaptadores en pesos de 16 bits y eliminar cualquier sobrecoste de inferencia. El resultado es un modelo de ~1B parametros que declara un 97,00% de accuracy y 0,9877 de AUC-ROC sobre un conjunto de test balanceado de 400 articulos, con una latencia de ~102,5 ms por muestra en una unica GPU Tesla T4.

Su relevancia actual radica en la combinacion de un modelo base pequeno con una tarea de clasificacion binaria muy especifica y un metodo de inferencia de una sola pasada, lo que permite desplegarlo en hardware modesto para tareas de cribado automatizado de desinformacion en bengali.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma3ForCausalLM, Gemma 3 1B) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_seq_length de entrenamiento; contexto nativo de Gemma 3 no indicado) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors 16-bit; no se documentan GGUF ni otras) |
| Idiomas soportados | Bengali (bn) e ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (16-bit, adaptadores LoRA fusionados) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base TigerLLM-1B-it, que a su vez emplea la arquitectura Gemma 3 de 1B parametros en su variante de modelo causal de texto (Gemma3ForCausalLM). El ajuste se realizo con rsLoRA (r=32, lora_alpha=32, use_rslora=True, lora_dropout=0.0) aplicado a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con perdida solo en la completacion (train_on_responses_only) y regularizacion NEFTune (neftune_noise_alpha=5.0). Los hiperparametros se ajustaron con Optuna (TPE Sampler + MedianPruner) sobre un proxy estratificado del 20% del conjunto de entrenamiento (639 ejemplos), seguido de un entrenamiento completo de 3 epocas.

El conjunto de datos procede de BanglaFakeNews2025 (Maliha et al., 2026), con normalizacion Unicode NFC, eliminacion de HTML y URLs y deduplicacion exacta, dando lugar a 3997 articulos unicos balanceados divididos en 3197 de entrenamiento, 400 de validacion y 400 de test. Solo se usaron el titular y el contenido del articulo; se excluyeron los metadatos de dominio y fuente para evitar fugas de informacion. El entrenamiento se ejecuto con adamw_8bit sobre 2x Tesla T4, learning rate 1.468e-4 con schedule coseno y warmup_ratio=0.0465, weight_decay=0.0152, batch efectivo de 16 (2 por dispositivo x 8 de acumulacion), max_seq_length=1024 y packing=True. Los adaptadores se fusionaron en pesos de 16 bits para inferencia sin sobrecoste.

## Capacidades

- Clasificacion binaria de noticias en bengali como "Real" o "Fake" mediante scoring del primer token generado.
- Inferencia de una sola pasada forward con `logits_to_keep=1`, lo que reduce la latencia frente a la generacion autoregresiva completa.
- Procesamiento de texto con normalizacion Unicode NFC y limpieza de HTML y URLs previa a la clasificacion.
- Soporte bilingue limitado: bengali como idioma principal y presencia del ingles en los tags del modelo.
- Capacidad de generacion de texto heredada del modelo base Gemma 3 1B, aunque el ajuste esta orientado a la clasificacion.
- Integracion con transformers y text-generation-inference, con endpoints compatibles.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Cribado automatizado de desinformacion en redacciones: el modelo clasifica articulos en bengali como reales o falsos en una sola pasada, con ~102,5 ms por muestra en una T4, lo que permite procesar volumenes altos de contenido antes de la revision humana.
- Moderacion de plataformas de contenido en bengali: se puede integrar como filtro previo que marque articulos sospechosos para revision, reduciendo la carga manual sobre los moderadores.
- Investigacion academica sobre desinformacion: sirve como linea base reproducible para experimentos de deteccion de noticias falsas en bengali, dado que el dataset y los hiperparametros estan documentados.
- Verificacion de hechos asistida: el modelo aporta una probabilidad (p_fake/p_real) que puede combinarse con otras senales en un pipeline de fact-checking, sin sustituir la decision editorial.
- Monitorizacion de medios y agregadores de noticias: se puede desplegar en un servicio que puntue articulos de forma continua en hardware modesto (una T4), gracias al bajo coste de inferencia del modelo de 1B.
- Analisis de campanas de desinformacion a escala: la salida probabilistica permite agregar patrones por dominio o periodo temporal para estudios de propagacion, aunque el modelo excluye metadatos de fuente en su entrenamiento.
- Filtrado previo en datasets de entrenamiento: puede usarse para etiquetar grandes corpus de noticias en bengali y separar contenido verificado de contenido dudoso.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 400 articulos de test balanceados (200 reales, 200 falsos) de BanglaFakeNews2025, con umbral de probabilidad 0,50:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9700 (97,00%) |
| Macro-F1 | 0,9700 |
| F1 clase Fake | 0,9698 (precision 0,97, recall 0,96) |
| F1 clase Real | 0,9700 (precision 0,97, recall 0,97) |
| Matthews Correlation Coefficient (MCC) | 0,9400 |
| AUC-ROC | 0,9877 |
| Latencia de inferencia (Tesla T4, batch=4) | 102,5 ms / muestra |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en 16-bit (bfloat16/float16): aproximadamente 2 GB para los pesos del modelo de ~1B parametros, mas overhead de activaciones y contexto.
- Cabe en GPUs de consumo: una RTX 3060, RTX 4060 o superior con 8 GB o mas es suficiente para inferencia en 16-bit; en cuantizacion de 8 bits o 4 bits cabria en GPUs con 4-6 GB, aunque no se documentan pesos cuantizados oficiales.
- GPUs de referencia: el autor reporta inferencia en una unica Tesla T4 (16 GB), con ~102,5 ms por muestra en batch=4.
- Despliegue: compatible con transformers (AutoModelForCausalLM) y con text-generation-inference segun los tags del modelo; tambien podria servirse con vLLM o llama.cpp si se generan pesos en formato GGUF, aunque no se proporcionan.
- Latencia y throughput: ~102,5 ms por muestra en T4 con batch=4; no se documentan cifras para otras GPUs ni throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos de deteccion de noticias falsas en bengali en la informacion proporcionada. Como referencia estructural, el modelo se basa en Gemma 3 1B (Google), pero no se han publicado comparativas de rendimiento frente a alternativas de la misma tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TigerLLM-1B-Bangla-FakeNews | ~1B | 1024 (entrenamiento) | Clasificacion de noticias falsas en bengali | CC BY 4.0 | Hugging Face |
| TigerLLM-1B-it (base) | ~1B | No disponible | Generacion de texto conversacional | No disponible | Hugging Face |
| Alternativas de deteccion de fake news en bengali | No disponible | No disponible | Clasificacion | No disponible | No disponible |

## Limitaciones y advertencias

- Ambito temporal y de dominio: entrenado con noticias en bengali de 2021-2025; el rendimiento puede degradarse con jerga de redes sociales, bengali romanizado (Banglish) o eventos fuera de la distribucion de entrenamiento.
- No debe usarse como unico arbitro de verdad en decisiones editoriales, legales o de moderacion de alto impacto; el autor lo plantea como herramienta de cribado y apoyo a la investigacion con humano en el bucle.
- Riesgo de alucinacion inherente al modelo base generativo, aunque la tarea de clasificacion limita la generacion libre al scoring de un unico token.
- Sesgos potenciales derivados del dataset BanglaFakeNews2025 y de la distribucion de fuentes y temas que contiene; no se documenta un analisis de sesgos.
- Limitacion de contexto: max_seq_length de 1024 tokens en entrenamiento, por lo que articulos largos se truncan y pueden perder informacion relevante.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base y del dataset original.
- Compatibilidad de idioma limitada: el modelo esta disenado para bengali; el rendimiento en otros idiomas no esta garantizado.
- El pipeline declarado es text-generation, pero la funcion real es de clasificacion, lo que puede requerir integracion especifica en lugar de un uso generativo estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sristi101/TigerLLM-1B-Bangla-FakeNews
- Modelo base: https://huggingface.co/md-nishat-008/TigerLLM-1B-it
- Dataset BanglaFakeNews2025: https://data.mendeley.com/datasets/c6hf7g5f3t/3
- Blog de Unsloth sobre Gemma 3: https://unsloth.ai/blog/gemma3
- Paper de referencia (arXiv:2503.10995): https://arxiv.org/abs/2503.10995
