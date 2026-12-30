# netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit-text

## Resumen

`netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit-text` es una cuantizacion de 2,5 bits en formato MLX del modelo MoE `google/gemma-4-26B-A4B-it` de Google DeepMind, preparada por el usuario netprojects para ejecutarse en Macs con Apple Silicon. Se distribuye como un build "text only": incluye el decodificador (`gemma_moe_trellis.py`) pero no el codificador de vision, y funciona en mlx-lm, MLX-VLM (con `--trust-remote-code`) y oMLX.

El modelo base es un mixture-of-experts de 26.000 millones de parametros con 3.800 millones activos por token, orientado a generacion de texto, codigo, razonamiento y tool calling. La cuantizacion emplea TCQ (trellis-coded quantization) de LayerFit: codifica los pesos de cada capa de lenguaje de forma conjunta sobre una retícula y despues ajusta las escalas contra las respuestas del modelo original, lo que permite bajar los expertos a 2,5 bits por peso manteniendo la atencion y el MLP denso a 4 bits (media global de 2,77 bits).

Su relevancia practica es el ahorro de memoria: el repo pesa 8,8 GB (8,15 GiB de modelo de texto), frente a los 9,9 GB del build completo con vision y los 14,4 GB del build de 4 bits, lo que permite ejecutar un MoE de 26B en un Mac de 16 GB de RAM unificada con picos medidos de 9,2 GB (prompt de 64 tokens) y 10,8 GB (prompt de 4.096 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), diseno Gemma 4 |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 3,8B por token |
| Longitud de contexto | no disponible en la informacion proporcionada (se mencionan pruebas con prompts de 4.096 tokens) |
| Tipos de cuantizacion | 2,5 bits TCQ en expertos, 4 bits en atencion y MLP denso, 4 bits en embeddings y cabeza de salida (media 2,77 bits); builds alternativos de 3, 3,5 y 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (formato MLX); libreria `mlx` |

## Arquitectura y entrenamiento

Se trata de una adaptacion cuantizada del modelo original de Google DeepMind: no hay entrenamiento desde cero, sino un proceso de compresion post-entrenamiento. LayerFit TCQ codifica los pesos de cada capa de lenguaje junto a lo largo de una retícula (trellis) y despues fija las escalas mediante ajuste contra las respuestas del modelo de referencia. Los expertos, que concentran la mayor parte de los pesos, se ajustan individualmente sobre los tokens que el modelo base envia a cada uno. El decodificador propietario del repo descomprime los pesos en la GPU dentro de la propia multiplicacion, lo que evita materializar el modelo descomprimido en memoria.

El modelo base de Google se entrenaria presumiblemente con la receta habitual de la familia Gemma (pre-entrenamiento masivo, ajuste supervisado y alineamiento), pero la informacion proporcionada no detalla el numero de tokens, la composicion del dataset ni las tecnicas de alineamiento (RLHF/DPO). El cuantizado parte de la revision `4d7ae498` de los pesos de Google y se valido con prompts de texto, codigo y tool calling en mlx-lm y MLX-VLM, y de texto y tool calling en oMLX.

## Capacidades

- Generacion de texto conversacional y multi-turno, con soporte de plantilla de chat de Gemma.
- Razonamiento con modo de pensamiento (thinking): mlx-lm lo activa por defecto; puede desactivarse con `enable_thinking=False`.
- Generacion de codigo (probado con prompts de codigo).
- Tool calling / function calling, verificado en este build.
- Razonamiento multi-paso orientado al modelo base (26B-A4B-it esta disenado para texto, codigo y razonamiento).
- Capacidades multilingues: no detalladas en la informacion proporcionada.
- Vision: no soportada en este build (solo texto); el codificador de vision se excluye deliberadamente. Para imagenes hay que usar el build completo de 2,5 bits, con pesos de texto identicos.
- Sin soporte de audio ni de otras modalidades indicadas.

## Casos de uso

- Asistente de codigo local en Mac: el modelo ha sido validado con prompts de codigo en mlx-lm y MLX-VLM, y su ventana de contexto admite prompts de miles de tokens; encaja en flujos de autocompletado y explicacion de codigo sin salir del portatil.
- Generacion de codigo con tool calling en local: soporta function calling, por lo que puede integrarse en agentes ligeros que invocan scripts, terminal o APIs internas desde un servidor OpenAI-compatible de mlx-lm.
- Atencion al cliente automatizada: conversacion multi-turno con plantilla de chat y un MoE con 3,8B de parametros activos que reduce el coste de calculo por token frente a un denso de 26B.
- Prototipado de agentes en oMLX: despliegue mediante la interfaz de administracion de oMLX y su API compatible en `http://localhost:8000/v1`, util para pruebas de razonamiento multi-paso antes de pasar a produccion.
- Investigacion de cuantizacion: los datos de KL (0,1352), coincidencia de siguiente token (87,6%) y GSM8K (191/200) frente al BF16 permiten estudiar el compromiso entre tamano, fidelidad y memoria en hardware de consumo.
- Educacion y analisis de textos en equipos con Mac de 16 GB: picos de 9,2 a 10,8 GB permiten ejecutar un 26B en RAM unificada, algo inviable en cuantizaciones de 4 bits (16,4 GB en el build de 4 bits).

## Benchmarks y rendimiento

