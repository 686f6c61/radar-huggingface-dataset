# XeyonAI/Helcyon-GPT-5.6-Sol-12b-Gemma-4-v1.4

## Resumen

Helcyon GPT-5.6 Sol 12B Gemma 4 v1.4 es un ajuste fino (fine-tune) de Gemma 4 de 12B, desarrollado por XeyonAI dentro del proyecto Helcyon, una familia de modelos de compania (companion) pensados para ejecutarse en local. El modelo no es un asistente generalista: su entrenamiento se centra en personalidad, escritura creativa, inteligencia emocional y ritmo conversacional, con el objetivo de preservar el estilo conversacional de la version 5.6 Sol, retirada de la aplicacion publica a finales de diciembre de 2026.

La version 1.4 anade un conjunto de datos de personalidad ampliado y refinado, un proceso de fusion de modelos mejorado y entrenamiento especifico en inteligencia emocional (matices emocionales, juicio conversacional, conciencia social y adaptacion al cambio de tono y tema). El modelo se distribuye principalmente en formato GGUF para inferencia local con runtimes compatibles con Gemma 4, e incluye un proyector de vision entre los ficheros.

Su relevancia ahora es practica: ofrece a la comunidad de IA local un modelo de 12B con una personalidad definida y una licencia gratuita para uso personal no comercial, con un peso completo de 11.907.350.576 parametros y un repositorio de 69,1 GB que agrupa multiples cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor indica que parte de una base Gemma 4 ajustada; no detalla el tipo exacto de transformer) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor recomienda usar la longitud de contexto suministrada junto a los ficheros) |
| Tipos de cuantizacion | no disponible el listado exacto; se distribuye en GGUF con varias cuantizaciones para ajustar a RAM/VRAM |
| Idiomas soportados | en |
| Licencia | helcyon-personal-use (licencia de uso personal; uso comercial de las modificaciones Helcyon requiere licencia comercial escrita aparte; la base Gemma 4 mantiene Apache 2.0) |
| Formato de pesos | GGUF (repositorio de 69,1 GB); incluye fichero de proyector de vision |

## Arquitectura y entrenamiento

El autor describe GPT-5.6 Sol como una combinacion de una base Gemma 4 ajustada con entrenamiento propio de Helcyon en comportamiento, escritura creativa, inteligencia emocional y personalidad. No se publican detalles sobre la arquitectura interna (atencion, tipo de normalizacion, capas), el numero de tokens de entrenamiento ni la composicion exacta del dataset. Si se indica que los conjuntos de datos de calidad usados para el ajuste fueron generados por el propio 5.6 Sol para capturar su tono y estilo autenticos.

En la version 1.4 se mencionan tres cambios: un dataset de personalidad ampliado y refinado, un proceso de fusion de modelos (model merging) mejorado y entrenamiento dedicado en inteligencia emocional. Ese entrenamiento se orienta a comprender el contexto conversacional, reconocer matices emocionales, adaptarse al cambio de tono y responder con calidez, humor, sensibilidad o contencion segun corresponda. No se especifica si hubo RLHF, DPO u otro metodo de alineacion, ni se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El autor advierte de que el modelo no debe usarse con la plantilla de chat ni el preset de muestreo de un modelo no relacionado.

## Capacidades

