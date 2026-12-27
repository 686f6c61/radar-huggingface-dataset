# Xylolabs/granite-3.0-8b-instruct-tt-model

## Resumen

`Xylolabs/granite-3.0-8b-instruct-tt-model` es un paquete de despliegue que permite ejecutar el modelo `ibm-granite/granite-3.0-8b-instruct` sobre hardware Tenstorrent Blackhole, concretamente en una tarjeta P150 (un chip Blackhole) o en configuraciones p300 y p300x2. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina un manifiesto de bundle, scripts e instrucciones para el gestor `tt-model` con pesos cuantizados en formato bfp8-packed.

El modelo subyacente es un transformer denso de 8.000 millones de parametros con licencia Apache-2.0, afinado para instrucciones. La aportacion de este repositorio no es el modelo en si, sino la ruta de inferencia: pesos en bfp8-packed de 9,28 GB, servidor HTTP compatible con la API de OpenAI sobre `ttnn==0.83.0` y soporte de tool calling. Es relevante porque permite evaluar modelos de 8B en aceleradores no-GPU con metricas de consumo energetico (vatios y julios por token) poco habituales en el ecosistema.

El contexto operativo queda limitado a `max_model_len = 4224` y `max_num_seqs = 1` en el servidor incluido, por lo que se trata de un despliegue de una sola peticion concurrente, orientado a pruebas, demos y cargas de baja concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-3.0-8b-instruct) ejecutado con tensix-runner sobre TT-NN; cuantizacion bfp8-packed |
| Parametros totales | 8B (aproximado, segun el modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | `max_model_len = 4224` en el servidor incluido (`tt-model serve`) |
| Tipos de cuantizacion | bfp8-packed (9,28 GB de pesos en el repositorio de pesos) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (scripts y manifiesto: Apache-2.0; pesos: Apache-2.0, heredada del modelo base) |
| Formato de pesos | bfp8-packed (`bfp8-packed/`), cargados desde `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` (commit `4cc835b5d93c`) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-3.0-8b-instruct`, un transformer denso de 8B afinado para instrucciones. Este repositorio no lo reentrena: actua como bundle de despliegue. Los pesos se han convertido a un formato bfp8-packed de 9,28 GB y se ejecutan mediante `tensix-runner` (ruta stock TT-NN) sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con OpenAI.

No se proporciona informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion disponible. La innovacion tecnica destacable del bundle es la propia cuantizacion bfp8-packed orientada a la arquitectura Tensix de Blackhole, junto con el aprovisionamiento automatico de SFPI `7.96.0` en el entorno virtual del bundle durante la instalacion.

## Capacidades

- Generacion de texto y seguimiento de instrucciones (modelo de la familia instruct).
- Tool calling y function calling: el bundle incluye una comprobacion especifica (`tt-model check --tools`) y la ultima revision conserva las etiquetas de herramienta en las respuestas.
- Compatibilidad con la API HTTP de OpenAI, lo que permite conectar clientes y agentes existentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de razonamiento, codigo y matematicas: no documentado de forma especifica en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Pruebas de integracion de agentes de codigo sobre aceleradores Tenstorrent: el servidor compatible con OpenAI y el comando `tt-model check --tools` permiten validar el flujo de tool calling sin adaptar el cliente. Es adecuado porque la limitacion a una peticion concurrente encaja con pruebas unitarias y de desarrollo.
- Evaluacion comparativa de eficiencia energetica: las metricas publicadas (68,0 W y 2,372 J/tok en p150; 100,6 W y 3,296 J/tok en p300) permiten comparar coste por token frente a GPU para modelos de 8B en escenarios de un solo usuario.
- Demostraciones en local con hardware no-GPU: con una tarjeta P150 y Linux x86_64 se puede levantar un endpoint de generacion de texto para prototipos sin depender de CUDA.
- Generacion de texto asistida en entornos de baja concurrencia: con 4.224 tokens de contexto maximo, es util para tareas como resumenes de documentos cortos o reescritura de correos, donde un solo usuario consume el servicio de forma secuencial.
- Validacion de cuantizacion bfp8: investigadores interesados en precision numerica pueden usar el bundle para medir divergencia KL y precision de respuestas frente al modelo original, datos que el autor referencia en el repositorio de pesos.
- Integracion en pipelines internos de evaluacion de modelos: el manifiesto y los scripts del bundle permiten automatizar despliegue y parada (`tt-model pull`, `tt-model serve`, `tt-model stop`) en entornos de CI con acceso a Blackhole.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`), con ISL 512, OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 118,7 | 4.314,4 | 28,62 | 68,0 | 2,372 | 1 chip bfp8-packed (d4096: 26,77) |
| p300 | 512 | 128 | 1 | 96,4 | 5.310,0 | 30,80 | 100,6 | 3,296 | 2 chips bfp8-packed (d4096: 28,70) |
| p300x2 | 512 | 128 | 1 | 98,3 | 5.207,0 | 33,51 | 182,5 | 5,492 | 4 chips bfp8-packed (d4096: 31,05) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` para divergencia KL y precision de answer-check.

## Requisitos de hardware

- VRAM: no aplica; se ejecuta sobre chips Tenstorrent Blackhole, no sobre GPU. Los pesos en bfp8-packed ocupan 9,28 GB.
- Hardware requerido: Linux x86_64, Blackhole P150 (1 chip), TT-KMD >= 2.11 y `tt-model-manager`. Los perfiles p300 y p300x2 usan 2 y 4 chips respectivamente (QuietBox 2 con 4x Blackhole `p300c`, 180 W TDP).
- GPU consumer: no aplica; no es un despliegue CUDA. No se documenta ruta alternativa en GPU en la informacion disponible.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` / `tt-model stop` con servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000); ruta stock TT-NN mediante `tensix-runner`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, pese a la etiqueta `vllm` del repositorio.
- Latencia y throughput: TTFT de 96,4 a 118,7 ms, prefill de 4.314 a 5.310 tok/s y generacion de 28,62 a 33,51 tok/s segun el perfil (ISL 512, OSL 128, 1 usuario).
- Arranque: la primera ejecucion compila los kernels TT-NN; el siguiente arranque tardo 48 segundos en 4 nucleos de un Ryzen 9 9950X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-tt-model | 8B (bfp8-packed) | 4.224 tokens (`max_model_len`) | 28,62-33,51 tok/s segun perfil; 2,372-5,492 J/tok | Apache-2.0 | Hugging Face (bundle) |
| ibm-granite/granite-3.0-8b-instruct | 8B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix | 8B (bfp8-packed) | no disponible | no disponible | Apache-2.0 (heredada) | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables ni de alternativas cuantificadas en otros backends, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`): no es adecuado para cargas con varios usuarios simultaneos.
- Ventana de contexto limitada a `max_model_len = 4224` tokens, inferior a la del modelo base original.
- La primera ejecucion compila kernels TT-NN, con un arranque inicial lento; los arranques posteriores rondan los 48 segundos en 4 nucleos.
- Depende de hardware especifico (Blackhole P150 o configuraciones p300/p300x2), version de driver (TT-KMD >= 2.11) y `ttnn==0.83.0`; no hay ruta documentada para GPU convencional.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; aplican los del modelo base.
- Idiomas soportados: no disponible en la informacion proporcionada; conviene validar el comportamiento en castellano antes de produccion.
- Licencia Apache-2.0 tanto en scripts como en pesos, permisiva para uso comercial, con obligacion de conservar avisos de licencia.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha compania.
- La calidad numerica de la cuantizacion bfp8-packed no se cuantifica en esta ficha: el autor remite a las metricas de divergencia KL del repositorio de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-tt-model
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Pesos cuantizados: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
