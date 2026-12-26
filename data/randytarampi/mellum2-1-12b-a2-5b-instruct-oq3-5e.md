# randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ3.5e

## Resumen

Mellum2.1-12B-A2.5B-Instruct-oQ3.5e es una cuantizacion mixta de precision de 3,5 bits en formato MLX (etiquetada `oQ3.5e`, con una media de 4,00 bits por peso) del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, un Mixture-of-Experts (MoE) orientado a generacion de codigo y conversacion con respuesta directa. El autor de la cuantizacion es randytarampi y se publica bajo licencia Apache 2.0.

El modelo base tiene 12B parametros totales con 2,5B activos por token, 64 expertos (8 activos por token) y una ventana de contexto de 131.072 tokens. La cuantizacion reduce el peso de los 24,30 GB originales en bfloat16 a 6,08 GB (5,66 GiB), lo que permite ejecutarlo en Macs de 16 GB de memoria unificada y en bucles de subagentes de alto rendimiento.

Es relevante ahora porque demuestra que una cuantizacion de 3,5 bits bien calibrada (con peso de canales `imatrix`, reajuste de escalas por minimos cuadrados y capas sensibles promovidas a mas bits) supera en HumanEval+ a una cuantizacion mxfp4 de 4 bits de mayor tamano (6,46 GB) y decodifica mas rapido en todos los contextos probados. La libreria es `mlx` y requiere runtime reciente por soporte de la arquitectura `mellum`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 64 expertos, 8 activos por token |
| Parametros totales | 12B |
| Parametros activos | 2,5B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | MLX afinada de precision mixta `oQ3.5e`: base de 3 bits (`group_size=64`), down-projections de expertos a 4 bits, routers y norms a precision completa, capas sensibles promovidas; media efectiva de 4,00 bits/peso |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6,08 GB / 5,66 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 12B parametros totales y 2,5B activos, con 64 expertos de los que 8 se activan por token. Soporta una ventana de contexto de 131.072 tokens. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base JetBrains/Mellum2.1-12B-A2.5B-Instruct, cuya informacion no se incluye aqui.

La innovacion destacable de esta publicacion es el proceso de cuantizacion con la herramienta oMLX 0.8.8 (cuantizador `oQe`): base de 3 bits con `group_size=64`, down-projections de expertos en 4 bits, ponderacion de canales consciente de activaciones (`imatrix`), reajuste de escalas por minimos cuadrados y verificacion de la salida por capa. Los routers de MoE y las norms se mantienen a precision completa, y las capas sensibles de atencion y cabezas se promueven a mayor precision. La configuracion de generacion fija `bos_token_id: 0` y `eos_token_id: 28` (`<|im_end|>`), sin hiperparametros de muestreo incrustados.

## Capacidades

- Generacion de texto conversacional con respuestas directas.
- Generacion y depuracion de codigo (principal caso de uso del modelo base).
- Razonamiento multi-turno y control de flujos con multiples pasos.
- Soporte de tool calling y function calling en bucles agenticos (JetBrains recomienda `temperature=1.0` para bucles de herramientas).
- Capacidades multilingues limitadas: solo ingles (`en`).
- Ejecucion de ventana larga (hasta 131.072 tokens) con latencia de decodificacion estable en los tramos de 1K, 4K y 16K probados.
- Modo instructivo con etiquetas think disponibles en la variante Thinking hermana de la misma serie (`Thinking-oQ3.5e`).

## Casos de uso

- Atencion y soporte tecnico de programadores: el modelo puede mantener conversaciones multi-turno con contexto largo (hasta 131.072 tokens) y devolver respuestas directas sin cadenas de razonamiento extensas, adecuado para diagnosticar errores en bases de codigo amplias.
- Revision de codigo en pipelines de integracion continua: se integra como servidor local compatible con OpenAI via `mlx-lm` u `oMLX` para ejecutar analisis estatico asistido y sugerencias de parches en Macs con 16 GB.
- Asistente de IDE en local y sin nube: con 6,08 GB de pesos y un pico de 7,27 GB a 16K de contexto, cabe en un Mac de 16 GB y evita enviar codigo propietario a servicios externos.
- Agentes de subtarea: la decodificacion de 169,3 tok/s a 1K y 146,9 tok/s a 16K (M3 Max) permite encadenar llamadas a subagentes sin los cuellos de botella tipicos de modelos densos de 12B.
- Generacion de funciones y tests en herramientas internas: soporta tool calling con `temperature=1.0` para orquestar ejecucion de tests y validacion automatica.
- Ensenanza de programacion en entornos con GPU o Mac limitados: la variante de 3,5 bits aporta una calidad de HumanEval+ del 87,8% con un consumo de memoria muy reducido, suficiente para demostraciones y ejercicios interactivos.

## Benchmarks y rendimiento

Los benchmarks provienen de la model card de esta cuantizacion, evaluados con EvalPlus (164 tareas de HumanEval / HumanEval+), muestreo greedy (`temperature=0.0`) y presupuesto de 8.192 tokens. Rendimiento de decodificacion medido en Apple M3 Max (128 GB, oMLX 0.8.8).

