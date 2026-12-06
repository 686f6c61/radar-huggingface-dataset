# Project-Ikusei/Jumoku-Archivist-Gemma-4-46B-A15B-QAT

## Resumen

Jumoku-Archivist-Gemma-4-46B-A15B-QAT es un modelo de lenguaje multimodal (image-text-to-text) desarrollado por Project Ikusei. Se construye mediante un proceso de "sparse upcycling" sobre Google Gemma 4 12B-it, transformando un transformer denso en una arquitectura Mixture-of-Experts (MoE) de grano fino con cabezas de Multi-Token Prediction (MTP). El resultado es un modelo de 45,93B parámetros totales con 15,14B activos por token, especializado en digitalización y estructuración de archivos históricos, manuscritos y documentos escaneados.

El modelo parte de una variante "abliterated" (Jumoku-Heretic-Gemma-4-12B) en la que se ha aplicado una ablación ortogonalizada de la dirección de rechazo, y posteriormente se entrena el router, los expertos y las cabezas MTP sobre 60 millones de tokens del dataset Archivist-Mix. Finalmente se aplica Quantization-Aware Training (QAT) sobre 15 millones de tokens para formatos de 4 bits, con una pasada de verificación de 10 millones de tokens.

Es relevante porque demuestra una técnica de upcycling eficiente (convertir un denso en MoE con un coste de entrenamiento relativamente bajo) aplicada a un dominio concreto de digitalización documental, con soporte de visión y cuantización de 4 bits lista para producción. La licencia es Apache 2.0 y el modelo está orientado exclusivamente al inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino con upcycling disperso, 1 experto compartido de ancho completo + 32 expertos enrutados (1/8 del ancho FFN), cabezas MTP |
| Parametros totales | 45,93B |
| Parametros activos | 15,14B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT para 4 bits: Q4_K_M, AWQ, EXL2 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); cuantizaciones Q4_K_M, AWQ, EXL2 |
| Modelo base | google/gemma-4-12B-it y Project-Ikusei/Jumoku-Heretic-Gemma-4-12B |
| Dataset de entrenamiento | Project-Ikusei/Project-Ikusei-Archivist-Mix (v1.0) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura parte del backbone denso de Gemma 4 12B, que se conserva intacto como un único experto compartido de ancho completo. Sobre él se añaden 32 expertos enrutados de grano fino, cada uno con 1/8 del ancho de la FFN original, más cabezas de Multi-Token Prediction (MTP) que permiten predecir varios tokens por paso. El enrutamiento es disperso: de los 45,93B parámetros totales, solo 15,14B se activan por token.

El pipeline de entrenamiento consta de cuatro fases: (1) ablación ortogonalizada de la dirección de rechazo sobre Gemma 4 12B-it para producir el rootstock Heretic sin degradar la inteligencia base; (2) upcycling a MoE e integración de cabezas MTP; (3) entrenamiento del router, expertos y cabezas MTP sobre 60 millones de tokens de datos intercalados multi-fuente del dataset Archivist-Mix v1.0; (4) QAT de 4 bits sobre 15 millones de tokens con una pasada de verificación de 10 millones de tokens. No se especifica en la información disponible si hubo fases de RLHF o DPO adicionales, ni la composición detallada del dataset más allá de su orientación a archivos históricos y documentación.

## Capacidades

