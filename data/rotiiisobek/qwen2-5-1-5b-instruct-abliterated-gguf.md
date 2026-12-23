# Rotiiisobek/Qwen2.5-1.5B-Instruct-abliterated-GGUF

## Resumen

Rotiiisobek/Qwen2.5-1.5B-Instruct-abliterated-GGUF es un reempaquetado en formato GGUF de la variante "abliterated" del modelo Qwen2.5-1.5B-Instruct de Alibaba. El modelo original ha sido modificado mediante tecnicas de abliteration (ablacion de la direccion de rechazo en los pesos) para eliminar los mecanismos de rechazo del modelo instructivo, dando lugar a una variante "uncensored". El repositorio lo publica el usuario Rotiiisobek y las cuantizaciones GGUF provienen de mradermacher.

El modelo base tiene 1.543.714.304 parametros (aproximadamente 1.500 millones), una arquitectura transformer densa con atencion por ventana deslizante y soporte multilingue en 29 idiomas, segun la documentacion de Qwen2.5. Su relevancia practica radica en que permite ejecutar un modelo conversacional en hardware muy modesto (incluso CPU o GPUs de gama baja) gracias a cuantizaciones que van de 0,8 GB a 3,2 GB, aunque con las salvedades propias de un modelo de 1,5B y de una variante sin filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con atencion por ventana deslizante |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Qwen2.5-1.5B-Instruct original soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0_4_4, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1/imatrix en otro repo) |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus, jpn, kor, vie, tha, ara (13 idiomas listados en tags) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers segun tags) |

## Arquitectura y entrenamiento

La arquitectura corresponde al Qwen2.5-1.5B-Instruct de Alibaba: un transformer denso de 1,5B parametros con tokenizacion BPE y soporte de contexto largo (hasta 32.768 tokens en el modelo original). El modelo fue entrenado con datos multilingues y ajustado con instrucciones, segun la documentacion oficial de Qwen2.5, aunque la model card de este repositorio no detalla los datos de entrenamiento ni el proceso de RLHF/DPO.

La modificacion "abliterated" consiste en la ablacion de la direccion de rechazo (refusal direction) en los pesos del modelo, una tecnica que elimina la tendencia del modelo a negarse a responder ciertas peticiones. Esta modificacion la realiza el autor del modelo base huihui-ai/Qwen2.5-1.5B-Instruct-abliterated, y Rotiiisobek (con cuantizaciones de mradermacher) la distribuye en GGUF. Las cuantizaciones static se generaron con convert_type: hf y quantize_version 2; existe ademas un repositorio separado con cuantizaciones i1 (imatrix) en mradermacher/Qwen2.5-1.5B-Instruct-abliterated-i1-GGUF.

## Capacidades

- Generacion de texto conversacional y chat multi-turno.
- Razonamiento basico, matematicas elementales y generacion de codigo (limitado por el tamano de 1,5B).
- Soporte multilingue en 13 idiomas listados (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes y arabe).
- Tool calling y function calling (heredado del Qwen2.5-Instruct original).
- Capacidad de agentes y razonamiento multi-paso, aunque limitada por el tamano del modelo.
- Modo "uncensored": al haber sido abliterated, el modelo no aplica los filtros de rechazo del instructivo original, lo que permite respuestas a peticiones que el modelo base rechazaria.
- No dispone de vision ni audio (es un modelo solo de texto).

## Casos de uso

- Generacion de texto en local en hardware muy limitado: con cuantizaciones Q4_K_M (1,1 GB) o Q2_K (0,8 GB) puede ejecutarse en CPU o en GPUs integradas, ideal para prototipos y pruebas offline.
- Chat conversacional embebido en aplicaciones de escritorio o moviles: el modelo cabe en menos de 2 GB de RAM con cuantizacion Q4, lo que permite integrarlo en apps sin dependencia de la nube.
- Generacion de codigo asistida en entornos con restricciones de privacidad: al ejecutarse localmente, no envia datos a servidores externos, adecuado para entornos con requisitos de confidencialidad.
- Traduccion y procesamiento multilingue en 13 idiomas: util para pipelines de traduccion ligera o clasificacion de texto en varios idiomas sin coste de API.
- Investigacion sobre seguridad y alineacion: la variante abliterated sirve para estudiar el comportamiento de modelos sin filtros de rechazo y comparar con el modelo original.
- Educacion y experimentacion con cuantizaciones GGUF: el repositorio ofrece 13 tipos de cuantizacion, lo que permite comparar calidad y rendimiento en funcion del tamano.
- Asistentes de bajo coste en entornos edge: con tool calling basico, puede integrarse en flujos simples de automatizacion donde no se requiere un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos. El modelo base Qwen2.5-1.5B-Instruct tiene resultados publicados por Alibaba, pero no se reproducen en este repositorio ni se han verificado para la variante abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,8 GB (Q2_K) y 3,2 GB (f16) segun la cuantizacion; con Q4_K_M (1,1 GB) es suficiente para la mayoria de usos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, etc.); tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, incluso integradas, con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI, transformers con la libreria correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para un modelo de 1,5B en Q4, en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay datos verificados en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-abliterated (este) | 1,5B | No disponible (32K en el original) | Apache 2.0 | GGUF, transformers |
| Qwen2.5-1.5B-Instruct (original) | 1,5B | 32.768 tokens | Apache 2.0 | HF, GGUF, transformers |
| Llama-3.2-1B-Instruct | 1,2B | 128K tokens | Llama 3.2 Community | HF, GGUF |
| Gemma-2-2B-it | 2,6B | 8K tokens | Gemma Terms | HF, GGUF |
| SmolLM2-1.7B-Instruct | 1,7B | 8K tokens | Apache 2.0 | HF, GGUF |

La ventaja diferencial de esta variante es la ausencia de filtros de rechazo (abliterated), que no ofrecen las alternativas oficiales. En rendimiento bruto, el Qwen2.5-1.5B-Instruct original y SmolLM2-1.7B-Instruct son comparables, aunque no hay benchmarks verificados para la variante abliterated.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterated, el modelo puede generar contenido que el modelo original rechazaria, incluyendo contenido sensible o inapropiado; no hay evaluacion de sesgos publicada.
- Riesgo de alucinacion: propio de un modelo de 1,5B; la capacidad de razonamiento y verificacion es limitada.
- Limitaciones de contexto o idioma: el contexto maximo no se especifica en el repositorio (el original soporta 32K, pero no se confirma en esta variante); el rendimiento en idiomas distintos del ingles y chino puede ser inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion abliterated puede plantear cuestiones eticas y legales segun el uso; el autor no ofrece garantias.
- Caveat para produccion: la eliminacion de filtros de rechazo implica que el modelo puede responder a peticiones daninas; no se recomienda su despliegue en aplicaciones orientadas al publico sin moderacion adicional.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; la calidad de las cuantizaciones no esta verificada de forma independiente.
- El tamano del repo (15,1 GB) incluye todas las cuantizaciones, pero cada archivo individual es pequeno (0,8-3,2 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rotiiisobek/Qwen2.5-1.5B-Instruct-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Qwen2.5-1.5B-Instruct-abliterated
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Qwen2.5-1.5B-Instruct-abliterated-i1-GGUF
- Repositorio de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/Qwen2.5-1.5B-Instruct-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Licencia: https://huggingface.co/huihui-ai/Qwen2.5-1.5B-Instruct-abliterated/blob/main/LICENSE
