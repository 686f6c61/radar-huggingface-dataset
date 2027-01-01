# SLM-Records/rtc2022__kirk-ballerina

## Resumen

Kirk Ballerina es un modelo de lenguaje de tipo Llama, de tamano diminuto (94,6 millones de parametros), desarrollado por SLM-Records como segunda entrega de la serie Kirk. A diferencia de los modelos habituales, no esta disenado para ofrecer respuestas seguras o utiles, sino para generar contenido interesante y humoristico: su conjunto de entrenamiento sobrerrepresenta espacios de Internet y temas tabu, y se ha evitado en lo posible el uso de datos sinteticos generados por otros LLM.

El modelo se entreno sobre aproximadamente 2.500 millones de tokens durante 15 horas en una unica GPU A100, con una longitud de contexto de 1.028 tokens y un vocabulario de 32.606 tokens. La propuesta principal es la procedencia de datos totalmente conforme a licencias y etica ("license-compliant and ethical data provenance"), utilizando el corpus rtc2022/novum-corpus-kirkensis.

Es relevante ahora como ejemplo de modelo experimental de nicho: sirve para investigar el comportamiento de modelos muy pequenos entrenados con datos no filtrados y sin RLHF, y para generar completions creativas o absurdas. Sus benchmarks son mediocres en comparacion con modelos de su tamano, pero la serie Kirk busca una mejora incremental respecto a sus predecesores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 94.576.128 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.028 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

Configuracion adicional: `num_attention_heads = 16`, `num_key_value_heads = 2` (GQA), `num_hidden_layers = 24`, `hidden_size = 512`, `intermediate_size = 1728`, `tie_word_embeddings = True`, `RoPE theta = 10000`, `vocab_size = 32606`.

## Arquitectura y entrenamiento

Kirk Ballerina emplea una arquitectura tipo Llama: transformer decoder-only con atencion grouped-query (16 cabezas de atencion y 2 de key/value), 24 capas, hidden size de 512 y capa intermedia de 1.728. Los embeddings de entrada y salida estan atados (`tie_word_embeddings = True`) y usa RoPE con theta de 10.000. El modelo se entreno aproximadamente con 2.500 millones de tokens durante 15 horas en una GPU A100.

Los hiperparametros de entrenamiento publicados son: batch por dispositivo de 12, learning rate 5e-4, scheduler coseno, weight decay 0,1, 1 epoca y 8 pasos de acumulacion de gradiente. No se mencionan RLHF, DPO ni tecnicas de alineacion. El autor senala que el dataset esta sobrerrepresentado por contenido tabu y comunidades de Internet, y que se introdujo la menor cantidad posible de datos sinteticos.

## Capacidades

- Generacion de texto libre en ingles, enfocada a contenido creativo, humoristico o absurdo.
- No esta alineado para seguridad ni para utilidad general; produce completions de estilo libre.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado modo de razonamiento, vision ni audio.
- Capacidades multilingues no disponibles: solo ingles.

## Casos de uso

- Generacion de texto creativo y humor: el modelo produce completions con giros inesperados, util para juegos narrativos, memes o contenido viral controlado.
- Investigacion sobre alineacion y sesgos: al entrenarse sin RLHF y con datos no filtrados, sirve para estudiar que tipos de sesgos, toxicidad o incoherencias emergen en modelos de ~95 M de parametros.
- Experimentos de procedencia de datos: util como caso de estudio de un modelo entrenado con un corpus conforme a licencias y sin apenas datos sinteticos.
- Prototipos de generacion en entornos muy limitados: su tamano permite ejecutarse en CPU y en GPU de gama baja, adecuado para pruebas rapidas de pipelines de transformers.
- Generacion de dialogos absurdos o de estilo "weird", por su tag `weird` y su orientacion a contenido interesante.
- Educacion y demostraciones sobre modelos diminutos: el modelo cabe en el repo de 0,4 GB y se carga con `pipeline` de transformers en segundos, util para docencia.
- Aumento de datos sinteticos en dominios creativos, aunque con advertencia por tratarse de un modelo no seguro.

## Benchmarks y rendimiento

Resultados publicados por el autor (0-shot):

| Benchmark | Valor |
|---|---|
| ARC-Easy | 32,91 % |
| BLiMP | 77,14 % |
| HellaSwag | 26,40 % |
| WikiText-2 (byte) | 2,23 |

El autor indica que el rendimiento es "middling" frente a otros modelos del mismo tamano, aunque con mejoras respecto a sus predecesores. No se proporcionan comparativas numericas con modelos concretos.

## Requisitos de hardware

- VRAM estimada: en torno a 0,4 GB en safetensors FP32 (4 bytes x 94,6 M parametros), con reduccion adicional en fp16/bf16 o cuantizacion a 8/4 bits.
- GPU recomendada: cualquier GPU con al menos ~1-2 GB de VRAM; el entrenamiento de referencia se hizo en una A100, pero la inferencia es trivial.
- Cabe en GPU consumer: si, en cualquier RTX, GTX o incluso en iGPU modernas; tambien funciona en CPU.
- Opciones de despliegue: `transformers` (recomendado por el autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y en general cualquier runtime que soporte transformers, incluidos llama.cpp y Ollama previa conversion a GGUF (no se proporciona formato GGUF oficial en el repo).
- Latencia y throughput: no disponibles de forma publicada; por el tamano y el contexto corto (1.028 tokens) se espera baja latencia en CPU y GPU, aunque no se ofrecen cifras medidas.

## Comparativa con modelos similares

No se han publicado comparativas numericas con modelos concretos en la informacion disponible. El autor solo indica que el rendimiento es intermedio respecto a modelos del mismo tamano y superior al de los modelos previos de la serie Kirk.

| Aspecto | Kirk Ballerina (94,6 M) | Alternativas de tamano similar |
|---|---|---|
| Parametros | 94,6 M | No disponible |
| Contexto | 1.028 tokens | No disponible |
| Licencia | CC-BY-SA-4.0 | No disponible |
| Benchmark publicados | ARC-Easy, BLiMP, HellaSwag, WikiText-2 | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el autor advertiza que el dataset sobrerrepresenta contenido tabu y espacios de Internet; se esperan sesgos y contenido inapropiado.
- Riesgo de alucinacion: alto; los ejemplos de completion muestran divagacion y respuestas incoherentes.
- Contexto muy corto (1.028 tokens), lo que limita dialogos multi-turno y tareas con mucho contexto.
- Solo ingles; no hay soporte documentado de otros idiomas.
- Licencia CC-BY-SA-4.0: permite uso comercial pero impone atribucion y share-alike sobre obras derivadas; debe revisarse antes de integrarlo en productos cerrados.
- No es apto para usos sensibles (medico, legal, financiero) ni para sistemas que requieran salidas seguras o fiables.
- No hay datos publicados de evaluacion de seguridad ni de toxicidad cuantificada.
- Repo muy reciente (creado en 2026-12-31) con 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/rtc2022__kirk-ballerina
- Dataset: rtc2022/novum-corpus-kirkensis (referenciado en el tag `dataset:rtc2022/novum-corpus-kirkensis`)
- Pagina del creador en Ko-Fi: https://ko-fi.com/hvilaverde
- Paper, blog y repositorios oficiales: no disponibles en la informacion proporcionada.
