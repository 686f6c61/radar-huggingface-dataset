# Tomoali/d1-2B-ryzen-ai-npu

## Resumen

d1-2B-ryzen-ai-npu es una conversión a ONNX Runtime del modelo LiquidAI/d1-2B, empaquetada específicamente para ejecutarse en la NPU integrada (XDNA 2) de los procesadores AMD Ryzen AI 300. El modelo base, desarrollado por LiquidAI, es un modelo de 2B parámetros de arquitectura Liquid Foundation Model (LFM3) orientado a tareas de decisión y clasificación imagen-texto. Esta conversión, mantenida por el usuario Tomoali, permite ejecutar inferencia multimodal local sobre hardware de consumo sin GPU dedicada.

El interés de esta ficha radica en que representa un caso poco común: un modelo multimodal de 2B parámetros optimizado para NPU de PC, con un runtime Windows propio que incluye optimizaciones de bajo nivel (atención por bloques, proyecciones empaquetadas, SwiGLU fusionado) y mediciones de energía por petición. Es relevante para desarrolladores que quieran desplegar modelos de decisión visual en portátiles o mini-PCs con Ryzen AI, priorizando consumo energético y latencia sobre capacidades generativas generales.

La licencia es LFM 1.0 (categoría "other"), con soporte de idiomas inglés y japonés, y un tamaño de repositorio de 2,4 GB en formato ONNX cuantizado a INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM3), transformer híbrido con capas de estado (líquidas) según la familia LFM3 de LiquidAI |
| Parametros totales | 2B (modelo base LiquidAI/d1-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (modelo principal); BFP16 en los pesos FastFlowLM separados |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | LFM 1.0 (license: other) |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B pertenece a la familia LFM3 de LiquidAI, que combina capas de atención con capas de estado recurrentes (arquitectura híbrida). Esta conversión mantiene la arquitectura del modelo base pero reorganiza los pesos en grafos ONNX optimizados para el compilador de la NPU XDNA 2 de AMD Ryzen AI 300. El pipeline declarado es image-text-to-text, con etiquetas que indican uso orientado a decisión ("decision").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión no añade entrenamiento: es una cuantización a INT4 y un reempaquetado de pesos para el runtime de Ryzen AI Software 1.8.0 y 1.9.0. Las innovaciones técnicas documentadas por el autor son de inferencia, no de entrenamiento: atención por bloques (tiled attention) en CPU, proyecciones empaquetadas que reducen las llamadas a la NPU de 143 a 97 por pasada de lenguaje, y SwiGLU fusionado en CPU que combina activación, multiplicación y conversiones de tipo en 24 capas.

## Capacidades

- Clasificación y decisión imagen-texto: el pipeline declarado es image-text-to-text con orientación a tareas de decisión (verificación de pantallas, preguntas sobre capturas).
- Generación de texto conversacional en inglés y japonés.
- Procesamiento de imágenes: el runtime incluye reutilización de características de imagen y tamaños de imagen ajustables.
- Agrupación de preguntas: el backend FastFlowLM permite agrupar varias preguntas sobre una misma imagen.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte de audio ni vídeo.

## Casos de uso

- Verificación automática de pantallas (screen-check): el runtime incluye un subcomando `screen-check` que responde preguntas sobre capturas de pantalla; es el caso de uso principal documentado, con latencias medidas de 0,5 a 2,3 segundos según número de preguntas.
- Control de calidad visual en líneas de producción: el modelo puede clasificar imágenes contra criterios textuales en un mini-PC con Ryzen AI, sin GPU, aprovechando el bajo consumo por petición (2,06 J por petición en el kernel de 128 filas).
- Asistente local de accesibilidad: descripción y respuesta a preguntas sobre contenido visual en portátiles, con inferencia en NPU que libera CPU y GPU para otras tareas.
- Automatización de pruebas de interfaz: integración en pipelines de QA que capturen pantallas y pregunten al modelo si el estado visual es el esperado, aprovechando la agrupación de preguntas por imagen.
- Clasificación documental ligera en inglés o japonés: extracción de decisiones binarias o categóricas sobre imágenes de documentos en entornos con restricciones de privacidad, al ejecutarse completamente en local.
- Prototipado de agentes visuales en el borde: el modelo puede servir como componente de decisión de bajo coste dentro de un sistema mayor, con el runtime Windows como capa de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones de latencia y energía del runtime:

| Medición | Configuración | Resultado |
|---|---|---|
| Latencia mediana, 24 preguntas por captura | Ryzen AI 1.8.0 estándar → 1.9.0 tiled | 2,536 s → 2,142 s (-15,6 %) |
| Latencia mediana, 3 preguntas por captura | Ryzen AI 1.8.0 estándar → 1.9.0 tiled | 0,566 s → 0,500 s |
| Latencia mediana, 24 preguntas | Tiled attention + SwiGLU fusionado | 2,280 s → 1,951 s (-14,4 %) |
| Latencia mediana, 3 preguntas | Tiled attention + SwiGLU fusionado | 0,577 s → 0,507 s (-12,2 %) |
| Latencia mediana, 24 capturas × 24 preguntas | Runtime v0.2.0 con proyecciones empaquetadas | 1,682 s → 1,478 s (-12,2 %) |
| Latencia mediana, 123 tokens y 3 preguntas | FastFlowLM 512 filas → 128 filas | 79,47 ms → 51,88 ms (-34,7 %) |
| Energía por petición, sistema completo | FastFlowLM 512 → 128 filas | 3,36 J → 2,06 J (-38,9 %) |
| Energía por petición, solo NPU | FastFlowLM 512 → 128 filas | 0,055 J → 0,040 J (-28,2 %) |

Las mediciones se realizaron en un Ryzen AI 7 PRO 350 con alimentación de red y NPU Turbo. En la comparación entre SDK 1.8.0 y 1.9.0, 9 de 1.152 decisiones cambiaron al cambiar de SDK, por lo que el autor recomienda recalibrar umbrales de decisión.

## Requisitos de hardware

- NPU: AMD Ryzen AI 300 series (XDNA 2) obligatoria para el modelo principal; el runtime Windows soporta Ryzen AI Software 1.8.0 y 1.9.0.
- CPU: AVX-512F y AVX-512BW necesarios para la opción `--fused-swiglu`; el backend FastFlowLM incluye host AVX-512.
- VRAM/RAM: no se especifica requisito de memoria; el repositorio ocupa 2,4 GB en INT4.
- GPU dedicada: no requerida; el modelo está diseñado para ejecutarse en NPU.
- Despliegue: runtime Windows propio del autor (v0.2.0), con subcomandos `decide` y `screen-check`; backend experimental FastFlowLM con pesos BFP16 separados. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,5 a 2,3 segundos por captura según número de preguntas en Ryzen AI 7 PRO 350; 51,88 ms para 123 tokens y 3 preguntas con el kernel FastFlowLM de 128 filas.
- Energía: 2,06 J por petición en sistema completo con el kernel de 128 filas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Ejecución |
|---|---|---|---|---|---|
| Tomoali/d1-2B-ryzen-ai-npu | 2B | no disponible | LFM 1.0 | ONNX INT4 | NPU Ryzen AI 300 |
| LiquidAI/d1-2B | 2B | no disponible | LFM 1.0 | safetensors | GPU/CPU |
| LiquidAI/d1-2B-ONNX | 2B | no disponible | LFM 1.0 | ONNX | CPU/GPU con onnxruntime |
| FastFlowLM/D1-2B-NPU2 | 2B | no disponible | no disponible | BFP16 | NPU Ryzen AI 300 |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento frente a modelos de otras familias. La diferencia principal entre esta conversión y LiquidAI/d1-2B-ONNX es el objetivo de ejecución: NPU XDNA 2 con runtime propio en lugar de onnxruntime genérico.

## Limitaciones y advertencias

- Licencia LFM 1.0 (categoría "other"): es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no se detallan aquí las restricciones concretas.
- Solo inglés y japonés; no hay soporte documentado de español.
- Modelo de 2B parámetros orientado a decisión: no está pensado para generación long-form ni razonamiento complejo; el riesgo de alucinación en preguntas abiertas es alto.
- Dependencia fuerte de hardware y software: requiere Ryzen AI 300, Windows 11 y Ryzen AI Software 1.8.0 o 1.9.0; no hay soporte documentado para Linux.
- Cambios de decisión entre versiones del SDK (9 de 1.152 decisiones entre 1.8.0 y 1.9.0): recalibrar umbrales al actualizar.
- El backend FastFlowLM es experimental y requiere pesos BFP16 separados.
- No se documenta longitud de contexto máxima; para entradas largas o muchas preguntas se recomienda `--tiled-attention`, pero no hay garantía de comportamiento más allá de las pruebas publicadas.
- El repositorio tiene pocas descargas (72) y un solo like: ecosistema de usuario muy reducido, con riesgo de falta de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tomoali/d1-2B-ryzen-ai-npu
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Modelo base ONNX: https://huggingface.co/LiquidAI/d1-2B-ONNX
- Pesos FastFlowLM BFP16: https://huggingface.co/FastFlowLM/D1-2B-NPU2
- Repositorio del runtime Windows: https://github.com/tomhda/d1-2b-ryzen-ai-npu
- Documentación técnica (how it works): https://github.com/tomhda/d1-2b-ryzen-ai-npu/blob/main/docs/how-it-works.md
- Documentación FastFlowLM: https://github.com/tomhda/d1-2b-ryzen-ai-npu/blob/main/docs/fastflow.md
- Release v0.2.0: https://github.com/tomhda/d1-2b-ryzen-ai-npu/releases/tag/v0.2.0
