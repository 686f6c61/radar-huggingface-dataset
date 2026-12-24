# Xylolabs/Hy4.1-flash-MLX-4bit

## Resumen

Hy4.1-flash-MLX-4bit es una cuantización a 4 bits en formato MLX de Hy4.1-flash, el modelo multimodal de Tencent presentado como su variante Hy más coste-eficiente hasta la fecha. Con 220.000 millones de parámetros totales (incluidos 64.000 millones de parámetros Engram) y solo 12.000 millones activos por token, el modelo base acepta entradas de texto e imagen, genera texto y soporta una ventana de contexto de hasta 1 millón de tokens.

Esta versión de Xylolabs convierte los pesos BF16 originales (revisión `0db369642c`) a 4 bits para el runtime oMLX, reduciendo la descarga de 440,6 GB a 131,8 GB. Es relevante porque acerca un MoE multimodal de gran escala a hardware menos convencional (Apple Silicon vía MLX o GPUs CUDA con MLX 0.32.5), manteniendo una divergencia KL de 0,0182 frente al modelo BF16 en las propias respuestas del modelo con el modo de razonamiento desactivado.

La cuantización está pensada para despliegue local y para agentes de código que necesiten consumir el modelo mediante una API compatible con OpenAI. La ficha cubre tanto la versión cuantizada como los datos del modelo base que afectan a su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (42 capas: 1 capa densa y 41 capas MoE) con Hyper-Connections de identidad (iHC); vision encoder adaptado de SigLIP2-So400m-Patch16-Res512 conectado por un proyector MLP |
| Parametros totales | 220.000 millones (incluye 64.000 millones de parámetros Engram) |
| Parametros activos | 12.000 millones por token |
| Longitud de contexto | Hasta 1 millón de tokens (modelo base) |
| Tipos de cuantizacion | 4-bit (MLX), cuantizado desde pesos BF16 |
| Idiomas soportados | Inglés y chino (`en`, `zh`); las evaluaciones de la cuantización usan preguntas en inglés y coreano |
| Licencia | Tencent Hy License, Version 1.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), 4 bits |

## Arquitectura y entrenamiento

El backbone de lenguaje tiene 42 capas, con una única capa densa de feed-forward y 41 capas de mezcla de expertos (MoE). El flujo de información entre capas se apoya en Hyper-Connections de identidad (iHC). La parte de visión emplea un codificador adaptado de SigLIP2-So400m-Patch16-Res512, conectado al backbone mediante un proyector MLP, lo que habilita entradas de imagen junto con texto.

Además del backbone, el modelo incorpora un drafter de 5 capas llamado DFly2.1, con 0,85.000 millones de parámetros, que reutiliza la caché KV y los índices dispersos del modelo objetivo para habilitar decodificación especulativa en contexto largo. El modelo base soporta además modo de razonamiento ("thinking"), que puede desactivarse enviando `"chat_template_kwargs": {"reasoning_effort": "no_think"}` en la petición.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable o desactivable por petición.
- Comprensión multimodal: el modelo acepta texto e imágenes (`image-text-to-text`).
- Conversación multi-turno con contexto de hasta 1 millón de tokens.
- Soporte de tool calling / function calling, verificado en las comprobaciones de la cuantización.
- Uso como agente de código y en tareas agénticas de varios pasos, mediante API compatible con OpenAI.
- Capacidades orientadas a trabajo de conocimiento diario, desarrollo frontend y "computer use", según las mejoras destacadas en la model card del modelo base.
- Multilingüe limitado a inglés y chino según los metadatos de idioma.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con prompts largos gracias a su contexto de hasta 1 millón de tokens, y la cuantización de 4 bits reduce el coste de memoria frente al BF16.
- Generación de código en producción: soporta tool calling y se expone mediante API compatible con OpenAI en oMLX, lo que permite integrarlo en pipelines de CI/CD o en agentes de programación.
- Análisis de documentos e imágenes: al aceptar texto e imagen con un codificador SigLIP2, resulta adecuado para extraer información de capturas, diagramas o documentos escaneados junto con el texto que los acompaña.
- Despliegue local en estaciones de trabajo con Apple Silicon: el formato MLX y la cuantización a 4 bits están pensados para ejecutarse con oMLX, aunque la runs documentadas no han probado Mac todavía.
- Agentes con razonamiento largo: el drafter DFly2.1 reutiliza la caché KV para decodificación especulativa en contexto largo, útil en tareas de razonamiento encadenado y análisis de prompts extensos.
- Asistentes de conocimiento en inglés o chino: los dos idiomas declarados cubren escenarios de consulta documental y resumen en esos idiomas, con aviso de que el resto de idiomas no están garantizados.
- Evaluación y ajuste fino de variantes cuantizadas: el repositorio incluye métricas KL y un CSV de precisión por tamaño, útil para comparar cuantizaciones antes de adoptar una en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card de la cuantización sí publica métricas de fidelidad frente al modelo BF16:

