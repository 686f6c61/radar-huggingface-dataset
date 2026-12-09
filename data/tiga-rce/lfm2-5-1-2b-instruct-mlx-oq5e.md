# TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ5e

## Resumen

LFM2.5-1.2B-Instruct-MLX-oQ5e es una version cuantizada del modelo LFM2.5-1.2B-Instruct, un modelo de lenguaje de 1.170 millones de parametros desarrollado originalmente por Liquid AI dentro de la familia LFM2. Esta variante concreta ha sido publicada por el usuario TiGa-RCE y esta orientada especificamente al ecosistema MLX de Apple, lo que permite ejecutar el modelo de forma eficiente en hardware Apple Silicon (chips M1, M2, M3, M4 y posteriores).

El modelo emplea una cuantizacion de precision mixta generada con la herramienta oQ (oMLX v0.8.6rc1), con un promedio efectivo de 5.700 bits por peso. La mayor parte de los pesos (80,6%) se almacena en 5 bits con grupo de 64, mientras que un 19,1% se mantiene en 6 bits y una fraccion residual minima en 8 bits y BF16. El resultado es un checkpoint de apenas 0,777 GiB, lo que lo hace muy atractivo para inferencia local en equipos de consumo.

La relevancia de esta ficha radica en que combina un modelo compacto de la familia LFM2 con un formato de cuantizacion optimizado para MLX, permitiendo desplegar un modelo instructivo de mas de mil millones de parametros en un portatil Apple sin necesidad de GPU dedicada. No obstante, la informacion publicada por el autor es muy limitada: no se detallan datos de entrenamiento, benchmarks ni la licencia original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2, segun el nombre del modelo; detalles no disponibles) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 5-bit grupo 64 (80,6%), affine 6-bit grupo 64 (19,1%), affine 8-bit grupo 64 (0,3%), BF16 (0,01%); promedio 5.700 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |
| Tamano del repositorio | 0,8 GB (0,777 GiB de pesos) |
| Libreria | mlx |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

La informacion disponible no permite confirmar la arquitectura interna del modelo base LFM2.5-1.2B-Instruct. Por el nombre y la familia a la que pertenece (LFM2, de Liquid AI), se trata presumiblemente de un transformer optimizado para eficiencia en dispositivos de borde, pero no se dispone de detalles sobre el numero de capas, dimensiones ocultas, tipo de atencion ni mecanismos concretos.

Respecto al entrenamiento, la model card de esta variante cuantizada no incluye informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste instructivo. Tampoco se documenta ninguna innovacion tecnica del modelo base. Lo unico documentado es el proceso de cuantizacion: se aplico oQ (oMLX v0.8.6rc1) con una distribucion de precision mixta que asigna 5 bits a la mayoria de los pesos y 6 bits a un subconjunto seleccionado, presumiblemente las capas mas sensibles a la cuantizacion, para preservar la calidad.

## Capacidades

- Generacion de texto e instrucciones: el sufijo "Instruct" indica que el modelo ha sido ajustado para seguir instrucciones, aunque no se detallan las capacidades concretas.
- Razonamiento y conversacion multi-turno: esperable en un modelo instructivo, pero sin datos verificables en la informacion proporcionada.
- Generacion de codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion nativa en Apple Silicon mediante MLX: capacidad confirmada por la libreria y el formato.

## Casos de uso

- Inferencia local en portatiles Apple: el modelo cabe en 0,777 GiB de pesos, por lo que puede ejecutarse en cualquier Mac con chip M1 o superior y al menos 8 GB de memoria unificada, ideal para prototipado sin conexion.
- Asistentes de escritorio offline: al integrarse via MLX en aplicaciones macOS, permite construir asistentes de texto que funcionan sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Pruebas rapidas de prompting: su tamano reducido permite iterar sobre plantillas de instrucciones y evaluar respuestas en segundos, como paso previo al despliegue de modelos mayores.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion mixta (5/6/8 bits) en la calidad de un modelo de 1,2B en tareas instructivas.
- Filtrado y clasificacion de texto en local: para tareas ligeras de etiquetado, resumen corto o reescritura que no requieran modelos de mayor escala, con latencia baja en Apple Silicon.
- Componente en pipelines de agentes ligeros: puede actuar como modelo auxiliar para tareas de enrutamiento o generacion de borradores dentro de un sistema mayor, aunque la ausencia de datos sobre tool calling limita su uso directo como agente autonomo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 0,8-1,2 GB para los pesos; con overhead de contexto y runtime, se recomienda un minimo de 4 GB de memoria disponible.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es un formato pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no esta pensado para GPUs NVIDIA/AMD via CUDA o ROCm.
- Opciones de despliegue: mlx-lm (libreria MLX), oMLX (herramienta de cuantizacion y ejecucion); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-MLX-oQ5e (este) | 1,17B | No disponible | MLX safetensors, oQ 5.7 bits | No disponible | Hugging Face (0 descargas) |
| LFM2.5-1.2B-Instruct (base) | 1,17B | No disponible | safetensors | No disponible | Presumiblemente en Hugging Face |
| Otros modelos instructivos ~1B en MLX | ~1B | Variable | MLX cuantizado | Variable | Amplia disponibilidad |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no especifica la licencia del modelo base ni de esta cuantizacion; antes de un uso comercial es imprescindible verificar la licencia original de LFM2.5-1.2B-Instruct en su repositorio de origen.
- No se documentan los idiomas soportados, por lo que no puede garantizarse un comportamiento correcto en castellano u otras lenguas.
- La cuantizacion a 5 bits puede degradar la calidad respecto al modelo en BF16, especialmente en tareas de razonamiento complejo o generacion de codigo; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- Riesgo de alucinacion inherente a modelos de este tamano (1,2B), agravado por la falta de benchmarks publicados.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo dia, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creacion indicada (2026-12-09) es futura respecto a la mayoria de referencias actuales; conviene verificar la integridad y procedencia del checkpoint.
- Compatibilidad limitada al ecosistema MLX: no puede desplegarse en infraestructura CUDA sin conversion y recuantizacion.
- No hay informacion sobre tool calling, agentes o modo thinking, por lo que no debe asumirse su soporte en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ5e
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Repositorio MLX (Apple): https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
