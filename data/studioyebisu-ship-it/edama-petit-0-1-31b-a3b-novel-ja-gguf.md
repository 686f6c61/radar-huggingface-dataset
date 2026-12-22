# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf

## Resumen

`edama-petit-0.1-31b-a3b-novel-ja-gguf` es la version cuantizada en GGUF `Q8_0` de un modelo de generacion de texto especializado en novela japonesa, publicado por StudioYebisu-ship-it. Deriva del modelo base `third-intelligence/edama-petit-0.1-31b-a3b`, un transformer hibrido de tipo MoE con arquitectura `nemotron_h_moe` que combina capas Mamba-2, atencion y mezcla de expertos.

El modelo tiene 31.224.242.496 parametros totales con aproximadamente 3.2B activos por token, 52 capas y una ventana de contexto de 262.144 tokens. Su interes practico radica en que ofrece calidad literaria cercana al BF16 original (perplejidad 2,4465 frente a 2,4485 del baseline) en un fichero de 30,9 GiB que cabe en una GPU de 48 GB y se puede ejecutar con `llama.cpp` en configuraciones de consumo o en Google Colab.

La publicacion incluye unicamente la cuantizacion `Q8_0`, elegida por el autor para preservar la calidad de prosa; las variantes de menor bit y las ternarias se distribuyen en repositorios hermanos orientados a rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_moe` (hibrida Mamba-2 + atencion + MoE), 52 capas |
| Parametros totales | 31.224.242.496 (31,2B) |
| Parametros activos | ~3,2B |
| Longitud de contexto | 262.144 tokens (verificado en metadatos GGUF) |
| Tipos de cuantizacion | `Q8_0` (unico GGUF publicado); matriz de importancia `llama-imatrix` |
| Idiomas soportados | Japones (`ja`), ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Q8_0` en 164 tensores, `F32` en 237 tensores; 401 tensores en total) |

Datos adicionales de metadatos: `tokenizer.ggml.model = gpt2`, `tokenizer.ggml.pre = starcoder`, `bos_token_id = 0`, `eos_token_id = 65001` (`<|im_end|>`), `padding_token_id = 1`. Tamano del repositorio: 33,2 GB. Tamano del fichero `Q8_0`: 30,924 GiB (33.204.664.320 bytes), 8,507 bits por peso de media.

## Arquitectura y entrenamiento

La arquitectura es `nemotron_h_moe`, una pila hibrida de 52 capas que alterna bloques Mamba-2 (modelo de espacio de estados) con capas de atencion y capas de mezcla de expertos. El modelo tiene 31,2B parametros totales pero solo ~3,2B activos por token, lo que reduce el coste computacional de inferencia a niveles cercanos a un modelo denso de 3B. Las dimensiones internas son `hidden_size = 2688` y `moe_intermediate_size = 1856`; ninguna de las dos es divisible por 256, motivo por el que el autor descarta los K-quants de bloques de 256 (`Q4_K_M`, `IQ*`) y publica unicamente `Q8_0`, que cuantiza sin fallbacks al ser ambas divisibles por 64 y por 32.

La cuantizacion se calibro con `llama-imatrix` sobre 24 fragmentos de 512 tokens (`-c 512 --parse-special`) extraidos de muestras de calibracion de novela japonesa, cubriendo tanto el modo de prosa directa como el modo de prosa con etiquetas think. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El modelo dispone de un modo de razonamiento opcional activable mediante etiquetas think y los parametros `--reasoning on/off` de `llama.cpp`.

## Capacidades

- Generacion de texto creativo en japones, con especializacion en prosa de novela: descripcion de escenas, dialogo y psicologia de personajes.
- Modo de razonamiento opcional (etiquetas think) para planificacion de estructura narrativa antes de escribir.
- Generacion de prosa directa sin fase de razonamiento, con mayor velocidad de salida.
- Conversacion multi-turno (tag `conversational` en el Hub) con plantilla de chat compatible con `--jinja` en `llama-server`.
- Soporte de contexto largo de hasta 262.144 tokens, adecuado para novelas completas o sagas.
- Capacidad multilingue limitada a japones e ingles.
- Compatible con la API OpenAI a traves de `llama-server`.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente.

## Casos de uso

- Escritura de novelas por capitulos: el modelo puede mantener coherencia de personajes y trama a lo largo de decenas de miles de tokens gracias a su ventana de 262.144 tokens, generando cada capitulo condicionado por los anteriores.
- Asistencia a autores japoneses: generacion de borradores de escenas, variantes de dialogo o continuaciones alternativas de un pasaje, con control de temperatura y top-p para ajustar el estilo.
- Serializacion editorial automatizada: produccion de resumenes, sinopsis y textos de contraportada a partir de un manuscrito largo cargado en el contexto.
- Prototipado de narrativa interactiva: integracion via `llama-server` con API compatible OpenAI para alimentar un frontend de ficcion interactiva que envia el estado de la historia en cada turno.
- Traduccion creativa japones-ingles de pasajes literarios, aprovechando que el modelo maneja ambos idiomas y esta ajustado a registro novelistico.
- Generacion de datos sinteticos en japones para ajuste fino de modelos mas pequenos: el modelo puede producir corpus de prosa etiquetada a gran velocidad (264,5 t/s en generacion directa sobre RTX PRO 6000).
- Experimentacion en Google Colab: el repositorio incluye un notebook de cuantizacion y el fichero `Q8_0` de 30,9 GiB es ejecutable en entornos con GPU de gama alta en la nube.

