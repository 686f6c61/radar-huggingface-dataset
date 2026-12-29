# stdlogits/drowse-web-olmicro-810m-base

## Resumen

`stdlogits/drowse-web-olmicro-810m-base` es un artefacto de modelo de lenguaje de tipo "raw completion" (base, sin ajuste instruccional) derivado de `allenai/olmicro-810m-base`, publicado por el usuario `stdlogits` para la aplicación drowse.ai. Su propósito no es el despliegue servidor convencional, sino la ejecución local en el navegador mediante WebGPU (motor `melatonin`), con capacidad de inspección y "steering" de las representaciones internas mientras genera texto (interpretability).

El repositorio contiene los pesos cuantizados a 4 bits, el tokenizador y el denominado "core geometry pack" (estadísticas neutras y variedades/concept manifolds por defecto para cada contexto). Los instrumentos de interpretabilidad (R lens y S lens) se distribuyen en un repositorio separado: `stdlogits/drowse-web-olmicro-810m-base-instruments`. El modelo base tiene 810 millones de parámetros y soporta ventanas de contexto de 2048 y 4096 tokens.

Es relevante ahora porque demuestra un patrón de distribución de modelos pequeños pensados para inferencia on-device en el navegador con cuantización GPTQ de 4 bits y metadatos de reproducibilidad (digests SHA-256), orientado a experimentación en interpretabilidad y no a producción como chatbot. Se publica con licencia compuesta (`mixed-artifact-licenses`), aplicada por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base derivado de allenai/olmicro-810m-base; la model card menciona proyecciones DeltaNet `a_proj` y `b_proj`) |
| Parametros totales | 810M (según el identificador y el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | `q4f32_1`: pesos en 4 bits con cómputo en float32; GPTQ en grupos de 32 con una escala float16 por grupo; `a_proj` y `b_proj` de DeltaNet permanecen en float16 |
| Idiomas soportados | No disponible |
| Licencia | `mixed-artifact-licenses` (licencia "other", aplicada por componente; ver LICENSES.md) |
| Formato de pesos | Artefactos para runtime de navegador (repo de 0,5 GB); formatos concretos de fichero no detallados |

## Arquitectura y entrenamiento

La información disponible es limitada. El repositorio es una derivación cuantizada de `allenai/olmicro-810m-base` (revisión `20b0f7e2f60945e1c301a59587f093e934395854` del modelo original), y la model card indica explícitamente la relación `base_model_relation: quantized`. La conversión se realiza con GPTQ a 4 bits en grupos de 32 con escala float16 por grupo, dejando en float16 las proyecciones `a_proj` y `b_proj` de DeltaNet. El cómputo se realiza en float32 (`q4f32_1`).

No se aportan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (se trata de un modelo base de completado, no de un modelo ajustado por instrucciones). La innovación destacable no está en el entrenamiento, sino en el empaquetado: los pesos se acompañan de un "core geometry pack" con estadísticas neutras y variedades de conceptos por defecto para cada contexto, que permite al motor `melatonin` leer y dirigir (steer) las activaciones internas durante la generación en el navegador. Ese pack se ajusta mediante `webui/scripts/build-hosted-whitener.mjs` y se documenta con digests en `hosted-pack-artifacts.json`. Las lentes de interpretabilidad (R lens y S lens) viven en un repositorio aparte.

## Capacidades

- Generación de texto en modalidad de completado ("raw completion"), sin plantilla de chat ni ajuste instruccional.
- Inspección y "steering" de representaciones internas durante la generación, orientado a interpretabilidad.
- Ejecución on-device en el navegador a través de WebGPU con el motor `melatonin`.
- Soporte de dos ventanas de contexto distintas (2048 y 4096 tokens).
- Soporte de cuantización GPTQ de 4 bits con cómputo en float32 para reducir huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles (los idiomas no se especifican).

## Casos de uso

- Experimentación en interpretabilidad en el navegador: cargar los pesos y el "core geometry pack" en drowse.ai para leer y dirigir activaciones internas mientras el modelo genera, sin necesidad de infraestructura GPU en servidor.
- Educación y demostraciones de mecánica interna de modelos: usar las variedades de conceptos por defecto y las lentes (R lens, S lens) para mostrar cómo se representan conceptos en un modelo de 810M con contexto de 2048/4096 tokens.
- Prototipado rápido de prompts de completado: al ser un modelo base, sirve para probar finalizaciones de texto y estudiar sensibilidad al prompt con un coste de cómputo bajo.
- Aplicaciones de privacidad por diseño: la inferencia ocurre íntegramente en el dispositivo vía WebGPU, de modo que el texto del usuario no sale del navegador; útil para demos con datos sensibles a nivel de prototipo.
- Investigación sobre cuantización GPTQ en modelos pequeños: el repositorio documenta el proceso de conversión (`convert_q4_artifacts.py`) con grupos de 32 y escalas float16, lo que permite reproducir y comparar efectos de cuantización en un modelo de 810M.
- Auditoría de reproducibilidad de artefactos: los ficheros se acompañan de digests SHA-256 y el catálogo fija revisiones inmutables, útil para verificar integridad en pipelines de distribución de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado a 4 bits con 810M de parámetros, la huella de pesos es del orden de 0,4-0,5 GB (el repositorio ocupa 0,5 GB), más las proyecciones DeltaNet en float16 y el pack de geometría; el consumo total de memoria depende del navegador y del runtime WebGPU, no de VRAM de GPU dedicada.
- GPU recomendadas: cualquier GPU con soporte WebGPU; no se indican modelos concretos (A100, H100, RTX 4090 u otros) en la información disponible.
- Cabe en GPU de consumo: sí, presumiblemente, por el tamaño del artefacto (0,5 GB), aunque la ejecución prevista es en el navegador vía WebGPU y no se documentan GPUs concretas probadas.
- Opciones de despliegue: el runtime previsto es el motor WebGPU `melatonin` a través de drowse.ai; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se ofrecen datos de rendimiento ni de modelos comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| stdlogits/drowse-web-olmicro-810m-base | 810M | 2048 / 4096 | mixed-artifact-licenses | HF + drowse.ai (WebGPU) |
| allenai/olmicro-810m-base (modelo fuente) | 810M | no disponible | no disponible | HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base de completado: no está ajustado para instrucciones ni para chat, por lo que no debe esperarse comportamiento de asistente.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; al ser un modelo base pequeño (810M), la generación puede ser incoherente o factualmente poco fiable.
- Limitaciones de contexto e idioma: contexto máximo de 4096 tokens; idiomas soportados no especificados.
- Licencia: `mixed-artifact-licenses` (licencia "other"), aplicada por componente; es necesario revisar `LICENSES.md` antes de cualquier uso comercial o redistribución.
- Producción: el modelo está pensado como artefacto de navegador instalado mediante drowse.ai, con verificación de SHA-256 y revisión inmutable; no se documentan garantías de servicio, latencia ni estabilidad para despliegue en servidor.
- Los instrumentos de interpretabilidad (R lens y S lens) están en un repositorio separado, por lo que funcionalidades de inspección dependen de descargar también ese repositorio.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base-instruments
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base/tree/20b0f7e2f60945e1c301a59587f093e934395854
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base/blob/main/LICENSES.md
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Aplicación drowse.ai (repositorio): https://github.com/stdlogits/drowse.ai
- Sitio drowse.ai: https://drowse.ai
