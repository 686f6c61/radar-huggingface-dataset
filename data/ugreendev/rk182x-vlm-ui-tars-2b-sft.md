# UGREENDEV/RK182X-VLM-UI-TARS-2B-SFT

## Resumen

RK182X-VLM-UI-TARS-2B-SFT es una conversión del modelo multimodal ByteDance-Seed/UI-TARS-2B-SFT al formato RKNN, publicada por UGREENDEV para su ejecución sobre el acelerador NPU RK1828 (familia RK182X). Se trata de un modelo de visión-lenguaje (VLM) de 2.000 millones de parámetros orientado a tareas de comprensión de interfaz gráfica y automatización de agentes GUI, empaquetado con cuantización w4a16 tanto en la torre de visión como en el LLM.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue edge: pesos cuantizados a 4 bits con activaciones en 16 bits, resolución de entrada de 448x448 píxeles y una ventana de contexto de 27.648 tokens (KVCache en fp16). El repositorio ocupa 1,9 GB y está distribuido bajo Apache 2.0, heredando las condiciones de la licencia del modelo original.

Para desarrolladores que trabajan con hardware Rockchip, este paquete permite ejecutar un VLM de 2B en NPU con 8 núcleos dedicados a visión y 8 al LLM, algo que no es posible con los pesos originales en safetensors. Para el resto de escenarios (GPU, servidor, CPU), la versión adecuada es el modelo base de ByteDance, no esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (torre de visión + LLM); arquitectura interna del modelo base no disponible en la información proporcionada |
| Parámetros totales | 2.000 millones (según el nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 27.648 tokens (27k) en el LLM; KVCache en fp16 |
| Tipos de cuantización | w4a16 en visión y w4a16 en LLM (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El repositorio contiene artefactos RKNN derivados de ByteDance-Seed/UI-TARS-2B-SFT, no los pesos originales. La model card no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, dimensión oculta ni composición del dataset de entrenamiento); únicamente especifica la configuración de despliegue: resolución de visión 448x448, cuantización w4a16 en ambos componentes, 8 núcleos NPU para visión y 8 para el LLM, y KVCache en fp16 con 27.648 tokens de contexto.

La innovación técnica de este paquete es la propia conversión a RKNN: los pesos se han cuantizado a 4 bits con activaciones de 16 bits para encajar en la NPU RK1828, y se incluye un manifiesto `config.json` con la configuración y los ficheros, además de sumas de verificación SHA-256 (`SHA256SUMS`) para validar la integridad antes del despliegue. No se documenta en la información disponible si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Comprensión de imagen y texto (pipeline `image-text-to-text`), con entrada visual a 448x448 píxeles.
- Generación de texto condicionada por imagen, orientada a descripción de escenas de interfaz y razonamiento sobre elementos visuales.
- Capacidad conversacional (etiqueta `conversational` en el repositorio).
- Soporte de contexto largo: hasta 27.648 tokens en el LLM, adecuado para historiales de interacción extensos.
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0, con 16 núcleos NPU en total (8 visión + 8 LLM).
- Capacidades de tool calling, agentes multi-paso, matemáticas o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de agentes GUI en dispositivos edge: el modelo base UI-TARS está diseñado para interpretar capturas de pantalla e interactuar con interfaces; con 27k tokens de contexto puede mantener el historial de acciones de una sesión de automatización sobre un dispositivo con NPU RK1828.
- Asistentes visuales embebidos en electrodomésticos o paneles industriales: la cuantización w4a16 y la resolución 448x448 permiten ejecutar un VLM de 2B en un SoC Rockchip sin GPU dedicada, respondiendo a consultas sobre lo que muestra una pantalla o cámara.
- Verificación de integridad en pipelines de despliegue: el repositorio incluye `SHA256SUMS` y un manifiesto `config.json`, de modo que un pipeline de CI/CD puede validar los artefactos antes de flashear el dispositivo.
- Procesamiento de documentación visual en kioscos o terminales de punto de venta: lectura de formularios, tickets o pantallas para extraer información estructurada en local, sin enviar imágenes a la nube.
- Control de calidad en línea de producción: inspección visual asistida donde el modelo describe defectos o estados de una pantalla de máquina y genera un informe textual en el propio dispositivo.
- Prototipado de interfaces conversacionales multimodales: gracias a la etiqueta `conversational` y al contexto de 27k tokens, se puede construir un asistente que recuerde turnos previos y referencias visuales dentro de una misma sesión.
- Evaluación comparativa de cuantización: como artefacto w4a16 con checksums, sirve para medir la degradación de precisión frente al modelo base en tareas de comprensión de UI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU RK1828 (familia RK182X). No está pensado para GPU ni CPU genéricas.
- Núcleos NPU: 8 para la torre de visión y 8 para el LLM.
- Memoria: el repositorio ocupa 1,9 GB; el KVCache del LLM se almacena en fp16 para 27.648 tokens, por lo que la memoria de trabajo supera el tamaño de los pesos.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Despliegue: los ficheros de un directorio de configuración deben usarse conjuntamente; no se incluyen las librerías del runtime en el paquete.
- VRAM estimada para GPU, latencia y throughput: no disponibles en la información proporcionada.
- Opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI: no aplicables a este formato RKNN; para esos entornos debe usarse el modelo base ByteDance-Seed/UI-TARS-2B-SFT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-VLM-UI-TARS-2B-SFT (este) | 2B | 27.648 tokens | RKNN w4a16 | Apache 2.0 | Hugging Face, solo NPU RK1828 |
| ByteDance-Seed/UI-TARS-2B-SFT (base) | 2B | No disponible en la información proporcionada | Pesos originales (no especificado) | Apache 2.0 | Hugging Face |
| Otros VLM de 2B (p. ej. familia Qwen2-VL-2B) | 2B | No disponible en la información proporcionada | Safetensors, GGUF | No disponible en la información proporcionada | Hugging Face |

La comparación relevante es frente al modelo base: misma arquitectura y licencia, pero este paquete solo es ejecutable en RK1828 con RKNN Runtime v1.1.0, mientras que el base es el punto de partida para GPU o servidor. No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en chips RK1828 con RKNN Runtime v1.1.0 y driver compatible; verificar con `rknn-smi -v`.
- Los artefactos son derivados convertidos de los pesos originales, no pesos sin modificar; siguen sujetos a la licencia Apache 2.0 y a las restricciones de uso del modelo fuente.
- Las licencias de RKNN Toolkit y RKNN Runtime también aplican; las librerías de runtime no se incluyen en el paquete.
- La cuantización w4a16 puede degradar la precisión respecto al modelo base; no se publican métricas de esa degradación.
- Idiomas soportados no documentados; no asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los del modelo base UI-TARS-2B-SFT.
- Debe usarse conjuntamente el contenido de un mismo directorio de configuración y validar con `sha256sum -c SHA256SUMS` antes de desplegar.
- Repositorio con 202 descargas y 0 likes en el momento de la consulta; ecosistema de soporte limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-UI-TARS-2B-SFT
- Modelo base: https://huggingface.co/ByteDance-Seed/UI-TARS-2B-SFT
- Documentación de configuración (inglés): `UI-TARS-2B-SFT-448x448-w4a16-8-27648/README.md` dentro del repositorio
- Documentación de configuración (chino): `UI-TARS-2B-SFT-448x448-w4a16-8-27648/README_CN.md` dentro del repositorio
- Licencia: `LICENSE` y `NOTICE` en el repositorio
