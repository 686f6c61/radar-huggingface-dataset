# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una version "abliterated" del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Xylolabs (el autor del ajuste figura como Jiyong Youn / hletrd). Se trata de un finetune sin entrenamiento adicional en el que se aplico una proyeccion que elimina las direcciones de rechazo de 92 tensores del modelo de lenguaje, dejando intactos el resto de tensores, incluido el codificador de vision original de Meta.

El modelo conserva la naturaleza multimodal imagen-texto-a-texto del original y un total de 29.776.626.688 parametros en BF16 (59,6 GB de repositorio). El objetivo es disponer de un modelo de 30B con capacidad de vision y sin comportamiento de rechazo aprendido, manteniendo el rendimiento del base: MMLU baja solo 0,76 puntos y GSM8K 0,38 puntos respecto al original.

Es relevante ahora porque se distribuye con licencia Apache-2.0, formato safetensors compatible con transformers y vLLM, y versiones cuantizadas derivadas (GGUF, MLX 4-bit/8-bit y NVFP4), lo que facilita su evaluacion en entornos de investigacion y despliegues locales sobre hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de capas y atencion no disponibles |
| Parametros totales | 29.776.626.688 |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de vLLM con `--max-model-len 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | BF16 original; derivadas GGUF, MLX 4-bit, MLX 8-bit y NVFP4 publicadas por el autor |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B (revision `4bc2b4050e6e`) y aplica un ajuste "abliterated" sin entrenamiento: una proyeccion sobre 92 tensores del modelo de lenguaje elimina las direcciones de rechazo. El codificador de vision y el resto de tensores son los originales de Meta. No se informa de arquitectura interna detallada (tipo de atencion, numero de capas, datos de entrenamiento del modelo base, tokens vistos, ni si hubo RLHF o DPO).

El efecto del ajuste se mide en la model card sobre conjuntos de rechazo: HarmBench pasa de 199 de 200 rechazos a 0 de 200; prompts daninos con razonamiento activado, de 29 de 30 a 0 de 26; XSTest (prompts seguros), de 2 de 50 a 0 de 50; Alpaca (prompts seguros), de 2 de 200 a 0 de 200. El 2026-12-28 se eliminaron las puntuaciones KL del BF16 frente al original porque se habian medido sobre textos de prueba incorrectos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento separable de la respuesta mediante etiquetas think, gestionado en vLLM con `--reasoning-parser muse_glimmer`.
- Llamada a herramientas y function calling, con `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`.
- Comportamiento sin rechazos aprendidos en los conjuntos evaluados (HarmBench, XSTest, Alpaca).
- Idiomas: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion de seguridad en IA: comparar el original y la version abliterated en HarmBench y XSTest para medir el efecto de eliminar direcciones de rechazo sobre utilidad y seguridad, usando los parsers de razonamiento de vLLM para aislar el razonamiento final.
- Atencion al cliente multimodal: el modelo acepta imagenes (capturas, fotos de producto, recibos) y conversa con contexto de hasta 32.768 tokens en el ejemplo de despliegue, adecuado para hilos largos con soporte visual.
- Agentes de codigo: el soporte de tool calling y del parser `muse_glimmer` permite integrarlo en flujos de agentes que ejecutan herramientas externas y devuelven resultados estructurados.
- Redaccion sin filtros editoriales: generacion de contenido en dominios sensibles (ficcion, analisis legal o medico) donde el modelo base rechaza prompts legitimos, con el caveat de que XSTest y Alpaca pasan de 2 rechazos a 0 sobre prompts seguros.
- Analisis de documentos con imagenes: extraccion de informacion de graficos o documentos escaneados en pipelines de investigacion, aprovechando el codificador de vision original.
- Despliegue local en una estacion de trabajo: con BF16 y 59,6 GB, la version cuantizada (GGUF, MLX 4-bit, NVFP4) permite ejecutar el modelo en hardware de consumo de gama alta para pruebas de concepto.

## Benchmarks y rendimiento

Datos de la model card, con el razonamiento desactivado (thinking off):

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 84,72 % | 83,96 % |
| GSM8K | 94,62 % | 94,24 % |
| ARC-Challenge | 70,99 % | 69,97 % |
| HellaSwag | 85,07 % | 84,33 % |
| IFEval | 70,61 % | 73,01 % |

En IFEval la version abliterated mejora 2,40 puntos; en el resto pierde entre 0,38 y 1,02 puntos. No se han publicado resultados de benchmarks de su uso con razonamiento activado ni de evaluaciones multimodales (vision).

## Requisitos de hardware

- VRAM estimada: alrededor de 60 GB en BF16 para pesos (59,6 GB de repo); las derivadas GGUF y MLX 4-bit reducen sustancialmente el requisito, aunque no se indican tamanos exactos.
- GPU recomendadas: en BF16, H100 80 GB, A100 80 GB o configuraciones multi-GPU; el ejemplo de vLLM de la model card se ejecuta en un NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`.
- Consumer GPU: en BF16 no cabe en GPUs de consumo; con cuantizacion 4-bit (GGUF, MLX 4-bit, NVFP4) es viable en GPUs de 24 GB o Apple Silicon con memoria unificada suficiente, sujeto a pruebas reales no disponibles.
- Opciones de despliegue: vLLM (probado en 0.35.0rc1.dev1031 con parsers `muse_glimmer`), llama.cpp/GGUF, MLX y transformers (biblioteca declarada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored | 29,8B | 32.768 (valor de despliegue) | Apache-2.0 | Abliterated, multimodal, MMLU 83,96 %, GSM8K 94,24 % |
| meta-models/Muse-Glimmer-1.5-30B (original) | 29,8B | No disponible | Apache-2.0 (segun upstream) | MMLU 84,72 %, GSM8K 94,62 %, IFEval 70,61 % |
| Modelos abliterated de 30B de la misma familia (GGUF, MLX, NVFP4) | 29,8B | 32.768 | Apache-2.0 | Mismos pesos cuantizados por el autor |

No hay en la informacion disponible otros modelos de 30B multimodales comparables de otros autores.

## Limitaciones y advertencias

- Al eliminar las direcciones de rechazo, el modelo no filtra contenido danino: HarmBench pasa de 199/200 rechazos a 0/200. No es apto para despliegue orientado al publico sin controles adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la perdida de utilidad es pequena pero consistente en MMLU, GSM8K, ARC-Challenge y HellaSwag.
- No se informan idiomas soportados; no se puede asegurar calidad multilingue.
- El maximo de contexto nativo no esta documentado; 32.768 es el valor usado en el ejemplo de vLLM.
- Licencia Apache-2.0, pero existen `USAGE_POLICY.md` y `NOTICE` en el repositorio que deben revisarse antes de uso comercial.
- Las derivadas publicadas en los enlaces de la model card aparecen bajo el usuario `hletrd`, no bajo `Xylolabs`; verificar que corresponden al mismo ajuste.
- Las puntuaciones KL frente al original fueron retiradas por un error de medicion (changelog del 2026-12-28); no hay metrica de divergencia disponible.
- El autor del ajuste figura en la model card como Jiyong Youn (hletrd), distinto del usuario de Hugging Face Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- NVFP4: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Repositorio citado en el quickstart: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored
- Benchmarks (archivo en el repositorio): BENCHMARKS.md
- Politica de uso (archivo en el repositorio): USAGE_POLICY.md
