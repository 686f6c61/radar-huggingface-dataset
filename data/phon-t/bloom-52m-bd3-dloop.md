# Phon-t/bloom-52m-bd3-dloop

## Resumen

Bloom-52M (BD3-LM + dLoop) es un prototipo de investigación de un modelo de lenguaje conversacional de 52,41 millones de parámetros, desarrollado por el usuario Phon-t y entrenado al 100 % desde cero en GPUs de consumo (2× Tesla T4 en Kaggle). Combina una formulación de difusión por bloques (Block Diffusion, BD3-LM, con tamaño de bloque 8) con un núcleo transformer recurrente con topología Prelude–Loop–Coda (dLoop) que logra 28 capas efectivas a partir de solo 10 bloques únicos con pesos compartidos.

El modelo se publica como prototipo abierto de investigación (v0.1) documentando tanto la arquitectura como los modos de fallo reales de los modelos de difusión discreta de tamaño reducido bajo presupuestos de cómputo ajustados: desajustes de máscara de atención entre entrenamiento e inferencia, eficiencia de muestreo, techo de comprensión por falta de entrenamiento y amplificación bidireccional de puntuación. No está pensado para producción: carece de alineación de seguridad, anclaje factual, capacidad de código y memoria multiturno fiable.

Su relevancia radica en ser un caso documentado y reproducible de entrenamiento desde cero de un LM de difusión discreta con bucle recurrente en hardware asequible, con scripts de entrenamiento y checkpoints publicados bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con Block Diffusion (BD3-LM) y topología Prelude–Loop–Coda (dLoop); 28 capas efectivas a partir de 10 bloques únicos |
| Parametros totales | 52,41 M (embeddings de entrada/salida con pesos atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usó seq_len de 512 y 256 en distintas sesiones |
| Tipos de cuantizacion | No disponible (checkpoint en FP16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); tokenizer.json (ByteLevel BPE de 8.192 tokens) |

## Arquitectura y entrenamiento

El modelo emplea una formulación de difusión por bloques: atención causal entre bloques (con caché KV) y difusión enmascarada bidireccional dentro de cada bloque de 8 tokens. La topología dLoop encadena 2 bloques Prelude, un núcleo compartido de 6 bloques repetido 4 veces (24 capas efectivas) y 2 bloques Coda, sumando 28 capas efectivas. La dimensión oculta es 512 con 8 cabezas (head_dim 64), RoPE, QK-Norm, RMSNorm, FFN SwiGLU con mlp_hidden 1408 y condicionamiento AdaLN-Zero con embeddings de ruido y de bucle. El tokenizador es un ByteLevel BPE propio de 8.192 tokens con tokens especiales `<pad>`, `<bos>`, `<eos>`, `<mask>`, `<user>` y `<bot>`.

El entrenamiento se realizó íntegramente desde cero en 2× Tesla T4 (FP16 DDP, ~30 h de cuota semanal de Kaggle) más un barrido corto de SFT en Colab Pro. La etapa 1 (checkpoint recomendado `ckpt_8000.pt`) cubrió 8.000 pasos (~16 h) con ~98k diálogos no de código de EmpatheticDialogues, Persona-Chat, SmolTalk y UltraChat, alcanzando train_loss 3,0043 y val_loss 3,1518. La etapa 1.5 (`stage15_ckpt_3600.pt`) añadió 150 M de tokens empaquetados (90 M de FineWeb-Edu, 0,41 M de SmolTalk y 59,6 M de UltraChat), bajando val_loss de 4,30 a 4,04. La etapa 2 de SFT de persona no se recomienda: los barridos con datos sintéticos colapsaron y los datos limpios no instalaron generalización de identidad ni memoria multiturno.

## Capacidades

- Generación de texto conversacional en inglés con plantillas de diálogo aprendidas.
- Decodificación por difusión de bloques con desenmascaramiento consciente de confianza (steps_per_block=8, remask_prob=0.0, temperature=0.5, top_p=0.8, repetition_penalty=1.15).
- Comprensión superficial de inglés y gramática limpia tras la etapa 1.5.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso fiable.
- Capacidad multilingüe limitada al inglés.
- No dispone de visión, audio, modo de razonamiento explícito ni otras capacidades especiales.

## Casos de uso

- Investigación sobre difusión discreta en LMs: el modelo sirve como banco de pruebas reproducible para estudiar el desajuste de máscara de atención entre entrenamiento e inferencia y la eficiencia de muestreo de BD3-LM con bucle recurrente.
- Estudio de eficiencia de parámetros con transformers recurrentes: permite analizar cómo 10 bloques únicos con 4 bucles igualan a 28 capas efectivas en un presupuesto de 2× T4.
- Experimentos de decodificación y muestreo: con los parámetros de muestreo documentados se pueden comparar estrategias de desenmascaramiento (por confianza frente a un token por paso) y medir su efecto en la calidad del texto.
- Generación de diálogo casual de dominio restringido: puede producir respuestas conversacionales breves en inglés para demos locales en CPU o GPU de consumo, siempre que no se requiera memoria multiturno ni anclaje factual.
- Docencia y formación: ejemplo práctico de entrenamiento desde cero con tokenizador propio, AdaLN-Zero y condicionamiento por bucle para cursos de arquitecturas generativas.
- Reproducción de fallos conocidos: útil para validar técnicas de mitigación de bucles de puntuación (amplificación bidireccional de `!`) y de duplicación de subpalabras BPE en decodificación por difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: train_loss 3,0043 y val_loss 3,1518 en la etapa 1 (`ckpt_8000.pt`), y val_loss de 4,30 a 4,04 en la etapa 1.5 (`stage15_ckpt_3600.pt`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 52,41 M de parámetros en FP16 el peso ocupa aproximadamente 0,1 GB, por lo que cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: el entrenamiento se realizó en 2× Tesla T4 (FP16 DDP); para inferencia basta una GPU de consumo o CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre; el repositorio ocupa 0,2 GB.
- Opciones de despliegue: script propio `bloom_52m.py` con PyTorch y tokenizers (modo chat interactivo o prompt de un turno); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. Como referencia estructural, el modelo se sitúa en la categoría de LMs diminutos de investigación (decenas de millones de parámetros) entrenados desde cero, pero no se dispone de métricas para compararlo con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo se entrenó con diálogos de EmpatheticDialogues, Persona-Chat, SmolTalk y UltraChat, por lo que puede heredar el tono de asistente corporativo de UltraChat en la etapa 1.5.
- Riesgo de alucinación: alto; el modelo no tiene anclaje factual y falla el recuerdo multiturno (por ejemplo, detalles mencionados dos turnos antes) e invierte ocasionalmente el sentimiento.
- Limitaciones de contexto o idioma: solo inglés; el entrenamiento usó seq_len de 512 y 256, y no se documenta una longitud de contexto de inferencia mayor.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el autor lo declara explícitamente no apto para producción.
- Caveats para producción: sin alineación de seguridad, sin capacidad de código, sin memoria multiturno fiable; la amplificación bidireccional de puntuación dentro de bloques de 8 tokens puede generar bucles de exclamaciones; el desajuste de máscara de atención entre `forward_train` (block-causal) y un `forward_step` anterior (token-causal) se corrigió con el decodificador parcheado y los parámetros de muestreo recomendados; el muestreo de BD3-LM con bucle es ~8–12× más caro por token aprendido que un transformer autorregresivo empaquetado en T4; el techo de comprensión está limitado por ~180 M–300 M de tokens vistos.

## Enlaces

- Hugging Face: https://huggingface.co/Phon-t/bloom-52m-bd3-dloop
- Código y scripts de entrenamiento: https://github.com/phon-t/bloom-52m
- BD3-LMs (Block Diffusion), Arriola et al., ICLR 2025: https://arxiv.org/abs/2503.09573
- dLoop, Li et al. (noviembre 2026): https://arxiv.org/abs/2611.26275
- Referencia adicional citada en la model card: https://arxiv.org/abs/2503.00307
- Referencia adicional citada en la model card: https://arxiv.org/abs/2402.14905
