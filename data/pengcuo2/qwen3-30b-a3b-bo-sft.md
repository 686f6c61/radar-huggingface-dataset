# Pengcuo2/Qwen3-30B-A3B-bo-sft

## Resumen

Qwen3-30B-A3B-bo-sft es un ajuste fino del modelo base Qwen3-30B-A3B-Base orientado al tibetano escrito y a la traduccion tibetano-chino. Lo desarrolla el usuario Pengcuo2 y se distribuye con licencia Apache 2.0. El modelo parte de la arquitectura MoE de Qwen3 (30.564 millones de parametros totales, aproximadamente 3.000 millones activos por token) y anade un tokenizador extendido con 8.192 tokens BPE especificos para tibetano, lo que reduce el coste de tokenizacion de 5,7 a 1,2 tokens por silaba.

El problema que aborda es la escasez de modelos abiertos con competencia real en tibetano, un idioma de bajos recursos con escritura no segmentada por espacios. El modelo traduce en ambos sentidos (bo→zh y zh→bo) y, por defecto, responde dos veces: primero en tibetano y despues en chino, con posibilidad de forzar una sola lengua mediante instruccion explicita.

El checkpoint actual es la ronda 6 de investigacion (sft6), publicado en noviembre de 2026 y actualizado en diciembre del mismo ano. Es relevante para investigadores en traduccion automatica de bajos recursos y para desarrolladores que necesiten un modelo bilingue tibetano-chino desplegable con vLLM o transformers. La traduccion es el punto fuerte del checkpoint; la generacion libre de respuestas es mas debil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 30B totales / 3B activos |
| Parametros totales | 30.564.628.480 |
| Parametros activos | Aproximadamente 3.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; compatible con cuantizacion estandar al ser un checkpoint Qwen3-MoE, pero el autor no publica variantes) |
| Idiomas soportados | Tibetano (bo) y chino (zh); replay de ingles durante el entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 122,3 GB); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3-30B-A3B, con 30.564 millones de parametros totales y aproximadamente 3.000 millones activos por token. Sobre esa base se realizaron tres intervenciones. Primero, una extension del tokenizador: se anadieron 8.192 tokens BPE tibetanos al vocabulario de Qwen3 (159.872 filas) y se modifico la regex de pre-tokenizacion para que las marcas combinantes Unicode (`\p{M}`) permanezcan unidas a las letras; la tokenizacion de chino e ingles no cambia.

Segundo, un preentrenamiento continuado en dos etapas. La etapa 1 uso 0,7 mil millones de tokens con 70 % tibetano (crawl web MC² y Wikipedia tibetana), 15 % chino y 15 % ingles de replay. La etapa 2 uso 0,6 mil millones de tokens con 30 % texto alineado tibetano-chino intercalado, 18 % dialogo tibetano, 25 % MC² y Wikipedia, 13 % chino y 13 % ingles de replay. Tercero, un SFT de una epoca sobre 6,83 millones de muestras (409 millones de tokens) que incluye 3,74 millones de pares humano tibetano-chino de dos corpus del NBSDC, 0,2 millones de frases tibetanas formales de MC² con traduccion automatica al chino, y datos sinteticos de dialogo y QA generados con Qwen3-30B-A3B-Instruct-2507 y filtrados con LaBSE. El entrenamiento se ejecuto con Megatron-Bridge sobre 8×GB200.

## Capacidades

- Traduccion tibetano→chino y chino→tibetano, con instruccion explicita obligatoria para tareas de traduccion.
- Respuesta bilingue por defecto: borrador corto en chino dentro de etiquetas think, seguido de respuesta en tibetano y respuesta en chino.
- Modo de lengua unica mediante instruccion ("solo tibetano" o "solo chino").
- Traduccion turno a turno en conversaciones multi-turno.
- Comprension lectora en tibetano (entrenado con TiconvQA).
- Manejo de terminologia moderna mediante diccionario de terminos.
- Capacidad de chino preservada: CMMLU 85,5 y C-Eval 86,5 en evaluacion 5-shot.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el modelo no se presenta como orientado a agentes.
- Vision y audio: no soportados.

## Casos de uso

- Traduccion de documentacion oficial y legal: el SFT incluye corpus de noticias, gobierno y texto legal del NBSDC, por lo que el modelo es adecuado para traducir comunicados y normativa entre tibetano y chino con instruccion explicita de traduccion.
- Localizacion de interfaces y contenido digital al tibetano: la reduccion de 5,7 a 1,2 tokens por silaba abarata el coste por caracter y mejora el throughput en la generacion de cadenas de UI y textos cortos.
- Atencion al cliente bilingue en entornos tibetano-chino: el formato de respuesta doble permite atender a usuarios de ambas comunidades en un mismo turno, con la posibilidad de forzar una sola lengua segun el canal.
- Investigacion en traduccion automatica de bajos recursos: los checkpoints sft2 y sft6, junto con las metricas chrF++ segmentadas publicadas, permiten reproducir y comparar experimentos sobre tokenizacion y preentrenamiento continuado.
- Generacion de material didactico bilingue: el modelo produce pares de frase alineados y respuestas en dos lenguas, util para crear ejercicios y glosarios para ensenanza del tibetano.
- Procesamiento de corpus tibetanos para archivado: la comprension lectora entrenada con TiconvQA permite extraer respuestas y resumenes de textos tibetanos digitalizados.
- Traduccion de conversaciones multi-turno: los datos de LCCC traducidos al tibetano permiten usar el modelo para transcribir y traducir dialogos completos manteniendo el contexto de la conversacion.

