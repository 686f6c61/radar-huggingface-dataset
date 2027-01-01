# szybkie-ai/SkrootLM-4B-GGUF

## Resumen
SKROOT-LM-4B GGUF es la versión cuantizada en formato GGUF de SKROOT-LM-4B, un ajuste fino experimental de Qwen3.5-4B desarrollado por szybkie-ai. El modelo está pensado para razonar mediante una notación compacta antes de emitir la respuesta final, un enfoque de "modo pensamiento" que el autor recomienda activar durante la inferencia.

Con 4.326.350.848 parámetros en los pesos completos recogidos en los metadatos del Hub y un repositorio de 14,8 GB que contiene dos cuantizaciones (Q4_K_M de 2,8 GB y Q8_0 de 4,6 GB), está orientado a su ejecución en llama.cpp y en aplicaciones construidas sobre este. Es un modelo solo de texto, publicado bajo licencia Apache 2.0, y requiere una versión de llama.cpp compatible con Qwen3.5.

Su relevancia radica en ofrecer una alternativa pequeña (4B) con un estilo de razonamiento particular para despliegues locales, si bien se trata de un modelo experimental con escasa tracción pública (410 descargas y 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste fino de Qwen3.5-4B (la model card no detalla más) |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (según el ejemplo de ejecución con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (2,8 GB) y Q8_0 (4,6 GB) en formato GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino experimental de Qwen3.5-4B, de modo que hereda la arquitectura del modelo base de Qwen; la model card no aporta detalles adicionales sobre capas, tipo de atención o configuración interna. La cuantización se distribuye en dos ficheros GGUF (Q4_K_M y Q8_0) generados por szybkie-ai a partir de los pesos originales.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni el uso de técnicas como RLHF o DPO. La característica técnica destacada por el autor es el modo de razonamiento en notación compacta: el modelo "piensa" brevemente antes de responder y se recomienda activar esa opción con temperatura 1.0, top-p 0.95, top-k 20 y una penalización de presencia de 1.5 cuando el motor lo permita. La model card no especifica si el pensamiento se delimita con etiquetas think.

## Capacidades
- Generación de texto conversacional para aplicaciones de chat (etiqueta `conversational`).
- Modo de razonamiento en notación compacta previo a la respuesta, recomendado activado.
- Comprensión de contexto largo: el autor propone ejecutar con ventana de 32768 tokens.
- Compatibilidad con llama.cpp y aplicaciones basadas en él, además de compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Solo texto: la model card indica explícitamente "Text only".
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso
- Asistente conversacional local: el modelo está etiquetado como conversacional y puede gestionar diálogos multi-turno con una ventana de hasta 32768 tokens, adecuado para uso en escritorio sin conexión a servicios en la nube.
- Prototipado con llama.cpp: dado que se distribuye en GGUF y la model card incluye un comando de `llama-server`, encaja en prototipos rápidos de generación de texto integrados en aplicaciones C++ o wrappers de llama.cpp.
- Despliegue en portátiles con GPU de gama media: la cuantización Q4_K_M de 2,8 GB permite cargar el modelo en equipos con memoria modesta, facilitando entornos personales de desarrollo.
- Evaluación de técnicas de razonamiento: el enfoque de notación compacta lo hace útil para experimentar con gestión de tokens de pensamiento en motores que permitan controlar la longitud del proceso.
- Generación de texto en entornos con restricciones de red: al ser un GGUF ejecutable localmente, sirve como motor de generación en aplicaciones offline.
- Retroalimentación sobre calidad de cuantizaciones: disponer de Q4_K_M y Q8_0 permite comparar degradación por cuantización en el mismo modelo, útil para seleccionar la versión adecuada según el hardware disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para Q4_K_M: aproximadamente 3-3,5 GB incluyendo overhead de contexto (fichero de 2,8 GB); para Q8_0: aproximadamente 5-5,5 GB (fichero de 4,6 GB). Estimaciones basadas en el tamaño de los ficheros.
- Con ventana de 32768 tokens la memoria adicional de caché KV puede incrementar sustancialmente los requisitos en GPU, especialmente con offload parcial.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una RTX 3060/4060 con 8 GB o superior puede ejecutar ambas cuantizaciones, y la Q4_K_M cabe en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp y `llama-server` con soporte para Qwen3.5, además de aplicaciones basadas en llama.cpp (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.
- Configuración de inferencia recomendada por el autor: `llama-server -m SKROOT-LM-4B-Q4_K_M.gguf --jinja -c 32768 --temp 1.0 --top-p 0.95 --top-k 20 --presence-penalty 1.5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SKROOT-LM-4B GGUF | 4,33B | 32768 | Apache 2.0 | GGUF | Ajuste experimental de Qwen3.5-4B |
| Qwen3.5-4B | No disponible en la información | No disponible | Apache 2.0 (según LICENSE referenciado) | No disponible | Modelo base según la model card |
| SKROOT-LM-4B | 4,33B (base_model) | No disponible | Apache 2.0 (según repo base) | No disponible en la información | Pesos sin cuantizar del que deriva esta versión |

No se dispone de datos de benchmarks ni de contexto detallado de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Modelo experimental: el autor lo describe explícitamente como un fine-tune experimental, sin garantías de calidad en producción.
- Solo texto: no admite entrada de imágenes, audio ni otros modalidades.
- Idiomas soportados no documentados, por lo que no se garantiza un comportamiento sólido fuera del idioma de entrenamiento del modelo base.
- No se documentan sesgos ni riesgos de alucinación específicos; como todo modelo generativo, puede producir contenido incorrecto o inventado.
- Requiere una versión de llama.cpp compatible con Qwen3.5; versiones anteriores no cargarán el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el ajuste fino proviene de Qwen3.5-4B, cuyo archivo LICENSE se enlaza en la model card; conviene verificar los términos del modelo base antes de un uso comercial.
- La configuración de muestreo (temperatura 1.0, top-p 0.95, top-k 20 y penalización de presencia 1.5) está recomendada por el autor y su omisión puede cambiar el comportamiento del modo de razonamiento.
- Con solo 410 descargas y 1 like, existe poca evidencia comunitaria sobre la fiabilidad del modelo.

## Enlaces
- Repositorio GGUF: https://huggingface.co/szybkie-ai/SkrootLM-4B-GGUF
- Modelo base: https://huggingface.co/szybkie-ai/SKROOT-LM-4B
- Demo en navegador: https://www.szybkie.ai/en/skroot-lm/
- Licencia del modelo base referenciada: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
