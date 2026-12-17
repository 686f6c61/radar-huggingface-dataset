# prithd/hyb-attn3-ntk

## Resumen

hyb_attn3-ntk es un modelo de lenguaje de investigacion de 21,5 millones de parametros (5,16 millones fuera de los embeddings) desarrollado por el usuario de Hugging Face prithd. Se trata de una arquitectura hibrida que combina cinco capas de Gated DeltaNet con ShortConv causal (un mecanismo de atencion lineal recurrente) y una unica capa de softmax attention con RoPE, aplicando ademas un ajuste NTK-aware del base de RoPE en tiempo de inferencia para extender el contexto mas alla de la longitud de entrenamiento.

El modelo es una base preentrenada sobre 131 millones de tokens de FineWeb-Edu, sin ajuste de instrucciones, y su proposito declarado es la investigacion de arquitecturas, no el uso en produccion. Su relevancia radica en que demuestra empiricamente que un diseno hibrido con una sola capa de atencion puede superar en perplejidad tanto a su padre recurrente puro como a la atencion softmax pura con el mismo presupuesto de parametros, y que el escalado NTK-aware de RoPE elimina la degradacion de la atencion a longitudes 16 veces superiores a las de entrenamiento sin reentrenar.

La ventana de contexto de entrenamiento es de 512 tokens, extensible a 8192 mediante el ajuste NTK. La licencia es Apache 2.0 y el modelo solo soporta ingles. El repositorio incluye tres semillas de entrenamiento (seed 0 en la raiz, mas `seed1/` y `seed2/`), con codigo de modelado independiente que no depende de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 5 capas Gated DeltaNet con ShortConv causal + 1 capa softmax attention con RoPE (capa 3) |
| Parametros totales | 21.539.056 (21,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; extensible a 8192 con NTK-aware RoPE base scaling |
| Tipos de cuantizacion | No disponible (pesos en safetensors fp16; no se documentan recetas de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), con `modeling_hyb_attn3.py` y `tokenizer.json` en el repo |

## Arquitectura y entrenamiento

La arquitectura consta de 6 capas de ancho 256 con 8 cabezas de atencion y MLP SwiGLU con factor de expansion 3. Las capas 0-2 y 4-5 son Gated DeltaNet con ShortConv causal, siguiendo el trabajo de Yang et al. (arXiv:2412.06464), y la capa 3 es atencion softmax causal con RoPE. Para entradas superiores a 512 tokens, la capa de atencion aplica NTK-aware RoPE base scaling con la formula base · (T/512)^(d/(d−2)), que no requiere entrenamiento adicional. El modelo mantiene el mismo presupuesto de parametros que una linea base totalmente Gated DeltaNet, sustituyendo una capa recurrente por atencion. El autor no reclama novedad metodologica: todos los componentes y el diseno hibrido son tecnicas publicadas, en la linea de Samba, Qwen3-Next y Kimi Linear.

El entrenamiento uso FineWeb-Edu (`sample-10BT`) tokenizado con el tokenizer de Mistral-7B-v0.1 (vocabulario de 32k). Se entrenaron 8000 pasos con batch 32 y contexto 512, lo que equivale a 131 millones de tokens. El optimizador fue AdamW con lr 0.0015, betas (0.9, 0.95), weight decay 0.1, warm-up lineal del 2%, decaimiento coseno hasta el 10% y gradient clip 1.0. El hardware fue una unica Kaggle T4 con autocast fp16, aproximadamente 67 minutos por semilla. El split de test (10 millones de tokens de FineWeb-Edu) se excluyo del entrenamiento mediante hash de documento y URL, descontaminacion de texto exacto y de 13-gramas, y se uso una sola vez tras pre-registrar todas las hipotesis.

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo base (sin ajuste de instrucciones).
- Modelado de lenguaje y calculo de perplejidad sobre texto en ingles.
- Procesamiento de secuencias largas hasta 8192 tokens mediante el ajuste NTK-aware de RoPE en la capa de atencion.
- Copia de contexto: el modelo muestra mejor NLL en tokens copiables que sus dos padres (1,410 ± 0,027 frente a 1,557 de la atencion pura y 2,095 del Gated DeltaNet puro).
- Inferencia en PyTorch puro (2.4 o superior) con `safetensors` y `tokenizers`; no requiere `transformers`.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de vision, audio ni soporte multilingue.
- No esta ajustado para seguir instrucciones ni para uso conversacional.

## Casos de uso

- Investigacion de arquitecturas hibridas: el modelo sirve como banco de pruebas reproducible para comparar el diseno hibrido (5 capas recurrentes + 1 de atencion) frente a variantes puras de Gated DeltaNet y de softmax attention, con tres semillas y recetas identicas.
- Estudio de extrapolacion de contexto: permite evaluar el efecto del NTK-aware RoPE base scaling en la capa de atencion a longitudes de 1024-8192 tokens sin reentrenar, comparando directamente con la variante sin NTK (`ntk=False`).
- Analisis de calibracion y fiabilidad: el modelo es util para investigar el fenomeno de calibracion que cambia de signo segun la clase de token (subconfianza en tokens copiables, sobreconfianza en tokens cuyo n-grama previo aparecio con otra continuacion).
- Experimentos de descontaminacion de datos: el protocolo de test (hash de documento y URL, texto exacto, 13-gramas) y los scripts de analisis pre-registrados sirven como referencia metodologica para otros estudios de modelos pequenos.
- Evaluacion de robustez generativa: el modelo permite medir bucles de repeticion greedy (15,3% ± 2,4%), diversidad de 4-gramas (0,319) y sensibilidad a ruido de caracteres, comparando con las lineas base recurrentes y de atencion.
- Prototipado educativo de mecanismos de atencion lineal: con 21,5M de parametros y un entrenamiento de 67 minutos en una T4, es adecuado para cursos o laboratorios donde se quiera reproducir un entrenamiento completo de un LM hibrido desde cero.
- Evaluacion de modelos fuera de dominio: el modelo obtuvo la menor perplejidad en 7 de 7 splits fuera de dominio frente a sus padres, lo que lo hace util como referencia en estudios de generalizacion.

## Benchmarks y rendimiento

Resultados en el split de test retenido (10M tokens de FineWeb-Edu), media ± desviacion estandar sobre 3 semillas:

| Modelo (3 semillas) | ppl @512 | NLL token copiable | NLL token novedoso | ppl 1024-2048 (T=2048) | ppl 4096-8192 (T=8192) |
|---|---|---|---|---|---|
| Gated DeltaNet + ShortConv | 55,69 ± 0,11 | 2,095 ± 0,048 | 4,068 ± 0,002 | 60,36 ± 0,34 | 59,28 ± 0,23 |
| Softmax attention (RoPE) | 57,37 ± 0,07 | 1,557 ± 0,047 | 4,115 ± 0,002 | 305,25 ± 21,03 | 348,37 ± 18,49 |
| Softmax attention + NTK | 57,37 ± 0,07 | 1,557 ± 0,047 | 4,115 ± 0,002 | 143,70 ± 10,63 | 286,03 ± 19,10 |
| hyb_attn3 (sin NTK) | 52,93 ± 0,10 | 1,410 ± 0,027 | 4,038 ± 0,001 | 61,51 ± 1,16 | 69,90 ± 1,47 |
| hyb_attn3-ntk (este modelo) | 52,93 ± 0,10 | 1,410 ± 0,027 | 4,038 ± 0,001 | 56,55 ± 0,34 | 60,07 ± 1,99 |

Bateria de robustez (split de validacion, 3 semillas por familia):

| Metrica | Familia de este modelo | GDN + ShortConv | Attention |
|---|---|---|---|
| Bucles de repeticion greedy | 15,3% ± 2,4% | 9,7% ± 2,4% | 20,8% ± 7,2% |
| Diversidad de 4-gramas | 0,319 | 0,394 | 0,370 |
| Ruido de caracteres, ΔNLL a p=0,05 | +2,349 | +2,351 | +2,353 |
| Menor perplejidad en splits fuera de dominio | 7 de 7 | 0 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (21,5M de parametros ocupan aproximadamente 43 MB de pesos; el resto es overhead de activaciones y cache del estado recurrente). El repo completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno con una unica Kaggle T4 en fp16 durante unos 67 minutos por semilla.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, T4, incluso GPUs integradas con PyTorch CPU).
- Opciones de despliegue: PyTorch 2.4 o superior con `safetensors` y `tokenizers` mediante `modeling_hyb_attn3.py`; no usa `transformers`, por lo que no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama sin adaptacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ppl @512 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyb_attn3-ntk | 21,5M | 512 (hasta 8192 con NTK) | 52,93 ± 0,10 | Apache 2.0 | Hugging Face (repo `prithd/hyb-attn3-ntk`) |
| Gated DeltaNet + ShortConv (linea base del autor) | 21,5M | 512 | 55,69 ± 0,11 | No disponible | No disponible como repo independiente |
| Softmax attention + NTK (linea base del autor) | 21,5M | 512 (hasta 8192 con NTK) | 57,37 ± 0,07 | No disponible | No disponible como repo independiente |
| Samba (referencia arquitectonica citada) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |
| Qwen3-Next (referencia arquitectonica citada) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |
| Kimi Linear (referencia arquitectonica citada) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

