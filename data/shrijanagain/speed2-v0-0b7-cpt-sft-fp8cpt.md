# Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt

## Resumen

SPEED2-V0-0B7-CPT-SFT-fp8cpt es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario Shrijanagain, publicado en Hugging Face bajo el pipeline de text-generation. Se trata de un checkpoint resultante de un proceso de continued pretraining (CPT) seguido de un ajuste supervisado (SFT), partiendo de una version anterior del propio modelo. El nombre "0B7" sugiere un tamano nominal en el entorno de los 0,7 mil millones de parametros, aunque el recuento real de pesos en safetensors asciende a 746.280.448 parametros totales.

El modelo emplea cuantizacion FP8 E4M3 para las operaciones GEMM de atencion y expertos durante el entrenamiento, manteniendo en bf16/fp16 los embeddings, el router y las capas de normalizacion RMSNorm. Los pesos se guardan de vuelta en fp16, de modo que el checkpoint es ejecutable en cualquier dispositivo sin necesidad de hardware con soporte FP8 nativo. El entrenamiento se realizo sobre el dataset Shrijanagain/Speed-5B-mX-parquet con una longitud de secuencia de 2048 tokens.

La relevancia de este modelo radica en su caracter experimental: combina una arquitectura MoE compacta con un esquema de precision mixta FP8 en entrenamiento, lo que resulta interesante para investigadores que estudian tecnicas de cuantizacion durante el preentrenamiento y su impacto en modelos de baja escala. La informacion publica disponible es muy limitada y no incluye datos sobre licencia, idiomas o resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con router y shared experts |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (longitud de entrenamiento; contexto maximo no confirmado) |
| Tipos de cuantizacion | FP8 E4M3 (GEMMs en entrenamiento), bf16/fp16 (embeddings, router, RMSNorm), fp32 (momentos del optimizador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Mixture of Experts con atencion multi-cabeza estandar y una capa de router que dirige los tokens hacia los expertos correspondientes, ademas de contar con shared experts (expertos compartidos) que procesan todos los tokens. La politica de precision es mixta: las proyecciones q/k/v/o de atencion, las proyecciones gate/up/down de los expertos y los shared experts se ejecutan en FP8 E4M3 (requiere sm89 o superior, es decir, GPUs Hopper o Ada Lovelace), mientras que `embed.weight` (atada con `lm_head`), el router, el router_bias y todos los pesos de RMSNorm permanecen en bf16/fp16. Los momentos del optimizador se mantienen en fp32.

El entrenamiento consistio en un continued pretraining sobre el dataset Shrijanagain/Speed-5B-mX-parquet, alcanzando el paso 50250 con 1.646.592.000 tokens vistos. Se uso precision bfloat16, 35 shards por rango, una unica GPU con DDP, longitud de secuencia de 2048, micro batch de 1, acumulacion de gradientes de 16, learning rate de 5e-05, 100 pasos de warmup y weight decay de 0.1. No se especifican detalles sobre la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en el pipeline text-generation.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo SFT, aunque no verificadas con benchmarks.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion con precision FP16 en cualquier dispositivo; el FP8 es solo una optimizacion de entrenamiento.

## Casos de uso

- Investigacion en cuantizacion FP8: el modelo sirve como banco de pruebas para estudiar el impacto de GEMMs en FP8 E4M3 durante el entrenamiento de MoE, comparando la perdida y la calidad frente a entrenamientos en bf16 puro.
- Experimentos de continued pretraining: al estar construido mediante CPT sobre un dataset especifico, es util para analizar como el preentrenamiento continuado afecta a modelos de ~0,7B parametros.
- Prototipado de pipelines MoE: su tamano compacto permite desplegar un MoE real en una sola GPU para validar routers, balanceo de expertos y shared experts en entornos de desarrollo.
- Fine-tuning academico: con 746M parametros totales, es viable ajustarlo en GPUs de consumo para tareas de investigacion sobre SFT y alineacion.
- Generacion de texto de baja latencia en entornos con recursos limitados: al guardarse en fp16, puede ejecutarse en GPUs consumer sin soporte FP8.
- Evaluacion de robustez y sesgos en modelos pequenos: util para estudiar comportamientos de modelos de baja escala entrenados con precision mixta antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp16 (746M parametros x 2 bytes), mas overhead de activaciones y cache KV para contexto de 2048 tokens; en torno a 0,8 GB en cuantizacion de 8 bits y ~0,4 GB en 4 bits, aunque no se publican pesos GGUF oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; para reproducir el entrenamiento con FP8 se requiere sm89+ (RTX 4090, L4, L40S, H100).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM, llama.cpp, Ollama o TGI requeririan conversion de pesos y no estan confirmados para esta arquitectura custom.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SPEED2-V0-0B7-CPT-SFT-fp8cpt | 746M (MoE) | 2048 | no disponible | Hugging Face |
| Qwen2.5-0.5B | 494M (denso) | 32.768 | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 362M (denso) | 8.192 | Apache 2.0 | Hugging Face |
| OLMo-1B | 1.176M (denso) | 2.048 | Apache 2.0 | Hugging Face |

La comparativa es orientativa: los modelos alternativos son densos y con licencias permisivas, mientras que SPEED2 es un MoE experimental sin licencia declarada ni benchmarks publicados, por lo que la comparacion de rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no declararse composicion del dataset ni idiomas, el riesgo de sesgos es desconocido.
- Riesgo de alucinacion: elevado en modelos de baja escala sin evaluacion publicada; no hay datos que lo cuantifiquen.
- Limitaciones de contexto o idioma: contexto de entrenamiento de 2048 tokens, corto para tareas de contexto largo; idiomas no declarados.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo custom del autor; auditar antes de usar en entornos sensibles.
- El checkpoint es un artefacto de investigacion con 4 likes y sin documentacion de evaluacion; no debe asumirse calidad de produccion.
- El FP8 solo aplica en entrenamiento; en inferencia el modelo corre en fp16, por lo que no se obtienen las ventajas de velocidad FP8.
- El campo base_model apunta al propio modelo, lo que sugiere un linaje de entrenamiento circular o mal documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt
- Dataset de continued pretraining: https://huggingface.co/datasets/Shrijanagain/Speed-5B-mX-parquet
