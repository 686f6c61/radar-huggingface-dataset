# UGREENDEV/LLM-Qwen3.5-9B-T20

## Resumen

LLM-Qwen3.5-9B-T20 es una adaptación del modelo Qwen3.5-9B de Qwen (Alibaba) preparada por UGREENDEV para ejecutarse sobre el chip RK1828 de Rockchip mediante el runtime RKNN. No se trata de un modelo entrenado desde cero, sino de una conversión cuantizada del modelo base a formatos w4a16 (pesos de 4 bits, activaciones de 16 bits) con KVCache en int4, empaquetada en dos segmentos (llm_seg0 y llm_seg1) que se reparten entre dos tarjetas RK1828.

El objetivo del repositorio es habilitar inferencia de texto en hardware embebido con aceleración NPU: cada segmento declara una longitud de contexto de 112.640 tokens (aproximadamente 110k) y 8 núcleos NPU, lo que lo convierte en una opción relevante para despliegues en dispositivos edge que requieren ventanas de contexto muy largas sin GPU dedicada. El repositorio incluye los ficheros de configuración por versión de runtime (v1.1.0), sumas SHA-256 para verificación de integridad y documentación bilingüe en inglés y chino.

La licencia del modelo base es Apache 2.0 y el repositorio se distribuye bajo la misma licencia. El tamaño total del repositorio es de 7,1 GB, coherente con pesos cuantizados a 4 bits de un modelo de 9B parámetros más los ficheros de configuración y checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 9B (según el nombre del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 112.640 tokens (110k) por segmento (llm_seg0 y llm_seg1) |
| Tipos de cuantizacion | w4a16 en ambos segmentos; KVCache int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio incluye también ficheros de configuración y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada de Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros. La adaptación de UGREENDEV no modifica la arquitectura del modelo base, sino que lo compila y cuantiza para el runtime RKNN v1.1.0 y el chip RK1828. La configuración distribuida divide el modelo en dos segmentos (llm_seg0 y llm_seg1), cada uno con 8 núcleos NPU y pesos w4a16, y con KVCache cuantizada a int4 en ambos segmentos. Esta división en dos tarjetas permite repartir tanto los pesos como el estado de la atención entre dos dispositivos RK1828.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la conversión más allá de la propia cuantización w4a16 y la KVCache int4, que son las que permiten reducir la huella de memoria y habilitar contextos de 110k tokens en hardware embebido.

## Capacidades

- Generación de texto y comprensión de lenguaje natural, heredadas del modelo base Qwen3.5-9B.
- Conversación multi-turno (el repositorio está etiquetado como `conversational`).
- Ventana de contexto muy larga: 112.640 tokens por segmento, adecuada para documentos extensos y conversaciones con historial amplio.
- Inferencia en hardware embebido con aceleración NPU (chip RK1828) mediante RKNN Runtime v1.1.0.
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito en la información proporcionada; deben considerarse no disponibles salvo confirmación con el modelo base.
- Multilingüismo: no disponible (el repositorio no declara idiomas soportados).

## Casos de uso

- Asistente conversacional en dispositivo edge: el modelo puede gestionar diálogos multi-turno con historial extenso gracias a su contexto de 110k tokens, ejecutándose íntegramente en dos tarjetas RK1828 sin depender de la nube.
- Procesamiento de documentos largos en local: análisis, resumen y extracción de información de contratos, informes o expedientes que superan ampliamente los contextos típicos de 8k-32k tokens, con la ventaja de mantener los datos en el dispositivo.
- Búsqueda y respuesta sobre bases documentales internas: al soportar contextos de 110k tokens, se pueden insertar varios documentos completos en el prompt para tareas de question answering sin necesidad de un pipeline RAG complejo.
- Automatización de atención al cliente en kioscos o terminales: el modelo puede atender consultas en tiempo real en hardware empotrado, con latencia controlada por la NPU y sin coste de API.
- Generación de texto en productos de consumo con SoC Rockchip: integración en asistentes de voz, electrodomésticos inteligentes o dispositivos industriales que requieren inferencia local y privacidad de datos.
- Prototipado de aplicaciones LLM en entornos sin GPU: útil para desarrolladores que quieren validar flujos de generación de texto sobre placas RK1828 antes de escalar a infraestructura mayor.
- Evaluación de cuantización w4a16 en contexto largo: el repositorio sirve como referencia para medir la degradación de calidad al cuantizar pesos a 4 bits y KVCache a int4 con ventanas de 110k tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chip RK1828 de Rockchip, con dos tarjetas (llm_seg0 y llm_seg1), 8 núcleos NPU por segmento.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar la versión del dispositivo con `rknn-smi -v` antes de ejecutar.
- Memoria: el repositorio ocupa 7,1 GB en disco; la huella en memoria depende de la configuración de dos tarjetas y de la KVCache int4, pero no se proporcionan cifras exactas de VRAM/RAM en la información disponible.
- No está diseñado para GPU consumer (RTX 4090, etc.) ni para despliegue con vLLM, llama.cpp, Ollama o TGI: el formato de pesos es RKNN, específico del runtime de Rockchip.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LLM-Qwen3.5-9B-T20 (este) | 9B | 112.640 tokens por segmento | RKNN (w4a16, KV int4) | Apache 2.0 | RK1828 (2 tarjetas) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible en esta ficha | safetensors (presumible) | Apache 2.0 | GPU/CPU genéricos |
| Alternativas de 9B en formato GGUF | ~9B | variable según configuración | GGUF | variable | CPU/GPU consumer |

La comparativa con modelos de la misma categoría (LLM de ~9B para edge) no está disponible con datos suficientes en la información proporcionada; el modelo base Qwen3.5-9B es la referencia natural, pero sus especificaciones completas no se detallan en este repositorio.

## Limitaciones y advertencias

- El modelo está restringido al chip RK1828 y al runtime RKNN v1.1.0; no es portable a GPU, CPU genérica ni a otros runtimes sin reconversión.
- La cuantización w4a16 y la KVCache int4 pueden introducir degradación de calidad frente al modelo base en tareas de razonamiento complejo o generación precisa; no se publican métricas que cuantifiquen esta pérdida.
- No se declaran idiomas soportados; el soporte multilingüe debe validarse empíricamente antes de usarlo en producción.
- No se documentan capacidades de tool calling, agentes ni visión; no deben asumirse.
- Riesgo de alucinación inherente a los LLM de 9B, especialmente en contextos muy largos donde la atención puede diluirse.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y las condiciones del modelo base Qwen3.5-9B.
- Es obligatorio usar conjuntamente todos los ficheros del directorio de configuración seleccionado y verificar los checksums SHA-256 antes del despliegue.
- El repositorio tiene pocas descargas (274) y ningún like, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/LLM-Qwen3.5-9B-T20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentación de configuración (inglés): `Qwen3.5-9B-w4a16-8-112640-normal-kv-int4-2cards/README.md` dentro del repositorio
- Documentación de configuración (chino): `Qwen3.5-9B-w4a16-8-112640-normal-kv-int4-2cards/README_CN.md` dentro del repositorio
- Checksums: `Qwen3.5-9B-w4a16-8-112640-normal-kv-int4-2cards/SHA256SUMS` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio
