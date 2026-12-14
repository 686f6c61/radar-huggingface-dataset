# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16 es una compilación cuantizada y optimizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Youssofal bajo el paraguas de MTPLX, una aplicación y CLI para macOS con motor Metal propio. El modelo base es un Mixture-of-Experts híbrido de Qwen con 35 mil millones de parámetros totales y 3 mil millones activos por token, pensado para código, razonamiento e imágenes, con una ventana de contexto de 1 millón de tokens, una tabla de memoria n-gram de 20B y una cabeza de borrador especulativo integrada.

Esta variante concreta está diseñada para Macs con Apple Silicon M1 y M2, cuyas GPU carecen de unidades de cómputo BF16 en hardware. Por ello almacena todas las escalas de punto flotante, hiperconexiones, normas y la torre de visión completa en FP16 nativo, manteniendo los pesos enteros de 8 bits idénticos a los del build BF16 de referencia. El resultado son 39,40 GB de pesos (52,20 GB de descarga total con la tabla n-gram de 4 bits de 12,80 GB) y una divergencia KL de 0,0211 en la prueba de 12K frente al BF16 original, con un 95,2 % de coincidencia Top-1.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de despliegue local en Apple Silicon: cuantización 8-bit con escalas FP16, decodificación especulativa sin pérdida (DFlash2) y una cadena de herramientas orientada a asistentes de código como Claude Code, Codex u OpenCode. No es un modelo nuevo, sino un artefacto de distribución optimizado para un hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Qwen4) con atención dispersa Qwen Sparse Attention y capas Gated DeltaNet; incluye cabeza de borrador MTP de 2B |
| Parametros totales | 35B (según el nombre del modelo; el recuento de parámetros del repo no está verificado) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Cuerpo y cabeza especulativa en 8-bit afín (group size 64, escalas FP16); pesos estructurales y torre de visión en FP16 nativo; tabla n-gram de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts híbrida: 40 capas con 256 expertos enrutados por capa más 40 MLP de experto compartido, combinando proyecciones de atención dispersa Qwen Sparse Attention con capas de atención lineal Gated DeltaNet. Incorpora además una tabla de memoria n-gram de 20B parámetros y una cabeza de predicción multi-token (MTP) de 2B que actúa como borrador especulativo integrado. La ventana de contexto alcanza 1 millón de tokens.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí documenta el autor es el proceso de cuantización y optimización: todos los 256 expertos enrutados de las 40 capas, los 40 MLP compartidos, las proyecciones de atención y DeltaNet, las puertas del router, los embeddings, el `lm_head` y la cabeza MTP de 2B se cuantizan a 8-bit afín con escalas FP16; los pesos estructurales de hiperconexión, las capas RMSNorm, los parámetros de recurrencia de atención lineal y la torre de visión (0,89 GB) se mantienen en FP16 nativo sin tensores BF16 residuales.

La innovación destacable es la decodificación especulativa DFlash2, activada por defecto en M1 y M2 con 36 GB o más de memoria unificada: un borrador de bloques a anchura de verificación M=4 ejecutado en Metal con aceptación por ratio de probabilidad exacto, lo que preserva la distribución del modelo a cualquier temperatura. El autor reporta métricas de fidelidad medias a través del stack de servicio real frente al BF16 sin cuantizar: 0,0211 de KL en 12K (95,2 % Top-1), 0,0218 en modo S (95,0 %) y 0,0094/0,0100 de KL en 40 chats de código reales.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1 millón de tokens.
- Generación y edición de código, con soporte para sesiones de agente largas (hasta 64K tokens documentados en las pruebas del autor).
- Visión imagen-texto: pipeline `image-text-to-text` con torre de visión completa en FP16 (0,89 GB).
- Razonamiento matemático y tareas de lógica (heredado del modelo base; sin benchmarks publicados en esta ficha).
- Decodificación especulativa multi-token (MTP) integrada, con borrador DFlash2 sin pérdida de distribución.
- Integración con arneses de agente de código: Claude Code, Codex, OpenCode, Pi y Hermes aparecen en las etiquetas del repo.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede ejecutarse dentro de Claude Code, Codex u OpenCode en un MacBook Pro o Mac Studio con M1/M2 y 64 GB o más, gestionando sesiones multi-turno de hasta 64K tokens sin enviar código a la nube.
- Refactorización de repositorios grandes: gracias a la ventana de 1M tokens y a la tabla de memoria n-gram, puede cargar fragmentos extensos de un proyecto y mantener coherencia entre archivos en una sola pasada.
- Análisis de capturas y diagramas: la torre de visión en FP16 permite extraer texto de imágenes, interpretar diagramas de arquitectura o revisar interfaces a partir de capturas, todo en local.
- Automatización de tareas de desarrollo en CI/CD: con tool calling y modo agente, puede encadenar pasos de lectura de repositorio, edición y verificación dentro de pipelines internos, siempre que el hardware sea Apple Silicon.
- Prototipado de asistentes conversacionales con contexto largo: útil para procesar documentación técnica extensa, contratos o manuales en una sola sesión sin truncar.
- Investigación en cuantización y decodificación especulativa: el paquete incluye métricas de divergencia KL y Top-1 frente al BF16 original, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de la cuantización 8-bit con escalas FP16.
- Despliegue de agentes de razonamiento multi-paso en estaciones de trabajo Mac: la combinación de MTP y DFlash2 reduce la latencia de decodificación (hasta 250,6 tok/s en M5 Ultra según el autor) manteniendo la distribución del modelo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización y velocidad, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles.