## Benchmarks y rendimiento

El autor publica unicamente metricas de perplejidad y velocidad, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano (GiB) | bpw | PPL (`-c 512 --chunks 8`) | Velocidad (RTX PRO 6000, CUDA0) |
|---|---:|---:|---:|---|
| BF16 (baseline) | 58,17 | 16,00 | 2,4485 ± 0,10134 | no disponible |
| `Q8_0` | 30,924 | 8,507 | 2,4465 ± 0,10113 | Direct: prompt 306,9 t/s / gen 264,5 t/s · Thinking: prompt 124,7 t/s / gen 109,5 t/s |

La cuantizacion `Q8_0` iguala o mejora ligeramente la perplejidad del BF16 original (diferencia dentro del margen de error), lo que respalda la decision del autor de no publicar variantes de menor bit en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: ~31 GB solo para los pesos `Q8_0`; con contexto de 8.192 tokens y overhead de KV cache, el consumo realista ronda los 34-38 GB.
- GPU recomendadas: RTX PRO 6000 (medida por el autor), A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB. Con 48 GB se puede ejecutar con contexto moderado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con `Q8_0`. Para esas tarjetas seria necesario recurrir a las variantes de menor bit publicadas en los repositorios hermanos (`roleplay-ja-gguf` con `Q4_0`, `MXFP4_MOE` o ternario `TQ2_0`).
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), y por extension cualquier runtime compatible con GGUF. El autor proporciona comandos con `-ngl 99` para descarga completa en GPU y `--jinja` para plantilla de chat en servidor.
- Throughput medido: 264,5 t/s en generacion directa y 109,5 t/s en modo thinking sobre RTX PRO 6000; el modo thinking casi duplica el coste por la generacion previa de tokens de razonamiento.
- Para contextos de 16.384 tokens o superiores, el KV cache escala de forma proporcional; con 262.144 tokens el requisito de memoria se dispara y no se recomienda en GPU unica.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales frente a alternativas de la misma familia y a modelos MoE de tamano similar.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| `edama-petit-0.1-31b-a3b-novel-ja-gguf` | 31,2B | ~3,2B | 262.144 | Apache-2.0 | GGUF `Q8_0` |
| `edama-petit-0.1-31b-a3b-novel-ja` (BF16) | 31,2B | ~3,2B | 262.144 | Apache-2.0 | safetensors + LoRA |
| `edama-petit-0.1-31b-a3b-novel-ja-w4a8` | 31,2B | ~3,2B | 262.144 | Apache-2.0 | PyTorch W4A8 |
| `edama-petit-0.1-31b-a3b-roleplay-ja-gguf` | 31,2B | ~3,2B | 262.144 | Apache-2.0 | GGUF (TQ2_0, MXFP4_MOE, Q4_0, Q8_0) |

Frente a los modelos densos de 30B, la ventaja de esta familia es el coste de inferencia (~3,2B activos), que permite velocidades de generacion de tres cifras en GPU profesional. Frente a los GGUF de menor bit de la familia roleplay, la version `Q8_0` prioriza fidelidad literaria sobre huella de memoria.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a novela japonesa; el rendimiento fuera de ese dominio (codigo, matematicas, razonamiento logico, tareas tecnicas) no esta documentado y previsiblemente sera inferior al de un modelo generalista.
- Riesgo de alucinacion: como todo modelo generativo de texto, puede inventar hechos, nombres o continuidades narrativas; no hay datos de evaluacion de factualidad.
- Sesgos: no se documentan analisis de sesgos; el corpus de ajuste es de novela japonesa, lo que puede introducir sesgos estilisticos y de representacion propios del genero.
- Idiomas: solo japones e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; el modelo base es `third-intelligence/edama-petit-0.1-31b-a3b` y conviene verificar que su licencia sea compatible en la cadena de derivacion.
- Consumo de memoria: `Q8_0` exige ~31 GB solo en pesos, lo que excluye GPU de consumo de 24 GB; para esas tarjetas hay que usar variantes de menor bit.
- Sin datos de evaluacion estandar: no hay MMLU, HumanEval ni GSM8K publicados, por lo que la comparacion con otros modelos es puramente estructural.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente y sin validacion de la comunidad.
- La cuantizacion `Q8_0` es la unica disponible en este repo; no hay K-quants por la incompatibilidad de `hidden_size` y `moe_intermediate_size` con bloques de 256.
- El modo thinking reduce el throughput a menos de la mitad (109,5 frente a 264,5 t/s) y consume tokens adicionales, lo que afecta al coste en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Modelo base BF16 + LoRA: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Variante PyTorch W4A8: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-w4a8
- Roleplay BF16 + LoRA Kit: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Roleplay GGUF (multiples cuantizaciones): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Roleplay PyTorch W4A8: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8
- Roleplay PyTorch ternario: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Notebook de cuantizacion en Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf/blob/main/colab/edama_quantized_colab_ja.ipynb
- Modelo base original: `third-intelligence/edama-petit-0.1-31b-a3b` (referenciado en la model card; no se proporciona URL directa)
