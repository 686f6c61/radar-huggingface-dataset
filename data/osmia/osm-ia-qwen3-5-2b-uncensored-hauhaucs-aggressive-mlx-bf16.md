# OSMIA/OSM-IA-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-MLX-bf16

## Resumen

OSM-IA-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-MLX-bf16 es una conversion al formato MLX (en bfloat16) del modelo Qwen3.5-2B-Uncensored-HauhauCS-Aggressive, un ajuste de la familia Qwen3.5-2B de Alibaba Qwen con las negativas a responder eliminadas. Lo publica la cuenta OSMIA en Hugging Face como reempaquetado de la version MLX de TheCluster, orientado a ejecucion local en hardware Apple Silicon mediante la libreria MLX.

El modelo es un transformer denso de 2.213.241.664 parametros (aproximadamente 2,2 mil millones) con 24 capas y una arquitectura hibrida que combina atencion lineal Gated DeltaNet con atencion softmax completa en proporcion 3:1. Declara 262.000 tokens de contexto nativo, ampliable a 1 millon mediante YaRN, y soporte multimodal nativo de texto, imagen y video, con pipeline image-text-to-text. Su relevancia actual radica en ofrecer un modelo pequeno, multimodal y sin rechazos, ejecutable en un portatil Apple con 8-16 GB de memoria unificada, lo que facilita prototipado de agentes y aplicaciones de vision por lenguaje sin depender de la nube.

La ficha refleja unicamente los datos disponibles en la informacion proporcionada; los apartados sin datos verificables se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa, ratio 3:1, 24 capas |
| Parametros totales | 2.213.241.664 (~2,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.000 tokens nativos, ampliable a 1.000.000 con YaRN |
| Tipos de cuantizacion | bfloat16 (bf16) en el repo; otros formatos no disponibles |
| Idiomas soportados | 29 declarados en metadatos: en, zh, ru, es, fr, it, ja, ko, af, de, ar, tr, is, pl, sw, sv, nl, he, id, uk, fa, pa, pt, ms, fi, el; la model card base menciona 201 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx), bfloat16 |
| Tamano del repositorio | 4,4 GB |
| Vocabulario | 248.000 tokens |
| Modalidades | Texto, imagen y video (pipeline image-text-to-text) |
| Modelo base | HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive (relacion: quantized) |
| Modelo original | Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 24 capas que alterna bloques de atencion lineal Gated DeltaNet con bloques de atencion softmax completa en una proporcion 3:1. Este diseno reduce el coste cuadratico de la atencion en secuencias largas y permite sostener una ventana de 262.000 tokens nativos, extensible a 1 millon con escalado YaRN. El modelo incorpora Multi-Token Prediction (MTP), lo que puede acelerar la decodificacion, y un vocabulario de 248.000 tokens orientado a cobertura multilingue amplia.

El entrenamiento original corresponde a Qwen3.5-2B, del que no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Sobre esa base, el ajuste de HauhauCS se presenta como un proceso de eliminacion de rechazos sin perdida de capacidades: la model card afirma 0 de 465 negativas en su evaluacion interna y no reporta cambios en datasets ni en capacidades. Esta version de OSMIA es una conversion a MLX bfloat16 de la publicacion de TheCluster, sin reentrenamiento adicional documentado. No se dispone de detalles sobre hiperparametros, datos de desbloqueo ni metodologia de evaluacion.

## Capacidades

- Generacion de texto conversacional en modo thinking (por defecto) y modo non-thinking, con ajustes recomendados distintos de temperatura y top-p.
- Razonamiento multi-paso y soporte de etiquetas think para separar el razonamiento interno de la respuesta final.
- Comprension multimodal nativa de imagen y video junto con texto (pipeline image-text-to-text).
- Capacidades multilingues: 29 idiomas declarados en metadatos y hasta 201 idiomas segun la model card base.
- Generacion de codigo y matematicas: no se documentan benchmarks, pero el modelo hereda las capacidades del Qwen3.5-2B original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: plausible por la ventana de contexto y MTP, pero no documentado explicitamente.
- Decodificacion acelerada mediante Multi-Token Prediction (MTP).
- Comportamiento sin rechazos: la model card indica que no rechaza prompts, aunque puede anadir un breve descargo al final de algunas respuestas.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: al estar en formato MLX bf16, se ejecuta directamente con la libreria MLX en un Mac con memoria unificada de 8-16 GB, sin GPU dedicada, lo que facilita iteracion rapida en desarrollo.
- Asistente conversacional de escritorio: el modelo gestiona dialogos multi-turno con hasta 262.000 tokens de contexto, adecuado para sesiones largas con historial extenso y documentos adjuntos.
- Analisis de imagenes y video en local: su pipeline image-text-to-text permite describir capturas, extraer texto de imagenes o resumir clips sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Generacion de codigo en editores y scripts: el modelo puede integrarse en asistentes de programacion locales; su tamano de 2,2 B permite respuestas rapidas en portatiles, aunque la calidad en codigo no esta verificada con benchmarks.
- Procesamiento de documentos largos: con 262.000 tokens de contexto (y hasta 1 millon con YaRN) puede resumir contratos, informes o articulos extensos en una sola pasada.
- Aplicaciones de investigacion sobre modelos sin censura: util para estudiar comportamiento de modelos sin rechazos, evaluar sesgos o experimentar con prompts que los modelos alineados rechazan, siempre con revision humana.
- Traduccion y atencion multilingue: con 29 idiomas declarados y vocabulario de 248.000 tokens, puede usarse en tareas de traduccion o atencion al cliente en varios idiomas, aunque la calidad por idioma no esta medida.
- Agentes con herramientas: si se confirma el soporte de tool calling en el modelo base, podria orquestar llamadas a APIs; no obstante, no hay documentacion que lo acredite en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una metrica interna de rechazos: 0 de 465 prompts rechazados en la variante Aggressive. No hay datos de MMLU, HumanEval, GSM8K ni de tareas multimodales.

