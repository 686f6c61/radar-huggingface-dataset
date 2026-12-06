# Project-Ikusei/Tane-MAIA-Gemma-4-9B-A3B-PLE-QAT

## Resumen

Tane-MAIA-Gemma-4-9B-A3B-PLE-QAT es un modelo multimodal de tipo image-text-to-text desarrollado por Project Ikusei, un proyecto que construye una familia de modelos de lenguaje basados en Mezcla de Expertos (MoE) de grano fino mediante *sparse upcycling* a partir de la familia Gemma 4 de Google. El modelo parte de `google/gemma-4-E2B-it` y de un derivado propio (`Tane-Heretic-Gemma-4-E2B`) al que se le ha aplicado una ablación ortogonalizada de la dirección de rechazo (denominada "Heretic"). El resultado es un modelo de 9,07 mil millones de parámetros totales con 2,67 mil millones activos por token, pensado para asistencia personal multimodal, gestión de tareas, *tool calling* y flujos agénticos.

La propuesta técnica combina tres innovaciones: un *upcycling* del backbone denso original en un MoE de grano fino (1 experto compartido de ancho completo más 32 expertos enrutados de 1/8 del ancho del FFN), cabezas de Predicción Multi-Token (MTP) y un proceso de *Quantization-Aware Training* (QAT) orientado a formatos de 4 bits. El entrenamiento se realizó sobre 60 millones de tokens del dataset propio MAIA-Mix v1.0, seguido de 15 millones de tokens de QAT y una pasada de verificación de 10 millones.

Es relevante porque demuestra un patrón de bajo coste para convertir un modelo denso pequeño (Gemma 4 E2B) en un MoE disperso con latencia de inferencia propia de un modelo de ~2,7B de parámetros activos, manteniendo capacidades multimodales (visión y audio según las etiquetas) y añadiendo MTP para decodificación especulativa. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo declara únicamente inglés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino con *sparse upcycling* sobre Gemma 4 E2B, cabezas MTP, multimodal (visión y audio según etiquetas) |
| Parametros totales | 9,07B |
| Parametros activos | 2,67B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT para 4 bits: Q4_K_M, AWQ, EXL2 (según model card) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); no se confirman otros formatos publicados |

## Arquitectura y entrenamiento

El modelo parte del backbone denso de `google/gemma-4-E2B-it`, que se conserva intacto como un único experto compartido de ancho completo. Sobre él se añaden 32 expertos enrutados de grano fino, cada uno con 1/8 del ancho del FFN original, y un enrutador que selecciona los expertos por token. A esta estructura se le incorporan cabezas de Predicción Multi-Token (MTP), que permiten predecir varios tokens futuros por paso y habilitan técnicas de decodificación especulativa. El pipeline consta de cuatro fases: (1) ablación ortogonalizada de la dirección de rechazo sobre Gemma 4 E2B para producir el rootstock `Tane-Heretic-Gemma-4-E2B`; (2) *upcycling* a MoE e integración de MTP; (3) entrenamiento de enrutador, expertos y cabezas MTP sobre 60 millones de tokens multi-fuente del dataset `Project-Ikusei-MAIA-Mix` v1.0; y (4) QAT de 4 bits con 15 millones de tokens más una pasada de verificación de 10 millones de tokens.

No se especifican en la información disponible el número total de tokens de preentrenamiento del modelo base, la composición detallada del dataset MAIA-Mix, ni si se aplicaron fases de RLHF o DPO adicionales. La innovación principal es la combinación de *upcycling* disperso de bajo coste (solo 60M tokens de entrenamiento de dominio) con MTP y QAT, lo que reduce el coste de adaptación frente a entrenar un MoE desde cero.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Procesamiento multimodal image-text-to-text: razonamiento sobre capturas de pantalla de interfaz y entradas visuales.
- Capacidades de audio declaradas en las etiquetas del modelo (no se detalla su alcance en la model card).
- *Tool calling* y orquestación de herramientas en JSON para flujos agénticos.
- Ejecución de tareas multi-paso y gestión de agenda.
- Predicción Multi-Token (MTP) para decodificación especulativa y mayor throughput.
- Comportamiento "abliterated"/"heretic": se eliminan respuestas de rechazo del modelo base.
- No se documentan capacidades de código, matemáticas ni *thinking mode* de forma explícita.

## Casos de uso

- Asistente personal agéntico: el modelo está ajustado para orquestar herramientas en JSON y ejecutar tareas multi-paso (agendar, recordar, consultar), con latencia reducida gracias a sus 2,67B parámetros activos.
- Automatización de tareas de escritorio: al aceptar entradas de capturas de pantalla, puede interpretar la UI y proponer acciones, adecuado para asistentes de productividad.
- Gestión de agenda y recordatorios: su orientación a *daily task management* lo hace apropiado para integrarse en aplicaciones de calendario y correo con *function calling*.
- Compañero conversacional multimodal: razonamiento contextual sobre texto e imágenes en conversaciones multi-turno de asistencia personal.
- Despliegue en hardware de consumo: gracias al QAT de 4 bits (Q4_K_M, AWQ, EXL2) y a los 2,67B activos, puede ejecutarse en GPUs de gama consumer para prototipos de asistentes locales.
- Servicio de inferencia de bajo coste: el patrón MoE disperso permite servir el modelo con throughput alto por token activo en entornos con presupuesto de VRAM limitado.
- Investigación sobre *upcycling* y MTP: sirve como referencia reproducible para estudiar la conversión de modelos densos en MoE y la decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamaño, 9,07B parámetros totales en 4 bits requieren del orden de 5-6 GB de pesos, más overhead de contexto y del codificador multimodal; en FP16 serían ~18 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 4090 (24 GB) en 4 bits y en A100/H100 para FP16 o mayor concurrencia.
- GPU de consumo: probable en 4 bits en tarjetas con 8-12 GB o más, si bien el dato no está confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); los formatos Q4_K_M, AWQ y EXL2 sugieren compatibilidad con llama.cpp, vLLM y ExLlamaV2, aunque no se confirma en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tane-MAIA-Gemma-4-9B-A3B-PLE-QAT | 9,07B / 2,67B | no disponible | Apache 2.0 | MoE upcycled desde Gemma 4 E2B, MTP, multimodal, QAT 4 bits |
| google/gemma-4-E2B-it | no disponible en la información | no disponible | Gemma (términos propios) | Modelo base denso original |
| Project-Ikusei/Tane-Heretic-Gemma-4-E2B | no disponible | no disponible | no disponible | Rootstock intermedio con ablación de rechazo |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La ablación de la dirección de rechazo ("abliterated"/"heretic") elimina respuestas de rechazo del modelo base, lo que puede aumentar el riesgo de generar contenido inapropiado o dañino sin salvaguardas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Entrenamiento de dominio limitado a 60M tokens, lo que puede implicar una especialización estrecha y pérdida de capacidades generales respecto al base.
- No se especifican la longitud de contexto ni los idiomas más allá del inglés, lo que limita su uso en escenarios multilingües o de contexto largo.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4, cuyos términos de uso podrían imponer condiciones adicionales; conviene revisarlos antes de un uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria ni reportes de producción.
- No hay benchmarks publicados que respalden las afirmaciones de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Ikusei/Tane-MAIA-Gemma-4-9B-A3B-PLE-QAT
- Hub del proyecto: https://huggingface.co/Project-Ikusei
- Dataset MAIA-Mix v1.0: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-MAIA-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Tane-Heretic-Gemma-4-E2B
- Modelo base upstream: https://huggingface.co/google/gemma-4-E2B-it
