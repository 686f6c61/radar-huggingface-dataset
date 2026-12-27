# Xylolabs/Qwen2.5-3B-Instruct-tt-model

## Resumen

Qwen2.5-3B-Instruct-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo Qwen2.5-3B-Instruct de Alibaba (3.000 millones de parametros, arquitectura transformer densa) sobre aceleradores Tenstorrent Blackhole, en concreto una o varias chips P150/P300. No se trata de un modelo entrenado desde cero: es un bundle con scripts, manifiesto y pesos cuantizados en formato bfp8 (`bfp8-packed/`, 4,20 GB) que habilitan inferencia sobre hardware no-GPU mediante el stack `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels`, exponiendo un servidor HTTP compatible con la API de OpenAI.

La relevancia radica en que amplia el ecosistema de inferencia de Qwen2.5 a aceleradores de Tenstorrent, ofreciendo una alternativa de hardware a las GPU tradicionales para modelos de 3B en entornos de bajo consumo (180 W TDP por chip en QuietBox 2). El modelo base mantiene las capacidades de Qwen2.5-3B-Instruct: generacion de texto, razonamiento, codigo multilingue y soporte de tool calling, con una ventana de contexto efectiva limitada a 4.224 tokens en este despliegue concreto.

La licencia es Qwen Research (no comercial), lo que restringe su uso en produccion comercial sin autorizacion de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8-packed (bfp8, block floating point de 8 bits) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Qwen Research License (solo uso no comercial) para los pesos; scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 4,20 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parametros desarrollado por Alibaba. Se distribuye aqui como bundle de despliegue: los pesos originales se han convertido a bfp8 (block floating point de 8 bits), un formato de cuantizacion nativo de los tensores Tensix de Tenstorrent, lo que reduce el peso a 4,20 GB y permite ejecutar la inferencia sobre chips Blackhole P150/P300.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, tecnicas de RLHF/DPO) corresponden al modelo base y no se detallan en la informacion proporcionada. El bundle incluye scripts de instalacion (`install.sh`) que provisionan SFPI 7.96.0 y fijan commits de `tensix-runner` y `tensix-kernels`, junto con un servidor HTTP compatible con OpenAI. El servidor usa `max_num_seqs = 1` (una sola peticion simultanea) y compila kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen2.5-3B-Instruct.
- Soporte de tool calling / function calling (`tt-model check --tools` lo verifica).
- Capacidades de razonamiento, codigo y matematicas heredadas del modelo base.
- Multilingue segun el modelo base, aunque la lista de idiomas no se especifica en la informacion disponible.
- Servidor HTTP compatible con la API de OpenAI para integracion con clientes existentes.
- Ejecucion sobre hardware Tenstorrent Blackhole (`P150`, `P300`, configuraciones multi-chip como `p300x2`).
- Soporte de gestion del ciclo de vida con `tt-model pull/serve/check/stop`.

## Casos de uso

- Prototipado local de asistentes conversacionales sobre hardware Tenstorrent: el bundle expone un servidor compatible con OpenAI en el puerto indicado, por lo que se puede conectar a clientes existentes sin adaptar el codigo.
- Pruebas de tool calling en pipelines agente-LLM: el modelo base Qwen2.5-3B-Instruct soporta function calling y el bundle lo verifica explicitamente, adecuado para validar integraciones antes de portarlas a GPU en produccion.
- Investigacion en aceleradores alternativos: permite medir TTFT, throughput (`pp` 6.267,9 tok/s y `tg` 76,33 tok/s en P150) y consumo (63,7 W) frente a GPU convencionales para modelos de 3B.
- Generacion de codigo asistida en entornos de escritorio: con 3B de parametros y cuantizacion bfp8 cabe en una unica chip Blackhole y puede alimentar editores locales mediante API HTTP.
- Evaluacion de cuantizacion bfp8 frente a fp16/bf16: al ser pesos convertidos con formatos nativos de Tensix, el bundle sirve para comparar divergencia KL y precision de respuestas (los datos se publican en el repositorio de pesos).
- Entornos educativos con hardware accesible de bajo consumo: el dispositivo QuietBox 2 con chips Blackhole (180 W TDP) permite ejecutar un LLM de 3B sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican datos de rendimiento de inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 1 | 81,7 | 6.267,9 | 76,33 | 63,7 | 0,822 |
| p300 (2 chips) | 512 | 128 | 1 | 67,5 | 7.584,1 | 93,60 | 107,0 | 1,097 |
| p300x2 (4 chips) | 512 | 128 | 1 | 50,9 | 10.065,0 | 108,04 | 195,1 | 1,752 |

Mediciones realizadas en QuietBox 2 (4 chips Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`).

## Requisitos de hardware

- Hardware especifico Tenstorrent Blackhole: al menos una chip `P150`; configurables `P300` (2 chips) y `p300x2` (4 chips).
- Factor de forma: QuietBox 2 (4 chips `p300c`, 180 W TDP) o equivalente con Blackhole `P150`.
- Memoria: pesos `bfp8-packed/` ocupan 4,20 GB; el bundle no indica requisitos adicionales de DRAM/on-chip.
- Sistema operativo y kernel: Linux x86_64, TT-KMD >= 2.11.
- Software: `ttnn==0.83.0`, `tt-model-manager` (`tt-model`), `tensix-runner`, `tensix-kernels`, SFPI 7.96.0 (provisionado por `install.sh`).
- Opciones de despliegue: servidor HTTP compatible con OpenAI del bundle `tt-model serve`; no se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de rendimiento (TTFT 50,9-81,7 ms; `tg` 76,3-108,0 tok/s en configuraciones de 1 a 4 chips).
- No cabe en GPU consumer: el despliegue esta orientado exclusivamente a aceleradores Tenstorrent Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-tt-model | 3B denso | 4.224 (en este despliegue) | Qwen Research (no comercial) | Blackhole P150/P300 | Bundle `tt-model` |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3B denso | hasta 32K segun modelo base (no especificado aqui) | Qwen Research / Apache-2.0 segun variante | GPU, CPU | Hugging Face |
| Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix | 3B denso (bfp8-packed) | igual que el bundle | Qwen Research | Blackhole | Pesos que consume este bundle |

Nota: no se dispone de datos de benchmarks comparativos que permitan establecer diferencias de calidad frente a los pesos originales.

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial unicamente; no puede desplegarse en produccion comercial sin autorizacion de Alibaba. Los scripts del bundle son Apache-2.0, pero los pesos no.
- Servidor monousuario: `max_num_seqs = 1`, por lo que no soporta concurrencia de peticiones.
- Ventana de contexto efectiva limitada a 4.224 tokens en este despliegue (`max_model_len = 4224`), menor que la del modelo base completo.
- Primer arranque lento: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Requiere Linux x86_64, TT-KMD >= 2.11 y drivers Tenstorrent; no funciona en GPU ni en CPU convencionales.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion inherente al modelo base de 3B; no se publican metricas de divergencia KL ni de precision de respuestas en esta ficha.
- Idiomas soportados y sesgos conocidos no se detallan en la informacion proporcionada.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-tt-model
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia de pesos: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-tt-model/blob/main/LICENSE-MODEL
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