## Requisitos de hardware

- VRAM/memoria estimada: en bfloat16, los 2,2 B de parametros ocupan aproximadamente 4,4 GB de pesos; con overhead de ejecucion y cache KV para contexto largo, se recomienda un minimo de 8 GB de memoria unificada en Apple Silicon y 12-16 GB para contextos de decenas de miles de tokens.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4). No es ejecutable directamente en GPU NVIDIA sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en Mac con 8 GB o mas de memoria unificada. En GPU NVIDIA consumer (RTX 3060, 4060, 4090) requeriria reconvertir los pesos a safetensors estandar o GGUF, no incluidos en este repositorio.
- Opciones de despliegue: libreria MLX (mlx-lm) en macOS; para otros entornos seria necesario usar el modelo base de HauhauCS o el Qwen3.5-2B original en formatos compatibles con llama.cpp, Ollama, vLLM o TGI, no disponibles en este repo.
- Latencia y throughput: no disponibles. La presencia de MTP sugiere aceleracion en decodificacion, pero no hay cifras publicadas.
- Almacenamiento: el repositorio ocupa 4,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| OSM-IA-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-MLX-bf16 | ~2,2 B | 262K (1M con YaRN) | Texto, imagen, video | Apache 2.0 | MLX safetensors bf16 | Hugging Face (11 descargas) |
| HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive | ~2,2 B | 262K (1M con YaRN) | Texto, imagen, video | Apache 2.0 | safetensors (formato no detallado) | Hugging Face |
| Qwen/Qwen3.5-2B | ~2,2 B | 262K (1M con YaRN) | Texto, imagen, video | Apache 2.0 | safetensors | Hugging Face |
| TheCluster/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-MLX-bf16 | ~2,2 B | 262K (1M con YaRN) | Texto, imagen, video | Apache 2.0 | MLX safetensors bf16 | Hugging Face |

Los cuatro modelos comparten arquitectura y tamano; las diferencias estan en el ajuste sin censura (HauhauCS), el reempaquetado (TheCluster) y la conversion a MLX (OSMIA). No se dispone de benchmarks comparativos que permitan ordenarlos por rendimiento.

## Limitaciones y advertencias

- Modelo sin censura: la variante Aggressive elimina los rechazos, por lo que puede generar contenido sensible, ilegal o danino si se solicita. Requiere filtros y supervision en produccion.
- Descargos residuales: la model card advierte de que puede anadir un breve descargo al final de algunas respuestas (por ejemplo, "esto es informacion general, no asesoramiento legal"), heredado del entrenamiento base.
- Riesgo de alucinacion: inherente a un modelo de 2,2 B; no hay evaluaciones publicadas de fidelidad factual.
- Contexto y calidad: aunque declara 262.000 tokens, la calidad efectiva en contextos muy largos no esta medida; el uso de YaRN hasta 1 millon degrada tipicamente el rendimiento.
- Idiomas: los 29 idiomas declarados no implican calidad uniforme; no hay evaluaciones por idioma. El espanol esta listado, pero sin datos de rendimiento.
- Licencia: Apache 2.0 permite uso comercial, pero el ajuste sin censura traslada al usuario la responsabilidad legal y etica del contenido generado.
- Compatibilidad: al estar en formato MLX, no es directamente usable en ecosistemas NVIDIA, vLLM o llama.cpp sin conversion.
- Madurez: el repositorio tiene 11 descargas y 0 likes, con fecha de creacion en diciembre de 2026; es un reempaquetado reciente sin validacion externa documentada.
- Tool calling y agentes: no documentados en esta ficha; no asumir su funcionamiento sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-MLX-bf16
- Modelo base (ajuste sin censura): https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Conversion MLX de origen (TheCluster): https://huggingface.co/TheCluster/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-MLX-bf16
- Variante 9B en MLX: https://huggingface.co/TheCluster/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-MLX-bf16
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Discord del autor: https://discord.gg/hKrYsatX9X