| Build | Pesos | bpw ef. | 1K PP/TG (tok/s) | 4K PP/TG (tok/s) | 16K PP/TG (tok/s) | Pico @16K | HumanEval | HumanEval+ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| JetBrains BF16 | 24,30 GB | 16,00 | 2255 / 69,1 | 2096 / 68,3 | 1858 / 65,5 | 25,42 GB | 149/164 (90,9%) | 146/164 (89,0%) |
| Instruct-oQ6e | 10,14 GB | 6,68 | 2219 / 124,1 | 1998 / 122,5 | 1774 / 112,7 | 11,33 GB | 151/164 (92,1%) | 148/164 (90,2%) |
| Instruct-oQ4e | 7,30 GB | 4,80 | 1950 / 141,9 | 1952 / 143,8 | 1765 / 128,6 | 8,48 GB | 149/164 (90,9%) | 146/164 (89,0%) |
| Instruct-oQ3.5e (este) | 6,08 GB | 4,00 | 2310 / 169,3 | 1993 / 166,5 | 1790 / 146,9 | 7,27 GB | 148/164 (90,2%) | 144/164 (87,8%) |
| randmaru mlx-mxfp4 | 6,46 GB | 4,25 | 1720 / 150,8 | 1909 / 150,8 | 1757 / 137,1 | 7,65 GB | 148/164 (90,2%) | 142/164 (86,6%) |

PP = prefill, TG = token generation. El modelo cuantizado obtiene 87,8% en HumanEval+ y 90,2% en HumanEval, frente a 89,0% y 90,9% del BF16 original.

## Requisitos de hardware

- Peso en disco: 6,08 GB (5,66 GiB), unos 4,00 bits/peso efectivos.
- VRAM o memoria unificada estimada: pico de 7,27 GB a 16K de contexto en Apple Silicon (medido por el autor); en Mac de 16 GB es la build recomendada de la serie Instruct.
- Macs recomendados: Mac con 16 GB o mas para esta variante; 24 GB+ para `oQ4e` (7,30 GB) o `oQ6e` (10,14 GB); M3 Max (128 GB) como referencia de rendimiento.
- GPU no Apple: no disponible en la informacion proporcionada; el formato es MLX (Apple Silicon), por lo que no hay ruta de despliegue directa con vLLM, TGI o llama.cpp.
- Despliegue: `mlx-lm >= 0.32.0` con `transformers >= 5.11.0`, `oMLX >= 0.8.8` y LM Studio. Servidor local compatible con OpenAI a traves de `mlx-lm` u `oMLX`.
- Rendimiento medido (M3 Max, oMLX 0.8.8): decodificacion de 169,3 tok/s a 1K, 166,5 tok/s a 4K y 146,9 tok/s a 16K; prefill de 2310, 1993 y 1790 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval / HumanEval+ | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Mellum2.1-12B-A2.5B-Instruct BF16 (JetBrains) | 12B totales / 2,5B activos | 131.072 | 149/164 / 146/164 | Apache 2.0 | Hugging Face |
| Mellum2.1-12B-A2.5B-Instruct-oQ6e | 12B / 2,5B | 131.072 | 151/164 / 148/164 | Apache 2.0 | Hugging Face |
| Mellum2.1-12B-A2.5B-Instruct-oQ4e | 12B / 2,5B | 131.072 | 149/164 / 146/164 | Apache 2.0 | Hugging Face |
| Mellum2.1-12B-A2.5B-Instruct-oQ3.5e (este) | 12B / 2,5B | 131.072 | 148/164 / 144/164 | Apache 2.0 | Hugging Face |
| Mellum2.1-12B-A2.5B-Instruct-mlx-mxfp4 | 12B / 2,5B | 131.072 | 148/164 / 142/164 | no disponible | Hugging Face |

Todas las variantes corresponden al mismo modelo base; las diferencias estan en la cuantizacion, el tamano en disco, la velocidad y la calidad. No hay en la informacion disponible modelos comparables de otros laboratorios.

## Limitaciones y advertencias

- Sesgos: no se han publicado datos de sesgo ni evaluaciones de seguridad en la informacion disponible.
- Alucinacion: la cuantizacion a 3,5 bits introduce una perdida de calidad de 1 a 2 puntos en HumanEval+ respecto al BF16 (144 vs 146 aciertos) y al oQ6e (144 vs 148); en tareas fuera de codigo la degradacion no esta cuantificada.
- Idioma: solo se declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta verificado.
- Licencia: Apache 2.0, lo que permite uso comercial, pero debe verificarse el cumplimiento de las notas del autor (la model card corta en "Licence, Notices &" sin detallar avisos adicionales).
- Requiere versiones de runtime concretas: `mlx-lm >= 0.32.0` y `transformers >= 5.11.0` por soporte de la arquitectura `mellum` y del tokenizador.
- Configuracion de muestreo: `generation_config.json` no incrusta hiperparametros de muestreo; es necesario pasar `temperature=0.6, top_p=0.95, top_k=20` para chat interactivo, o `temperature=1.0` en bucles de herramientas.
- Portabilidad: el formato es exclusivo de MLX (Apple Silicon); no se puede desplegar directamente en GPU NVIDIA/AMD con los runtimes habituales (vLLM, TGI, llama.cpp), la alternativa es usar el modelo base o cuantizaciones GGUF del base si existieran (no verificadas aqui).
- Populares: 39 descargas y 0 likes en la fecha de publicacion; el despliegue en produccion depende de un unico publicador.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ3.5e
- Modelo base JetBrains: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Variantes hermanas: [Instruct-oQ6e](https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ6e), [Thinking-oQ6e](https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ6e), [Instruct-oQ4e](https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ4e), [Thinking-oQ4e](https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ4e), [Thinking-oQ3.5e](https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ3.5e)
- Cuantizacion comparada: https://huggingface.co/randmaru/Mellum2.1-12B-A2.5B-Instruct-mlx-mxfp4
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
- Documentacion del cuantizador oQe: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Investigacion que origina el protocolo de evaluacion Mellum-MLX: https://github.com/imaddde867/mellum-mlx
- Paper referenciado en los tags (arXiv:2605.31268): https://arxiv.org/abs/2605.31268
