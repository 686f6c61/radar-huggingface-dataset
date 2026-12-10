# siddharthmb/2026.TA.gemma2_2b_huge_tc16384_decb_l1w0.0003_norm_sch_tarbb_lb2.0_ln1.0_dr500000_sl15995284

## Resumen

Este repositorio no contiene un modelo de lenguaje convencional, sino un adaptador de transcodificadores (transcoder adapters) entrenado sobre `google/gemma-2-2b` congelado. El autor, siddharthmb, añade una rama ReLU `dec(relu(enc(x)))` sobre cada MLP del modelo base y la entrena en modo *bridging* para que la combinación de base más rama reproduzca el comportamiento de `google/gemma-2-2b-it`. El objetivo no es mejorar el modelo, sino hacer que el ajuste fino quede expresado como un conjunto de características dispersas e inspeccionables, siguiendo la línea del paper "Transcoder Adapters for Reasoning-Model Diffing" (arXiv:2602.20904).

La relevancia es metodológica: permite diffear y atribuir comportamientos entre un modelo base y su versión instruida mediante grafos de atribución y *steering* por característica (identificada por un cantor id), en lugar de tratar el ajuste fino como una caja negra. El checkpoint pesa 9,2 GB e incluye la rama del adaptador; los pesos declarados en safetensors suman 4.577.762.048 parámetros, un valor que excede ampliamente los 2B del base y que corresponde al conjunto base más rama más cabezas auxiliares.

Se trata de un artefacto de investigación con 16 descargas, sin pipeline declarado, sin licencia especificada y sin idiomas declarados. No está pensado como modelo de producción generalista, sino como herramienta de interpretabilidad y análisis de diferencias entre modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 2 con rama transcodificadora ReLU por MLP (adaptador disperso) |
| Parametros totales | 4.577.762.048 (safetensors, incluye base y rama) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Gemma 2; no confirmada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

