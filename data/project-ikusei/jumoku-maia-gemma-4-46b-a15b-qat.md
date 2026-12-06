# Project-Ikusei/Jumoku-MAIA-Gemma-4-46B-A15B-QAT

## Resumen
Jumoku-MAIA-Gemma-4-46B-A15B-QAT es un modelo multimodal de tipo image-text-to-text desarrollado por Project Ikusei, un proyecto independiente que construye una familia de modelos derivados de Google Gemma 4. El modelo parte de `google/gemma-4-12B-it`, al que se le aplica una ablación ortogonalizada de la dirección de rechazo (denominada Heretic) y posteriormente un proceso de sparse upcycling a una arquitectura Mixture-of-Experts (MoE) de grano fino, con 45,93B parámetros totales y 15,14B activos, más cabezas de Multi-Token Prediction (MTP).

El objetivo declarado es un asistente personal multimodal y agéntico: ejecución de tareas multi-paso, gestión de agenda, orquestación de herramientas vía JSON y razonamiento contextual sobre texto, capturas de pantalla de interfaz y otras entradas visuales. La eficiencia proviene de activar solo una fracción de los parámetros por token, lo que reduce la latencia frente a un modelo denso de tamaño equivalente.

El modelo incorpora además Quantization-Aware Training (QAT) para formatos de 4 bits (Q4_K_M, AWQ, EXL2), lo que lo hace relevante para despliegue en hardware con memoria limitada. Se publica bajo licencia Apache 2.0, aunque solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino con sparse upcycling desde Gemma 4 12B denso; 1 experto compartido full-width + 32 expertos enrutados (1/8 del ancho FFN); cabezas MTP |
| Parametros totales | 45,93B |
| Parametros activos | 15,14B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT para 4 bits: Q4_K_M, AWQ, EXL2 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); no se confirma GGUF en la información disponible |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | google/gemma-4-12B-it; Project-Ikusei/Jumoku-Heretic-Gemma-4-12B |
| Dataset de entrenamiento | Project-Ikusei/Project-Ikusei-MAIA-Mix (v1.0) |

## Arquitectura y entrenamiento
La arquitectura parte del backbone denso de Gemma 4 12B, que se conserva intacto como un único experto compartido de ancho completo. Sobre él se añaden 32 expertos enrutados de grano fino, cada uno con 1/8 del ancho FFN, y se integran cabezas de Multi-Token Prediction (MTP) que permiten predecir varios tokens por paso. El pipeline de "cultivation" consta de cuatro fases: (1) ablación ortogonalizada de la dirección de rechazo sobre Gemma 4 12B para producir el rootstock Heretic; (2) sparse upcycling a MoE e integración de MTP; (3) entrenamiento del router, expertos y cabezas MTP sobre 60 millones de tokens de datos intercalados multi-fuente del dataset MAIA-Mix v1.0; (4) QAT de 4 bits con 15 millones de tokens más una pasada de verificación de 10 millones de tokens.

La innovación principal es la combinación de upcycling disperso (convertir un modelo denso en MoE preservando el conocimiento del backbone como experto compartido) con MTP y QAT. No se detalla en la información disponible la composición exacta del dataset MAIA-Mix, ni si se emplearon técnicas de RLHF o DPO, ni el número total de tokens de preentrenamiento originales del modelo base.

## Capacidades
- Generación de texto y razonamiento general en inglés.
- Procesamiento multimodal image-text-to-text: razonamiento sobre capturas de pantalla de interfaz y otras entradas visuales.
- Orquestación de herramientas (tool calling / function calling) con salida estructurada en JSON.
- Ejecución de tareas agénticas multi-paso y gestión de agenda.
- Multi-Token Prediction (MTP) para acelerar la decodificación.
- Modelo "abliterated" / Heretic: se elimina la dirección de rechazo, por lo que no aplica rechazos estándar de seguridad.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se mencionan capacidades de audio ni modo "thinking" explícito.