- Generación de texto y razonamiento general, heredados del backbone Gemma 4 12B.
- Procesamiento de imagen y texto (image-text-to-text): transcripción de manuscritos, diarios históricos y escaneos multicolumna.
- Digitalización y estructuración de documentos: extracción de metadatos limpios, tablas, Dublin Core, BibTeX y esquemas JSON/CSV.
- Síntesis fundamentada para investigación institucional (bibliotecarios, docentes, historiadores, gestores de registros).
- Capacidades multimodales de visión integradas en el pipeline de transformers.
- Multi-Token Prediction (MTP) para decodificación más eficiente.
- Modelo "abliterated": se ha eliminado la dirección de rechazo, por lo que no aplica rechazos por defecto ante solicitudes.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe manuscritos, diarios y escaneos multicolumna directamente desde imagen, lo que permite convertir fondos documentales físicos en texto estructurado sin pipeline OCR separado.
- Estructuración de metadatos bibliotecarios: a partir de un escaneo o texto, genera registros Dublin Core, BibTeX o esquemas JSON/CSV listos para importar en sistemas de gestión documental.
- Extracción de tablas de documentos escaneados: convierte tablas impresas o manuscritas en formatos estructurados, útil para censos, registros contables históricos y actas.
- Apoyo a investigadores e historiadores: síntesis fundamentada sobre corpus documentales, con capacidad de citar y organizar fuentes extraídas de los propios documentos.
- Gestión de registros institucionales: clasificación y normalización de expedientes y archivos administrativos para gestores documentales.
- Digitalización asistida para docentes: preparación de materiales históricos y transcripciones para uso educativo a partir de imágenes de archivo.
- Despliegue en producción con cuantización 4 bits: gracias al QAT (Q4_K_M, AWQ, EXL2), puede servirse en infraestructura con VRAM limitada manteniendo calidad cercana al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 45,93B parámetros totales, en FP16/BF16 requeriría aproximadamente 92 GB; con cuantización 4 bits (QAT: Q4_K_M, AWQ, EXL2) se reduce a aproximadamente 23-26 GB, aunque los 15,14B activos por token reducen el coste computacional por token respecto a un denso equivalente.
- GPU recomendadas: para FP16, múltiples A100 80 GB o H100 80 GB; para 4 bits, una sola A100 40 GB, L40S o RTX 6000 Ada es suficiente en VRAM.
- Cabe en GPU de consumo: sí, en configuraciones de 4 bits con 24 GB o más (RTX 3090, RTX 4090), siempre que el backend soporte el formato cuantizado y el enrutamiento MoE.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir el modelo; llama.cpp/Ollama para el formato Q4_K_M; EXL2 vía ExLlamaV2; AWQ vía backends compatibles (vLLM, AutoAWQ).
- Latencia y throughput estimados: no disponible en la información proporcionada. La arquitectura MoE con 15,14B activos y las cabezas MTP deberían mejorar el throughput frente a un denso de 46B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Jumoku-Archivist-Gemma-4-46B-A15B-QAT | 45,93B | 15,14B | no disponible | Apache 2.0 | MoE upcycled desde Gemma 4 12B, multimodal, QAT 4 bits, abliterated |
| google/gemma-4-12B-it | 12B (denso) | 12B | no disponible | Gemma license | Modelo base original, denso, sin especialización de dominio |
| Project-Ikusei/Jumoku-Heretic-Gemma-4-12B | 12B (denso) | 12B | no disponible | Apache 2.0 | Rootstock abliterated previo al upcycling, sin MoE ni MTP |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Al ser un modelo "abliterated" (ablación de la dirección de rechazo), no aplica rechazos por defecto, lo que traslada al despliegue la responsabilidad de filtrar contenido inapropiado o dañino.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en transcripción de manuscritos degradados o documentos con caligrafía difícil; se recomienda verificación humana en contextos archivísticos.
- El entrenamiento de dominio se realizó sobre solo 60 millones de tokens más 15 millones de QAT, un volumen relativamente bajo que puede limitar la generalización fuera del dominio Archivist.
- No se especifica la longitud de contexto soportada, lo que impide planificar documentos largos con garantías.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Gemma 4, cuyos términos upstream deben respetarse; conviene revisar la compatibilidad de licencias en producción.
- No hay información sobre tool calling, razonamiento multi-paso ni modo thinking, por lo que no debe asumirse su disponibilidad en pipelines de agentes.
- Las cuantizaciones QAT declaradas (Q4_K_M, AWQ, EXL2) pueden no estar publicadas como artefactos separados; verificar disponibilidad antes de desplegar.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Ikusei/Jumoku-Archivist-Gemma-4-46B-A15B-QAT
- Hub del autor: https://huggingface.co/Project-Ikusei
- Dataset Archivist Mix: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-Archivist-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Jumoku-Heretic-Gemma-4-12B
- Modelo base upstream: https://huggingface.co/google/gemma-4-12B-it