Otros parámetros del entrenamiento: `n_features` = 16384, `dec_bias` = true, `l1_weight` = 0.0003, learning rate 0.0002, batch size 1, 1 época, warmup ratio 0.05, pérdida KL, `lambda_adapt` = 1.0, `lambda_bridge` = 2.0, `lambda_nmse` = 1.0, `n_cutoffs` = 2, backbone = target.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b` congelado y añade, sobre cada MLP, una rama transcodificadora de 16384 características con activación ReLU y sesgo en el decodificador. El entrenamiento se realiza en modo *bridging*: la rama no se limita a reconstruir activaciones, sino que se optimiza para que la salida del conjunto (base más rama) coincida con la de `google/gemma-2-2b-it`, usando una pérdida KL combinada con términos de adaptación, puente y NMSE ponderados por `lambda_adapt`, `lambda_bridge` y `lambda_nmse`. El tokenizador es el de `gemma-2-2b-it`.

Los datos de entrenamiento son `science-of-finetuning/fineweb-1m-sample` y `siddharthmb/2026.transcoder-adapters.lmsys-chat-1m-splits`. No se documenta el número total de tokens procesados ni la composición exacta del dataset. El campo `transcoder.normalize_by_layer` aparece en el nombre del run, pero según la propia model card fue aceptado y etiquetado sin ser leído por las pérdidas, por lo que no afectó al entrenamiento. El checkpoint permite desactivar la rama con `set_transcoders_enabled(False)` para obtener un modelo híbrido con los MLP del base y la atención y embeddings del modelo de referencia.

## Capacidades

- Generación de texto y conversación, heredadas de `gemma-2-2b-it` a través del puente entrenado.
- Inspección de características dispersas: cada característica de la rama tiene un identificador (cantor id) y puede examinarse de forma individual.
- *Steering* por característica mediante `--steer CANTOR_ID:STRENGTH` en la CLI de chat del repositorio.
- Construcción de grafos de atribución con `analysis.attribution.graphs.build_graphs`, con soporte para GemmaScope y presupuestos configurables.
- Modo híbrido con `set_transcoders_enabled(False)` para comparar el comportamiento con y sin rama.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Análisis de diferencias entre modelos: comparar `gemma-2-2b` y `gemma-2-2b-it` a nivel de características para identificar qué circuitos implementan el comportamiento instruido, usando los grafos de atribución incluidos.
- Interpretabilidad mecanicista: estudiar las 16384 características por capa y su contribución a la salida, con la ventaja de que la rama es dispersa y legible por diseño.
- *Steering* controlado: activar o amplificar una característica concreta durante la generación para observar su efecto causal sobre el estilo o el contenido de la respuesta.
- Investigación en adaptación dispersa: servir como referencia reproducible para comparar variantes de transcodificadores (distinto `n_features`, `l1_weight` o `lambda_bridge`) sobre el mismo base.
- Docencia y divulgación: demostrar en un modelo pequeño (2B) cómo se descompone un ajuste fino en características y cómo se construyen grafos de atribución.
- Auditoría de comportamiento: usar el modo híbrido para aislar cuánto del comportamiento instruido proviene de la rama y cuánto de la atención y embeddings del modelo de referencia.
- Reproducción experimental: reentrenar desde `train_config.yaml` con `uv run python -m training.train --config train_config.yaml` para validar resultados en otro entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 9,2 GB en safetensors, por lo que en precisión nativa (bf16/fp16) se necesita al menos 10-12 GB de VRAM para cargar pesos, más memoria para activaciones y KV cache.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento y análisis con grafos de atribución; para inferencia, una RTX 4090 (24 GB) es suficiente para cargar el checkpoint en bf16.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y, con cuantización (no documentada), potencialmente en GPUs de 8-12 GB; la cuantización no está soportada oficialmente en la información disponible.
- Despliegue: la carga se realiza con las clases propias del repositorio (`models.auto.load_transcoder_model`), no con `AutoModelForCausalLM` estándar; el tag `text-generation-inference` sugiere compatibilidad con TGI, pero no se documenta el procedimiento. No hay soporte declarado para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (gemma2_2b transcoder) | 4.577.762.048 (con rama) | No disponible | Interpretabilidad y diffing sobre Gemma 2 2B | No disponible | Hugging Face, 16 descargas |
| google/gemma-2-2b | 2.614.341.888 (aprox., 2B) | 8K tokens | Modelo base de texto | Gemma Terms of Use | Hugging Face, ampliamente usado |
| google/gemma-2-2b-it | 2.614.341.888 (aprox., 2B) | 8K tokens | Modelo instruido de texto | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Transcoder estándar (p. ej. GemmaScope) | Variable por capa | No aplica | Descomposicion de activaciones | Segun publicacion | GemmaScope en Hugging Face |

La comparación directa con modelos de propósito general no es significativa: este artefacto no compite en calidad de generación, sino que envuelve a Gemma 2 2B para hacer su ajuste fino analizable. Frente a un transcoder estándar, la diferencia es el modo *bridging* hacia el modelo instruido y la posibilidad de desactivar la rama.

## Limitaciones y advertencias

- No es un modelo para producción: su función es el análisis y la interpretabilidad, no la generación de alta calidad.
- Licencia no especificada: no se puede asumir uso comercial; además, hereda las restricciones de los Gemma Terms of Use del modelo base.
- Idiomas no declarados: aunque Gemma 2 es multilingüe, no se confirma el comportamiento del adaptador en idiomas distintos del inglés.
- Longitud de contexto no confirmada en la información disponible; no se debe asumir la del base sin verificación.
- El recuento de 4.577.762.048 parámetros excede el tamaño esperado del base, lo que sugiere que el checkpoint incluye componentes adicionales; conviene verificar la carga antes de dimensionar hardware.
- Riesgo de alucinación y sesgos heredados de `gemma-2-2b-it`, sin evaluación específica publicada para este adaptador.
- El campo `normalize_by_layer` del nombre del run no tuvo efecto en el entrenamiento, según la propia model card; no debe interpretarse como una decisión de diseño.
- No hay *run manifest* ni comando exacto de entrenamiento registrado; la reproducibilidad depende de `train_config.yaml`.
- La carga requiere las clases del repositorio `transcoder-adapters`; no funciona con el cargador estándar de transformers sin adaptación.
- El tag `text-generation-inference` no va acompañado de instrucciones de despliegue verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siddharthmb/2026.TA.gemma2_2b_huge_tc16384_decb_l1w0.0003_norm_sch_tarbb_lb2.0_ln1.0_dr500000_sl15995284
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Modelo de referencia: https://huggingface.co/google/gemma-2-2b-it
- Tokenizador: https://huggingface.co/google/gemma-2-2b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/science-of-finetuning/fineweb-1m-sample
- Dataset de entrenamiento: https://huggingface.co/datasets/siddharthmb/2026.transcoder-adapters.lmsys-chat-1m-splits
- Paper: https://arxiv.org/abs/2602.20904
- Pagina del proyecto: https://transcoder-adapters.github.io/
- Codigo: https://github.com/Sid-MB/transcoder-adapters
- Decisiones de diseno del repositorio: https://github.com/Sid-MB/transcoder-adapters/blob/main/docs/decisions.md
