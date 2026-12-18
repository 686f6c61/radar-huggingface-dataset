# vparkash/gpt2-small-rope-gutenberg.0

## Resumen

`vparkash/gpt2-small-rope-gutenberg.0` es un modelo de lenguaje de tipo GPT-2 small reimplementado desde cero en PyTorch por el usuario vparkash, en el que las embeddings posicionales absolutas aprendidas se sustituyen por Rotary Position Embeddings (RoPE) aplicadas a las consultas (Q) y claves (K) de cada capa. Se entrena desde cero sobre libros de Project Gutenberg (aproximadamente 5.200 millones de tokens, una época) y se publica con licencia MIT y pesos en safetensors.

El modelo tiene 12 capas, 12 cabezas de atencion y dimension oculta de 768, con una longitud de contexto de 1024 tokens y tokenizador BPE de GPT-2 (50.257 tokens). Su interes es principalmente experimental y didactico: permite comparar el efecto de RoPE frente a embeddings posicionales absolutas en un transformer pequeno entrenado sobre un corpus de dominio concreto, y sirve como base reproducible para estudiar variantes de codificacion posicional.

No es un modelo de proposito general ni esta alineado para instrucciones: es un modelo de continuacion de texto en ingles, sin ajuste por instrucciones ni filtrado de seguridad. Su relevancia practica es limitada fuera de investigacion sobre arquitecturas, pero su trazabilidad (codigo propio, datos publicos y evaluacion comparativa frente a GPT-2 small) lo hace util como referencia reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder GPT-2 (pre-LayerNorm, MLP con GELU) con RoPE |
| Parametros totales | 162M segun la model card; 174.806.016 segun metadatos del Hub (embeddings de entrada y salida no compartidas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin cuantizaciones precalculadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |
| Codificacion posicional | RoPE con theta = 10000, aplicada a Q y K en cada capa |
| Capas / cabezas / dimension oculta | 12 / 12 / 768 |
| Tokenizador | BPE de GPT-2, 50.257 tokens |
| Libreria | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de estilo GPT-2 con pre-LayerNorm y MLP con activacion GELU. La innovacion principal respecto a GPT-2 small estandar es la sustitucion de las embeddings posicionales absolutas aprendidas por RoPE (theta = 10000), aplicada sobre Q y K en todas las capas. La implementacion es codigo propio del autor, por lo que la arquitectura se carga mediante `trust_remote_code=True` en `transformers`.

El entrenamiento se realizo desde cero sobre libros de Project Gutenberg, con aproximadamente 5.200 millones de tokens y una sola epoca. Se ejecutaron unas 10.000 iteraciones de optimizador de aproximadamente 524.000 tokens cada una (batch de 4, secuencia de 1024 tokens y 128 pasos de acumulacion de gradiente). Se uso AdamW (beta 0,9 y 0,95, weight decay 0,1), tasa de aprendizaje inicial de 6e-4 con 715 pasos de calentamiento y decaimiento coseno hasta 6e-5, recorte de gradiente de 1,0, precision mixta bfloat16 y sin dropout. La perdida final de entrenamiento fue de aproximadamente 3,27 (media de los ultimos 100 pasos). No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles (continuacion de texto, no seguimiento de instrucciones).
- Modelado de lenguaje sobre dominio literario clasico (libros de dominio publico de Project Gutenberg).
- Capacidad de generalizacion a texto moderno y enciclopedico, segun la evaluacion del autor en BookCorpus y WikiText-2.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso explicito.
- No dispone de capacidades de vision, audio ni modo de razonamiento (thinking).
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre codificacion posicional: el modelo permite comparar directamente RoPE frente a embeddings absolutas en un GPT-2 small con el mismo presupuesto de entrenamiento, usando las metricas de perplejidad publicadas como linea base.
- Reproduccion de experimentos academicos: al estar entrenado desde cero con hiperparametros documentados (AdamW, LR 6e-4, 10.000 pasos, bfloat16), sirve como referencia reproducible para estudiar el efecto de RoPE en modelos pequenos.
- Generacion de texto con estilo literario clasico: dado su entrenamiento sobre Gutenberg, puede continuar fragmentos con vocabulario y sintaxis propios de literatura del siglo XIX en ingles.
- Pruebas de infraestructura de inferencia: con 162M de parametros y pesos safetensors de 0,7 GB, es adecuado para validar pipelines de carga con `trust_remote_code`, servidores de inferencia y pruebas de integracion en CI sin coste elevado de GPU.
- Analisis de perplejidad y deteccion de deriva de dominio: las metricas del autor sobre PG19, BookCorpus y WikiText-2 permiten usar el modelo como sonda para medir cuanto se degrada la perplejidad al cambiar de dominio (literatura antigua a ficcion moderna o Wikipedia).
- Docencia y formacion: su implementacion propia en PyTorch y su tamano reducido lo hacen util para explicar el funcionamiento interno de un decoder transformer y de RoPE en cursos o talleres.
- Experimentos de ajuste fino de bajo coste: al ser un modelo pequeno con licencia MIT, se puede reentrenar o ajustar en una unica GPU consumer para tareas de continuacion de texto especificas de dominio.

## Benchmarks y rendimiento

El autor publica una comparacion de perdida media y perplejidad frente a GPT-2 small en tres conjuntos de evaluacion:

| Benchmark | Solapamiento | Dominio | Avg Loss (GPT2-RoPE) | Avg Loss (GPT2) | Perplejidad (GPT2-RoPE) | Perplejidad (GPT2) |
|---|---|---|---|---|---|---|
| `emozilla/pg19-test` | En datos de entrenamiento | Libros del siglo XIX | 3,5693 | 3,7214 | 35,49 | 41,32 |
| `rojagtap/bookcorpus` | Sin solapamiento | Ficcion moderna | 4,2902 | 4,3340 | 72,98 | 76,25 |
| `Salesforce/wikitext:wikitext-2-v1` | Sin solapamiento | Wikipedia moderna | 4,7331 | 4,8755 | 113,65 | 131,04 |

Perdida final de entrenamiento: aproximadamente 3,27 (media de los ultimos 100 pasos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 para los pesos (162M de parametros), alrededor de 0,35 GB en fp16/bf16; con cache KV para 1024 tokens el consumo adicional es minimo (12 capas, 12 cabezas, dimension 768).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada por el autor, dado que usa codigo propio). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; la ausencia de pesos GGUF publicados obliga a convertir manualmente si se quiere usar llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codificacion posicional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vparkash/gpt2-small-rope-gutenberg.0` | 162M (174,8M en metadatos) | 1024 | RoPE | MIT | Hugging Face, requiere `trust_remote_code` |
| GPT-2 small (OpenAI) | 124M | 1024 | Embeddings absolutas aprendidas | MIT | Hugging Face, `transformers` estandar |
| GPT-2 medium (OpenAI) | 355M | 1024 | Embeddings absolutas aprendidas | MIT | Hugging Face, `transformers` estandar |

Frente a GPT-2 small, este modelo usa 12 capas, 12 cabezas y 768 de dimension oculta (misma configuracion que GPT-2 small), pero con embeddings de entrada y salida no compartidas, lo que eleva el recuento de parametros. La comparacion publicada por el autor muestra perplejidad inferior a GPT-2 small en los tres conjuntos evaluados (35,49 frente a 41,32 en PG19; 72,98 frente a 76,25 en BookCorpus; 113,65 frente a 131,04 en WikiText-2), aunque con la salvedad de que el modelo se entreno sobre Gutenberg y GPT-2 small no.

## Limitaciones y advertencias

- Modelo pequeno preentrenado sin ajuste por instrucciones ni filtrado de seguridad: continua texto, no sigue instrucciones.
- Sesgos y estilo: entrenado con libros de dominio publico, por lo que su vocabulario, estilo y puntos de vista reflejan mayoritariamente literatura antigua.
- Generacion por lotes: requiere prompts de igual longitud; no soporta lotes con padding a la izquierda.
- Contexto limitado a 1024 tokens por pasada; con cache KV la generacion puede extenderse, pero la calidad mas alla de 1024 tokens no esta probada.
- Riesgo de alucinacion: al ser un modelo de continuacion de texto sin alineacion, puede generar contenido factualmente incorrecto o incoherente, especialmente fuera del dominio literario.
- Solo ingles: no hay soporte multilingue.
- Restricciones de licencia: MIT permite uso comercial, pero el codigo personalizado requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor en el entorno de inferencia; conviene auditar dicho codigo antes de usarlo en produccion.
- El modelo depende de una implementacion propia no estandar, lo que puede complicar la integracion con ecosistemas de despliegue (vLLM, TGI, llama.cpp) y la portabilidad a otras librerias.

## Enlaces

- Hugging Face: https://huggingface.co/vparkash/gpt2-small-rope-gutenberg.0
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
