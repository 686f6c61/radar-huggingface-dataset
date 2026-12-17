# UGREENDEV/RK1828-LLM-Qwen3.8-27B

## Resumen

UGREENDEV/RK1828-LLM-Qwen3.8-27B es una compilación del modelo Qwen3.8-27B de Qwen adaptada para ejecutarse en el chip RK1828 mediante el runtime RKNN (versión v1.1.0). No se trata de un modelo entrenado desde cero, sino de una cuantización y empaquetado específico para NPU: los pesos se distribuyen en cuatro segmentos (`llm_seg0` a `llm_seg3`), cada uno con cuantización w4a16 y caché KV en int4, con una longitud de contexto de 51.200 tokens por segmento.

El repositorio ocupa 18,0 GB e incluye únicamente los artefactos necesarios para desplegar la parte de lenguaje (texto) del modelo base en hardware RK1828, junto con ficheros de configuración (`config.json`), sumas de verificación SHA-256 y la licencia Apache 2.0 heredada del modelo original. La relevancia de esta ficha radica en que documenta una variante de despliegue en borde (edge) de un modelo de 27B parámetros, algo poco habitual en el ecosistema open source.

La información pública disponible es limitada: no se detallan parámetros activos, composición del dataset, benchmarks ni idiomas soportados más allá de lo que indica la model card. Los datos que faltan se marcan explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.8-27B; empaquetado para NPU RK1828 con 4 segmentos) |
| Parametros totales | 27B (según el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | 51.200 tokens por segmento (llm_seg0 a llm_seg3) |
| Tipos de cuantizacion | w4a16 en los cuatro segmentos; KVCache en int4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y RKNN (tags del repo: gguf, rknn); artefactos por segmento en directorios de configuración |
| Runtime | RKNN Runtime v1.1.0 |
| Chip soportado | RK1828 (4 tarjetas, 8 núcleos NPU por segmento) |
| Tamano del repositorio | 18,0 GB |
| Descargas / likes | 254 descargas, 0 likes |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.8-27B ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO, etc.). Lo único documentado es el esquema de despliegue: el modelo se divide en cuatro segmentos (`llm_seg0`, `llm_seg1`, `llm_seg2`, `llm_seg3`), cada uno con 8 núcleos NPU, cuantización w4a16 para los pesos y caché KV en int4, con una ventana de contexto de 51.200 tokens por segmento. La configuración se etiqueta como `normal-kv-int4-4cards`, lo que indica un despliegue distribuido en cuatro tarjetas RK1828.

No hay información sobre innovaciones técnicas del modelo base (decodificación especulativa, atención lineal, modo thinking, etc.) en la documentación proporcionada. Cualquier afirmación al respecto sería especulativa y no se incluye.

## Capacidades

- Generación de texto en modo conversacional (tag `conversational` en el repo).
- Procesamiento de contexto largo: 51.200 tokens por segmento, lo que permite ventanas amplias en tareas de comprensión y generación.
- Ejecución en NPU RK1828 con cuantización de 4 bits en pesos y caché KV, orientada a despliegue en borde.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con APIs de inferencia estándar.
- Capacidades de tool calling, agentes, visión, audio, matemáticas o código: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo puede gestionar diálogos multi-turno con hasta 51.200 tokens de contexto por segmento, ejecutándose localmente en hardware RK1828 sin depender de la nube.
- Procesamiento de documentos largos en el dispositivo: con 50k tokens de ventana, es adecuado para resumir o extraer información de contratos, informes o manuales técnicos en entornos con requisitos de privacidad.
- Automatización de atención al cliente en kioscos o terminales: al ejecutarse en NPU local, permite desplegar un asistente de texto sin conexión a internet en comercios o sedes físicas.
- Generación de texto en aplicaciones industriales o de robótica: el chip RK1828 está orientado a sistemas embebidos, por lo que el modelo puede integrarse en paneles de control o interfaces de operador.
- Prototipado de aplicaciones de IA generativa en borde: el repositorio incluye scripts de descarga y verificación SHA-256, lo que facilita la reproducibilidad en entornos de desarrollo con hardware RK1828.
- Evaluación de cuantización w4a16 en NPU: útil para investigadores que quieran medir la degradación de calidad de un modelo de 27B al cuantizarlo a 4 bits y compararlo con el modelo base Qwen3.8-27B.
- Integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` sugiere que puede conectarse a servidores de inferencia estándar para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chip RK1828 (obligatorio; el modelo está compilado para RKNN Runtime v1.1.0).
- Configuración de despliegue: 4 tarjetas RK1828, con 8 núcleos NPU por segmento (32 núcleos NPU en total según la tabla de la model card).
- VRAM/RAM: no disponible en la información proporcionada; el repositorio ocupa 18,0 GB, lo que da una cota inferior del almacenamiento necesario.
- GPU consumer (RTX 4090, etc.): no aplica; el modelo está empaquetado para NPU RK1828, no para GPU.
- Opciones de despliegue: RKNN Runtime v1.1.0 con el driver correspondiente; verificar la versión del dispositivo con `rknn-smi -v` antes de ejecutar.
- Latencia y throughput: no disponible.
- Verificación de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-LLM-Qwen3.8-27B | 27B (según nombre) | 51.200 tokens/segmento | Apache 2.0 | RKNN, NPU RK1828 | Hugging Face (254 descargas) |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible | Apache 2.0 | Pesos originales (safetensors, presumiblemente) | Hugging Face |
| Alternativas de 27B en borde | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (modelos de ~27B optimizados para NPU o edge). La comparación más directa es con el modelo base Qwen/Qwen3.8-27B, del que esta ficha no tiene especificaciones detalladas.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a GPU ni a otros aceleradores sin recompilación.
- Cuantización agresiva: pesos en w4a16 y caché KV en int4, lo que puede degradar la calidad de generación respecto al modelo base en tareas sensibles (razonamiento matemático, código).
- Información incompleta: la model card no documenta idiomas, benchmarks, sesgos, ni composición de datos de entrenamiento; no se puede evaluar el rendimiento real sin pruebas propias.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay documentación específica sobre mitigaciones en esta variante.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y las condiciones del modelo base Qwen3.8-27B.
- Verificación obligatoria: la model card exige comprobar SHA-256 antes del despliegue; no desplegar sin que todas las entradas muestren `OK`.
- Uso conjunto de ficheros: deben usarse los ficheros del directorio de configuración seleccionado en conjunto; mezclar versiones o segmentos puede provocar fallos.
- Sin soporte de visión ni audio documentado: el repositorio corresponde únicamente al componente de lenguaje (texto).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de configuración (inglés): `Qwen3.8-27B-w4a16-8-51200-normal-kv-int4-4cards/README.md` dentro del repositorio
- Documentación de configuración (chino): `Qwen3.8-27B-w4a16-8-51200-normal-kv-int4-4cards/README_CN.md` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio (Apache 2.0)