## Casos de uso
- Asistente personal agéntico: el modelo puede planificar y ejecutar tareas multi-paso (agendar, recordar, orquestar APIs) gracias a su soporte de tool calling en JSON y a las cabezas MTP para respuestas más rápidas.
- Automatización de operaciones sobre interfaces: al ser image-text-to-text, puede interpretar capturas de pantalla de UI y decidir la siguiente acción, útil en agentes de navegación o RPA.
- Orquestación de herramientas en pipelines de desarrollo: su salida JSON estructurada permite integrarlo como planificador que invoca funciones externas en flujos de CI/CD o backoffice.
- Asistencia multimodal en escritorio: razonamiento contextual sobre texto e imágenes para tareas de productividad diaria (resumir pantallas, extraer datos de formularios visuales).
- Despliegue en hardware con memoria limitada: gracias al QAT de 4 bits (Q4_K_M, AWQ, EXL2) y a sus 15,14B parámetros activos, puede servirse en GPUs de consumo o en nodos con VRAM moderada para prototipos de asistentes.
- Investigación sobre MoE y upcycling: sirve como base para estudiar enrutamiento de expertos, MTP y efectos de la ablación de rechazo en modelos derivados de Gemma.
- Chat de dominio general en inglés con baja latencia: la activación parcial de parámetros reduce el coste por token frente a un denso de 46B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con QAT de 4 bits, el peso ronda los ~23-25 GB (45,93B parámetros a ~4 bits), más overhead de contexto y KV cache; en precisión completa (BF16) requeriría ~92 GB.
- GPU recomendadas: para 4 bits, una RTX 4090 (24 GB) puede quedar al límite y probablemente requiera offloading parcial; A100 40/80 GB, H100 o L40S son opciones holgadas para servir el modelo.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más con cuantización 4 bits y posible offloading; en 16 GB no es viable sin offloading agresivo a CPU.
- Opciones de despliegue: transformers (librería declarada); para los formatos QAT indicados (Q4_K_M, AWQ, EXL2) se presupone compatibilidad con llama.cpp/Ollama (Q4_K_M), vLLM/TGI (AWQ) y ExLlamaV2 (EXL2), aunque no se confirma explícitamente en la información disponible.
- Latencia y throughput: no disponibles; el uso de MTP y de 15,14B parámetros activos sugiere latencia inferior a un denso de 46B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Jumoku-MAIA-Gemma-4-46B-A15B-QAT | 45,93B / 15,14B | no disponible | Apache 2.0 | Sí (image-text-to-text) | MoE upcycled, MTP, QAT 4 bits, abliterated |
| google/gemma-4-12B-it (base) | 12B denso | no disponible | Gemma (no Apache) | Sí | Modelo denso de referencia; menor capacidad total pero sin ablación de rechazo |
| Project-Ikusei/Jumoku-Heretic-Gemma-4-12B | 12B denso | no disponible | Apache 2.0 | Sí | Rootstock intermedio, sin upcycling MoE |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Modelo abliterated/Heretic: se ha eliminado la dirección de rechazo, por lo que puede generar contenido que otros modelos rechazarían; no es adecuado para despliegues sin filtros de seguridad externos.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de fiabilidad.
- Entrenamiento de dominio y QAT con volúmenes relativamente pequeños (60M + 15M + 10M tokens), lo que puede limitar la generalización frente al modelo base.
- Longitud de contexto no documentada; planificar el despliegue sin asumir ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4, cuyos términos de uso podrían imponer restricciones adicionales; conviene revisar la licencia upstream antes de uso comercial.
- Sin benchmarks publicados ni descargas/likes, lo que indica un modelo muy reciente y sin validación comunitaria.
- No se confirma disponibilidad de pesos en GGUF ni de recetas de despliegue verificadas.

## Enlaces
- Hugging Face: https://huggingface.co/Project-Ikusei/Jumoku-MAIA-Gemma-4-46B-A15B-QAT
- Hub del proyecto: https://huggingface.co/Project-Ikusei
- Dataset MAIA-Mix: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-MAIA-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Jumoku-Heretic-Gemma-4-12B
- Modelo base upstream: https://huggingface.co/google/gemma-4-12B-it
