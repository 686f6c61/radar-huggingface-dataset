# tahadhiab/README

## Resumen

`tahadhiab/README` no es un modelo de lenguaje, sino un repositorio de Hugging Face cuyo contenido es la página de perfil del autor, Taha Mohammed Mohammed Saleh Dhiab (`tahadhiab`), estudiante de ingeniería informática e ingeniero de IA. El repositorio funciona como índice o hub de su catálogo de artefactos publicados en la plataforma, con licencia Apache 2.0 y sin ficha técnica de modelo asociada (pipeline no disponible, cero descargas y cero likes en el momento de la creación de esta ficha).

El contenido recoge enlaces a dos colecciones (LLMs en árabe y VLMs de documentos con GRPO/GGUF; IA en dispositivo y sistemas aplicados) y a cuatro proyectos destacados: un VLM de documentos cuantizado en GGUF derivado de Qwen3.5-2B (`aradegdoc-vlm-gguf`), un LLM de razonamiento matemático en árabe afinado desde Qwen3-1.7B (`ara-reason-qwen3-1.7b-grpo`), un contador de inventario minorista YOLO11 en NCNN (`shelf-pulse-ai`) y un segmentador de documentos YOLO11n en NCNN (`aravision-yolo11n-doc-seg-ncnn`).

Su relevancia es de tipo documental: sirve como punto de entrada al trabajo del autor, que el propio README cifra en más de 5.855 descargas totales, y como referencia para localizar los modelos reales. Cualquier evaluación técnica debe hacerse sobre esos repositorios concretos, no sobre este README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es una pagina de perfil, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este repositorio (se mencionan GGUF Q4_K_M y Q8_0 en el artefacto enlazado `aradegdoc-vlm-gguf`, y NCNN FP16 en los artefactos YOLO11) |
| Idiomas soportados | no disponibles (se mencionan arabe e ingles en los proyectos enlazados) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (sin pesos; solo README) |

## Arquitectura y entrenamiento

No aplica: `tahadhiab/README` no contiene pesos ni artefactos de entrenamiento, únicamente un documento Markdown que describe el perfil del autor. Las referencias técnicas que aparecen son a los repositorios enlazados: el README cita `Qwen3.5-2B` como base del VLM de documentos `aradegdoc-vlm-gguf` y `Qwen3-1.7B` como base del modelo de razonamiento `ara-reason-qwen3-1.7b-grpo`, entrenado según el texto mediante SFT y "Language-Gated GRPO". Respecto al modelo de razonamiento en árabe, se indica una pureza de árabe del 98,6% y un artefacto GGUF de 1,11 GB; para el segmentador de documentos NCNN se indican resultados de 0,9901 en mAP50-M sobre test real y 0,9654 de IoU medio de cuadriláteros.

No hay en la información disponible número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO para ninguno de los artefactos enlazados.

## Capacidades

- El repositorio no ofrece por sí mismo ninguna capacidad de inferencia: es un documento descriptivo.
- Enumera modelos de su autor orientados a razonamiento matemático en árabe (`ara-reason-qwen3-1.7b-grpo`), extracción de JSON en árabe e inglés con calibración de abstención a partir de documentos (`aradegdoc-vlm-gguf`), conteo de inventario en estanterías en dispositivo (`shelf-pulse-ai`) y segmentación de documentos (`aravision-yolo11n-doc-seg-ncnn`).
- Menciona trabajo en evaluación de agentes con MCP (Model Context Protocol) como área de actividad del autor.
- Menciona despliegue en dispositivo mediante NCNN y TFLite (visión por computador móvil, conteo de inventario minorista y segmentación de documentos).
- No se documentan soporte de tool calling, ventanas de contexto ni capacidades multilingües concretas para este repositorio.

## Casos de uso

- Punto de entrada al catálogo del autor: un desarrollador que busque modelos de razonamiento en árabe o VLMs de documentos en árabe puede usar este README como índice y saltar directamente a `ara-reason-qwen3-1.7b-grpo` o `aradegdoc-vlm-gguf`.
- Localización de artefactos GGUF: el README enlaza cuantizaciones concretas (`Q4_K_M`, `Q8_0`, `mmproj`, GGUF de 1,11 GB), útil para quien prepare despliegues con llama.cpp u Ollama sobre esos modelos.
- Selección de modelos NCNN para Android: los enlaces a `shelf-pulse-ai` y `aravision-yolo11n-doc-seg-ncnn` permiten identificar modelos de visión listos para inferencia offline en dispositivo.
- Trazabilidad y contacto profesional: el documento concentra enlaces a GitHub, LinkedIn, Kaggle y correo, útil para verificar autoría, licencia y soporte antes de adoptar cualquier artefacto del catálogo.
- Documentación de conjunto: para un equipo que evalúe la línea de trabajo del autor (GRPO/RLVR, QLoRA, GGUF, VLMs árabes, evaluación con MCP), el README resume el alcance en una sola página.
- Gestión de licencias: al ser Apache 2.0, el usuario puede consultar las condiciones de partida del repositorio antes de revisar los repositorios individuales, cuyas licencias deben verificarse por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README solo menciona cifras internas de los proyectos enlazados (pureza de árabe del 98,6% en `ara-reason-qwen3-1.7b-grpo`; mAP50-M de 0,9901 e IoU medio de 0,9654 en `aravision-yolo11n-doc-seg-ncnn`), que no son benchmarks del repositorio descrito.

