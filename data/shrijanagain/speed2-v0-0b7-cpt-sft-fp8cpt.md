# Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt

## Resumen

SPEED2-V0-0B7-CPT-SFT-fp8cpt es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario Shrijanagain y publicado en Hugging Face. Se trata de un checkpoint resultante de un proceso de continued pretraining (CPT) seguido de un ajuste supervisado (SFT), partiendo de una version anterior del mismo modelo. El nombre del repositorio sugiere un modelo de aproximadamente 0,7 mil millones de parametros totales, aunque el dato real de safetensors indica 746.280.448 parametros, lo que confirma esa escala.

El modelo emplea una politica de precision mixta orientada al entrenamiento: pesos en fp8 E4M3 para las operaciones GEMM de atencion y expertos, mientras que embeddings, router y normalizaciones se mantienen en bf16/fp16. Segun la model card, los pesos se guardan de vuelta en fp16, por lo que el checkpoint es ejecutable en cualquier dispositivo aunque el fp8 sea una optimizacion exclusiva de entrenamiento. El entrenamiento se realizo sobre el dataset Shrijanagain/Speed-5B-mX-parquet con 1.646.592.000 tokens vistos en el paso 50.250.

La relevancia de este modelo es limitada pero concreta: se trata de un experimento de entrenamiento con precision fp8 en un MoE pequeno, lo que puede interesar a investigadores que estudien tecnicas de cuantizacion durante el entrenamiento y a desarrolladores que quieran probar un MoE compacto en hardware consumer. La model card es extremadamente escasa y no documenta capacidades, idiomas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, con expertos compartidos y router |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con seq_len de 2048) |
| Tipos de cuantizacion | fp8 E4M3 (entrenamiento), bf16/fp16 (pesos guardados), fp32 (momentos del optimizador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con custom_code, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de Mixture of Experts. La model card menciona explicitamente expertos enrutados (gate/up/down) y expertos compartidos (shared experts), ademas de un router con su bias. La atencion incluye proyecciones q/k/v/o y se aplican RMSNorm. No se detalla el numero de capas, dimension oculta, numero de expertos ni top-k de enrutamiento.

El entrenamiento consistio en continued pretraining sobre el dataset Shrijanagain/Speed-5B-mX-parquet, con 1.646.592.000 tokens vistos, una longitud de secuencia de 2048, micro batch de 1 y acumulacion de gradiente de 16. Se uso una tasa de aprendizaje de 5e-05, warmup de 100 pasos y weight decay de 0.1. El run se ejecuto en una sola GPU con DDP y 35 shards por rank. La innovacion tecnica destacable es la politica de precision: las GEMM de atencion y expertos se ejecutan en fp8 E4M3 (solo en sm89 o superior), mientras que embeddings, router y normalizaciones permanecen en bf16/fp16, y los momentos del optimizador en fp32. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de texto autoregresiva mediante pipeline de text-generation.
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el dataset de entrenamiento no se describe en cuanto a composicion linguistica.
- Capacidades especiales (thinking mode, vision, audio): no documentadas.

## Casos de uso

- Investigacion en entrenamiento con fp8: el modelo sirve como referencia reproducible de un run de continued pretraining con GEMM en fp8 E4M3 y momentos en fp32, util para estudiar estabilidad numerica y convergencia en MoE pequenos.
- Pruebas de infraestructura de inferencia: al ser un MoE de ~746 millones de parametros con pesos en fp16, permite validar pipelines de despliegue (vLLM, TGI, transformers) en entornos con recursos limitados antes de escalar a modelos mayores.
- Experimentos academicos de fine-tuning: su tamano compacto facilita iterar sobre tecnicas de SFT y CPT en una sola GPU, con ciclos de entrenamiento cortos.
- Generacion de texto de proposito general en prototipos: puede emplearse para tareas basicas de completado y generacion en demos internas, siempre que se validen previamente sus salidas.
- Evaluacion comparativa de politicas de precision: permite contrastar el comportamiento de un mismo modelo con pesos fp16 frente a variantes cuantizadas, al ser el fp8 una optimizacion de entrenamiento y no de despliegue.
- Docencia y formacion: como ejemplo practico de arquitectura MoE con router, expertos compartidos y RMSNorm, resulta adecuado para explicar el funcionamiento interno de estos modelos con un coste computacional bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 746 millones de parametros en fp16, los pesos ocupan aproximadamente 1,5 GB; en fp32, unos 3 GB. El overhead de activaciones y cache KV depende del contexto efectivo, que no esta documentado.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento con fp8 se requiere sm89 o superior (por ejemplo, RTX 4090, L40S, H100).
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas con 8 GB o mas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el custom_code); compatibilidad con vLLM, llama.cpp u Ollama no esta confirmada y dependeria de que la arquitectura custom sea soportada.
- Latencia y throughput estimados: no disponibles. El modelo se entreno en una sola GPU con DDP y micro batch de 1, lo que sugiere un perfil de recursos modesto, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SPEED2-V0-0B7-CPT-SFT-fp8cpt | 746 M | no disponible (entrenado a 2048) | no disponible | Hugging Face |
| Modelos MoE pequenos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria. La model card no incluye benchmarks ni detalles de arquitectura que permitan emparejarlo con modelos MoE publicos de escala similar.

## Limitaciones y advertencias

- La model card es practicamente vacia: no documenta licencia, idiomas, composicion del dataset ni capacidades, lo que impide evaluar su idoneidad para produccion.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado; al ser un modelo pequeno entrenado con un volumen limitado de tokens (1.646 millones), es probable que presente una calidad de generacion inferior a la de modelos mayores.
- Limitaciones de contexto: el entrenamiento uso seq_len de 2048; no se documenta si soporta ventanas mayores en inferencia.
- Restricciones de licencia: al no especificarse licencia, no se puede asumir permiso para uso comercial; debe contactarse con el autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de desplegarlo en entornos sensibles.
- El fp8 es una optimizacion exclusiva de entrenamiento en sm89+; los pesos se guardan en fp16, por lo que el checkpoint no ofrece ventajas de fp8 en inferencia.
- El repositorio ocupa 344,8 GB, un tamano desproporcionado para 746 millones de parametros, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento; conviene revisar los archivos antes de descargar.
- No hay evidencia de alineacion (RLHF/DPO), por lo que las salidas pueden ser inseguras o poco utiles sin filtrado adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt
- Dataset de entrenamiento: https://huggingface.co/datasets/Shrijanagain/Speed-5B-mX-parquet
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