| Métrica | Valor |
|---|---|
| KL 12K (frente a BF16 upstream) | 0,0211 (FP16) / 0,0213 (BF16) |
| Top-1 match 12K | 95,2 % |
| KL 12K modo S | 0,0218 (95,0 %) |
| KL 40 chats de código (Lossless / S-Mode) | 0,0094 / 0,0100 |
| KL 12,8K trazas de contexto largo hasta 64K | 0,0242 / 0,0245 |
| Decodificación M5 Max (Default / S-Mode) | 115,8 / 122,2 tok/s |
| Decodificación M5 Ultra (Default / S-Mode) | 250,6 / 231,4 tok/s |
| Prefill 4K M5 Max (TTFT) | 5.679 tok/s (0,71 s) |
| Prefill 4K M5 Ultra (TTFT) | 7.516 tok/s (0,63 s) |
| Código 4K M5 Ultra | 210,7 tok/s (Default) / 225,5 tok/s (S-Mode) |

Las cifras de velocidad se midieron en M5 Max y M5 Ultra; el autor indica que en M1 y M2 escalan con el ancho de banda de memoria y el número de núcleos GPU de cada chip, sin publicar valores concretos para esas generaciones.

## Requisitos de hardware

- Memoria unificada: 64 GB, 96 GB, 128 GB o 192 GB en Apple Silicon M1 y M2 (el autor indica este rango como objetivo del pack).
- Pesos: 39,40 GB; descarga total 52,20 GB incluyendo la tabla n-gram de 4 bits de 12,80 GB.
- GPU: exclusivamente Apple Silicon M1 y M2 (M1, M1 Max, M1 Ultra, M2, M2 Max, M2 Ultra). Para M3, M4 o M5 el autor recomienda el build BF16 hermano.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 64 GB o superior; no está pensado para GPU NVIDIA ni AMD.
- Despliegue: aplicación y CLI MTPLX 3.0 con motor Metal V3; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 115,8 tok/s de decodificación en M5 Max y 250,6 tok/s en M5 Ultra (Default); TTFT de 0,63–0,73 s para prefill de 4K. En M1/M2 no se publican cifras.
- DFlash2 requiere 36 GB o más de memoria unificada para activarse automáticamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16 (este) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face, solo Apple Silicon M1/M2 | 8-bit con escalas FP16, visión FP16, DFlash2 |
| Qwen4-35B-A3B-MTPLX-Optimized-Quality (BF16) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face, Apple Silicon M3/M4/M5 | Mismo cuerpo 8-bit, pesos estructurales en BF16 |
| Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face, Apple Silicon M1/M2 | Prioriza velocidad y RAM libre sobre fidelidad |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | Referencia BF16 sin cuantizar, 113,65 GB |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- Exclusividad de hardware: el pack está diseñado para Apple Silicon M1 y M2; en M3, M4 o M5 el autor recomienda el build BF16. No es ejecutable en GPU NVIDIA, AMD ni en CPU convencional mediante los runners habituales.
- Requisito de memoria elevado: 64 GB de memoria unificada como mínimo; en configuraciones de 36–64 GB la tabla n-gram y el contexto largo pueden comprometer el espacio disponible.
- Idiomas soportados: no documentados en la información disponible; no se puede garantizar cobertura multilingüe más allá de lo que herede el modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad para este pack.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Fidelidad de cuantización: aunque la KL reportada es baja (0,0211), no es cero; en tareas de código de alta precisión o contextos muy largos puede haber desviaciones respecto al BF16 original.
- Dependencia de la herramienta: el uso práctico requiere la aplicación o CLI MTPLX 3.0, un producto de terceros; la portabilidad a otros runners no está garantizada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la herramienta MTPLX por separado.
- Métricas de velocidad medidas en M5 Max y M5 Ultra: no hay cifras publicadas para M1/M2, por lo que el rendimiento real en el hardware objetivo es incierto.
- El recuento de parámetros del repositorio no está verificado; el tamaño de pesos no debe inferirse de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build BF16 hermano (M3/M4/M5): https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Build Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Build Bare Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Sitio de MTPLX: https://mtplx.com