## Requisitos de hardware

- No aplica al repositorio `tahadhiab/README`: no contiene pesos y su uso no requiere GPU ni VRAM.
- Para los artefactos enlazados, en la información disponible figuran tamaños de archivo que dan una referencia orientativa: 1,11 GB de GGUF para `ara-reason-qwen3-1.7b-grpo` (modelo base de 1,7 mil millones de parámetros) y cuantizaciones `Q4_K_M`/`Q8_0` más `mmproj` para `aradegdoc-vlm-gguf` (base `Qwen3.5-2B`).
- Los modelos YOLO11 en NCNN FP16 (`shelf-pulse-ai`, `aravision-yolo11n-doc-seg-ncnn`) están pensados para inferencia en dispositivo Android sin GPU dedicada; entrada de 320x320 en el segmentador.
- No se detallan GPU recomendadas, latencia ni throughput para ninguno de los artefactos.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Licencia | Pesos | Uso directo |
|---|---|---|---|---|
| `tahadhiab/README` | Documento de perfil e índice | apache-2.0 | No | No |
| `tahadhiab/ara-reason-qwen3-1.7b-grpo` | LLM de razonamiento en árabe (base Qwen3-1.7B, GGUF 1,11 GB) | no disponible | Sí | Sí |
| `tahadhiab/aradegdoc-vlm-gguf` | VLM de documentos en GGUF (base Qwen3.5-2B) | no disponible | Sí | Sí |
| `tahadhiab/aravision-yolo11n-doc-seg-ncnn` | Segmentación de documentos YOLO11n en NCNN | no disponible | Sí | Sí |

No hay modelos estrictamente comparables: el repositorio descrito es una página de perfil, y las alternativas de la tabla son artefactos del propio autor con funciones distintas entre sí.

## Limitaciones y advertencias

- El repositorio no es un modelo y no debe integrarse en pipelines de inferencia: no contiene configuración, tokenizer ni pesos.
- La model card es fundamentalmente material promocional y de auto-descripción; las cifras que cita sobre los proyectos enlazados no están respaldadas por benchmarks públicos en la información disponible.
- Las licencias de los repositorios individuales enlazados no están indicadas en esta ficha y deben comprobarse antes de cualquier uso comercial; la licencia Apache 2.0 del README no debe extrapolarse a ellos.
- No se ofrece información sobre sesgos, riesgo de alucinación, cobertura idiomática ni límites de contexto.
- Los recuentos de descargas (5.855 acumuladas, según el README) corresponden al conjunto del catálogo del autor, no a este repositorio, que registra cero descargas y cero likes.
- Para producción, el repositorio a evaluar y auditar es cada modelo individual, no esta página de índice.

## Enlaces

- Repositorio: https://huggingface.co/tahadhiab/README
- Colección "Arabic LLMs & Document VLMs (GRPO · GGUF · Benchmarks)": https://huggingface.co/collections/tahadhiab/arabic-llms-and-document-vlms-grpo-gguf-benchmarks-6b2614b8a20210a27c5e6308
- Colección "On-Device Edge AI & Applied Systems": https://huggingface.co/collections/tahadhiab/on-device-edge-ai-and-applied-systems-6b261589cce66ea665ec38bf
- Modelo `tahadhiab/aradegdoc-vlm-gguf`: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Modelo `tahadhiab/ara-reason-qwen3-1.7b-grpo`: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo
- Modelo `tahadhiab/shelf-pulse-ai`: https://huggingface.co/tahadhiab/shelf-pulse-ai
- Modelo `tahadhiab/aravision-yolo11n-doc-seg-ncnn`: https://huggingface.co/tahadhiab/aravision-yolo11n-doc-seg-ncnn
- GitHub (AI Engineering Hub): https://github.com/tahadeab-ai
- GitHub (portafolio full-stack y legacy): https://github.com/tahadeab
- LinkedIn: https://www.linkedin.com/in/taha-dhiab
- Kaggle: https://www.kaggle.com/tahadhiab
- Correo de contacto: tahadeab60@gmail.com
