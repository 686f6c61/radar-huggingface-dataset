# unigilby/Inkling-2-Mini-DFlash2-SiOQ-L0-sm70

## Resumen

Inkling-2-Mini-DFlash2-SiOQ-L0-sm70 es un paquete de pesos cuantizados en formato SiOQ del modelo base `incoai/Inkling-2-Mini-DFlash2`, publicado por el usuario `unigilby` bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una conversión de cuantización de un modelo existente, empaquetada con la librería `tensorfold` y orientada a una arquitectura de destino concreta (la etiqueta `sm70` sugiere un target SM 7.0, es decir, GPU de arquitectura Volta como la V100, aunque no se confirma en la documentación).

La model card indica explícitamente que este repositorio ha sido trasladado a `OpenSiOQ/Inkling-2-Mini` (subcarpeta `DFlash2-L0/`), donde se consolidan todas las publicaciones SiOQ bajo un contenedor canónico universal `SIOQ_ABI_CANONICAL = 16` sin duplicación por ABI de hardware. El repositorio original ocupa 1.0 GB y registra 46 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada y de nicho: interesa únicamente a quienes necesiten ejecutar el modelo base `incoai/Inkling-2-Mini-DFlash2` mediante el runtime TensorFold en su rama `sioq`, o a quienes estudien formatos de cuantización alternativos a GGUF/AWQ/GPTQ. Para cualquier otro caso, conviene acudir al repositorio canónico en la organización OpenSiOQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `incoai/Inkling-2-Mini-DFlash2`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SiOQ (nivel L0, target `sm70`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ (contenedor canónico `SIOQ_ABI_CANONICAL = 16`, librería `tensorfold`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `incoai/Inkling-2-Mini-DFlash2` en la documentación proporcionada: no se especifica si es un transformer denso, un MoE, un modelo híbrido o basado en SSM, ni el número de parámetros, capas o cabezas de atención. Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o similares.

Lo único documentado es el proceso de empaquetado posterior: el modelo ha sido convertido a un contenedor SiOQ de nivel L0 con target `sm70`, gestionado por la librería `tensorfold` y consolidado en el repositorio universal `OpenSiOQ/Inkling-2-Mini` bajo el ABI canónico 16. La etiqueta `DFlash2` del nombre sugiere una variante o familia del modelo base, pero no se detalla en qué consiste.

## Capacidades

- Generación de texto: el pipeline declarado en Hugging Face es `text-generation`.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de formatos de cuantización SiOQ: el paquete permite comparar la calidad de salida del modelo base frente a otras cuantizaciones (GGUF Q4/Q8, AWQ, GPTQ) en el mismo hardware, siempre que se disponga del runtime TensorFold en la rama `sioq`.
- Despliegue en GPU Volta (V100): la etiqueta `sm70` apunta a un target de arquitectura Volta, por lo que el paquete resultaría adecuado para entornos con V100 donde no se puedan usar kernels optimizados para Ampere o superiores.
- Integración en pipelines de generación de texto con `transformers`/`tensorfold`: al declarar el pipeline `text-generation`, puede cargarse como modelo de texto en aplicaciones que ya usen la librería `tensorfold`.
- Reproducción de experimentos de la organización OpenSiOQ: útil para validar el contenedor canónico `SIOQ_ABI_CANONICAL = 16` y verificar la paridad de salidas con el repositorio consolidado `OpenSiOQ/Inkling-2-Mini`.
- Archivado y trazabilidad de artefactos: al estar marcado como `moved`, el repositorio sirve como referencia histórica del traslado a la organización OpenSiOQ y de la evolución del formato SiOQ v0.9.3.
- Pruebas de compatibilidad de runtime: permite comprobar que la rama `sioq` de TensorFold carga correctamente pesos con target `sm70` antes de migrar a producción con el repositorio canónico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 1.0 GB, lo que da una cota inferior aproximada del espacio en disco de los pesos cuantizados, pero no se especifica el consumo en VRAM ni el overhead del runtime.
- GPU recomendadas: la etiqueta `sm70` sugiere compatibilidad con GPU de arquitectura Volta (por ejemplo, V100). No se confirma soporte para Ampere (A100), Hopper (H100) ni Ada (RTX 4090) en la documentación.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime `gilby/TensorFold` (rama `sioq`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento, tamaño de parámetros ni contexto que permitan comparar este paquete con alternativas de la misma categoría (otras cuantizaciones del mismo modelo base, como GGUF o AWQ, o modelos de tamaño equivalente). La única comparación documentada es con el propio repositorio canónico `OpenSiOQ/Inkling-2-Mini`, que contiene la misma información bajo el contenedor universal.

## Limitaciones y advertencias

- Repositorio trasladado: la model card indica que el contenido se ha movido a `OpenSiOQ/Inkling-2-Mini` (subcarpeta `DFlash2-L0/`). Este repositorio puede quedar obsoleto o sin mantenimiento.
- Dependencia de un runtime específico: los pesos están en formato SiOQ y requieren la librería `tensorfold` en la rama `sioq`; no son directamente cargables con `transformers`, `llama.cpp` ni `vLLM`.
- Target de hardware restringido: la etiqueta `sm70` apunta a un ABI de hardware concreto; no hay garantía de funcionamiento en GPU más modernas sin reconversión.
- Ausencia total de documentación técnica: no se especifican arquitectura, parámetros, contexto, idiomas ni datos de entrenamiento, lo que impide evaluar sesgos, riesgo de alucinación o idoneidad para producción.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo base `incoai/Inkling-2-Mini-DFlash2` debería verificarse por si impone condiciones adicionales no reflejadas aquí.
- Sin métricas de calidad: no hay benchmarks que permitan estimar la degradación introducida por la cuantización SiOQ L0 respecto al modelo base.
- Bajo nivel de adopción: 46 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unigilby/Inkling-2-Mini-DFlash2-SiOQ-L0-sm70
- Repositorio canónico (destino del traslado): https://huggingface.co/OpenSiOQ/Inkling-2-Mini
- Organización OpenSiOQ: https://huggingface.co/OpenSiOQ
- Modelo base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
