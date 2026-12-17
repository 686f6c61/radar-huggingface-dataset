# UGREENDEV/LLM-Hunyuan-MT-7B-T20

## Resumen

LLM-Hunyuan-MT-7B-T20 es una conversión a RKNN del modelo Tencent-Hunyuan/Hunyuan-MT-7B, publicada por UGREENDEV para su ejecución en el chip NPU RK1828 de Rockchip. El modelo original es un LLM de 7.000 millones de parámetros orientado a traducción automática y generación de texto, y esta versión lo empaqueta en formato RKNN con cuantización w4a16 para aprovechar los 8 núcleos NPU del RK1828.

La relevancia de esta ficha radica en que no se trata de un modelo entrenado desde cero, sino de una distribución de inferencia para hardware embebido: el repositorio (5,6 GB) incluye los artefactos RKNN, el runtime v1.1.0, checksums SHA-256 y la documentación de configuración. El contexto operativo está limitado a 3584 tokens con KVCache en fp16, lo que condiciona los casos de uso a tareas de traducción y generación de texto de longitud moderada en dispositivos con NPU RK1828.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Hunyuan-MT-7B; detalles de capas no disponibles en la información proporcionada) |
| Parametros totales | 7B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 3584 tokens (3.5k) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | other (Tencent Hunyuan Community License Agreement para el modelo base) |
| Formato de pesos | RKNN (runtime v1.1.0), KVCache en fp16 |

## Arquitectura y entrenamiento

El modelo subyacente es Tencent-Hunyuan/Hunyuan-MT-7B, un LLM de 7.000 millones de parámetros de arquitectura transformer decoder-only orientado a traducción automática y generación de texto. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución específica de esta ficha es la conversión a RKNN para el chip RK1828: el repositorio proporciona una configuración `Hunyuan-MT-7B-w4a16-8-3584` con cuantización w4a16, 8 núcleos NPU y KVCache en fp16. El runtime RKNN v1.1.0 y el driver correspondiente son requisitos obligatorios, y la versión del dispositivo debe verificarse con `rknn-smi -v` antes de ejecutar. Los archivos de una configuración deben usarse conjuntamente y validarse con `sha256sum -c SHA256SUMS`.

## Capacidades

- Generación de texto y traducción automática (capacidad principal del modelo base Hunyuan-MT-7B).
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base está orientado a traducción, pero no se detallan los idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Traducción automática en dispositivos embebidos: el modelo base Hunyuan-MT-7B está especializado en traducción, y esta versión RKNN permite ejecutarlo en el NPU RK1828 de Rockchip sin depender de la nube, con un contexto de 3584 tokens adecuado para párrafos y documentos cortos.
- Asistentes conversacionales en hardware local: la etiqueta `conversational` y el soporte de endpoints permiten integrar el modelo en aplicaciones de chat multi-turno sobre dispositivos con RK1828, manteniendo la conversación dentro de la ventana de 3584 tokens.
- Procesamiento de texto en el borde (edge computing): al ejecutarse en NPU con cuantización w4a16, el modelo puede desplegarse en equipos con restricciones de consumo y sin conectividad, por ejemplo en tareas de resumen o reescritura de texto.
- Integración en pipelines de traducción por lotes: el formato RKNN y los checksums SHA-256 facilitan la verificación de integridad y el despliegue reproducible en flotas de dispositivos RK1828.
- Prototipado de aplicaciones de generación de texto en NPU: los desarrolladores pueden validar el comportamiento del modelo en el runtime RKNN v1.1.0 antes de portar cargas de trabajo a producción.
- Evaluación comparativa de cuantización w4a16: el repositorio permite medir la degradación de calidad frente al modelo base Hunyuan-MT-7B en tareas de traducción y generación, con KVCache en fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 5,6 GB y la cuantización w4a16 reduce el peso de los parámetros a 4 bits.
- Hardware objetivo: chip NPU RK1828 de Rockchip, con 8 núcleos NPU en la configuración `Hunyuan-MT-7B-w4a16-8-3584`.
- GPU recomendadas: no aplica; el modelo está empaquetado en formato RKNN para NPU RK1828, no para GPU convencionales.
- Cabe en consumer GPU: no disponible; la distribución está orientada a NPU RK1828.
- Opciones de despliegue: RKNN Runtime v1.1.0 con el driver correspondiente; verificar la versión del dispositivo con `rknn-smi -v`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLM-Hunyuan-MT-7B-T20 (esta ficha) | 7B | 3584 tokens | RKNN (w4a16) | other (Tencent Hunyuan Community License) | Hugging Face, 247 descargas |
| Tencent-Hunyuan/Hunyuan-MT-7B | 7B | no disponible | no disponible | Tencent Hunyuan Community License Agreement | ModelScope |
| Alternativas de traducción de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otras distribuciones RKNN para RK1828 no está disponible en la información proporcionada. El modelo base Hunyuan-MT-7B es la referencia natural, pero no se detallan sus especificaciones completas en esta ficha.

## Limitaciones y advertencias

- La licencia es "other" y está sujeta a la Tencent Hunyuan Community License Agreement del modelo base; es necesario revisar `LICENSE` y `Notice` en el repositorio antes de cualquier uso comercial.
- El uso también está sujeto a los términos de licencia del RKNN Toolkit y del RKNN Runtime.
- Compatibilidad restringida al chip RK1828; no es un modelo portable a otras NPU o GPU sin reconversión.
- Es obligatorio usar el RKNN Runtime y el driver correspondientes (v1.1.0) y verificar la versión del dispositivo con `rknn-smi -v` antes de ejecutar.
- Los archivos de una configuración deben usarse conjuntamente; mezclar archivos de distintas configuraciones puede provocar fallos.
- La ventana de contexto de 3584 tokens limita el procesamiento de documentos largos y conversaciones extensas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados en la información proporcionada.
- El número de descargas (247) y de likes (0) es bajo, por lo que la validación comunitaria de esta conversión es limitada.
- El repositorio se actualizó por última vez el 2026-12-17; conviene comprobar si existen revisiones más recientes del runtime o de la configuración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/LLM-Hunyuan-MT-7B-T20
- Modelo base en ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hunyuan-MT-7B
- Documentación de configuración (inglés): `Hunyuan-MT-7B-w4a16-8-3584/README.md` dentro del repositorio
- Documentación de configuración (chino): `Hunyuan-MT-7B-w4a16-8-3584/README_CN.md` dentro del repositorio
- Licencia y atribución: `LICENSE` y `Notice` en la raíz del repositorio