## Benchmarks y rendimiento

Metrica: chrF++ calculada tras segmentar el texto objetivo en unidades (un caracter chino por token, una silaba tibetana por token). Los resultados no son comparables con el chrF++ plano de la version sft2 de la model card. Todos los sistemas se ejecutaron con decodificacion greedy sobre las mismas frases.

Pares de frases humanos reservados (formal / cotidiano / Northwest Minzu University):

| Sistema | bo→zh formal / cotidiano / NWMU | zh→bo formal / cotidiano / NWMU |
|---|---|---|
| NLLB-200-3.3B | 16,8 / 17,4 / 13,5 | 28,1 / 28,7 / 24,6 |
| Qwen3.8-27B | 36,2 / 27,5 / 24,2 | – |
| Qwen3.5-397B-A17B (FP8) | 45,7 / 33,6 / 30,9 | – |
| Este modelo | 56,2 / 42,5 / 41,1 | 64,9 / 56,7 / 52,1 |

FLORES-200 devtest (1012 frases, referencia fuera de fuente):

| Sistema | bo→zh | zh→bo |
|---|---|---|
| NLLB-200-3.3B | 17,1 | 27,3 |
| MADLAD-400-7B-mt | 19,6 | 23,2 |
| Qwen3.8-27B | 20,5 | 26,3 |
| Qwen3.5-397B-A17B (FP8) | 26,0 | 35,1 |
| Este modelo | 21,7 | 36,6 |

Capacidad en chino (5-shot, option-logit scoring): CMMLU 85,5 y C-Eval 86,5, frente a 86,9 y 88,3 del Base original. Cumplimiento del formato bilingue sobre 500 prompts reservados: 94,4 %.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 61 GB solo para pesos, mas cache KV; se recomienda al menos 80 GB por GPU o reparto multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, GB200 (el entrenamiento uso 8×GB200). En consumer GPU no cabe en bfloat16.
- Cuantizacion: no se publican variantes GGUF ni cuantizadas oficiales. Una cuantizacion de 4 bits reduciria los pesos a unos 15-16 GB, lo que permitiria ejecucion en RTX 4090 (24 GB) o RTX 3090, pero el autor advierte que los conversores GGUF que recalculan la regex de pre-tokenizacion desde el tipo de modelo tokenizaran mal el tibetano; habria que preservar el tokenizer.json personalizado.
- Despliegue: transformers (codigo de ejemplo en la model card) y vLLM como checkpoint Qwen3-MoE estandar con el tokenizer.json incluido. Ollama, llama.cpp y TGI no estan documentados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | bo→zh / zh→bo (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-bo-sft | 30,5B totales / 3B activos | No disponible | 21,7 / 36,6 | Apache 2.0 | Hugging Face |
| NLLB-200-3.3B | 3,3B | No disponible | 17,1 / 27,3 | CC-BY-NC 4.0 | Hugging Face |
| MADLAD-400-7B-mt | 7B | No disponible | 19,6 / 23,2 | Apache 2.0 | Hugging Face |
| Qwen3.5-397B-A17B (FP8) | 397B totales / 17B activos | No disponible | 26,0 / 35,1 | No disponible | No disponible |

El modelo supera a NLLB-200 y MADLAD-400 en ambas direcciones sobre FLORES-200 y es el mejor en zh→bo, aunque Qwen3.5-397B-A17B le supera en bo→zh sobre ese mismo conjunto. En los pares reservados de origen interno la ventaja frente a los modelos genericos es amplia.

## Limitaciones y advertencias

- La traduccion tibetano→chino sobre texto fuera de fuente sigue siendo debil; la model card se corta en ese punto y no detalla el resto de la limitacion.
- Las respuestas libres como asistente son mas debiles que la traduccion; el checkpoint esta optimizado para traduccion.
- Las metricas sobre pares reservados son pruebas in-source: el resto de los mismos corpus esta en el entrenamiento y no se eliminaron casi-duplicados que difieren en una o dos palabras.
- El tokenizador usa una regex de pre-tokenizacion modificada; cargadores que la recalculen desde el tipo de modelo (algunos conversores GGUF) tokenizaran mal el tibetano.
- Para traducir hay que usar la instruccion explicita; una frase suelta se trata como turno de chat y devuelve una respuesta, no una traduccion.
- El modelo base es Qwen3-30B-A3B-Base, sin ajuste de instrucciones previo; el alineamiento conversacional procede del SFT propio y es limitado fuera del dominio bilingue.
- Riesgo de alucinacion en generacion libre y en terminologia no cubierta por el diccionario de terminos modernos.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre calidad en produccion fuera de los dominios evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pengcuo2/Qwen3-30B-A3B-bo-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Revision sft2 (checkpoint anterior): revision `a9d43f130287aec34e9670a4ce35aec3bc152aa5` del mismo repositorio
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
