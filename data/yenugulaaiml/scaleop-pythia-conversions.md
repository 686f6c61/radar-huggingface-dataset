# YenugulaAIML/scaleop-pythia-conversions

## Resumen

ScaleOp — Pythia size-conversion checkpoints es un artefacto de investigación publicado por YenugulaAIML (Ravi Satya Durga Prasad Yenugula) que acompaña al artículo "Wiring Beats Blending: Structure-Aware Compensation for Transformer Downscaling" (arXiv:2608.02829, v3). No es un modelo entrenado para uso general, sino una colección de `state_dict`s que representan los puntos finales de experimentos controlados sobre cómo inicializar un transformer pequeño a partir de los pesos de un hermano mayor, en lugar de entrenarlo desde cero. El modelo donante es EleutherAI/pythia-1.4b y los receptores son las tallas estándar de la familia Pythia (410M y 160M), con arquitectura GPT-NeoX.

La relevancia del repositorio es metodológica: cada brazo del experimento recibe la misma forma objetivo, el mismo orden de datos, el mismo schedule y el mismo presupuesto de tokens (30M, 100M o 1B), de modo que la única variable es la inicialización. Se comparan seis estrategias: aleatoria, proyección lineal densa, selección estructurada por magnitud (`subclone`), selección con reescalado que preserva varianza (`subclone_rs`), selección con compensación por mínimos cuadrados (`hybrid`) y la combinación de selección, compensación y reescalado (`hybrid_rs`), que es el método propuesto.

