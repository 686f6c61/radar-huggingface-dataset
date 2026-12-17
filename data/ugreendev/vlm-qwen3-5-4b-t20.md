# UGREENDEV/VLM-Qwen3.5-4B-T20

## Resumen

VLM-Qwen3.5-4B-T20 es una conversión a formato RKNN del modelo multimodal Qwen/Qwen3.5-4B, publicada por UGREENDEV para su ejecución sobre el acelerador NPU RK1828. Se trata de un modelo de visión-lenguaje (VLM) que acepta imagen y texto como entrada y genera texto como salida, cuantizado a w4a16 tanto en la torre de visión como en el LLM y con resolución de imagen fija de 384x384.

El repositorio distribuye dos configuraciones diferenciadas por la gestión de la caché KV: una con contexto de 28.672 tokens y caché en fp16, y otra con contexto de 68.096 tokens (66,5k) y caché KV en int4. Ambas emplean 8 núcleos NPU para visión y 8 para el LLM, y están etiquetadas para el runtime RKNN v1.1.0. El tamaño total del repositorio es de 6,9 GB.

Su relevancia es acotada pero concreta: no es un modelo para servidores GPU, sino una pieza de despliegue edge que permite llevar un VLM de 4B parámetros a hardware con NPU RK1828 manteniendo ventanas de contexto largas mediante cuantización agresiva de pesos y de caché KV.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (torre de visión + LLM), conversión RKNN del modelo base Qwen/Qwen3.5-4B; arquitectura interna del LLM no detallada en la información disponible |
| Parámetros totales | 4B (según el nombre del modelo base Qwen3.5-4B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 28.672 tokens (configuración con KVCache fp16) o 68.096 tokens / 66,5k (configuración con KVCache int4) |
| Tipos de cuantización | w4a16 en visión y en LLM; KVCache fp16 o int4 según configuración |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo fuente); se aplican además los términos de licencia de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); el repo también incluye etiqueta gguf, aunque las configuraciones documentadas son RKNN |
| Resolución de visión | 384x384 |
| Núcleos NPU | Visión: 8; LLM: 8 |
| Chips soportados | RK1828 |
| Versión de runtime | RKNN v1.1.0 |
| Tamaño del repositorio | 6,9 GB |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento propio: se parte de Qwen/Qwen3.5-4B y se transforma a RKNN para ejecución en NPU RK1828. La información disponible no detalla la arquitectura interna del LLM (tipo de atención, número de capas, dimensiones), ni datos de entrenamiento del modelo base, ni si hubo RLHF/DPO. Lo que sí se especifica es la configuración de despliegue: torre de visión a 384x384 con cuantización w4a16, LLM con cuantización w4a16, y dos variantes de caché KV (fp16 para 28k de contexto, int4 para 66,5k).

La innovación técnica destacable es precisamente la gestión de memoria: al cuantizar la caché KV a int4 se multiplica la ventana de contexto efectiva (de 28.672 a 68.096 tokens) sin cambiar el número de núcleos NPU asignados. El repositorio incluye checksums SHA-256 por configuración y un `config.json` con el manifiesto de ficheros, lo que facilita la verificación de integridad en despliegues embebidos.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Comprensión de imágenes a resolución 384x384.
- Conversación multi-turno (etiqueta `conversational`).
- Ventana de contexto larga: hasta 28.672 tokens con caché fp16 o 68.096 tokens con caché int4.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling, modo de razonamiento explícito, audio o vídeo: no disponible en la información proporcionada.

## Casos de uso

- Inspección visual en dispositivos edge: el modelo permite describir o clasificar imágenes capturadas por una cámara conectada a un SoC con NPU RK1828, con la imagen reescalada a 384x384 y el texto generado en local sin depender de la nube.
- Asistencia en documentación técnica con contexto largo: la configuración de 68.096 tokens permite introducir manuales extensos o transcripciones junto a capturas de pantalla y formular preguntas sobre ellos en una única ventana.
- Automatización de atención al cliente en kioscos o terminales: la etiqueta `conversational` y la ventana de 28k permiten mantener conversaciones multi-turno con historial amplio en hardware embebido.
- Moderación y etiquetado de contenido visual: el modelo puede generar descripciones textuales de imágenes para pipelines de moderación o catalogación, ejecutándose en el propio dispositivo.
- Extracción de información de capturas y formularios: combinando imagen y texto de entrada, el modelo puede transcribir o resumir el contenido de capturas de pantalla en aplicaciones de escritorio o móviles con NPU RK1828.
- Prototipado de asistentes multimodales en robótica o domótica: al ser un modelo de 4B cuantizado a w4a16, cabe en el presupuesto de memoria de un SoC y puede integrarse en bucles de percepción-acción con latencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU RK1828 exclusivamente; no se documenta ejecución en GPU.
- Núcleos NPU: 8 para la torre de visión y 8 para el LLM.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión del dispositivo con `rknn-smi -v`.
- Memoria: el repositorio ocupa 6,9 GB; el consumo en ejecución depende de la configuración elegida (la variante con KVCache int4 reduce el uso de memoria frente a la de fp16).
- Despliegue: los ficheros de una configuración deben usarse conjuntamente; se recomienda verificar con `sha256sum -c SHA256SUMS` antes de desplegar.
- Opciones de despliegue en GPU (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato; el artefacto es específico de RKNN.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLM-Qwen3.5-4B-T20 | 4B | 28.672 o 68.096 tokens | RKNN sobre NPU RK1828 | Apache 2.0 (+ términos RKNN) | Hugging Face, 552 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible en esta ficha | Pesos originales para GPU/CPU | Apache 2.0 | Hugging Face |
| Otros VLM de ~4B (p. ej. familia Qwen-VL de 4B) | ~4B | No disponible | safetensors / GGUF | Variable según modelo | Hugging Face |

La comparación con alternativas de la misma categoría no está respaldada por datos de rendimiento en la información disponible; la diferencia clave de esta ficha frente al modelo base es el formato RKNN y la cuantización w4a16 con caché KV int4 opcional.

## Limitaciones y advertencias

- Solo funciona en chips RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU sin reconversión.
- La resolución de visión está fijada en 384x384, lo que limita la lectura de texto pequeño o detalles finos en imágenes.
- La cuantización w4a16 y, especialmente, la caché KV en int4 pueden degradar la calidad de generación frente al modelo base en fp16/bf16.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe sin verificación.
- No hay benchmarks publicados que permitan estimar la pérdida de precisión respecto a Qwen/Qwen3.5-4B.
- Riesgo de alucinación propio de un VLM de 4B cuantizado; en producción conviene validar salidas en tareas críticas.
- La licencia Apache 2.0 del modelo fuente se complementa con los términos de RKNN Toolkit y RKNN Runtime, que deben revisarse antes de uso comercial.
- Es imprescindible usar conjuntamente los ficheros de una misma configuración y verificar los SHA-256 antes del despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/VLM-Qwen3.5-4B-T20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuración 28k (KVCache fp16): `Qwen3.5-4B-384x384-w4a16-8-28672/README.md` dentro del repositorio
- Configuración 66,5k (KVCache int4): `Qwen3.5-4B-384x384-w4a16-8-68096-kv-int4/README.md` dentro del repositorio
- Descarga por revisión: `hf download UGREENDEV/VLM-Qwen3.5-4B-T20 --revision v1.1.0 --local-dir ./VLM-Qwen3.5-4B-T20`