Las lineas base Gated DeltaNet + ShortConv y Softmax attention + NTK son los dos padres directos del modelo, entrenados con la misma receta y el mismo numero de parametros. Samba, Qwen3-Next y Kimi Linear se citan en la model card unicamente como referencias estilisticas del diseno hibrido, sin datos comparativos disponibles.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no debe usarse para tareas de chat, seguimiento de instrucciones ni aplicaciones de usuario final.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Ventana de contexto de entrenamiento de solo 512 tokens; el uso por encima de esa longitud depende del ajuste NTK-aware de RoPE y solo se ha validado hasta 8192 tokens.
- Mayor tendencia a bucles de repeticion que su padre recurrente (15,3% ± 2,4% frente a 9,7% ± 2,4%, diferencia de 2,3 desviaciones estandar) y la menor diversidad de 4-gramas de las tres familias (0,319). El autor recomienda usar repetition penalty al muestrear.
- Calibracion problematica: subconfianza en tokens copiables del contexto y sobreconfianza en tokens cuyo n-grama previo aparecio con otra continuacion (+0,135 en este modelo); la cifra agregada de -0,017 oculta ambos efectos. Debe tratarse con cautela la confianza alta en patrones aparentemente repetidos.
- El autor declara explicitamente que el modelo es para investigacion de arquitecturas y no para uso downstream.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo no esta disenado ni validado para produccion.
- No es compatible con `transformers`, vLLM, TGI, llama.cpp ni Ollama sin adaptacion del codigo de modelado.
- El autor no reclama novedad metodologica; todos los componentes son tecnicas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/prithd/hyb-attn3-ntk
- Paper de Gated DeltaNet (Yang et al.): https://arxiv.org/abs/2412.06464
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio de investigacion con pre-registro y scripts de analisis (experimentos C-B, C-C y S4-T): referenciado en la model card como "source research repository", sin URL directa disponible en la informacion proporcionada.
