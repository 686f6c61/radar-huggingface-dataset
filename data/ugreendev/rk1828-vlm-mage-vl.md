# UGREENDEV/RK1828-VLM-Mage-VL

## Resumen

RK1828-VLM-Mage-VL es una conversión a formato RKNN del modelo visión-lenguaje microsoft/Mage-VL, publicada por UGREENDEV para ejecutarse sobre el chip NPU Rockchip RK1828. El repositorio contiene pesos cuantizados w4a16 tanto para el codificador de visión como para el modelo de lenguaje, con una resolución de imagen fija de 384x384 y una longitud de contexto de 15 360 tokens (15k) con KVCache en fp16. La conversión está pensada para despliegues en borde (edge) sobre hardware Rockchip, no para GPU de servidor.

El modelo resuelve la tarea image-text-to-text (generación de texto condicionada por imagen) en un entorno de cómputo muy restringido, empleando 8 núcleos NPU para la visión y 8 para el LLM. Su relevancia radica en que permite llevar un VLM a dispositivos embebidos con el runtime RKNN v1.1.0, algo poco habitual dada la escasez de VLM cuantizados y validados para NPUs de bajo consumo.

El repositorio ocupa 3,5 GB e incluye una única configuración publicada (`Mage-VL-384x384-w4a16-8-15360`), checksums SHA-256 y documentación en inglés y chino. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (codificador de visión + LLM); arquitectura interna del modelo base no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 15 360 tokens (15k), KVCache en fp16 |
| Tipos de cuantización | w4a16 (visión y LLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); el repo también incluye tags gguf |

## Arquitectura y entrenamiento

Se trata de una conversión cuantizada del modelo microsoft/Mage-VL, un VLM de tipo image-text-to-text. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, tipo de atención ni mecanismo de fusión visión-lenguaje), por lo que esos datos figuran como no disponibles. La conversión aplica cuantización w4a16 a ambos componentes: el codificador de visión, que procesa imágenes a 384x384 píxeles, y el LLM, que opera con 8 núcleos NPU. El contexto máximo del LLM es de 15 360 tokens con KVCache en fp16.

No se proporciona información sobre el dataset de entrenamiento, el número de tokens vistos, ni sobre si hubo etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones técnicas específicas de la conversión más allá del propio pipeline RKNN (runtime v1.1.0) y la asignación de 8 núcleos NPU por componente. El repositorio incluye verificación de integridad mediante SHA256SUMS y un fichero Notice con atribución y requisitos de uso.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Procesamiento de imágenes a resolución fija de 384x384 píxeles.
- Conversación multi-turno dentro de la ventana de 15 360 tokens.
- Ejecución sobre NPU Rockchip RK1828 con runtime RKNN v1.1.0.
- Soporte de cuantización w4a16 para reducir huella de memoria en dispositivo.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Inspección visual en dispositivos embebidos: el modelo puede analizar imágenes capturadas por una cámara conectada a un SoC Rockchip RK1828 y generar descripciones o respuestas en lenguaje natural, aprovechando la cuantización w4a16 para caber en la NPU.
- Asistencia en robótica de bajo consumo: integrado en un robot con RK1828, permite interpretar escenas a 384x384 y responder a comandos de voz transcritos, con contexto de 15k tokens para mantener el historial de la tarea.
- Control de calidad industrial en el borde: análisis de imágenes de producto en línea de producción para detectar defectos y generar informes textuales, sin enviar datos a la nube.
- Accesibilidad en dispositivos portátiles: descripción de escenas para usuarios con discapacidad visual en hardware de bajo consumo, con latencia local y sin dependencia de conectividad.
- Automatización de documentos escaneados: extracción de información de formularios o recibos fotografiados y generación de resúmenes estructurados en el propio dispositivo.
- Kioscos interactivos y señalización: respuesta a consultas de usuarios sobre imágenes mostradas en pantalla, con despliegue local sobre RK1828 y sin coste de inferencia en servidor.
- Prototipado de VLM en edge: base para experimentar con pipelines de visión-lenguaje en hardware Rockchip antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: Rockchip RK1828 (único chip soportado según la model card).
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar versión en dispositivo con `rknn-smi -v`.
- NPU: 8 núcleos para visión y 8 núcleos para LLM.
- Memoria: el repositorio ocupa 3,5 GB; el peso en memoria de inferencia depende de la configuración w4a16 y del KVCache fp16 para 15 360 tokens.
- No está diseñado para GPU consumer (RTX 4090, etc.) ni para A100/H100; el formato RKNN no es ejecutable en esos entornos.
- Opciones de despliegue: runtime RKNN sobre RK1828; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK1828-VLM-Mage-VL (este) | no disponible | 15 360 tokens | RKNN (w4a16) | Apache 2.0 | Hugging Face, 156 descargas |
| microsoft/Mage-VL (base) | no disponible | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Otros VLM para edge en RKNN | no disponible | no disponible | RKNN | variable | no disponible |

La comparación con alternativas de la misma categoría (VLM cuantizados para NPU Rockchip) no está disponible en la información proporcionada. El único punto de referencia claro es el modelo base microsoft/Mage-VL, del que este repositorio es una conversión cuantizada.

## Limitaciones y advertencias

- Solo funciona en el chip RK1828; no es portable a otras NPU ni a GPU sin reconversión.
- Requiere RKNN Runtime v1.1.0 y driver compatible; versiones distintas pueden fallar.
- Resolución de imagen fija a 384x384, lo que limita el detalle en escenas complejas o texto pequeño.
- Contexto máximo de 15 360 tokens; conversaciones o documentos más largos requieren truncado o resumen.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Riesgo de alucinación inherente a los VLM; no se han publicado evaluaciones de fidelidad.
- Los archivos de la configuración seleccionada deben usarse conjuntamente; mezclar ficheros de distintas configuraciones puede romper la inferencia.
- El uso está sujeto a la licencia Apache 2.0 del modelo base y a los términos de RKNN Toolkit y RKNN Runtime.
- Verificar integridad con `sha256sum -c SHA256SUMS` antes de desplegar.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK1828-VLM-Mage-VL
- Modelo base: https://huggingface.co/microsoft/Mage-VL
- Documentación de la configuración: `Mage-VL-384x384-w4a16-8-15360/README.md` (dentro del repositorio)
- Documentación en chino: `Mage-VL-384x384-w4a16-8-15360/README_CN.md` (dentro del repositorio)
- Licencia: `LICENSE` en la raíz del repositorio
- Atribución y requisitos de uso: `Notice` en la raíz del repositorio
