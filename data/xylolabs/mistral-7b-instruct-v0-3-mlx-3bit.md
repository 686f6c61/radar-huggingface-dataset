# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs el 5 de diciembre de 2026. El objetivo es ofrecer una version del modelo base que quepa y funcione con fluidez en equipos Apple Silicon con memoria unificada limitada, mediante pesos de 3.390 GB (3,74 bits por peso) cuantizados con OBS/GPTQ.

El modelo conserva la arquitectura transformer densa de 7.241 millones de parametros del Mistral-7B-v0.3 original, con vocabulario de 32.768 tokens, soporte de function calling y una ventana de contexto de 32.768 tokens en el modelo base. Al ser una cuantizacion derivada, aqui no se entrenan pesos nuevos: se comprime el checkpoint BF16 de Mistral AI usando un mapa de precision mixta para preservar las capas mas sensibles.

Es relevante porque el 3-bit es el punto de compresion mas agresivo de la familia MLX publicada por Xylolabs (junto con 4-bit, 6-bit y 8-bit) y permite desplegar un modelo instructivo de 7B en Macs con 8 GB de RAM unificada, a costa de una caida medible de fidelidad frente al original BF16: 0,1027 de divergencia KL en WikiText-2 y un 86,45 % de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B-Instruct-v0.3), cuantizado en formato MLX affine |
| Parametros totales | 7.241 millones (modelo base); tamano de pesos cuantizados: 3.390 GB (3,74 bpw) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | 3-bit affine, group size 64 con mapa de precision mixta (v_proj a 6-bit, embeddings y LM head a 8-bit, RMSNorms en BF16); cuantizacion con OBS/GPTQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX; fichero `model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es la de Mistral-7B-Instruct-v0.3: un transformer denso de 32 capas con atencion por ventana deslizante y atencion completa alternadas, GQA y rotary embeddings, con vocabulario extendido a 32.768 tokens y tokenizer v3. El modelo base fue afinado por instrucciones a partir de Mistral-7B-v0.3 y anade function calling y v3 Tokenizer respecto a la v0.2.

La cuantizacion es la innovacion de esta publicacion: Xylolabs aplica MLX affine quantization con un mapa de precision mixta escalonado. Las proyecciones de valor de atencion (`v_proj`) de las 32 capas se mantienen a 6 bits para protegerse frente a degradacion, los embeddings y la LM head a 8 bits y las RMSNorms en BF16; el resto de proyecciones de atencion (q, k, o) y las del MLP se cuantizan a 3 bits con OBS/GPTQ, con group size 64. El resultado es un fichero de 3.390 GB y 3,74 bits por peso, con degradacion controlada frente a la cuantizacion uniforme.

## Capacidades

- Generacion de texto y conversacion instructiva multi-turno.
- Razonamiento general, matematicas basicas y generacion de codigo (propiedades heredadas del modelo base).
- Soporte de function calling y tool calling, segun la model card del modelo base.
- Capacidad de seguir instrucciones en formato chat (`ChatCompletionRequest` en `mistral-common`).
- Capacidades multilingues: no disponibles en la informacion; el modelo base es mayoritariamente ingles con soporte parcial de otros idiomas europeos.
- Sin vision, sin audio, sin thinking mode.
- Ejecucion nativa en Apple Silicon via MLX (pipeline `mlx_lm.generate`).

## Casos de uso

- Chat asistente local en Mac: ejecutar `mlx_lm.generate` o una interfaz tipo `mlx-lm.server` en un Mac con 8-16 GB de memoria unificada para conversaciones instructivas sin dependencias de nube; el 3-bit es el formato que maximiza la memoria libre disponible.
- Prototipado rapido de prompts en portatil: testear instrucciones y llamadas de function calling localmente antes de mover el pipeline a un modelo desplegado en servidor o a una cuantizacion de mayor bits.
- Generacion de codigo en local para tareas de autocompletado o explicacion de fragmentos, sin enviar codigo propietario fuera del ordenador del desarrollador.
- Asistentes personales offline en Apple Silicon: agentes sencillos de consulta y redaccion que no requieren red y que pueden ejecutarse en computo personal con baja huella de memoria.
- Evaluacion comparativa de cuantizaciones: como punto de referencia del limite inferior de la familia 3/4/6/8-bit de Xylolabs para medir el efecto de la compresion en calidad (KL 0,1027 global frente a 0,0210 en 4-bit).
- Pipelines de desarrollo y CI en macOS runners con recursos limitados: pruebas de integracion con el tokenizer v3 y con `mistral-common` que no exigen la fidelidad del BF16.
- Educacion y experimentacion: analisis del efecto de OBS/GPTQ y de mapas de precision mixta en el rendimiento del modelo, con scripts reproducibles via `mlx-lm`.

## Benchmarks y rendimiento

Metricas de fidelidad frente a Mistral-7B-Instruct-v0.3 BF16 (WikiText-2: 80 chunk de 512 tokens; texto held-out: 40 chunk de 512; start token ID 1 por chunk). Suministradas por el autor en la model card.

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7.701 | 0.000540 | 98.60 | 0.000732 | 98.65 | 6/7 |
| Xylolabs MLX 6-bit | 5.957 | 0.001894 | 97.90 | 0.002579 | 97.77 | 6/7 |
| Xylolabs MLX 4-bit | 4.203 | 0.021049 | 93.50 | 0.025143 | 93.57 | 6/7 |
| Xylolabs MLX 3-bit | 3.390 | 0.102687 | 86.45 | 0.133357 | 84.07 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las unicas metricas presentes son las anteriores de fidelidad frente al modelo BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 3.390 GB de pesos (3,74 bpw) mas overhead de KV cache y activaciones. En un Mac con 8 GB de memoria unificada el modelo cabe con varios gigabytes libres; en 16 GB o mas hay margen amplio para contexto largo.
- GPU/plataforma recomendada: Apple Silicon con Metal (M1, M2, M3, M4 y familia Pro/Max/Ultra). No esta pensado para CUDA; el formato MLX no se carga en GPUs NVIDIA sin conversion.
- Cabe en consumer GPU: si, en Mac con 8 GB o mas de memoria unificada. En GPUs dedicadas no aplica directamente por el formato.
- Opciones de despliegue: `mlx-lm` (`pip install -U mlx-lm`, comando `mlx_lm.generate` o servidor MLX local). No es compatible con vLLM, TGI o llama.cpp en su formato actual; habria que reconvertir a GGUF para llama.cpp u Ollama, lo que no garantiza la misma precision mixta.
- Latencia y throughput: no disponibles; dependen del chip Apple Silicon, del contexto y de la version de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Fidelidad frente al base |
|---|---|---:|---:|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 3-bit | 7.241 M | MLX 3-bit, 3.390 GB | 32.768 | Apache 2.0 | KL 0,1027 / top-1 86,45 % |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7.241 M | MLX 4-bit, 4.203 GB | 32.768 | Apache 2.0 | KL 0,0210 / top-1 93,50 % |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 6-bit | 7.241 M | MLX 6-bit, 5.957 GB | 32.768 | Apache 2.0 | KL 0,0019 / top-1 97,90 % |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit | 7.241 M | MLX 8-bit, 7.701 GB | 32.768 | Apache 2.0 | KL 0,00054 / top-1 98,60 % |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7.241 M | safetensors BF16 | 32.768 | Apache 2.0 | referencia |

No se dispone de comparativa con cuantizaciones GGUF de la comunidad en la informacion proporcionada; la model card la referencia a un fichero `BENCHMARKS.md` no incluido aqui.

## Limitaciones y advertencias

- Degradacion medible de calidad: con KL 0,1027 en WikiText-2 y un 86,45 % de acuerdo top-1, el 3-bit es significativamente menos fiel que el 4-bit (0,0210 / 93,5 %); para tareas sensibles conviene usar 4-bit o superior.
- Riesgo de alucinacion presente y mayor que en el modelo BF16 por la compresion; en tareas factuelles o de codigo de precision la diferencia puede ser visible.
- Limitaciones de idioma: el modelo base esta entrenado principalmente en ingles; la model card de esta publicacion no lista idiomas soportados y el comportamiento en castellano no esta verificado.
- Licencia Apache 2.0: uso comercial permitido con atribucion y sin restricciones de pesos; la cuantizacion no cambia la licencia del modelo base.
- Formato exclusivo MLX: no es portable a CUDA ni directamente a otros runtimes; la conversion a GGUF puede introducir nuevas perdidas de precision.
- El mapa de precision mixta (v_proj a 6-bit, embeddings a 8-bit) implica que el 3-bit no es una cuantizacion uniforme; herramientas que asuman cuantizacion uniforme pueden comportarse de forma distinta.
- El recuento de parametros sin verificar en los metadatos de Hugging Face no debe usarse para inferir el tamano de pesos ni el consumo de memoria; usar los 3.390 GB medidos.
- El numero de descargas (895) y de likes (0) refleja una adopcion aun baja; la validacion por la comunidad es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variantes MLX de Xylolabs:
  - https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
  - https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
  - https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio mistral-inference: https://github.com/mistralai/mistral-inference