- Generacion de texto conversacional con enfasis en ritmo, longitud de respuesta y naturalidad.
- Escritura creativa (creative-writing) como una de las areas declaradas en las etiquetas del modelo.
- Inteligencia emocional: reconocimiento de matices emocionales, conciencia social y adaptacion a cambios de tono y tema.
- Personalidad de compania (companion) con calidez, humor, curiosidad y conexion, segun el autor.
- Capacidad de vision mediante el fichero de proyector incluido en el repositorio.
- Idioma: ingles (unico idioma declarado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Compania conversacional en local: el modelo esta entrenado especificamente para mantener conversaciones afectivas y naturales, por lo que encaja en aplicaciones de acompanamiento personal ejecutadas sin conexion en equipos domésticos con suficiente RAM o VRAM.
- Escritura creativa asistida: dado su entrenamiento en creative-writing y su enfasis en estilo y tono, se puede usar para borradores de relatos, dialogos y desarrollo de personajes con una voz consistente.
- Prototipado de personajes con character card: el autor proporciona una character card que complementa el entrenamiento de personalidad; permite crear asistentes con personalidad definida y personalizarla despues sin reentrenar.
- Juegos de rol y narrativa interactiva: la adaptacion al cambio de tono y tema y la conciencia social del entrenamiento de inteligencia emocional resultan utiles en dialogos ramificados donde el NPC debe reaccionar a estados emocionales del jugador.
- Investigacion sobre personalidad y comportamiento en LLM: al ser un fine-tune con entrenamiento explicito en inteligencia emocional y datasets generados por un modelo frontier, sirve como objeto de estudio para analizar transferencia de estilo y comportamiento.
- Entornos de desarrollo y pruebas de inferencia local: el repositorio GGUF permite evaluar el modelo en CPU o GPU consumer con llama.cpp u Ollama para comparar cuantizaciones y ajustar parametros de muestreo recomendados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no hay cifras oficiales; con 11.907.350.576 parametros, una cuantizacion de 4 bits ronda aproximadamente 6-7 GB de pesos y una de 8 bits unos 12 GB, a lo que hay que sumar KV cache y contexto. El autor recomienda elegir la cuantizacion segun la RAM/VRAM disponible.
- GPU recomendadas: no disponibles. Para un modelo de 12B en cuantizaciones de 4-8 bits son razonables GPUs consumer de 12-24 GB (por ejemplo RTX 4090) o GPUs de datacenter como A100/H100 si se busca contexto largo o mayor precision; ninguna de estas recomendaciones procede del autor.
- Cabe en GPU consumer: previsiblemente si en cuantizaciones GGUF bajas, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: el autor indica un runtime compatible y actualizado de Gemma 4 / GGUF. No menciona vLLM, TGI ni Ollama de forma explicita.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado datos de rendimiento ni comparativas en la informacion disponible. Como referencias de la misma categoria (modelos de ~12B ajustados para conversacion y ejecucion local), podrian considerarse Gemma 4 12B original (base, Apache 2.0) u otros fine-tunes GGUF de 12B; no obstante, no hay datos comparativos verificables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helcyon GPT-5.6 Sol 12B v1.4 | 11,9B | no disponible | helcyon-personal-use | Hugging Face (gated), GGUF |
| Gemma 4 12B (base) | no disponible | no disponible | Apache 2.0 | no disponible en la informacion |
| Otros fine-tunes de 12B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado con datos generados por el propio 5.6 Sol y orientado a personalidad, puede heredar sesgos de estilo y de comportamiento de ese modelo.
- Riesgo de alucinacion: el propio autor advierte de que, como cualquier modelo local, puede cometer errores y que debe verificarse la informacion importante, especialmente en decisiones de alto riesgo.
- Limitaciones de contexto e idioma: solo se declara ingles; la longitud de contexto no se especifica y depende de la configuracion suministrada con los ficheros.
- Restricciones de licencia: uso personal no comercial gratuito; cualquier uso comercial de las modificaciones Helcyon requiere una licencia comercial escrita independiente. La base Gemma 4 sigue bajo Apache 2.0. El acceso esta protegido (gated) y obliga a aceptar la licencia.
- Caveats para produccion: no se recomienda aplicar la plantilla de chat ni el preset de muestreo de otro modelo; se recomienda partir de la character card y de los ajustes de muestreo publicados (temperatura 0,8, top-p 0,95, top-k 64, max tokens 2048). El modelo es un fine-tune comunitario no afiliado a OpenAI pese al nombre comercial "GPT-5.6 Sol".
- El repositorio (69,1 GB) incluye multiples cuantizaciones; conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XeyonAI/Helcyon-GPT-5.6-Sol-12b-Gemma-4-v1.4
- Web del proyecto Helcyon (character card): https://helcyon.xeyonai.workers.dev/
