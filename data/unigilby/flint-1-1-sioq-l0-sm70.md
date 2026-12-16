# unigilby/Flint-1.1-SiOQ-L0-sm70

## Resumen

Flint-1.1-SiOQ-L0-sm70 es un paquete de pesos cuantizados en formato SiOQ (TensorFold) del modelo base RecursiveSI/flint-v1.1, publicado por el usuario unigilby. No se trata de un modelo entrenado desde cero, sino de una conversión a un contenedor canónico alineado a 16 KiB (SIOQ_ABI_CANONICAL = 16) orientado a ejecución zero-copy sobre GPUs NVIDIA Volta (sm_70). El repositorio ocupa 22,9 GB y se distribuye bajo licencia Apache 2.0.

La model card indica que este repositorio ha sido movido a la organización OpenSiOQ, donde todos los lanzamientos SiOQ se consolidan en un único repositorio universal por modelo (OpenSiOQ/Flint-1.1, subcarpeta L0/). Ese paquete canónico es compatible tanto con Blackwell sm_12x como con Volta sm_70, eliminando la duplicación por ABI de hardware. El runtime necesario es la rama `sioq` de gilby/TensorFold.

La relevancia de esta ficha es limitada: el repositorio original está marcado como movido y no aporta información sobre arquitectura, parámetros, contexto o datos de entrenamiento del modelo subyacente. Cualquier evaluación técnica debe hacerse sobre el repositorio consolidado OpenSiOQ/Flint-1.1 y sobre la documentación de RecursiveSI/flint-v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SiOQ (contenedor canónico alineado a 16 KiB, SIOQ_ABI_CANONICAL = 16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ (runtime TensorFold, rama `sioq`); no se indica safetensors ni GGUF |
| Modelo base | RecursiveSI/flint-v1.1 |
| Tamano del repositorio | 22,9 GB |
| ABI de hardware objetivo | NVIDIA Volta sm_70 (el paquete universal cubre también Blackwell sm_12x) |
| Libreria declarada | tensorfold |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura del modelo subyacente (transformer, MoE, SSM o híbrida), el número de parámetros, la longitud de contexto ni el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). La model card de este repositorio únicamente describe el formato de empaquetado.

La innovación técnica documentada es el formato SiOQ v0.9.3 en su variante canónica universal: contenedores alineados a 16 KiB que permiten ejecución zero-copy sobre distintos ABI de GPU sin duplicar artefactos por hardware. El paquete L0 está pensado para cargarse directamente en GPUs Volta sm_70 y, según la model card, el mismo contenedor canónico funciona en Blackwell sm_12x. El runtime de referencia es TensorFold (rama `sioq`), que interpreta los contenedores y gestiona la carga sin copias intermedias.

## Capacidades

- Generación de texto: el pipeline declarado en Hugging Face es text-generation.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.
- Ejecución zero-copy en GPUs Volta sm_70 mediante contenedores SiOQ alineados a 16 KiB.

## Casos de uso

- Despliegue en infraestructura Volta (V100): el paquete está compilado para sm_70 y permite cargar los pesos en GPUs V100 sin recompilación ni conversión adicional, usando el runtime TensorFold en la rama `sioq`.
- Evaluación de formato SiOQ: sirve como caso de prueba para validar la carga zero-copy de contenedores canónicos de 16 KiB en pipelines de investigación sobre formatos de pesos.
- Integración en entornos con ABI heterogéneo: al existir un contenedor universal que cubre sm_70 y sm_12x, se puede servir el mismo artefacto en clústeres mixtos con V100 y GPUs Blackwell sin mantener dos copias de los pesos.
- Reproducción de experimentos sobre el modelo base: al estar el modelo base identificado como RecursiveSI/flint-v1.1, este paquete permite reproducir inferencias de ese modelo en el formato SiOQ para comparar con otras cuantizaciones.
- Archivado y distribución interna: el repositorio de 22,9 GB puede emplearse como artefacto versionado en un registro interno, descargando solo los ficheros necesarios con el comando `hf download` indicado en la model card.
- Punto de partida para migración a OpenSiOQ: cualquier flujo que aún apunte a este repositorio debe redirigirse a OpenSiOQ/Flint-1.1 (subcarpeta L0/), por lo que este paquete sirve para identificar dependencias obsoletas en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 22,9 GB, por lo que la huella en memoria será del orden de esa cifra más overhead del runtime, sin poder confirmarlo con los datos proporcionados.
- GPU objetivo declarada: NVIDIA Volta sm_70 (V100). El contenedor canónico también es compatible con Blackwell sm_12x según la model card.
- GPU consumer: no se indica compatibilidad con GPUs consumer; sm_70 corresponde a la familia Volta de datacenter, no a tarjetas de consumo actuales.
- Opciones de despliegue: runtime TensorFold (rama `sioq`, repositorio gilby/TensorFold). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, parámetros ni rendimiento que permitan comparar este paquete con alternativas de la misma categoría. El único punto de referencia identificable es el modelo base RecursiveSI/flint-v1.1, del que tampoco se aportan especificaciones.

## Limitaciones y advertencias

- Repositorio movido: la model card indica que todo el contenido se ha consolidado en OpenSiOQ/Flint-1.1 (subcarpeta L0/). Este repositorio puede quedar obsoleto o sin mantenimiento.
- Ausencia total de especificaciones del modelo: no hay datos de arquitectura, parámetros, contexto, idiomas ni entrenamiento, lo que impide evaluar su idoneidad para producción.
- Dependencia de un runtime específico: requiere TensorFold en la rama `sioq`; no hay constancia de soporte en frameworks estándar como vLLM, llama.cpp o TGI.
- Compatibilidad de hardware restringida: el paquete está orientado a sm_70 (y sm_12x en la versión canónica); no se documenta funcionamiento en otras arquitecturas.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base RecursiveSI/flint-v1.1, no incluida en esta información.
- Idiomas no declarados: el campo de idiomas del repositorio está vacío, por lo que no se garantiza soporte multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unigilby/Flint-1.1-SiOQ-L0-sm70
- Repositorio consolidado: https://huggingface.co/OpenSiOQ/Flint-1.1
- Organización OpenSiOQ: https://huggingface.co/OpenSiOQ
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Runtime TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
