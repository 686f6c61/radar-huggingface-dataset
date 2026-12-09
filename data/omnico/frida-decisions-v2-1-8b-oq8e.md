# Omnico/FRIDA-Decisions-V2-1.8B-oQ8e

## Resumen

FRIDA-Decisions-V2-1.8B-oQ8e es una cuantizacion mixta de un modelo de la familia Qwen3.5, publicado por el usuario Omnico bajo el identificador FRIDA-Decisions-V2. Se trata de un checkpoint de 1.755 millones de parametros (1,8B) que combina un modelo de lenguaje de 1.424B parametros con un modulo de vision de 0.331B, lo que lo convierte en un modelo multimodal de pequeno tamano orientado a tareas de decision.

El modelo ha sido cuantizado con oQ (oMLX v0.8.5), una tecnica de cuantizacion de precision mixta que asigna 8 bits afines con grupo de 64 a la mayor parte de los pesos (81,1% de los parametros logicos) y mantiene en BF16 el 18,9% restante, presumiblemente las capas mas sensibles. El resultado es un checkpoint de 2,027 GiB con un promedio efectivo de 9,917 bits por peso, disenado para ejecutarse en Apple Silicon mediante la libreria MLX.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva del modelo base, no declara licencia, idiomas ni pipeline, y no se han publicado resultados de benchmarks. La informacion disponible se reduce a los metadatos de cuantizacion y a la arquitectura inferida del tag qwen3_5. Cualquier evaluacion de capacidades o rendimiento debe considerarse pendiente de validacion empirica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (inferida del tag qwen3_5); multimodal con modulo de vision |
| Parametros totales | 1.755.489.249 (1,755B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 8-bit grupo 64 (81,1% de pesos) + BF16 (18,9%); promedio 9,917 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |
| Tamano del checkpoint | 2,027 GiB (2,176 GB) |
| Desglose de almacenamiento | Lenguaje: 1,424B pesos / 1,409 GiB; Vision: 0,331B pesos / 0,617 GiB |
| Libreria de inferencia | mlx |
| Fecha de publicacion | 2026-12-08 (actualizado 2026-12-09) |

## Arquitectura y entrenamiento

La arquitectura exacta no esta documentada en la informacion disponible. El tag qwen3_5 indica que el modelo base pertenece a la familia Qwen3.5 de Alibaba, y el desglose de almacenamiento confirma una estructura multimodal con un tronco de lenguaje de 1.424B parametros y un codificador de vision de 0.331B. No se especifica si emplea atencion lineal, atencion completa o una combinacion hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

Respecto al entrenamiento, no hay informacion sobre el numero de tokens, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de alineacion. El nombre "FRIDA-Decisions" sugiere un ajuste fino orientado a tareas de decision, pero no se aporta ninguna evidencia documental. La unica innovacion tecnica verificable es la cuantizacion oQ de oMLX v0.8.5, que preserva en BF16 el 18,9% de los pesos (0.332B) mientras comprime el resto a 8 bits, un reparto que sugiere proteccion de capas criticas como embeddings, cabezas de salida o modulos de vision.

## Capacidades

- Generacion de texto: capacidad esperada por herencia de la familia Qwen3.5, no verificada en la informacion disponible.
- Procesamiento de vision: confirmado por la presencia de un modulo de vision de 0.331B parametros en el checkpoint.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking o razonamiento extendido: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Procesamiento de documentos con imagen en local: el modulo de vision de 0.331B permite extraer informacion de capturas, formularios o diagramas en un equipo Apple Silicon sin conexion a la nube, gracias al formato MLX optimizado para memoria unificada.
- Clasificacion y toma de decisiones sobre entradas multimodales: el nombre del checkpoint sugiere un ajuste para tareas de decision; podria emplearse para enrutar o categorizar solicitudes que combinen texto e imagen en un pipeline interno.
- Prototipado rapido en Mac: con 2,027 GiB de checkpoint, el modelo cabe holgadamente en la memoria unificada de un Mac con 16 GB, lo que permite iterar en local sobre aplicaciones de asistente multimodal antes de desplegar en produccion.
- Asistente de escritorio con contexto visual: integrado en una aplicacion nativa de macOS mediante MLX, podria responder preguntas sobre el contenido de la pantalla o de archivos de imagen abiertos por el usuario.
- Filtrado y moderacion de contenido multimodal: un modelo pequeno con vision puede preclasificar imagenes y texto en un pipeline de moderacion de bajo coste, derivando los casos dudosos a un modelo mayor.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint es util como referencia para medir la perdida de calidad de oQ frente al modelo base en tareas de decision y vision, dado el detallado desglose de bits por componente.
- Inferencia en dispositivos con memoria limitada: al ocupar 2,027 GiB, es viable en entornos donde un modelo multimodal de mayor tamano no cabria, como portatiles con 8-16 GB de RAM unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,0-2,5 GB para los pesos en el formato oQ publicado; el runtime de MLX anade overhead adicional segun la longitud de contexto.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en cualquier Mac con 8 GB o mas de memoria unificada; tambien en GPU consumer NVIDIA si se reconvierte el checkpoint a otro formato, aunque no se distribuye en GGUF.
- Opciones de despliegue: libreria MLX (mlx-lm / mlx-vlm) y oMLX; no se proporcionan pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| FRIDA-Decisions-V2-1.8B-oQ8e | 1,755B (1,424B lenguaje + 0,331B vision) | no disponible | Texto + vision | no disponible | MLX safetensors (oQ) |
| Qwen2.5-VL-3B | ~3,75B | 32.768 tokens (ampliable) | Texto + vision | Apache 2.0 (tipico en la familia) | safetensors, GGUF |
| Qwen3.5 base (1,8B) | 1,8B aprox. | no disponible | Texto (segun variante) | no disponible | safetensors |
| SmolVLM-2.2B | ~2,2B | 16.384 tokens aprox. | Texto + vision | Apache 2.0 | safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo FRIDA ni de confirmacion de la licencia del modelo base Qwen3.5. Los datos de los modelos alternativos reflejan especificaciones publicas habituales de sus familias y deben verificarse en sus repositorios oficiales.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no se documentan capacidades, idiomas, contexto ni proceso de entrenamiento, lo que impide evaluar su idoneidad para produccion.
- Licencia no declarada: no puede confirmarse el uso comercial; ademas, la licencia del modelo base Qwen3.5 condiciona la del derivado y no se especifica.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, agravado por la falta de datos de alineacion o evaluacion.
- Cuantizacion con perdida: el 81,1% de los pesos esta a 8 bits; aunque el reparto mixto protege parte del modelo en BF16, puede haber degradacion en tareas sensibles respecto al checkpoint original.
- Sesgos desconocidos: sin informacion sobre la composicion del dataset de entrenamiento ni sobre filtros de seguridad.
- Dependencia de MLX: el checkpoint esta atado al ecosistema Apple Silicon; su uso en otras plataformas requiere conversion y posible recalibracion de la cuantizacion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-08) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.
- Sin garantias de soporte: al ser un checkpoint de cuantizacion de un tercero, no hay compromiso de mantenimiento ni de correccion de errores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omnico/FRIDA-Decisions-V2-1.8B-oQ8e
- Herramienta de cuantizacion oQ / oMLX: https://github.com/jundot/omlx
- Libreria MLX (Apple): https://github.com/ml-explore/mlx
- No se han encontrado en la busqueda web papers, blogs, demos ni repositorios adicionales asociados a este modelo.
