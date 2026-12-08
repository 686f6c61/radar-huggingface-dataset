# Omnico/T-Decision-1-0.8B-oQ8h

## Resumen

T-Decision-1-0.8B-oQ8h es una versión cuantizada del modelo T-Decision-1-0.8B, publicado por el usuario Omnico en Hugging Face. Se trata de un modelo multimodal (incluye un componente de visión de 0,101B de parámetros junto al modelo de lenguaje de 0,642B) construido sobre la arquitectura qwen3_5, según las etiquetas del repositorio. El checkpoint original ha sido re-cuantizado con oQ (oMLX v0.8.5) aplicando cuantización de precisión mixta, con un promedio efectivo de 13,542 bits por peso.

El modelo está empaquetado en formato MLX, lo que lo orienta específicamente al ecosistema de Apple Silicon (frameworks MLX y mlx-lm). El repositorio contiene 742.106.176 parámetros reales según los safetensors y ocupa 1,3 GB, con los pesos distribuidos entre almacenamiento afín de 8 bits (68,5% de los pesos lógicos), BF16 (14,7%) y U32 (16,8%).

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeño y multimodal pensado para ejecución local en hardware Apple, con licencia no especificada y sin métricas publicadas. La información disponible en la model card es exclusivamente técnica sobre el proceso de cuantización; no hay datos sobre entrenamiento, capacidades declaradas ni evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal con componente de vision), segun tags del repo |
| Parametros totales | 742.106.176 (0,742B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ (oMLX v0.8.5): afin 8 bits grupo 64, BF16 y U32; promedio efectivo 13,542 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Lo unico documentado es el proceso de cuantizacion posterior. Segun los tags, la arquitectura base es qwen3_5, lo que sugiere una variante de la familia Qwen 3.5, aunque el autor no lo confirma explicitamente ni detalla la configuracion de capas, atencion o normalizacion.

El checkpoint combina dos componentes: un modelo de lenguaje de 0,642B de parametros logicos (1,055 GB) y un modulo de vision de 0,101B (0,201 GB). La cuantizacion oQ distribuye los pesos en tres formatos: 0,509B en afin 8 bits con grupo de 64 (68,529% del total, 8,50 bits/peso efectivos), 0,109B en BF16 (14,707%, 16 bits/peso) y 0,124B en U32 (16,764%, 32 bits/peso). Esta mezcla indica que ciertas capas o tensores se han mantenido en mayor precision, probablemente las mas sensibles a la cuantizacion, mientras que el grueso del modelo se comprime a 8 bits. No se documenta ninguna innovacion de decodificacion, atencion lineal ni decodificacion especulativa.

## Capacidades

- Generacion de texto: capacidad inferida por tratarse de un modelo de lenguaje, aunque no se documenta explicitamente en la model card.
- Procesamiento de vision: el checkpoint incluye un componente de vision de 0,101B de parametros, lo que sugiere entrada de imagenes, sin que se detallen las tareas soportadas.
- Razonamiento y codigo: no disponible; no hay declaracion del autor al respecto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 1,3 GB permiten ejecutar el modelo en un Mac con memoria unificada, usando mlx-lm como runtime. Es el caso de uso mas directo y el unico claramente respaldado por el empaquetado.
- Prototipado rapido de pipelines multimodales: al incluir un modulo de vision, puede servir para experimentar con entrada de imagenes en local antes de escalar a modelos mayores, aunque las capacidades concretas de vision no estan documentadas.
- Pruebas de cuantizacion mixta: el checkpoint es un ejemplo practico de la salida de oQ (oMLX), util para evaluar el impacto de la precision mixta (8 bits, BF16, U32) en calidad frente al modelo original.
- Educacion y experimentacion: su tamano reducido (0,742B) permite estudiar el comportamiento de un transformer multimodal pequeno en entornos con recursos limitados.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como punto de referencia para medir perplejidad o calidad generativa frente a otras variantes del mismo modelo base.
- Despliegue en entornos con restricciones de memoria: los 1,3 GB del repo encajan en dispositivos con poca RAM unificada, lo que facilita demos y pruebas de concepto sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,2-1,5 GB para los pesos en formato MLX, mas el overhead del runtime y la cache KV (no cuantificada en los datos disponibles).
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4); no es compatible de forma nativa con CUDA.
- Cabe en GPU consumer: si, en cualquier Mac con memoria unificada de 8 GB o superior; no aplica a GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: mlx-lm y el ecosistema MLX (libreria declarada: mlx). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion fundamentada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial; es imprescindible contactar con el autor o consultar el repositorio antes de cualquier despliegue en produccion.
- Ausencia total de evaluacion: no hay benchmarks, ni datos de entrenamiento, ni declaracion de capacidades; el comportamiento real del modelo es desconocido.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, agravado por la falta de datos de ajuste (no se documenta RLHF ni DPO).
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de genero, idioma o dominio.
- Restricciones de plataforma: el formato MLX limita el uso a hardware Apple Silicon; no es portable a CUDA sin conversion previa.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en ningun otro idioma.
- Cuantizacion agresiva: aunque el promedio es de 13,542 bits/peso, el 68,5% de los pesos esta a 8 bits, lo que puede degradar la calidad frente al checkpoint original en tareas sensibles.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omnico/T-Decision-1-0.8B-oQ8h
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
