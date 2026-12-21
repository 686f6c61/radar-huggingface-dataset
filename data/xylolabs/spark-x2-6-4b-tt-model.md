# Xylolabs/Spark-X2.6-4B-tt-model

## Resumen

Spark-X2.6-4B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base XHToken/Spark-X2.6-4B (4.000 millones de parametros) sobre hardware Tenstorrent Blackhole `P150`, una unica chip de aceleracion con arquitectura Tensix. No se trata de un modelo entrenado desde cero, sino de un bundle que empaqueta scripts, manifiesto y pesos cuantizados en `bfp8` (formato de punto flotante en bloque propio de Tenstorrent) para su ejecucion mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI.

El modelo resuelve un problema concreto de despliegue: llevar un LLM de 4B a aceleradores Tenstorrent con una pila de software reproducible (`tt-model-manager`) y sin depender de GPUs NVIDIA. Es relevante ahora porque los formatos de pesos y las pilas de inferencia para hardware no NVIDIA estan en fase de consolidacion, y este bundle documenta cifras de rendimiento medidas sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP).

La informacion disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y capacidades del modelo base: la model card se centra en el procedimiento de despliegue y en las metricas de rendimiento del perfil `p150`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el pipeline `text-generation`; detalles internos no publicados) |
| Parametros totales | 4B (segun el nombre del modelo y el base model Spark-X2.6-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | `bfp8` (formato de bloque de Tenstorrent; pesos en `bfp8/`, 8,91 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle); pesos bajo Apache-2.0 del modelo base |
| Formato de pesos | `bfp8` (bundle Tenstorrent); no se indica GGUF ni safetensors en la informacion disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base XHToken/Spark-X2.6-4B: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o tipo de atencion. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento.

Lo que si se detalla es la capa de despliegue: el bundle ejecuta el modelo sobre Blackhole `P150` (1 chip Blackhole) con `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, sirviendo un endpoint HTTP compatible con OpenAI. Los pesos se cargan desde `Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix` (revision `8766860fe81b`, directorio `bfp8/`, 8,91 GB). El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce una latencia inicial dependiente de la longitud de entrada.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con OpenAI (`tt-model serve`, puerto 20000).
- Soporte de tool calling: la model card incluye una comprobacion explicita `tt-model check --tools`, lo que indica que el endpoint admite herramientas.
- Capacidades multilingues: no disponible.
- Razonamiento, codigo, matematicas, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Ejecucion en un unico chip Blackhole `P150` con un unico flujo de peticiones (`max_num_seqs = 1`).

## Casos de uso

- Prototipado de inferencia en hardware Tenstorrent: el bundle permite levantar un endpoint OpenAI-compatible en un Blackhole `P150` con tres comandos (`tt-model pull`, `tt-model serve`, `tt-model check`), util para validar flujos de inferencia sin GPUs NVIDIA.
- Evaluacion de cuantizacion `bfp8`: los pesos en `bfp8` (8,91 GB) permiten medir la perdida de calidad frente al modelo base; la model card remite a `Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix` para divergencia KL y precision de answer-check.
- Integracion en pipelines de agentes con tool calling: el soporte de herramientas (`tt-model check --tools`) habilita casos de function calling en entornos controlados de un solo usuario.
- Servicio de generacion de texto para un unico usuario concurrente: con `max_num_seqs = 1` y contexto de 4224 tokens, encaja en asistentes internos o demos donde no se requiere concurrencia.
- Banco de pruebas de rendimiento en borde: las metricas medidas (TTFT de 125,0 ms, 47,06 tokens/s de generacion, 1,307 J/token) permiten comparar eficiencia energetica frente a otras plataformas.
- Validacion de la pila `tt-model-manager`: util para equipos que quieran estandarizar el despliegue de modelos en flotas de Blackhole con el mismo manifiesto y scripts.

## Benchmarks y rendimiento

La model card publica unicamente metricas de rendimiento de inferencia medidas sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 125,0 | 4.096,6 | 47,06 | 63,2 | 1,307 | 1-chip bfp8 (d4096: 45,09) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente en el acelerador: pesos `bfp8` de 8,91 GB; el bundle esta disenado para una unica chip Blackhole `P150`.
- GPU recomendadas: no aplica; el bundle requiere hardware Tenstorrent Blackhole (`P150`). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el despliegue documentado es sobre Blackhole, no sobre GPU de consumo.
- Sistema operativo y requisitos: Linux x86_64, Blackhole `P150`, TT-KMD >= 2.11 y `tt-model-manager`. `install.sh` instala SFPI `7.96.0` en el venv del bundle si es necesario.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` (servidor HTTP compatible con OpenAI, puerto 20000) sobre `tensix-runner` y `tensix-kernels` con `ttnn==0.83.0`. No se documentan vLLM, llama.cpp, Ollama ni TGI operativos en esta informacion, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput: TTFT de 125,0 ms con ISL 512 y OSL 128; 4.096,6 tokens/s de prefill y 47,06 tokens/s de generacion; 1,307 J/token; 63,2 W.
- Nota de arranque: el primer lanzamiento compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este bundle con alternativas equivalentes en hardware Tenstorrent. Como referencia del modelo base, se indica lo siguiente:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B-tt-model (bundle Tenstorrent) | 4B | 4224 tokens | Apache-2.0 | Hugging Face, requiere Blackhole `P150` |
| XHToken/Spark-X2.6-4B (modelo base) | 4B | no disponible | Apache-2.0 | Hugging Face |
| Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix (pesos `bfp8`) | 4B | no disponible | Apache-2.0 (segun modelo base) | Hugging Face |

No se han identificado en la informacion proporcionada otros bundles comparables de la misma categoria (modelos de 4B empaquetados para aceleradores no NVIDIA).

## Limitaciones y advertencias

- Servidor de una sola peticion: `max_num_seqs = 1`, por lo que no soporta concurrencia real; no es adecuado para cargas de produccion multiusuario.
- Contexto limitado a 4224 tokens (`max_model_len = 4224`), muy por debajo de los 32k-128k habituales en modelos de su tamano.
- Primer arranque lento: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia de una pila de software concreta: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI `7.96.0` y `tt-model-manager`; cualquier cambio de version puede romper la compatibilidad.
- Hardware especifico: solo Blackhole `P150`; no hay ruta documentada para GPU NVIDIA, AMD o CPU.
- Calidad del modelo no verificada en esta ficha: no hay benchmarks de exactitud ni datos de entrenamiento del modelo base; la model card remite a otro repositorio para divergencia KL y answer-check.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento en castellano.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; deben evaluarse antes de uso en produccion.
- Licencia: scripts y manifiesto Apache-2.0 (copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.); los pesos siguen la licencia Apache-2.0 de XHToken/Spark-X2.6-4B. Verificar terminos del modelo base antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/Xylolabs/Spark-X2.6-4B-tt-model
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Pesos cuantizados `bfp8`: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner/tree/ec82aea4c15adb1bafce0ca986583ecf6501dc75
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels/tree/b77bc8545e3ad25f0e968d4dc9c00fe55fbcf2ff
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Repositorio `tensix-bfp-gptq` (referenciado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
