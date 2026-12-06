# Qntology/embeddinggemma-2-distill-heads

## Resumen

`Qntology/embeddinggemma-2-distill-heads` es un conjunto de cabezas (heads) de destilación y pesos de operador de Koopman destilados a partir de `google/embeddinggemma-2`, publicado por el usuario Qntology bajo licencia Apache 2.0. No se trata de un modelo de lenguaje completo, sino de un paquete de artefactos auxiliares que se montan sobre el modelo base de embeddings de Google para tareas específicas de procesamiento de representaciones.

El repositorio contiene tres cabezas neuronales (una cabeza densa de parcheo, una cabeza de evaluación de navegación y un codificador de estado hacia Koopman) más un operador dinámico bilineal en formato `.kpm2`. Todo el material está destilado en precisión F32 (sin tensores F16) y verificado con paridad numérica entre implementaciones en Rust (Candle) y Python.

El interés actual reside en su carácter experimental: combina técnicas de destilación con arquitecturas de espacio de estados (operadores de Koopman) y herramientas de serialización propias (`flashmask-3`, `vha`, `kpm2`), lo que lo hace relevante para investigadores que trabajen en representaciones dinámicas sobre embeddings, no para uso directo como modelo generativo. El tamaño total del repositorio es de 0,0 GB, lo que sugiere que los pesos son ligeros o que los ficheros no están efectivamente alojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de destilación sobre modelo base de embeddings (GemmaDensePatchHead, PdEvalNavHead, ReflexGmoHead) + operador de Koopman bilineal |
| Parametros totales | 5.913.600 (dense patch head) + 4.328.960 (nav head) + 197.376 (reflex gmo head) = 10.439.936 en total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 exclusivamente (la model card indica "zero F16 tensors") |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`.safetensors`) y `.kpm2` (operador Koopman propietario) |

## Arquitectura y entrenamiento

El paquete se compone de tres cabezas independientes que se montan sobre las representaciones del modelo base `google/embeddinggemma-2` (commit `f9972ac22e696a105c482202646979e33e4b5a1e`). La `GemmaDensePatchHead` implementa una convolución parcial enmascarada DWConv3x3 combinada con una agregación VHA MAP y un MLP de tipo Option-B, con dimensión de entrada y salida de 768, 4 cabezas de atención de dimensión 192 y un MLP oculto de 2304. La `PdEvalNavHead` es una cabeza de evaluación de navegación de 4 niveles con absorción VHA, dimensión 768 y capa oculta de 2816. La `ReflexGmoHead` es un codificador MLP de 3 capas que proyecta un estado de tallo (stem) de dimensión 128 a un estado Koopman de 256 dimensiones.

El componente dinámico es el operador `koopman_dyn.kpm2`, un operador bilineal restringido con `state_dim=256`, `control_dim=8` y restricción de estabilidad `sigma_max(A) <= 0.999`. La destilación se realizó con semilla de desarrollo `20260501` y se verificó la paridad entre Rust (Candle) y Python mediante el ejemplo `verify_heads`, obteniendo errores máximos del orden de 1e-7 en coseno y error absoluto. No se especifican datos de entrenamiento, número de tokens ni composición del dataset.

## Capacidades

- Extracción de representaciones densas de parche sobre embeddings del modelo base (cabeza `GemmaDensePatchHead`).
- Evaluación de navegación en 4 niveles con absorción VHA (cabeza `PdEvalNavHead`).
- Codificación de estados hacia un espacio latente de Koopman de 256 dimensiones (cabeza `ReflexGmoHead`).
- Modelado de dinámica bilineal con control de 8 dimensiones y garantía de estabilidad espectral (operador `koopman_dyn.kpm2`).
- Verificación de paridad numérica Rust/Python mediante Candle.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo ni visión en la información disponible.

## Casos de uso

- Investigación en representaciones dinámicas: el operador de Koopman permite modelar la evolución de estados latentes sobre embeddings, útil para estudiar dinámicas en espacios de representación.
- Análisis de navegación en entornos simulados: la `PdEvalNavHead` está diseñada para evaluar políticas de navegación en 4 niveles, aplicable a robótica o agentes simulados.
- Extracción de características densas por parche: la `GemmaDensePatchHead` permite obtener representaciones locales de 768 dimensiones sobre las que construir clasificadores downstream.
- Sistemas de control con garantías de estabilidad: el operador bilineal con `sigma_max(A) <= 0.999` es adecuado para control predictivo donde se requiera estabilidad espectral.
- Reproducibilidad entre lenguajes: la verificación Rust/Python con Candle facilita portar pipelines de inferencia a producción en Rust sin pérdida numérica.
- Prototipado de cabezas de destilación: sirve como plantilla para destilar cabezas adicionales sobre `embeddinggemma-2` con formato safetensors y checksums SHA-256 en `manifest.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la verificación de paridad numérica Rust/Python:

| Componente | Métrica | Valor |
|---|---|---|
| GemmaDensePatchHead | cos_pool / err_pool | 1.0000000 / 5.96e-8 |
| GemmaDensePatchHead | cos_patch / err_patch | 1.0000000 / 1.34e-7 |
| PdEvalNavHead | cos / err | 1.0000000 / 2.51e-8 |
| ReflexGmoHead + KPM2 | cos_z / cos_zn / err_zn | 1.0000000 / 1.0000000 / 1.42e-7 |

## Requisitos de hardware

- VRAM estimada: al tratarse de ~10,4 M de parámetros en F32, el peso total ronda los 42 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en CPU.
- Opciones de despliegue: inferencia vía Candle (Rust) según la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qntology/embeddinggemma-2-distill-heads | ~10,4 M (cabezas) | no disponible | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otras cabezas de destilación sobre Gemma | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas equivalentes de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde a prompts; solo proporciona cabezas y pesos auxiliares.
- El repositorio tiene tamaño 0,0 GB y 0 descargas, lo que sugiere que los artefactos podrían no estar efectivamente alojados o son meramente referenciales.
- No se documentan idiomas soportados ni sesgos conocidos.
- El formato `.kpm2` es propietario y no estándar; requiere herramientas específicas para su carga.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/embeddinggemma-2` puede tener sus propias restricciones que deben verificarse por separado.
- Sin datos de benchmarks de tarea, no es posible evaluar su rendimiento real frente a alternativas.
- Riesgo de alucinación no aplicable (no genera texto), pero sí riesgo de sobreajuste a la semilla de desarrollo `20260501` en los pesos destilados.

## Enlaces

- Hugging Face: https://huggingface.co/Qntology/embeddinggemma-2-distill-heads
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Commit del modelo base: `f9972ac22e696a105c482202646979e33e4b5a1e`
- Repositorio Candle: https://github.com/huggingface/candle (referenciado por la herramienta de verificación)