| Metrica | Valor (build 2,5 bits text only) | Build 2,5 bits completo | Build 3 bits | Build 3,5 bits | Build 4 bits |
|---|---|---|---|---|---|
| KL frente a BF16 | 0,1352 | 0,1352 | 0,0929 | 0,0623 | 0,0432 |
| Mismo siguiente token | 87,6 % | 87,6 % | 89,6 % | 91,4 % | 92,8 % |
| GSM8K (200 preguntas, greedy, sin thinking) | 191/200 | 191/200 | 191/200 | 194/200 | 192/200 |
| Fidelidad QuantMark | 87,4 % | 87,4 % | no disponible | no disponible | no disponible |
| Memoria pico, prompt 4.096 tokens | 10,8 GB | 11,9 GB | 13,1 GB | 14,6 GB | 16,4 GB |

Otras mediciones del autor: en un MacBook Pro M5 Max (128 GB), mlx-lm genera entre 112 y 131 tokens por segundo y lee entre 325 y 3.815 tokens de prompt por segundo con `prefill_step_size=512`, lo que reduce la memoria pico del prompt de 4.096 tokens de 10,8 a 10,2 GB. Los datos de KL y coincidencia de siguiente token proceden de QuantMark (210 filas publicas) contra la publicacion BF16 de Google; GSM8K se ejecuto sobre el build completo. No se publican resultados de MMLU ni HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: disenado para Macs Apple Silicon con 16 GB o mas; memoria pico medida de 9,2 GB con prompt de 64 tokens y de 10,8 GB con prompt de 4.096 tokens (10,2 GB con `prefill_step_size=512`).
- GPU recomendadas: hardware Apple Silicon; el microscopio de pruebas del autor es un M5 Max con 128 GB. Compatibilidad detallada con M1, M2, M3 o M4 no se indica.
- No funciona en GPU NVIDIA ni en software CUDA: no es compatible con LM Studio, Ollama ni llama.cpp. Para LM Studio hay que usar el build LayerFit MLX de 2,5 bits completo.
- Opciones de despliegue: mlx-lm (a partir de la version 0.32.2, con `trust_remote_code=True`), MLX-VLM (con `--trust-remote-code`) y oMLX (activando Trust Remote Code). Servidor compatible con OpenAI mediante `python -m mlx_lm server`.
- Latencia y throughput: 112-131 tokens/s de generacion y 325-3.815 tokens/s de lectura de prompt en M5 Max con mlx-lm.

## Comparativa con modelos similares

| Build | Descarga | Modelo de texto | Bits en expertos | Media de bits | KL | Memoria pico (4.096 tokens) |
|---|---|---|---|---|---|---|
| 4-bit LayerFit TCQ | 14,4 GB | 12,34 GiB | 4 | 4,20 | 0,0432 | 16,4 GB |
| 3,5-bit LayerFit TCQ | 12,6 GB | 10,63 GiB | 3,375 | 3,62 | 0,0623 | 14,6 GB |
| 3-bit LayerFit TCQ | 11,1 GB | 9,26 GiB | 2,875 | 3,15 | 0,0929 | 13,1 GB |
| 2,5-bit LayerFit TCQ | 9,9 GB | 8,15 GiB | 2,5 | 2,77 | 0,1352 | 11,9 GB |
| 2,5-bit LayerFit TCQ text only (este) | 8,8 GB | 8,15 GiB | 2,5 | 2,77 | 0,1352 | 10,8 GB |

No se dispone en la informacion proporcionada de datos de modelos de otros autores comparables (mismo tamano o misma tarea) para una tabla adicional; los unicos terminos de comparacion son los builds del mismo autor y el modelo original BF16 de Google.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion proporcionada; el modelo hereda los sesgos y riesgos de seguridad del base de Google.
- Alucinaciones: el modelo presentaba un mismo siguiente token del 87,6% frente al BF16 en la evaluacion QuantMark, por lo que debe esperarse degradacion en tareas sensibles a la precision y revisar las salidas antes de usos criticos.
- Contexto e idioma: no se documentan el tamano maximo de contexto ni los idiomas soportados; los picos de memoria crecen con la longitud del prompt.
- Licencia: Apache 2.0 en los metadatos del repo, pero el peso subyacente es Gemma 4, y el propio autor enlaza la licencia de Gemma 4 de Google, cuyas condiciones pueden afectar al uso comercial; conviene revisarla antes de desplegar.
- Compatibilidad: no ejecutable en LM Studio, Ollama ni llama.cpp, solo en el ecosistema MLX (mlx-lm, MLX-VLM, oMLX). Ademas requiere `trust_remote_code=True` porque carga codigo propio del repo (`gemma_moe_trellis.py`), lo que implica ejecutar codigo no auditado si no se revisa antes.
- Solo texto: demanda prompts de imagen requiere el build completo de 2,5 bits, con los mismos pesos de texto.
- Memoria en 16 GB: el margen es muy ajustado; el autor recomienda cerrar otras aplicaciones y usar prompts cortos. Con prompts largos, `prefill_step_size=512` reduce el consumo.
- Estado de publicacion: el repo tiene 0 descargas y 0 likes en el momento del registro, y la evaluacion QuantMark no habia sido incorporada a su tabla publica cuando el autor la ejecuto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit-text
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build 2,5 bits completo (con vision): https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit
- Build 3 bits LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit
- Build 3,5 bits LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3.5bit
- Build 4 bits LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit
- Build 2,5 bits LayerFit para LM Studio: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Build 3 bits LayerFit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Build 4 bits LayerFit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Explicacion tecnica de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- QuantMark: https://kindlingai.github.io/quantmark/
- oMLX: https://github.com/jundot/omlx
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
