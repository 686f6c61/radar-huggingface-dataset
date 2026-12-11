# WiTi4Bit/WiTi4Bit-Unlimited-SVG-qnm

## Resumen

WiTi4Bit/Unlimited-SVG-qnm es una versión cuantizada del modelo multimodal baidu/Unlimited-SVG, orientada a la conversión de imágenes a código SVG vectorial. Lo desarrolla el autor independiente WiTi4Bit y emplea el esquema de cuantización propio QnM, que empaqueta los pesos en bloques dentro de tensores U8 de Safetensors estándar. El objetivo declarado es permitir la inferencia eficiente en CPU sin depender de GPU, algo poco habitual en modelos multimodales de esta categoría.

El modelo conserva la arquitectura del original: un codificador visual serial DeepEncoder (SAM-ViT-B seguido de CLIP-L y un proyector lineal de 2048 a 1280) acoplado a un modelo de lenguaje DeepSeek-V2 con mezcla de expertos. La cuantización aplica precisión mixta: mantiene en INT8 las partes sensibles (torre de visión, proyector, normalizaciones, biases y tokens especiales) y comprime las matrices del LM MoE a INT4 por defecto, con variantes de Q2M a Q12M.

Con 2.096.922.640 parámetros totales y un repositorio de 4,2 GB, se publica bajo licencia Apache 2.0 y se distribuye con la librería transformers, aunque requiere un runtime específico de dequantización y kernels QnM, por lo que no carga directamente con `AutoModelForCausalLM.from_pretrained()` estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-VL-V2 (DeepEncoder serial SAM-ViT-B + CLIP-L + proyector 2048→1280, con LM DeepSeek-V2 MoE) |
| Parametros totales | 2.096.922.640 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (visión, proyector, normalizaciones, biases, tokens especiales) e INT4 por defecto en matrices LM MoE; variantes Q2M–Q12M; bloques de 32 elementos (o 8) con escala float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensores U8 con layout de bloques QnM `[scale f16][data empaquetada]`) |

## Arquitectura y entrenamiento

El modelo base Unlimited-SVG combina un DeepEncoder serial compuesto por SAM-ViT-B y CLIP-L con un proyector lineal que mapea de 2048 a 1280 dimensiones, alimentando un modelo de lenguaje DeepSeek-V2 basado en mezcla de expertos. Esta variante no reentrena el modelo: aplica una conversión de cuantización sobre los pesos originales, separando automáticamente la precisión por tensor según su sensibilidad.

La política de cuantización QnM preserva en INT8 los componentes críticos para la fidelidad visual (torre de visión, proyector, capas de normalización, todos los biases, parámetros de token especiales como `image_newline` y `view_seperator`, y escalares de un solo elemento), mientras que las matrices del LM y los embeddings se comprimen a INT4 mediante bloques de 32 elementos con cabecera de escala float16. La conversión utiliza redondeo determinista round-to-nearest-even y round-half-up a través de rutas exactas Q64.64 (INT128) y Q128.128 (INT256), sin ruido estocástico. No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF o DPO.

## Capacidades

- Conversión de imagen a SVG: tarea principal del modelo, genera código vectorial a partir de imágenes de entrada.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Extracción de características (feature-extraction) según los tags del repositorio.
- Inferencia en CPU mediante runtime QnM dedicado, sin necesidad de GPU.
- Generación condicionada por imagen con preservación de fidelidad visual gracias al mantenimiento en INT8 de la torre de visión y el proyector.
- Soporte de precisión mixta configurable (INT4 por defecto, variantes de Q2M a Q12M).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión adicional, audio: no disponible.

## Casos de uso

- Vectorización automática de logotipos e iconos: el modelo recibe una imagen rasterizada y devuelve SVG editable, adecuado para equipos de diseño que necesitan convertir activos gráficos a formato vectorial sin intervención manual.
- Digitalización de diagramas técnicos y esquemas: al preservar en INT8 el codificador visual serial, mantiene la estructura de líneas y formas en planos o diagramas convertidos a SVG.
- Generación de ilustraciones vectoriales para web: permite producir SVG ligeros y escalables para sitios que requieren gráficos responsivos, ejecutando la inferencia en CPU en servidores sin GPU.
- Procesamiento por lotes en entornos edge: el runtime QnM orientado a CPU y edge-llm permite desplegar la conversión imagen-SVG en dispositivos sin acelerador gráfico.
- Automatización de pipelines de diseño gráfico: integrable como paso de conversión dentro de flujos que transforman bocetos o capturas en recursos vectoriales para documentación o publicaciones.
- Prototipado e investigación en cuantización: sirve como referencia práctica del esquema QnM para estudiar el impacto de la precisión mixta INT8/INT4 en tareas multimodales sobre CPU.
- Archivado y reproducción de material gráfico heredado: conversión de imágenes antiguas a SVG para conservar escalabilidad y editabilidad en repositorios documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en GPU; el modelo está diseñado para ejecución en CPU. El repositorio ocupa 4,2 GB y los pesos se almacenan en INT4/INT8 empaquetados, por lo que la huella de memoria en RAM es del orden de varios GB.
- GPU recomendadas: no disponible; el modelo no está orientado a GPU.
- ¿Cabe en GPU de consumo? No es el objetivo declarado; requiere runtime QnM específico en CPU.
- Opciones de despliegue: runtime CPU oficial del repositorio GitHub de WiTi4Bit (kernel de dequantización QnM); no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, ni con `AutoModelForCausalLM.from_pretrained()` estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| WiTi4Bit/Unlimited-SVG-qnm | 2.096.922.640 | no disponible | Apache 2.0 | Cuantizado QnM, CPU, imagen a SVG |
| baidu/Unlimited-SVG | no disponible | no disponible | no disponible | Modelo base original, imagen a SVG |
| Alternativas de imagen a SVG (p. ej. modelos de vectorización dedicados) | no disponible | no disponible | no disponible | Conversión raster a vector |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No carga con transformers estándar: requiere el runtime QnM específico del autor, lo que limita la portabilidad y añade dependencia de un repositorio externo.
- La cuantización INT4 por defecto en las matrices del LM puede degradar la calidad del SVG generado frente al modelo original; las variantes Q2M–Q12M permiten ajustar el equilibrio precisión/tamaño, pero no se han publicado métricas de degradación.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación en la generación de código SVG: puede producir geometrías o atributos inválidos que requieran validación posterior.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base baidu/Unlimited-SVG, cuya licencia original no se detalla en la información disponible.
- El esquema QnM es propietario del autor y poco documentado fuera de su repositorio; la madurez y el mantenimiento del runtime no están verificados.
- Sin benchmarks publicados, no es posible evaluar su calidad frente al modelo base ni frente a alternativas.
- El contexto máximo no está documentado, lo que dificulta planificar entradas de imágenes grandes o secuencias SVG extensas.

## Enlaces

- Hugging Face: https://huggingface.co/WiTi4Bit/WiTi4Bit-Unlimited-SVG-qnm
- Runtime CPU (GitHub): https://github.com/WiTi4Bit/WiTi4Bit-Unlimited-SVG-qnm
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
