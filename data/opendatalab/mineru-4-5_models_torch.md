# opendatalab/MinerU-4.5_models_torch

## Resumen

MinerU-4.5_models_torch es un paquete de pesos (bundle) publicado por OpenDataLab que reúne todos los modelos locales necesarios para el análisis y extracción de contenido de PDF e imágenes con el backend `torch` de MinerU 4.5, la herramienta open source de parseo de documentos. No se trata de un único modelo generativo, sino de un conjunto de detectores y reconocedores especializados: layout, detección y reconocimiento de texto (OCR), detección de sellos, estructura de tablas y reconocimiento de fórmulas matemáticas.

El paquete cubre tareas concretas con modelos específicos: PP-DocLayoutV4 para layout, PP-OCRv6 Tiny Det y Small Det para detección de texto, PP-OCRv4 Seal Det para sellos, PP-OCRv6 Small Rec para reconocimiento, una combinación de UNet y LynxTSR para estructura de tablas y PP-FormulaNet Plus-M Lite para fórmulas (con los ficheros `PP-FormulaNet_plus-M.safetensors` y `plus_m_draft.safetensors`). El repositorio ocupa aproximadamente 1,0 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que permite ejecutar todo el pipeline de MinerU 4.5 de forma local y reproducible, sin depender de servicios externos, con verificación de integridad mediante `manifest.json` y utilidades de línea de comandos (`mineru-kit models download` y `verify`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos especializados: detector de layout (PP-DocLayoutV4), detectores OCR (PP-OCRv6 Tiny/Small Det, PP-OCRv4 Seal Det), reconocedor OCR (PP-OCRv6 Small Rec), UNet + LynxTSR para tablas y PP-FormulaNet Plus-M Lite para fórmulas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (orientado a OCR y parseo de documentos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El bundle agrupa varios modelos con arquitecturas distintas según la tarea. El módulo de layout usa PP-DocLayoutV4; la detección de texto emplea PP-OCRv6 en variantes Tiny Det (cuerpo de texto) y Small Det (tablas), junto con PP-OCRv4 Seal Det para sellos; el reconocimiento de texto utiliza PP-OCRv6 Small Rec. La reconstrucción de estructura de tablas combina una UNet con LynxTSR, y el reconocimiento de fórmulas se basa en PP-FormulaNet Plus-M Lite, que incluye un modelo principal (`PP-FormulaNet_plus-M.safetensors`) y un borrador (`plus_m_draft.safetensors`).

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición de los datasets ni el uso de técnicas como RLHF o DPO. La model card indica que, para el reconocimiento de fórmulas, debe descargarse el directorio completo `MFR/pp_formulanet_plus_m_lite/` y mantenerse juntos ambos ficheros safetensors, la configuración del tokenizador y el mapeo de vocabulario.

## Capacidades

- Detección de layout de página (PP-DocLayoutV4) para segmentar regiones de un documento.
- Detección de texto en cuerpo de documento y en tablas (PP-OCRv6 Tiny Det / Small Det).
- Detección de sellos (PP-OCRv4 Seal Det).
- Reconocimiento óptico de caracteres (PP-OCRv6 Small Rec).
- Reconstrucción de estructura de tablas mediante UNet y LynxTSR.
- Reconocimiento de fórmulas matemáticas con PP-FormulaNet Plus-M Lite, que incluye un modelo principal y un borrador.
- Verificación de integridad de pesos mediante `manifest.json` y la orden `mineru-kit models verify`.
- Ejecución local con el backend `torch` de MinerU 4.5.
- No se documenta soporte de tool calling, agentes, visión general ni modo de razonamiento en la información disponible.

## Casos de uso

- Digitalización de artículos científicos: el pipeline aplica layout, OCR y PP-FormulaNet Plus-M Lite para extraer texto y fórmulas LaTeX de PDFs de investigación, manteniendo la fidelidad de las expresiones matemáticas.
- Extracción de tablas en informes financieros: la combinación de UNet y LynxTSR permite reconstruir la estructura de tablas complejas, y los detectores PP-OCRv6 procesan el texto de cada celda.
- Procesamiento de documentación administrativa con sellos: PP-OCRv4 Seal Det localiza sellos y firmas, lo que facilita el archivado y la verificación de documentos oficiales.
- Pipeline de ingestión para RAG: MinerU transforma PDFs e imágenes en texto estructurado (Markdown/JSON) que puede indexarse en un sistema de recuperación de información.
- Archivado masivo local sin servicios en la nube: el bundle se ejecuta íntegramente en local con `torch` y se verifica con `mineru-kit`, lo que resulta adecuado para entornos con requisitos de privacidad.
- Automatización de extracción en lotes: scripts que invocan MinerU 4.5 sobre directorios completos de PDFs para generar salidas consistentes y reproducibles.
- Integración con herramientas de minería de documentos: el formato de pesos safetensors/ONNX y el manifiesto permiten integrar los modelos en flujos propios de parseo y postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa aproximadamente 1,0 GB; el espacio en disco necesario es al menos ese tamaño más el espacio temporal durante la descarga y verificación.
- VRAM estimada para inferencia: no disponible. Al tratarse de modelos especializados de OCR, layout y fórmulas, el consumo dependerá de la resolución de página y del tamaño de lote.
- GPU recomendadas: no disponible en la información proporcionada.
- Ejecución en GPU de consumo: no disponible; no se confirma compatibilidad con modelos concretos como RTX 4090.
- Opciones de despliegue: backend `torch` de MinerU 4.5, con descarga y verificación mediante `mineru-kit`; existen pesos en ONNX y safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano repo | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinerU-4.5_models_torch | Bundle de modelos de parseo de documentos (layout, OCR, tablas, fórmulas) | ~1,0 GB | Apache 2.0 | Hugging Face y ModelScope |
| MinerU-4_models_torch | Bundle anterior de MinerU 4 | No disponible | No disponible en la información | Hugging Face |
| Otros modelos de OCR/parseo | No disponible | No disponible | No disponible | No disponible |

La model card indica explícitamente que los clientes antiguos de MinerU deben seguir utilizando MinerU 4.

## Limitaciones y advertencias

- No es un modelo de propósito general: está diseñado exclusivamente para tareas de parseo de documentos (layout, OCR, sellos, tablas y fórmulas).
- La model card no documenta los idiomas soportados; no se puede asumir cobertura multilingüe sin verificación.
- Para el reconocimiento de fórmulas es obligatorio descargar el directorio `MFR/pp_formulanet_plus_m_lite/` completo y mantener juntos ambos safetensors, la configuración del tokenizador y el mapeo de vocabulario; de lo contrario, el reconocimiento fallará.
- Los clientes anteriores a MinerU 4.5 deben seguir usando MinerU 4 (`MinerU-4_models_torch`); la compatibilidad hacia atrás no está garantizada.
- No se dispone de datos sobre sesgos, tasas de alucinación ni rendimiento cuantitativo en benchmarks.
- La licencia Apache 2.0 permite uso comercial, pero deben cumplirse las obligaciones de atribución y conservación de avisos.
- No se han publicado parámetros, contexto ni resultados de evaluación, lo que limita la evaluación comparativa.

## Enlaces

- Hugging Face: https://huggingface.co/opendatalab/MinerU-4.5_models_torch
- ModelScope: https://modelscope.cn/models/OpenDataLab/MinerU-4.5_models_torch
- Documentación de configuración de modelos de MinerU: https://opendatalab.github.io/MinerU/usage/model_source/
- MinerU 4 (versión anterior): https://huggingface.co/opendatalab/MinerU-4_models_torch
- Manifiesto de hashes: `manifest.json` dentro del repositorio de Hugging Face
