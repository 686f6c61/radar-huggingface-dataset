# UGREENDEV/RK182X-VLM-Qwen3-VL-2B-Instruct

## Resumen

RK182X-VLM-Qwen3-VL-2B-Instruct es una conversión a formato RKNN del modelo multimodal Qwen/Qwen3-VL-2B-Instruct, publicada por UGREENDEV para su ejecución sobre el acelerador NPU RK1828 de Rockchip. No se trata de un modelo entrenado desde cero, sino de una cuantización y empaquetado específico para hardware embebido: el repositorio incluye dos configuraciones con cuantización de pesos w4a16 tanto en el codificador visual como en el LLM, con 8 núcleos NPU asignados a cada componente.

El modelo resuelve el problema de desplegar un VLM de 2.000 millones de parámetros en dispositivos de borde con recursos limitados, ofreciendo ventanas de contexto de 28.672 y 66.560 tokens según la configuración (esta última con KVCache en int4). Es relevante porque permite inferencia imagen-texto local en placas RK1828 sin depender de GPU ni de servicios en la nube, con resolución de visión fijada en 384x384 píxeles.

El repositorio ocupa 2,1 GB e incluye los ficheros de configuración, checksums SHA-256 y documentación en inglés y chino. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen3-VL (transformer multimodal, codificador visual + LLM); conversión RKNN para NPU RK1828 |
| Parametros totales | 2B (según el modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 28.672 tokens (configuración KVCache fp16) o 66.560 tokens (configuración KVCache int4) |
| Tipos de cuantizacion | w4a16 en visión y LLM; KVCache fp16 o int4 según configuración |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); el repo también incluye tags gguf |
| Resolucion de vision | 384x384 |
| Nucleos NPU | 8 (visión) + 8 (LLM) |
| Chips soportados | RK1828 |
| Version de runtime RKNN | v1.1.0 |

## Arquitectura y entrenamiento

El modelo es una conversión del VLM Qwen3-VL-2B-Instruct de Qwen, que combina un codificador visual con un LLM de 2.000 millones de parámetros. La conversión a RKNN aplica cuantización de pesos w4a16 (pesos de 4 bits, activaciones de 16 bits) tanto al componente de visión como al LLM, y fija la entrada visual a 384x384 píxeles. Cada componente se despliega sobre 8 núcleos NPU del chip RK1828.

No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) en la documentación proporcionada. La innovación principal de esta publicación es el empaquetado para hardware: dos configuraciones diferenciadas por la precisión de la KVCache (fp16 para 28k tokens, int4 para 65k tokens), con verificación de integridad mediante SHA-256 y compatibilidad con el runtime RKNN v1.1.0.

## Capacidades

- Generación de texto e inferencia imagen-texto (pipeline `image-text-to-text`).
- Comprensión de imágenes a resolución 384x384.
- Conversación multi-turno (tag `conversational`).
- Ventana de contexto extensa: hasta 28.672 o 66.560 tokens según configuración.
- Razonamiento y descripción visual heredados del modelo base Qwen3-VL-2B-Instruct.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, agentes, audio o modo thinking.

## Casos de uso

- Inspección visual en dispositivos de borde: el modelo puede analizar imágenes capturadas por cámaras locales en placas RK1828 y generar descripciones o respuestas en lenguaje natural, sin conexión a la nube, gracias a su empaquetado RKNN y cuantización w4a16.
- Asistencia en robótica y automatización industrial: con 8 núcleos NPU dedicados a visión y 8 al LLM, permite interpretar escenas en tiempo real para tareas de navegación o control de calidad en línea de producción.
- Digitalización de documentos en kioscos o terminales: la ventana de contexto de hasta 65k tokens (con KVCache int4) permite procesar documentos extensos junto con su representación visual en un único dispositivo empotrado.
- Chat multimodal en electrodomésticos o paneles inteligentes: el tag `conversational` y la licencia Apache 2.0 facilitan integrar un asistente visual en productos de consumo con hardware Rockchip.
- Verificación de accesibilidad: descripción automática de imágenes para usuarios con discapacidad visual en dispositivos de bajo consumo, aprovechando la resolución 384x384 suficiente para escenas cotidianas.
- Prototipado de aplicaciones VLM en entornos sin GPU: los ficheros RKNN con checksums SHA-256 permiten desplegar de forma reproducible en placas RK1828 para pruebas de concepto y validación de pipelines de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chip NPU RK1828 (Rockchip), con 8 núcleos NPU para visión y 8 para el LLM.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en dispositivo con `rknn-smi -v`.
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio completo ocupa 2,1 GB, y cada configuración se descarga por separado.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para despliegue en vLLM, llama.cpp, Ollama o TGI: el formato es RKNN y requiere el runtime de Rockchip.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: las dos configuraciones (28k con KVCache fp16 y 65k con KVCache int4) se distribuyen en subdirectorios independientes dentro del repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK182X-VLM-Qwen3-VL-2B-Instruct (este) | 2B | 28k / 65k | RKNN | Apache 2.0 | NPU RK1828 |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible | safetensors (original) | Apache 2.0 | GPU / CPU genérica |
| Otros VLM de 2B en formato GGUF | ~2B | variable | GGUF | variable | CPU / GPU consumer |

La diferencia clave frente al modelo base es el formato RKNN y la cuantización w4a16 orientada a NPU, lo que sacrifica portabilidad en GPU a cambio de eficiencia en hardware embebido RK1828. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo es ejecutable en chips RK1828 con RKNN Runtime v1.1.0 y driver compatible; no funciona en GPU ni en runtimes estándar como vLLM o llama.cpp.
- La resolución de visión está fijada en 384x384, lo que limita la lectura de texto pequeño o detalles finos en imágenes.
- La cuantización w4a16 introduce pérdida de precisión frente al modelo base en fp16/bf16; no se documenta el impacto exacto en calidad.
- La configuración de 65k tokens usa KVCache int4, con posible degradación adicional en contextos largos.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar ficheros de configuraciones distintas puede fallar.
- Riesgo de alucinación inherente al modelo base Qwen3-VL-2B-Instruct; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0 para el modelo, pero el RKNN Toolkit y RKNN Runtime tienen sus propios términos que también aplican.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-Qwen3-VL-2B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Documentación de configuración (inglés): `Qwen3-VL-2B-Instruct-384x384-w4a16-8-28672/README.md` y `Qwen3-VL-2B-Instruct-384x384-w4a16-8-66560-kv-int4/README.md` dentro del repositorio
- Documentación de configuración (chino): `README_CN.md` en cada subdirectorio de configuración