El resultado central es que la inicialización por transferencia reduce la perplejidad en WikiText-103 hasta 18 veces frente a entrenar desde cero con 30M de tokens, y que ambas variantes con reescalado convergen a paridad con 1B de tokens. El repositorio ocupa 98,5 GB e incluye además controles con destilación de conocimiento y selección basada en energía de activación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only denso), implementado como `GPTNeoXForCausalLM` |
| Parametros totales | 410M (par A, destino) y 160M (par B, destino); donantes de 1.4B y 410M respectivamente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de la config estandar de Pythia) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen como `state_dict` en punto flotante PyTorch |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`), no safetensors ni GGUF; 1,62 GB por checkpoint |
| Tamano del repo | 98,5 GB |
| Modelo base | EleutherAI/pythia-1.4b (donante principal), EleutherAI/pythia-410m (destino y donante del par B) |
| Dataset de entrenamiento | monology/pile-uncopyrighted (stream determinista) |
| Presupuestos de tokens | 30M, 100M y 1B (0,01–0,3 % del preentrenamiento de Pythia) |

## Arquitectura y entrenamiento

La arquitectura es la de la familia Pythia, es decir, un transformer decoder-only denso con atención causal estándar y sin mezcla de expertos. Los checkpoints se cargan sobre la configuración stock de la talla objetivo (`EleutherAI/pythia-410m` o `EleutherAI/pythia-160m`), no sobre la del donante, lo que implica que la conversión de tamaño altera el número de capas y/o la dimensión oculta según el par. El par A reduce de 1.4B a 410M; el par B reduce de 410M a 160M y está descrito como dominado por la profundidad.

El entrenamiento consiste en preentrenamiento continuado sobre un flujo determinista de `pile-uncopyrighted`, con un corpus de evaluación congelado de 10.000 secuencias de 128 tokens, protegido contra contaminación respecto al flujo de entrenamiento. Cada brazo recibe idéntico orden de datos, schedule y presupuesto, y las semillas son semillas de extracción de datos (`skip_docs` desplazado por semilla). La innovación técnica es la construcción de la inicialización: `subclone` selecciona canales por norma de pesos del donante, `hybrid` añade una compensación por mínimos cuadrados para corregir la salida tras la poda, y `hybrid_rs` añade un reescalado que preserva la varianza. La versión v3 incorpora además un control con selección puntuada por energía de activación (√Σ_dd·‖col‖) en V/O y MLP, y brazos con destilación de conocimiento desde un profesor congelado Pythia-1.4B (T=2, α=0,5, batch 16).

## Capacidades

- Generación de texto autoregresiva en inglés, como modelo base sin ajuste por instrucciones.
- Modelado de lenguaje y evaluación de perplejidad sobre WikiText-103 y corpus fijo de 10.000×128.
- Estudio de inicializaciones por transferencia entre tallas de transformer (objetivo principal del artefacto).
- Reproducción de experimentos controlados de compresión estructurada y poda por magnitud.
- Comparación de recetas de destilación de conocimiento frente a entrenamiento sin destilación.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades de agente.
- No dispone de ajuste por instrucciones ni de entrenamiento de seguridad.

## Casos de uso

- Investigación sobre inicialización por transferencia: cargar `pairA_1.4b-to-410m/hybrid_rs_1B.pt` sobre la config de Pythia-410M para reproducir la curva de convergencia del artículo y comparar con `random_1B.pt`, que marca 57,4 de perplejidad frente a 40,0.
- Estudio de poda estructurada: usar los pares `subclone_30M` y `hybrid_30M` del par A para medir la brecha entre selección por magnitud y selección con compensación (355,8 frente a 114,1 de perplejidad con 30M de tokens).
- Docencia y formación en compresión de modelos: el repositorio ofrece seis inicializaciones con presupuesto idéntico, lo que permite montar un laboratorio donde el alumno aísle el efecto de la inicialización sin confundirlo con cambios de datos o de schedule.
- Validación de recetas de destilación: los brazos `*_30M_distill_s{0..2}.pt` permiten comparar poda más destilación frente a poda sin destilación con el mismo batch y presupuesto.
- Análisis de sensibilidad a semillas: el par B incluye tres semillas de extracción de datos por brazo, adecuado para estimar la varianza entre ejecuciones (por ejemplo, 113,2 ± 4,5 para `hybrid_30M` frente a 1.505,2 ± 57,9 para `random_30M`).
- Reproducibilidad de resultados publicados: los checkpoints v3 cubren las tablas `tab:conv1b`, `tab:actsel`, `tab:seeded` y `tab:distill` del artículo, de modo que un revisor puede recalcular las cifras sin reentrenar.
- Punto de partida para preentrenamiento continuado a mayor escala: un equipo puede tomar `hybrid_rs_1B` como inicialización de un Pythia-410M y continuar el entrenamiento con más tokens, aunque el artefacto no garantiza ventaja a presupuestos largos.

## Benchmarks y rendimiento

Los datos disponibles son de perplejidad en WikiText-103 sobre los checkpoints finales, no benchmarks de tareas (MMLU, HumanEval, GSM8K no están publicados en la información proporcionada).

Par A (Pythia-1.4B → 410M):

| Inicializacion | Presupuesto | Perplejidad WikiText-103 |
|---|---:|---:|
| `hybrid_rs` | 1B | 40,0 |
| `subclone_rs` | 1B | 40,0 |
| `random` | 1B | 57,4 |
| `hybrid` | 100M | 62,3 |
| `subclone` | 100M | 103,1 |
| `hybrid` | 30M | 114,1 |
| `subclone` | 30M | 355,8 |
| `projection` | 30M | 1.054,5 |
| `random` | 30M | 1.519,0 |

Referencia: Pythia-410M real puntúa ≈15,6 en la misma evaluación.

Par B (Pythia-410M → 160M, media sobre 3 semillas):

| Inicializacion | Presupuesto | Perplejidad (media ± desv.) |
|---|---:|---:|
| `hybrid` | 30M | 113,2 ± 4,5 |
| `subclone` | 30M | 118,5 ± 3,3 |
| `random` | 30M | 1.505,2 ± 57,9 |
| `hybrid` | 100M | 77,1 (semilla 0) |
| `subclone` | 100M | 74,4 (semilla 0) |

Controles v3 (par A): `hybrid_rs_act_30M` alcanza 80,2 ± 2,3, el mejor punto final con 30M de tokens; las repeticiones de convergencia a 1B dan 40,3 ± 0,3 frente a 40,3 ± 0,5 en tres semillas.

## Requisitos de hardware

- VRAM para inferencia del destino de 410M: aproximadamente 1,6 GB en fp32 (tamaño del checkpoint), ~0,8 GB en fp16 y ~0,4 GB en cuantización de 4 bits, más overhead de activaciones y caché KV.
- VRAM para el destino de 160M: aproximadamente 0,65 GB en fp32 y ~0,3 GB en fp16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más sirve para el destino de 410M en fp16; RTX 3060, RTX 4060, RTX 4090 y superiores son suficientes. Para reentrenar los brazos hacen falta GPUs de datacenter (A100, H100) o varias consumer, dado que el repositorio completo ocupa 98,5 GB en disco.
- Cabe en GPU consumer: sí, tanto el destino de 410M como el de 160M, en fp32 o fp16.
- Opciones de despliegue: al ser `state_dict`s en `.pt`, la ruta natural es `transformers` con `GPTNeoXForCausalLM`; no se distribuyen pesos GGUF, por lo que llama.cpp u Ollama requerirían una conversión previa. vLLM y TGI son viables tras exportar el checkpoint a safetensors con la config correcta.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-103 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ScaleOp `hybrid_rs_1B` (par A) | 410M | no disponible | 40,0 | Apache-2.0 | Hugging Face, `state_dict` |
| EleutherAI/pythia-410m | 410M | 2.048 (config estandar de Pythia) | ≈15,6 | Apache-2.0 | Hugging Face, safetensors |
| ScaleOp `hybrid_rs_1B` (par B) | 160M | no disponible | no disponible a 1B | Apache-2.0 | Hugging Face, `state_dict` |
| EleutherAI/pythia-160m | 160M | 2.048 (config estandar de Pythia) | no disponible en la informacion | Apache-2.0 | Hugging Face, safetensors |

La comparación relevante no es de capacidad final sino de eficiencia de inicialización: con 1B de tokens, el artefacto ScaleOp se queda en 40,0 de perplejidad frente al ≈15,6 de un Pythia-410M completamente preentrenado, lo que cuantifica la brecha que queda por cubrir. Frente a un Pythia-410M entrenado desde cero con el mismo presupuesto de 1B de tokens (57,4), la inicialización por transferencia gana de forma clara.

## Limitaciones y advertencias

- No son asistentes utilizables: son modelos base sin ajuste por instrucciones ni entrenamiento de seguridad.
- Los presupuestos de entrenamiento (30M–1B tokens) equivalen al 0,01–0,3 % del preentrenamiento de Pythia, por lo que la calidad final está muy lejos de la talla objetivo real.
- Heredan los sesgos del dataset Pile y de la familia Pythia, incluyendo sesgos de género, raza y dominio lingüístico.
- Riesgo elevado de alucinación y de generación incoherente, especialmente en los brazos con 30M de tokens.
- Solo inglés; no hay soporte multilingüe declarado.
- La licencia Apache-2.0 permite uso comercial, pero el artefacto no está pensado para producción y su valor comercial es prácticamente nulo.
- Varias celdas son de una sola semilla (marcadas en el artículo), por lo que las comparaciones finas entre métodos pueden no ser estadísticamente robustas.
- Los pesos se distribuyen como `state_dict` de PyTorch, no como safetensors; requieren `torch.load` y la config correcta de la talla destino, y no se cargan directamente con `from_pretrained`.
- El repositorio pesa 98,5 GB, lo que exige planificación de almacenamiento y ancho de banda para su descarga completa.
- No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/YenugulaAIML/scaleop-pythia-conversions
- Paper: https://arxiv.org/abs/2608.02829
- Repositorio de código, configs y receta del corpus congelado: https://github.com/rsdpyenugula/ScaleOp
- Dataset: https://huggingface.co/datasets/monology/pile-uncopyrighted
- Modelo donante: https://huggingface.co/EleutherAI/pythia-1.4b
- Modelo destino par A: https://huggingface.co/EleutherAI/pythia-410m
- Modelo destino par B: https://huggingface.co/EleutherAI/pythia-160m
