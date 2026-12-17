# UGREENDEV/RK182X-OCR-HunyuanOCR-1.5

## Resumen

RK182X-OCR-HunyuanOCR-1.5 es una conversión a formato RKNN del modelo OCR multimodal Tencent-Hunyuan/HunyuanOCR, publicada por UGREENDEV para su ejecución en el acelerador NPU Rockchip RK1828 (familia RK182X). No se trata de un modelo entrenado desde cero, sino de una cuantización y empaquetado específico para hardware embebido: el repositorio incluye dos configuraciones precompiladas (resolución de visión 1024x1024 con contexto de 4096 tokens, y 512x512 con contexto de 32768 tokens), ambas con cuantización w4a16 en visión y LLM y 8 núcleos NPU asignados a cada componente.

El interés de esta ficha radica en que permite desplegar un OCR basado en modelo de lenguaje sobre un SoC con NPU de bajo consumo, algo relevante para escenarios de edge computing donde no hay GPU disponible. El pipeline declarado es image-text-to-text, con etiquetas que indican compatibilidad con endpoints conversacionales. El tamaño total del repositorio es de 1,3 GB, coherente con pesos cuantizados a 4 bits.

La información pública disponible es limitada: no se detallan parámetros totales, idiomas soportados ni resultados de benchmarks, y la licencia figura como "other" remitiendo al fichero LICENSE del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; conversión RKNN para NPU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (config 1024x1024) o 32768 tokens (config 512x512) |
| Tipos de cuantizacion | w4a16 (visión y LLM); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | other (ver LICENSE del modelo base; aplican además términos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio también aparece etiquetado como gguf |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura interna del modelo base Tencent-Hunyuan/HunyuanOCR más allá de su naturaleza multimodal image-text-to-text. La conversión realizada por UGREENDEV genera artefactos RKNN ejecutables sobre el NPU RK1828, con dos variantes diferenciadas por la resolución de entrada de visión (1024x1024 o 512x512) y por la longitud de contexto del LLM (4k o 32k tokens). En ambas variantes se emplea cuantización w4a16 tanto en la torre de visión como en el LLM, con 8 núcleos NPU dedicados a cada componente y KVCache en fp16.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones técnicas específicas de la conversión más allá de la propia cuantización w4a16 y la asignación de núcleos NPU.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a partir de imágenes, con pipeline image-text-to-text.
- Procesamiento de imágenes de entrada a resolución 1024x1024 o 512x512 según la configuración elegida.
- Generación de texto condicionada a imagen (descripción/transcripción), con contexto de 4096 o 32768 tokens.
- Ejecución en NPU Rockchip RK1828 mediante RKNN Runtime v1.1.0.
- Compatibilidad declarada con endpoints conversacionales (tag `endpoints_compatible`).
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).

## Casos de uso

- Digitalización de documentos en dispositivos edge: el modelo puede ejecutarse sobre un SoC con NPU RK1828 para transcribir facturas, formularios o tickets sin depender de la nube, usando la configuración 1024x1024 cuando se requiere mayor fidelidad de reconocimiento.
- Procesamiento de documentos largos en una sola pasada: la variante 512x512 con contexto de 32768 tokens permite encadenar la transcripción de múltiples páginas o mantener contexto extenso en una única sesión de OCR.
- Kioscos y terminales de autoservicio: integración en dispositivos con NPU Rockchip para leer documentos de identidad, tarjetas o códigos impresos en local, con latencia controlada y sin conexión a internet.
- Automatización de archivo físico: escaneo masivo en hardware embebido donde el coste energético y la ausencia de GPU hacen inviable desplegar un VLM de gran tamaño.
- Extracción de texto en entornos industriales o de campo: lectura de etiquetas, placas o señalización en dispositivos autónomos con RK1828, aprovechando la cuantización w4a16 para reducir el consumo de memoria.
- Verificación de integridad en pipelines de despliegue: el repositorio incluye sumas SHA-256 por configuración, lo que permite validar los artefactos antes de instalarlos en flotas de dispositivos.
- Procesamiento de imagen en aplicaciones de accesibilidad: transcripción de texto impreso a voz o texto digital en dispositivos de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU: Rockchip RK1828 (familia RK182X), único chip soportado según la model card.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Núcleos NPU: 8 para visión y 8 para LLM en ambas configuraciones.
- Memoria: no se especifica VRAM/RAM requerida; el repositorio completo ocupa 1,3 GB, con pesos cuantizados w4a16 y KVCache en fp16.
- GPU: no aplica; el modelo está empaquetado para NPU, no para CUDA.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-OCR-HunyuanOCR-1.5 (este) | no disponible | 4k / 32k según config | RKNN (tag gguf) | other | Hugging Face, 253 descargas |
| Tencent-Hunyuan/HunyuanOCR (base) | no disponible | no disponible | no disponible | other | Hugging Face |
| Alternativas OCR edge (p. ej. PaddleOCR, TrOCR) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo solo funciona en chips Rockchip RK1828; no es ejecutable en GPU convencional ni en CPU sin conversión adicional.
- Requiere RKNN Runtime v1.1.0 y driver compatible; versiones distintas pueden provocar fallos.
- La licencia es "other" y remite al LICENSE del modelo base; es necesario revisar los términos del modelo Tencent-Hunyuan/HunyuanOCR y los del RKNN Toolkit/Runtime antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La resolución de visión está fijada por configuración (1024x1024 o 512x512); no se describe soporte para resoluciones arbitrarias.
- El contexto máximo depende de la configuración elegida (4k o 32k tokens); la variante de mayor resolución reduce el contexto a 4096 tokens.
- No hay benchmarks publicados que permitan estimar la precisión del OCR tras la cuantización w4a16.
- El repositorio tiene 253 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- Se recomienda verificar las sumas SHA-256 (`sha256sum -c SHA256SUMS`) antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-OCR-HunyuanOCR-1.5
- Modelo base: https://huggingface.co/Tencent-Hunyuan/HunyuanOCR
- Repositorio de configuración (referenciado en la model card): `HunyuanOCR-1.5-1024x1024-w4a16-8-4096/README.md` y `HunyuanOCR-1.5-512x512-w4a16-8-32768/README.md` dentro del propio repositorio de Hugging Face.
