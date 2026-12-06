# Sristi101/TigerLLM-1B-Bangla-FakeNews

## Resumen

TigerLLM-1B-Bangla-FakeNews es un modelo de lenguaje afinado para la deteccion de noticias falsas en bengali (bangla). Lo desarrolla la usuaria de Hugging Face Sristi101 partiendo de `md-nishat-008/TigerLLM-1B-it`, un modelo de instrucciones construido sobre la arquitectura Gemma 3 de 1B parametros (`Gemma3ForCausalLM`). El resultado es un modelo causal que se emplea como clasificador binario (Real frente a Fake) mediante una unica pasada de inferencia sobre los logits del primer token generado.

El problema que aborda es la verificacion automatica de noticias en bengali, un idioma con menos recursos que el ingles y donde los clasificadores dedicados suelen escasear. El modelo se entrena con rsLoRA y perdida solo sobre la completion (completion-only loss) mediante Unsloth, y los adaptadores se fusionan de vuelta en pesos de 16 bits, de modo que la inferencia no tiene sobrecoste de adaptadores.

Con aproximadamente 1.000 millones de parametros, ventana de contexto de 1.024 tokens en entrenamiento segun la model card y licencia CC BY 4.0, el modelo declara una precision del 97,00 % y un AUC-ROC de 0,9877 sobre un conjunto de prueba balanceado de 400 articulos. Es relevante ahora porque demuestra que un modelo pequeno puede resolver una tarea de clasificacion linguistica concreta con latencia baja (unos 102,5 ms por muestra en una Tesla T4) y sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, clase `Gemma3ForCausalLM`) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (max_seq_length de entrenamiento; contexto nativo de Gemma 3 no indicado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de 16 bits; no se documentan GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | bengali (bn) e ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (16 bits, adaptadores LoRA fusionados) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 con 1B parametros, cargado mediante `AutoModelForCausalLM` y la clase `Gemma3ForCausalLM`. Sobre la base `md-nishat-008/TigerLLM-1B-it` se aplico un afinado con rsLoRA de rango 32 y alpha 32, sin dropout, sobre todas las proyecciones de atencion y del MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Los adaptadores se fusionaron posteriormente en pesos de 16 bits, por lo que el repositorio contiene un modelo unico sin capa LoRA separada.

El entrenamiento uso perdida solo sobre la completion (`train_on_responses_only`) y regularizacion NEFTune con alpha 5,0. Los hiperparametros se ajustaron con Optuna (TPE Sampler y MedianPruner) sobre un subconjunto estratificado del 20 % (639 ejemplos) y despues se ejecuto un entrenamiento completo de 3 epocas. Se empleo tasa de aprendizaje 1,468e-4 con schedule coseno y warmup del 4,65 %, weight decay 0,0152, batch efectivo de 16 (2 por dispositivo con 8 pasos de acumulacion), `max_seq_length=1024`, packing activado y optimizador `adamw_8bit` sobre 2 GPU Tesla T4.

El conjunto de datos procede de BanglaFakeNews2025 (Maliha et al., 2026, licencia CC BY 4.0). Tras normalizacion Unicode NFC, eliminacion de HTML y URL conservando puntuacion, y deduplicacion exacta, quedaron 3.997 articulos balanceados divididos de forma estratificada en 3.197 de entrenamiento, 400 de validacion y 400 de prueba. Solo se usaron el titular y el cuerpo; se excluyeron metadatos como dominio y fuente para evitar fuga de informacion.

## Capacidades

- Clasificacion binaria de noticias en bengali: determina si un texto es "Real" o "Fake" mediante el calculo de probabilidad sobre los logits de los tokens "Fake" y "Real" en una unica pasada.
- Inferencia de una sola pasada con `logits_to_keep=1` y `padding_side="left"`, optimizada para latencia baja.
- Generacion de texto conversacional heredada del modelo base TigerLLM-1B-it, aunque el afinado esta orientado a la tarea de clasificacion.
- Soporte de plantilla de chat (`apply_chat_template`) con prompt de sistema en bengali.
- Capacidad multilingue limitada a bengali e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Moderacion de contenido en plataformas de noticias en bengali: el modelo puede puntuar articulos entrantes y marcar los de alta probabilidad de ser falsos antes de la revision humana, con una latencia de unos 102,5 ms por muestra que permite procesar volumenes altos en una unica T4.
- Verificacion previa en redacciones: integrado como primer filtro en el flujo editorial, clasifica titulares y cuerpos de noticia y deriva los casos dudosos a un periodista, reduciendo el tiempo de triaje.
- Investigacion academica sobre desinformacion en lenguas de bajos recursos: sirve como linea base reproducible para comparar tecnicas de deteccion en bengali, dado que el dataset y los hiperparametros estan documentados.
- API de comprobacion de hechos para aplicaciones moviles: al caber en una GPU de consumo y en una T4, puede desplegarse detras de un endpoint ligero que devuelva la etiqueta y las probabilidades al usuario final.
- Monitorizacion de redes sociales y agregadores: el modelo puede procesar lotes de articulos compartidos y generar alertas cuando la probabilidad de "Fake" supere un umbral configurable, ajustable segun la tolerancia a falsos positivos.
- Filtrado en pipelines de curación de datos: antes de incorporar noticias en bengali a un corpus de entrenamiento o a un indice de busqueda, el modelo descarta las entradas sospechosas para mejorar la calidad del conjunto.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 400 articulos de prueba (200 reales, 200 falsos) de BanglaFakeNews2025, con umbral de probabilidad 0,50 y puntuacion por logits del primer token. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Accuracy | 0,9700 (97,00 %) |
| Macro F1 | 0,9700 |
| F1 clase Fake | 0,9698 (precision 0,97, recall 0,96) |
| F1 clase Real | 0,9700 (precision 0,97, recall 0,97) |
| MCC | 0,9400 |
| AUC-ROC | 0,9877 |
| Latencia de inferencia (Tesla T4, batch=4) | 102,5 ms por muestra |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: en torno a 2 GB de pesos mas overhead de activaciones y cache KV; con contexto de 1.024 tokens cabe comodamente en GPUs de 8 GB o mas.
- GPU recomendadas: Tesla T4 (validada por el autor), RTX 3090, RTX 4090, A100 y H100 para mayor throughput. Cualquier GPU con al menos 6-8 GB de VRAM deberia bastar.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en configuraciones con cuantizacion a 8 o 4 bits si se generan pesos GGUF, aunque no se publican en el repositorio.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (el modelo declara `endpoints_compatible` y `text-generation-inference`), y potencialmente vLLM o llama.cpp si se convierten los pesos; no se documenta soporte explicito de Ollama ni TGI en la model card.
- Latencia y throughput: 102,5 ms por muestra en Tesla T4 con batch de 4 segun el autor; el throughput agregado no se especifica.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables sobre BanglaFakeNews2025 u otros conjuntos de noticias falsas en bengali. Como referencia estructural, se compara con el modelo base y con alternativas genericas de clasificacion.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TigerLLM-1B-Bangla-FakeNews | ~1B | 1.024 tokens (entrenamiento) | Clasificacion fake/real en bengali | CC BY 4.0 | Hugging Face |
| md-nishat-008/TigerLLM-1B-it (base) | ~1B | no disponible | Generacion de instrucciones | no disponible | Hugging Face |
| Gemma 3 1B (arquitectura subyacente) | ~1B | no disponible | Generacion general | no disponible | Hugging Face |

No se identifican en la informacion disponible clasificadores especializados comparables con metricas publicadas sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- Ambito temporal y de dominio: entrenado con noticias en bengali de 2021 a 2025; el rendimiento puede degradarse con jerga de redes sociales, bengali romanizado (banglish) o eventos fuera de la distribucion de entrenamiento.
- Uso responsable: el autor lo plantea como herramienta de cribado automatico y de investigacion, no como arbitro unico de verdad en decisiones editoriales, legales o de moderacion de alto impacto; requiere supervision humana.
- Riesgo de alucinacion: aunque la tarea es de clasificacion, el modelo es generativo y podria producir respuestas no deseadas si se usa fuera del patron de puntuacion por logits documentado.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible; al derivar de un modelo base de proposito general, puede heredar sesgos de sus datos de preentrenamiento.
- Limitacion de contexto: la ventana de entrenamiento es de 1.024 tokens; articulos mas largos se truncan, lo que puede afectar a la clasificacion.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base TigerLLM-1B-it y de Gemma 3, que pueden imponer terminos adicionales.
- Metricas no verificadas: los resultados de benchmarks los declara el autor y no han sido validados de forma independiente.
- Idiomas: solo bengali e ingles; no se garantiza un comportamiento correcto en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sristi101/TigerLLM-1B-Bangla-FakeNews
- Modelo base TigerLLM-1B-it: https://huggingface.co/md-nishat-008/TigerLLM-1B-it
- Dataset BanglaFakeNews2025 (Mendeley Data): https://data.mendeley.com/datasets/c6hf7g5f3t/3
- Blog de Unsloth sobre Gemma 3: https://unsloth.ai/blog/gemma3
- Paper de referencia citado en los tags (arXiv 2503.10995): https://arxiv.org/abs/2503.10995