| Metrica | Xylolabs MLX 4-bit |
|---|---|
| Tamano | 131,8 GB |
| KL, respuestas propias | 0,0182 |
| KL, WikiText-2 | 0,0344 |
| KL, hold-out (coreano y codigo) | 0,0395 |
| KL, con thinking activado | 0,0177 |
| Top-1 (coincidencia de token) | 97,2% |
| Check points aprobados | 10/11 |

Las comprobaciones consisten en once tareas cortas ejecutadas en oMLX sobre una NVIDIA H200, entre ellas una llamada a herramienta, dos imágenes y una pregunta con un prompt de 8.427 tokens. La prueba fallida tenía un prompt de aproximadamente 95.000 tokens, demasiado largo para la memoria de esa GPU. Las métricas KL se calcularon frente a las respuestas del modelo BF16 con thinking desactivado (120 preguntas, mitad en inglés y mitad en coreano) y sobre WikiText-2 y texto hold-out en un turno de chat.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 131,8 GB de memoria, más el espacio adicional que requiere el contexto. La model card advierte explícitamente de que los pesos toman esos 131,8 GB y que el contexto se suma aparte.
- GPU recomendadas: la cuantización se ha ejecutado en una NVIDIA H200; no consta que se haya validado en otros aceleradores CUDA o en Mac.
- Cabe en GPU de consumo: no disponible; con 131,8 GB de pesos no cabe en GPUs consumer convencionales y no hay validación documentada.
- Opciones de despliegue: oMLX 0.8.9 o superior, con `omlx serve` y API en `http://localhost:8000/v1`, nombre de modelo `Hy4.1-flash-MLX-4bit`. El modelo base soporta vLLM y SGLang, pero la cuantización MLX se distribuye para oMLX.
- Latencia y throughput: no disponible. Se documenta un fallo de MLX 0.32.5 en CUDA con los chunks de 4.096 tokens que oMLX usa para este modelo; en la prueba se redujeron a 2.048.
- Se han ejecutado prompts de hasta 20.020 tokens; una prueba de unos 95.000 tokens falló por memoria en la H200.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-MLX-4bit (esta ficha) | 220.000 M | 12.000 M | 1 M | Tencent Hy License 1.0 | MLX 4-bit, 131,8 GB |
| tencent/Hy4.1-flash (BF16) | 220.000 M | 12.000 M | 1 M | Tencent Hy License 1.0 | BF16, 440,6 GB |
| Modelos comparables de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otras familias (por ejemplo, MoE multilingües de tamaño parecido) no está documentada en la información proporcionada. La única comparación con datos es frente al modelo base BF16, cuyos pesos reducen de 440,6 GB a 131,8 GB con las métricas KL descritas arriba.

## Limitaciones y advertencias

- La cuantización no se ha probado todavía en Mac; las ejecuciones documentadas son en oMLX 0.8.9 con MLX CUDA 0.32.5 sobre una NVIDIA H200.
- En CUDA, MLX 0.32.5 falla con los chunks de 4.096 tokens que oMLX usa por defecto para este modelo; en la prueba se redujeron a 2.048 en el código fuente, lo que conviene reproducir.
- La prueba de prompt de aproximadamente 95.000 tokens falló por memoria en una H200; el contexto nominal de 1 M no es alcanzable en ese hardware sin estrategias adicionales.
- El modelo multimodal es sensible al formato de entrada; los checks fallidos indican que entradas muy largas pueden degradar el comportamiento.
- Riesgo de alucinación estándar en modelos generativos: no hay datos de benchmarks de razonamiento que permitan acotarlo.
- Idiomas declarados: inglés y chino. Las evaluaciones de la cuantización usaron también coreano, pero no hay garantía de soporte fuera de los idiomas declarados.
- Licencia: Tencent Hy License, Version 1.0, con condiciones particularizadas; deben revisarse los términos antes de uso comercial. Es la misma licencia que el modelo base.
- Sesgos conocidos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model card en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Web oficial de Tencent Hy: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- oMLX: https://github.com/jundot/omlx
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Ficheros de evaluación de la cuantización: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio de la cuantización
- Licencia: `LICENSE` en el repositorio (Tencent Hy License, Version 1.0)
