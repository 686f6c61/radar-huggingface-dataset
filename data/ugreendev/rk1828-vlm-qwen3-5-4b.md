# UGREENDEV/RK1828-VLM-Qwen3.5-4B

## Resumen

RK1828-VLM-Qwen3.5-4B es una conversión a formato RKNN del modelo multimodal Qwen/Qwen3.5-4B, publicada por UGREENDEV para su ejecución sobre el chip NPU RK1828. El repositorio no contiene pesos genéricos de Hugging Face, sino artefactos compilados y cuantizados específicamente para el runtime RKNN v1.1.0 de Rockchip, con dos configuraciones disponibles que difieren en la longitud de contexto y en el formato de la caché KV.

El modelo base es un VLM de 4.000 millones de parámetros aproximadamente, capaz de procesar entradas de imagen y texto y generar texto. La conversión aplica cuantización w4a16 (pesos en 4 bits, activaciones en 16 bits) tanto a la torre de visión como al modelo de lenguaje, y utiliza 8 núcleos NPU en cada componente. Las dos configuraciones ofrecidas cubren contextos de 28.672 y 68.096 tokens, esta última con caché KV en int4 para reducir el consumo de memoria.

Su relevancia radica en que permite desplegar un VLM de 4B en hardware embebido con NPU RK1828, un escenario habitual en dispositivos de borde, cámaras inteligentes y terminales industriales donde no hay GPU dedicada. El repositorio ocupa 6,9 GB e incluye documentación de configuración, manifiestos y sumas de verificación SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (torre de visión + LLM transformer), convertido a RKNN |
| Parámetros totales | ~4B (según modelo base Qwen/Qwen3.5-4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 28.672 tokens (config. fp16 KV) / 68.096 tokens (config. int4 KV) |
| Tipos de cuantización | w4a16 (visión y LLM); caché KV en fp16 o int4 según configuración |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base); se aplican además los términos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0), con config.json y SHA256SUMS por configuración |
| Resolución de visión | 384x384 |
| Núcleos NPU | 8 (visión) + 8 (LLM) |
| Chips soportados | RK1828 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un VLM compuesto por una torre de visión y un modelo de lenguaje transformer. La conversión a RKNN no reentrena el modelo: compila y cuantiza los grafos para el NPU RK1828, fijando la resolución de entrada de visión en 384x384 y aplicando cuantización w4a16 a ambos componentes. La caché KV del LLM se almacena en fp16 en la configuración de 28.672 tokens y en int4 en la de 68.096 tokens, lo que permite cuadruplicar aproximadamente la ventana de contexto a costa de precisión en la atención.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales en la conversión más allá de la propia cuantización w4a16 y la gestión de la caché KV en dos precisiones. El repositorio incluye dos directorios de configuración (`Qwen3.5-4B-384x384-w4a16-8-28672` y `Qwen3.5-4B-384x384-w4a16-8-68096-kv-int4`) con su propio config.json y sumas SHA-256.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes a resolución 384x384.
- Conversación multi-turno con ventanas de contexto de 28.672 o 68.096 tokens.
- Razonamiento y generación de código heredados del modelo base Qwen3.5-4B (no verificados en la documentación de la conversión).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inspección visual en dispositivos de borde: el modelo se ejecuta sobre el NPU RK1828 y permite clasificar o describir imágenes capturadas por cámaras integradas en equipos industriales o domésticos sin necesidad de GPU ni conexión a la nube.
- Asistentes de accesibilidad en terminales dedicados: con 28.672 tokens de contexto, el modelo puede mantener conversaciones largas describiendo escenas o leyendo documentos capturados por cámara en un dispositivo con NPU.
- Análisis de documentos extensos con imágenes: la configuración de 68.096 tokens con caché KV int4 permite procesar manuales, informes o expedientes con múltiples figuras en una sola pasada.
- Automatización de control de calidad: integrado en una línea de producción, el VLM puede revisar imágenes de piezas a 384x384 y emitir descripciones o alertas textuales en tiempo real sobre el NPU.
- Terminales de atención en punto de venta: el modelo puede interpretar capturas de tickets o productos y responder preguntas del usuario en un dispositivo empotrado con RK1828.
- Robótica y vehículos autónomos de baja potencia: la ventana de contexto larga y la cuantización w4a16 permiten mantener memoria de interacciones y observaciones previas en plataformas con presupuesto energético reducido.
- Prototipado de aplicaciones VLM en hardware Rockchip: el repositorio ofrece artefactos listos para el runtime RKNN v1.1.0 con sumas SHA-256, lo que facilita la verificación de integridad en pipelines de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (NPU de Rockchip). No es ejecutable en GPU convencional ni en CPU mediante llama.cpp, Ollama o vLLM, ya que los pesos están en formato RKNN.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v`.
- Núcleos NPU: 8 para la torre de visión y 8 para el LLM en ambas configuraciones.
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio completo ocupa 6,9 GB y cada configuración se descarga por separado.
- Cabe en GPU consumer: no aplica; requiere NPU RK1828.
- Opciones de despliegue: únicamente RKNN Runtime v1.1.0 sobre RK1828. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK1828-VLM-Qwen3.5-4B (este) | ~4B | 28.672 / 68.096 | RKNN | Apache 2.0 | NPU RK1828 |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | safetensors | Apache 2.0 | GPU/CPU genéricos |
| Otros VLM de 4B en formato GGUF | ~4B | variable | GGUF | variable | CPU/GPU consumer |

La comparación directa con alternativas en formato RKNN para RK1828 no está disponible en la información proporcionada. Frente al modelo base Qwen/Qwen3.5-4B, la conversión sacrifica portabilidad (solo RK1828) y precisión (cuantización w4a16) a cambio de ejecución en NPU embebida. Frente a VLM en GGUF, la diferencia clave es el hardware objetivo: GGUF se ejecuta en CPU/GPU, mientras que este repositorio requiere RKNN Runtime.

## Limitaciones y advertencias

- Ejecución restringida al chip RK1828 y al runtime RKNN v1.1.0; no es portable a GPU, CPU ni a otros NPU sin reconversión.
- La cuantización w4a16 introduce pérdida de precisión respecto al modelo base, especialmente en tareas de razonamiento numérico o generación de código.
- La configuración de 68.096 tokens usa caché KV en int4, lo que puede degradar la calidad en contextos muy largos.
- La resolución de visión está fijada en 384x384, insuficiente para tareas que requieran leer texto pequeño o detalles finos.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base en la información proporcionada.
- Riesgo de alucinación inherente a modelos de 4B cuantizados; no se han publicado evaluaciones específicas de la conversión.
- La licencia Apache 2.0 del modelo base se complementa con los términos del RKNN Toolkit y RKNN Runtime, que deben revisarse para uso comercial.
- Es obligatorio verificar las sumas SHA-256 con `sha256sum -c SHA256SUMS` antes de desplegar; el autor indica desplegar solo si todas las entradas muestran `OK`.
- Los archivos de una configuración deben usarse conjuntamente; mezclar directorios puede provocar fallos de carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK1828-VLM-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Descarga por revisión: `hf download UGREENDEV/VLM-Qwen3.5-4B-T20 --revision v1.1.0 --local-dir ./VLM-Qwen3.5-4B-T20`
- Documentación de configuración (inglés): `Qwen3.5-4B-384x384-w4a16-8-28672/README.md` y `Qwen3.5-4B-384x384-w4a16-8-68096-kv-int4/README.md` dentro del repositorio
- Documentación de configuración (chino): `README_CN.md` en cada subdirectorio de configuración
