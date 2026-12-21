# Xylolabs/granite-3.0-8b-instruct-tt-model

## Resumen

`Xylolabs/granite-3.0-8b-instruct-tt-model` es un paquete de despliegue (bundle) que permite ejecutar el modelo `ibm-granite/granite-3.0-8b-instruct` de IBM sobre aceleradores Tenstorrent Blackhole, concretamente sobre una tarjeta P150, mediante el stack `ttnn==0.83.0` y el runner `tensix-runner` de Xylolabs. No es un modelo nuevo: es una redistribución empaquetada con manifiesto, scripts de instalación y pesos en formato `bfp8-packed` (9,28 GB) que se cargan desde el repositorio hermano `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix`.

El objetivo es ofrecer una vía reproducible para servir el modelo con una API HTTP compatible con OpenAI sobre hardware Tenstorrent, gestionada con `tt-model` (tt-model-manager). El bundle expone un servidor de una sola petición simultánea (`max_num_seqs = 1`) con longitud máxima de modelo de 4224 tokens, lo que lo orienta a pruebas, demostraciones y despliegues de baja concurrencia en placas Blackhole.

Su relevancia es acotada pero concreta: permite evaluar el modelo Granite 3.0 8B Instruct en silicio no-GPU (Blackhole P150 y configuraciones multi-chip p300/p300x2) con métricas de rendimiento publicadas (TTFT, throughput de prefill y decodificación, vatios y julios por token), algo poco habitual en el ecosistema de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `ibm-granite/granite-3.0-8b-instruct`); empaquetado para TT-NN en Blackhole |
| Parametros totales | 8B (según el modelo base `granite-3.0-8b-instruct`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4224 tokens en el servidor incluido (`max_model_len = 4224`) |
| Tipos de cuantizacion | `bfp8-packed` (block floating point de 8 bits, formato nativo de Tenstorrent); pesos empaquetados de 9,28 GB |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 (scripts y manifiesto: Apache-2.0; pesos: Apache-2.0 según el modelo base) |
| Formato de pesos | `bfp8-packed` (directorio `bfp8-packed/`, commit `4cc835b5d93c`); no se distribuyen safetensors ni GGUF en este repositorio |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), p300 (2 chips), p300x2 (4 chips) |
| Runtime | `ttnn==0.83.0`, `tensix-runner` (rama `eabf478dc37db5707bebb437646cad58eba2d7b6`), `tt-model-manager` |
| Servidor | HTTP compatible con OpenAI, `max_num_seqs = 1` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-3.0-8b-instruct`: un transformer decoder-only de 8B parámetros ajustado para instrucciones. Este repositorio no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card de IBM.

La contribución técnica de este bundle es de infraestructura: compila y ejecuta el grafo del modelo en el path estándar TT-NN sobre Blackhole, con pesos preempaquetados en `bfp8-packed` para evitar conversiones en tiempo de carga. El primer arranque compila kernels TT-NN por longitud de prompt en la caché `.tt-cache`, lo que introduce una latencia inicial dependiente de la longitud de entrada. El servidor expone una API compatible con OpenAI y soporta comprobación de tool calling mediante `tt-model check --tools`.

## Capacidades

- Generación de texto en modo instructivo, heredada de Granite 3.0 8B Instruct.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Razonamiento multi-turno dentro del límite de 4224 tokens de contexto del servidor.
- Servidor HTTP compatible con OpenAI para integración con clientes estándar.
- Ejecución en aceleradores Tenstorrent Blackhole (P150, p300, p300x2) con métricas de eficiencia energética publicadas.
- Capacidades multilingües, de visión o de audio: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de hardware Tenstorrent en laboratorio: sirve para medir TTFT, throughput de prefill y decodificación, y consumo (vatios, julios por token) de Granite 3.0 8B sobre Blackhole P150 o configuraciones p300 antes de comprometer un despliegue mayor.
- Prototipado de asistentes conversacionales de baja concurrencia: con `max_num_seqs = 1` y 4224 tokens de contexto, es adecuado para demos internas y pruebas de concepto con un único usuario simultáneo.
- Integración con clientes compatibles con OpenAI: al exponer un endpoint OpenAI-compatible en el puerto 20000, se puede conectar a librerías y frameworks que ya hablan ese protocolo sin adaptadores propios.
- Validación de tool calling en pipelines de agentes: el comando `tt-model check --tools` permite comprobar el soporte de function calling antes de integrar el modelo en un flujo de agentes.
- Despliegue en entornos con restricciones energéticas: las métricas publicadas (68 W en P150, 100,6 W en p300, 182,5 W en p300x2) permiten dimensionar instalaciones donde el consumo por token sea un criterio de selección.
- Reproducibilidad de experimentos: el bundle fija versiones (`ttnn==0.83.0`, commit del runner, commit de pesos `4cc835b5d93c`), lo que facilita reproducir resultados de inferencia en un entorno Linux x86_64 con TT-KMD >= 2.11.

## Benchmarks y rendimiento

Métricas de rendimiento publicadas en la model card (QuietBox 2 con 4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`, ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Vatios | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 118,7 | 4.314,4 | 28,62 | 68,0 | 2,372 | 1 chip bfp8-packed (d4096: 26,77) |
| p300 | 512 | 128 | 1 | 96,4 | 5.310,0 | 30,80 | 100,6 | 3,296 | 2 chips bfp8-packed (d4096: 28,70) |
| p300x2 | 512 | 128 | 1 | 98,3 | 5.207,0 | 33,51 | 182,5 | 5,492 | 4 chips bfp8-packed (d4096: 31,05) |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros); la model card remite al repositorio `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` para divergencia KL y precisión de answer-check.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: P150 (1 chip), p300 (2 chips) o p300x2 (4 chips). No hay soporte para GPU NVIDIA/AMD en este bundle.
- Memoria: los pesos `bfp8-packed` ocupan 9,28 GB; el repositorio no detalla el presupuesto de memoria por chip ni el espacio adicional de la caché `.tt-cache`.
- Sistema: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager`; `install.sh` instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Consumo medido: 68,0 W (p150), 100,6 W (p300), 182,5 W (p300x2) bajo el perfil de prueba indicado.
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`, `tt-model stop`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de despliegue para este bundle (la etiqueta `vllm` aparece en los tags del repositorio, pero la model card describe el servidor de `tt-model`).
- Latencia y throughput: TTFT de 96,4 a 118,7 ms y decodificación de 28,62 a 33,51 tok/s según perfil, con ISL 512 y OSL 128.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia de arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-tt-model | 8B | 4224 tokens (servidor) | Tenstorrent Blackhole P150/p300 | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| ibm-granite/granite-3.0-8b-instruct | 8B | No disponible en esta ficha | GPU convencional | Apache-2.0 | Hugging Face (modelo base oficial) |
| Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix | 8B | No disponible en esta ficha | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (repositorio de pesos referenciado) |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento frente a alternativas; la comparación anterior es de alcance, hardware y licencia.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no apto para cargas con concurrencia real sin cambios en el stack.
- Contexto limitado a 4224 tokens en el servidor incluido, inferior al contexto nativo del modelo base.
- Primer arranque con compilación de kernels TT-NN por longitud de prompt en `.tt-cache`, con latencia inicial variable.
- Dependencia estricta de hardware Tenstorrent Blackhole y de versiones concretas (`ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0); no es portable a GPU sin otro empaquetado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.
- Proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; deben evaluarse a partir del modelo base `ibm-granite/granite-3.0-8b-instruct`.
- Licencia Apache-2.0 en scripts, manifiesto y pesos (según el modelo base), lo que permite uso comercial, pero sin garantías asociadas.
- Idiomas soportados no documentados en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-tt-model
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
