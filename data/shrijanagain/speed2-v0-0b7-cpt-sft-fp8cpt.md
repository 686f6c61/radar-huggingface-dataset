# Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt

## Resumen

SPEED2-V0-0B7-CPT-SFT-fp8cpt es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario Shrijanagain, distribuido a traves de Hugging Face bajo la libreria transformers. Se trata de un checkpoint resultado de un entrenamiento continuado (continued pretraining) seguido de un ajuste supervisado (SFT), partiendo de una version previa del mismo autor. El modelo emplea cuantizacion FP8 E4M3 durante el entrenamiento para las operaciones GEMM de atencion y expertos, mientras que los pesos finales se guardan en fp16 para garantizar compatibilidad con cualquier dispositivo.

Con 746.280.448 parametros totales (aproximadamente 0,75 mil millones), el modelo se posiciona en la gama de modelos pequenos, lo que lo hace adecuado para despliegues con recursos limitados. El entrenamiento reportado cubre 1.513.160.704 tokens vistos en 46.178 pasos, con una longitud de secuencia de 2048 tokens. La relevancia actual reside en su enfoque de cuantizacion FP8 en entrenamiento combinada con arquitectura MoE, una combinacion poco frecuente en modelos de este tamano.

El repositorio tiene un tamano de 316,5 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales. La model card es escueta y no proporciona informacion sobre licencia, idiomas soportados ni resultados de evaluacion, lo que limita la evaluacion rigurosa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, con atencion y expertos en FP8 E4M3 durante entrenamiento |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | FP8 E4M3 (entrenamiento), fp16/bf16 (pesos finales), fp32 (momentos del optimizador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con componentes de atencion y expertos compartidos. La politica de precision del entrenamiento distingue entre pesos mantenidos en bf16/fp16 (embedding, router, router_bias y pesos de RMSNorm) y operaciones GEMM en FP8 E4M3 para las proyecciones de atencion (q/k/v/o), los expertos (gate/up/down) y los expertos compartidos. Los momentos del optimizador se mantienen en fp32. Esta politica requiere GPUs con capacidad de computo sm89 o superior (arquitecturas Ada Lovelace y posteriores) para aprovechar las GEMM en FP8.

El entrenamiento se realizo con precision bfloat16, con 1 GPU en configuracion DDP, 35 shards por rango, longitud de secuencia de 2048, micro batch de 1 y acumulacion de gradientes de 16. Se empleo una tasa de aprendizaje de 5e-05, 100 pasos de warmup y un weight decay de 0.1. El modelo fue entrenado sobre el dataset `Shrijanagain/Speed-5B-mX-parquet` mediante continued pretraining y posterior SFT. No se especifica si hubo RLHF o DPO, ni la composicion detallada del dataset.

La innovacion tecnica principal es el uso de FP8 E4M3 en las GEMM durante el entrenamiento, lo que reduce el uso de memoria y acelera el computo en hardware compatible, mientras que los pesos se guardan de vuelta en fp16 para que el checkpoint funcione en cualquier dispositivo. El modelo requiere `trust_remote_code=True` para su carga, lo que implica codigo personalizado en el repositorio.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo SFT, aunque no documentadas explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Carga mediante `trust_remote_code=True` con la libreria transformers.

## Casos de uso

- Generacion de texto en entornos con recursos limitados: con 0,75 mil millones de parametros, el modelo puede ejecutarse en GPUs de consumo y en CPU, lo que lo hace util para prototipado rapido y aplicaciones de generacion de texto en dispositivos con poca VRAM.
- Experimentacion academica con arquitecturas MoE: investigadores pueden estudiar el comportamiento de un MoE pequeno entrenado con FP8 y analizar el enrutamiento de expertos sin necesidad de infraestructura de gran escala.
- Fine-tuning adicional sobre dominios especificos: su tamano reducido permite ajustar el modelo en una sola GPU para tareas de clasificacion, resumen o generacion especializada, partiendo de un checkpoint ya sometido a SFT.
- Despliegue en edge computing o entornos embebidos: al guardarse en fp16 y caber en memoria de GPUs de gama media, es viable en dispositivos con 8-16 GB de VRAM tras cuantizacion adicional.
- Generacion de texto en pipelines de bajo coste: adecuado para tareas de completado de texto, reescritura o generacion de borradores donde no se requiere maxima calidad pero si baja latencia y coste.
- Base para comparativas de eficiencia MoE vs densos: util como referencia en estudios que midan el trade-off entre parametros totales, parametros activos y calidad en modelos de menos de mil millones de parametros.
- Prototipado de asistentes conversacionales simples: con contexto de 2048 tokens, puede gestionar conversaciones cortas de atencion al cliente o generacion de respuestas en dominios acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp16 (746 M parametros x 2 bytes), mas overhead de activaciones y cache KV. En cuantizacion de 8 bits, alrededor de 0,75 GB; en 4 bits, aproximadamente 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16. Para aprovechar las GEMM FP8 en entrenamiento se requiere sm89 o superior (RTX 4090, L4, L40S, H100).
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas (RTX 3060 en adelante) e incluso en iGPUs con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True`; conversiones a GGUF para llama.cpp u Ollama no estan documentadas pero serian viables dado el formato safetensors. vLLM y TGI requeririan verificar compatibilidad con el codigo personalizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SPEED2-V0-0B7-CPT-SFT-fp8cpt | 746 M (MoE) | 2048 | no disponible | Hugging Face |
| TinyLlama-1.1B | 1,1 B (denso) | 2048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5 B (denso) | 32768 | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 0,36 B (denso) | 8192 | Apache 2.0 | Hugging Face |

La comparativa se basa en el tamano y la categoria (modelos pequenos de generacion de texto). No se dispone de datos de rendimiento del modelo SPEED2 para comparar calidad. Los modelos alternativos citados cuentan con licencias permisivas y contextos significativamente mayores, lo que supone una ventaja para uso comercial y aplicaciones con contexto largo.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de usarlo en produccion.
- Idiomas no documentados: se desconoce la cobertura linguistica y la calidad en castellano u otros idiomas.
- Contexto limitado a 2048 tokens: insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente sin datos de evaluacion que lo cuantifiquen.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Requiere `trust_remote_code=True`: implica ejecutar codigo personalizado del autor, lo que supone un riesgo de seguridad que debe evaluarse.
- Sin benchmarks publicados: no es posible verificar la calidad del modelo frente a alternativas.
- Repositorio de 316,5 GB: el checkpoint final es pequeno, pero el repositorio incluye artefactos adicionales que pueden complicar la descarga y el almacenamiento.
- Modelo base apunta a si mismo: la metadata indica `base_model` igual al propio ID, lo que sugiere una cadena de entrenamiento poco clara o mal documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt
- Dataset de entrenamiento: https://huggingface.co/datasets/Shrijanagain/Speed-5B-mX-parquet
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
