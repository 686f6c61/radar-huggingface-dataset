# UGREENDEV/RK182X-LLM-Qwen3-4B-Instruct-2507

## Resumen

RK182X-LLM-Qwen3-4B-Instruct-2507 es una conversión a formato RKNN del modelo Qwen3-4B-Instruct-2507 de Qwen, publicada por UGREENDEV para su ejecución sobre el acelerador NPU RK1828 de Rockchip. No se trata de un modelo entrenado desde cero, sino de una cuantización y compilación específica para hardware embebido con el runtime RKNN v1.1.0, orientada a despliegues en dispositivos con NPU en lugar de GPU.

El repositorio ofrece dos configuraciones con cuantización de pesos w4a16 y 8 núcleos NPU: una con contexto de 16.896 tokens y KVCache en fp16, y otra con contexto de 39.424 tokens y KVCache en int4. El tamaño total del repositorio es de 3,3 GB y la licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que permite ejecutar un modelo de 4.000 millones de parámetros en un SoC con NPU dedicada, algo poco habitual en el ecosistema open source, donde la mayoría de cuantizaciones se distribuyen en GGUF para CPU o GPU. Está pensado para desarrolladores que integran inferencia LLM local en dispositivos UGREEN con chip RK1828.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507), compilada como RKNN |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.896 tokens (config. KVCache fp16) / 39.424 tokens (config. KVCache int4) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache fp16 o int4 según configuración |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 (modelo base); aplican además los términos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0), con ficheros de configuración y manifiesto `config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros desarrollado por Qwen y ajustado para instrucciones en su versión 2507. UGREENDEV no ha entrenado el modelo: ha realizado una conversión a RKNN con cuantización w4a16 y compilación para 8 núcleos NPU del chip RK1828, usando el RKNN Runtime v1.1.0.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas propias de esta conversión más allá de la cuantización de pesos a 4 bits con activaciones en 16 bits y la elección entre KVCache fp16 o int4 para ampliar el contexto efectivo de 16,5k a 38,5k tokens.

## Capacidades

- Generación de texto conversacional en modo instruct, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y resolución de problemas de complejidad media, limitado por el tamaño de 4B parámetros.
- Generación de código y respuesta a preguntas técnicas, según las capacidades del modelo base.
- Soporte multilingüe: no confirmado en la información proporcionada para esta conversión.
- Ejecución en NPU RK1828 con 8 núcleos, sin necesidad de GPU.
- Gestión de contexto largo mediante la configuración con KVCache int4 (hasta 39.424 tokens).
- No se documenta soporte de tool calling, agentes, visión ni audio en esta ficha.

## Casos de uso

- Asistentes conversacionales en dispositivos UGREEN con chip RK1828: el modelo se ejecuta íntegramente en la NPU local, lo que permite atención al cliente o asistentes de voz sin enviar datos a la nube, con contextos de hasta 16,5k o 38,5k tokens según configuración.
- Procesamiento de documentos largos en el borde: la variante con KVCache int4 y 39.424 tokens permite resumir contratos, informes o transcripciones en dispositivos con memoria limitada, sin depender de servidores externos.
- Automatización de tareas de oficina en hardware empotrado: generación de borradores de correos, resúmenes de reuniones y extracción de información estructurada en un SoC con NPU, aprovechando la cuantización w4a16 para reducir el consumo energético.
- Integración en aplicaciones de domótica o electrodomésticos inteligentes con UGREEN: el modelo puede gestionar diálogos multi-turno breves y comandos en lenguaje natural dentro del propio dispositivo.
- Prototipado de pipelines de inferencia local para investigación: útil para evaluar el rendimiento de LLM de 4B en NPU frente a CPU o GPU, con el runtime RKNN v1.1.0 como referencia.
- Despliegue en entornos sin conectividad: aplicaciones de campo, vehículos o instalaciones industriales donde no hay acceso a internet y se requiere un modelo instruct local con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip compatible: RK1828 exclusivamente, según la model card.
- Núcleos NPU: 8 núcleos utilizados en ambas configuraciones.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 3,3 GB en disco, pero no se detalla el consumo en tiempo de ejecución.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; se recomienda verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para despliegue con vLLM, llama.cpp, Ollama o TGI: el formato RKNN es específico del ecosistema Rockchip.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación de integridad: el repositorio incluye `SHA256SUMS` por configuración; se debe comprobar con `sha256sum -c SHA256SUMS` antes del despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-LLM-Qwen3-4B-Instruct-2507 (este) | 4B | 16.896 / 39.424 tokens | RKNN (w4a16) | Apache 2.0 | Hugging Face, 303 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | safetensors (original) | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF de Qwen3-4B | 4B | depende de la variante | GGUF | Apache 2.0 | Hugging Face (terceros) |

La comparativa se limita al modelo base y a cuantizaciones GGUF genéricas, ya que no se dispone de datos de otros modelos convertidos a RKNN para RK1828 en la información proporcionada.

## Limitaciones y advertencias

- Hardware restringido: solo funciona en el chip RK1828 con RKNN Runtime v1.1.0; no es portable a GPU, CPU convencional ni otros aceleradores sin reconversión.
- Dependencia de versión: es obligatorio usar el runtime y el driver correspondientes; una discrepancia de versión puede impedir la carga del modelo.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar configuraciones (por ejemplo, KVCache fp16 e int4) no está soportado.
- Riesgo de alucinación inherente a un modelo de 4B parámetros, mayor que en modelos de mayor tamaño.
- Idiomas soportados no confirmados en la información disponible; conviene validar el comportamiento en castellano antes de producción.
- La cuantización w4a16 puede degradar la calidad respecto al modelo base en tareas de razonamiento complejo o generación de código.
- Licencia Apache 2.0 para el modelo, pero se aplican además los términos de licencia del RKNN Toolkit y del RKNN Runtime, que deben revisarse para uso comercial.
- Sin datos publicados de benchmarks ni de latencia/throughput en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen3-4B-Instruct-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentación de configuración (inglés): `Qwen3-4B-Instruct-2507-w4a16-8-16896/README.md` y `Qwen3-4B-Instruct-2507-w4a16-8-39424-kv-int4/README.md` dentro del repositorio
- Documentación de configuración (chino): `README_CN.md` en cada subdirectorio de configuración
