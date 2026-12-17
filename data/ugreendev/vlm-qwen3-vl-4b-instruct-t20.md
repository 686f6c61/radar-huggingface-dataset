# UGREENDEV/VLM-Qwen3-VL-4B-Instruct-T20

## Resumen

VLM-Qwen3-VL-4B-Instruct-T20 es una conversión a formato RKNN del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por el usuario UGREENDEV. Se trata de un modelo de visión-lenguaje (VLM) de 4.000 millones de parámetros que procesa entradas de imagen y texto y genera texto, empaquetado específicamente para su ejecución en el acelerador NPU RK1828 mediante RKNN Runtime v1.1.0.

El repositorio no distribuye los pesos en safetensors ni GGUF estándar, sino dos configuraciones RKNN precompiladas que combinan cuantización w4a16 (4 bits de pesos, 16 bits de activaciones) tanto en la torre de visión como en el LLM, con resolución de imagen fija de 384x384 y 8 núcleos NPU asignados a cada componente. Las dos variantes difieren en la longitud de contexto y el formato de la caché KV: una ofrece 14.336 tokens con caché en fp16 y otra 34.816 tokens con caché cuantizada a int4.

Su relevancia radica en que permite desplegar un VLM de 4B en hardware de borde con NPU RK1828, algo que no es posible con los formatos convencionales de Hugging Face. El modelo está pensado para integradores que trabajan con el ecosistema RKNN Toolkit y necesitan inferencia multimodal local con presupuesto de memoria reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen3-VL-4B-Instruct (transformer multimodal, torre de visión + LLM) |
| Parametros totales | 4B (según el modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 14.336 tokens (variante fp16 KV) o 34.816 tokens (variante int4 KV) |
| Tipos de cuantizacion | w4a16 en visión y LLM; caché KV en fp16 o int4 según variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base); se aplican además los términos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0), no safetensors ni GGUF |
| Resolución de visión | 384x384 fija |
| Núcleos NPU | 8 para visión, 8 para LLM |
| Chip soportado | RK1828 |
| Tamaño del repositorio | 3,6 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del Qwen3-VL-4B-Instruct original: conserva la arquitectura multimodal del modelo base (torre de visión que codifica la imagen a 384x384 y un LLM de 4B parámetros que consume los tokens visuales junto con el texto), pero los pesos se han transformado a formato RKNN con cuantización w4a16. No se ha realizado entrenamiento adicional ni ajuste fino en esta conversión; el autor indica explícitamente que se trata de un modelo cuantizado derivado del original.

La innovación técnica relevante no está en el entrenamiento sino en el empaquetado para NPU: dos configuraciones diferenciadas por la gestión de la caché KV (fp16 para 14k de contexto, int4 para 34k) y por el reparto de núcleos NPU entre visión y LLM. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text), con pipeline declarado `image-text-to-text`.
- Comprensión visual: descripción de imágenes, respuesta a preguntas sobre contenido visual y razonamiento multimodal, heredados del modelo base Qwen3-VL-4B-Instruct.
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes, matemáticas o código: no disponibles en la documentación de esta conversión; dependen de las del modelo base, pero no se detallan aquí.

## Casos de uso

- Inspección visual en dispositivos de borde: el modelo se ejecuta en NPU RK1828 con cuantización w4a16, lo que permite clasificar o describir imágenes capturadas por cámaras locales sin enviar datos a la nube, siempre que la imagen se redimensione a 384x384.
- Asistencia en línea de producción: con 14k o 34k tokens de contexto, el modelo puede mantener conversaciones multi-turno sobre una imagen fija (por ejemplo, una pieza defectuosa) y responder preguntas sucesivas del operario.
- Digitalización de documentos cortos: extracción de texto y estructura de etiquetas o formularios fotografiados, usando la variante de 34k tokens para incluir instrucciones extensas junto con la imagen.
- Kioscos interactivos con reconocimiento visual: el formato RKNN y el bajo consumo de la NPU permiten integrar el modelo en terminales con pantalla táctil que respondan a preguntas sobre lo que enfoca la cámara.
- Control de calidad automatizado: análisis de imágenes de producto en cadenas de montaje, comparando la descripción generada con criterios predefinidos en el prompt.
- Prototipado de asistentes multimodales en hardware embebido: gracias a la compatibilidad con endpoints, se puede exponer el modelo como servicio local y consumirlo desde aplicaciones móviles o de escritorio en la misma red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (única plataforma soportada). No es ejecutable en GPU convencional ni en CPU con los formatos incluidos.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Memoria: el repositorio ocupa 3,6 GB; el peso real en NPU depende de la variante (w4a16 en visión y LLM, más caché KV en fp16 o int4).
- Núcleos NPU: 8 para visión y 8 para LLM en ambas configuraciones.
- Despliegue: exclusivamente mediante RKNN Toolkit/Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| VLM-Qwen3-VL-4B-Instruct-T20 | 4B | 14k / 34k | RKNN (w4a16) | Apache 2.0 | RK1828 NPU |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible en esta ficha | safetensors (original) | Apache 2.0 | GPU/CPU genérica |
| Otras conversiones RKNN de VLMs | no disponible | no disponible | RKNN | variable | RK1828 NPU |

La comparación directa con el modelo base Qwen3-VL-4B-Instruct es la más relevante: esta conversión sacrifica resolución de imagen (fijada a 384x384) y cuantiza a 4 bits para ganar ejecutabilidad en NPU. Frente a otros VLM de 4B en formato estándar, la ventaja es el despliegue en hardware de borde; la desventaja es la dependencia total del chip RK1828 y del runtime RKNN.

## Limitaciones y advertencias

- Solo funciona en RK1828 con RKNN Runtime v1.1.0; no es portable a GPU, CPU u otras NPU.
- La resolución de imagen está fijada a 384x384, lo que limita la lectura de texto pequeño o detalles finos en las imágenes.
- La cuantización w4a16 puede degradar la precisión respecto al modelo base en tareas de razonamiento visual complejo.
- La variante con caché KV int4 (34k de contexto) puede introducir pérdida de calidad adicional en contextos largos frente a la variante fp16.
- Los idiomas soportados no están documentados en esta conversión; deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 del modelo base se complementa con los términos de licencia de RKNN Toolkit y RKNN Runtime, que deben revisarse antes de uso comercial.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de esta cuantización.
- Es necesario verificar las sumas SHA-256 (`sha256sum -c SHA256SUMS`) antes del despliegue y usar conjuntamente todos los ficheros de la configuración seleccionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/VLM-Qwen3-VL-4B-Instruct-T20
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Documentación de configuración (inglés): `Qwen3-VL-4B-Instruct-384x384-w4a16-8-14336/README.md` y `Qwen3-VL-4B-Instruct-384x384-w4a16-8-34816-kv-int4/README.md` dentro del repositorio
- Documentación de configuración (chino): `README_CN.md` en cada subdirectorio de configuración
