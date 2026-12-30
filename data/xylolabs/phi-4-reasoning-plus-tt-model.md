# Xylolabs/Phi-4-reasoning-plus-tt-model

## Resumen

Phi-4-reasoning-plus-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo microsoft/Phi-4-reasoning-plus sobre aceleradores Tenstorrent Blackhole (chip P150 y configuraciones p300/p300x2). No se trata de un modelo nuevo: reempaqueta los pesos originales en formato BFP4 empaquetado (11,04 GB) y proporciona scripts, manifiestos y kernels Tensix para servirlos mediante un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la portabilidad de un modelo de razonamiento de gran tamano a hardware no-GPU (ASIC Tensix de Tenstorrent), con metricas de latencia y consumo energetico publicadas. Es relevante ahora porque amplia las opciones de inferencia fuera de NVIDIA/AMD y porque el paquete esta mantenido activamente (ultima actualizacion el 29 de diciembre de 2026).

El modelo subyacente es Phi-4-reasoning-plus, orientado a razonamiento paso a paso con modo de pensamiento (etiquetas think). El bundle expone un servidor OpenAI-compatible con `max_num_seqs = 1` y `max_model_len = 4224`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: microsoft/Phi-4-reasoning-plus; Transformer decoder con modo de razonamiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | BFP4 empaquetado (`bfp4-packed/`, 11,04 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT (bundle: Apache-2.0; pesos: MIT de microsoft/Phi-4-reasoning-plus) |
| Formato de pesos | BFP4 empaquetado para ttnn; pesos cargados desde Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix (commit `ff9ee70fc952`) |

## Arquitectura y entrenamiento

El paquete no documenta el entrenamiento del modelo base. Phi-4-reasoning-plus es el modelo de razonamiento de Microsoft sobre el que se construye este bundle; la model card de Xylolabs solo describe el proceso de compilacion y empaquetado: pesos cuantizados a BFP4, kernels Tensix compilados por longitud de prompt en `.tt-cache`, y ejecucion sobre `ttnn==0.83.0` mediante tensix-runner y tensix-kernels (commits fijados en `install.sh`).

La innovacion tecnica destacable del bundle es la cuantizacion BFP4 propia de Tenstorrent y la compilacion de kernels TT-NN especificos por longitud de prompt, que introduce un coste de arranque (compilacion inicial) pero reduce la latencia en regimen estable. El servidor es de peticion unica (`max_num_seqs = 1`), por lo que no hay batching concurrente.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think en el modelo base).
- Soporte de tool calling / function calling (la changelog menciona conservacion de tipos de argumentos en llamadas a herramientas).
- Streaming de respuestas: la changelog indica soporte de listas en streams y ocultacion de cadenas de parada.
- Servidor HTTP compatible con la API de OpenAI, consumible por clientes y agentes estandar.
- Razonamiento multi-paso y resolución de problemas, heredado de Phi-4-reasoning-plus.
- Capacidades multilingues: no disponibles en la informacion del bundle (dependen del modelo base).

## Casos de uso

- Servicio de razonamiento en hardware Tenstorrent: desplegar Phi-4-reasoning-plus en una Blackhole P150 sin GPU NVIDIA, usando `tt-model pull` y `tt-model serve`, con 41,10 tok/s de generacion y 216,9 ms de TTFT para ISL 512/OSL 128.
- Prototipado de agentes con API OpenAI: el servidor expone la interfaz estandar, por lo que frameworks de agentes que hablan OpenAI pueden conectarse directamente, con la limitacion de una sola peticion concurrente.
- Evaluacion energetica de inferencia: el bundle publica J/tok (1,951 para P150, 2,331 para p300, 3,122 para p300x2) y potencia (85,5 W, 167,2 W, 263,4 W), util para estudios de eficiencia.
- Pruebas de cuantizacion BFP4: permite comparar precision frente al modelo en punto flotante; el bundle remite a KL divergence y answer-check accuracy en Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix.
- Entornos de laboratorio con hardware Tenstorrent: ideal para equipos que ya dispongan de QuietBox 2 (4x Blackhole p300c) y quieran validar la pila ttnn 0.83.0.
- Inferencia en bajo consumo: el perfil P150 a 85,5 W es adecuado para despliegues donde la potencia sea la restriccion principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de rendimiento de inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 216,9 | 2.360,4 | 41,10 | 85,5 | 1,951 | 1 chip, bfp4-packed (d4096: 38,03 tok/s) |
| p300 | 512 | 128 | 1 | 145,7 | 3.514,1 | 68,55 | 167,2 | 2,331 | 2 chips, bfp4-packed (d4096: 61,74 tok/s) |
| p300x2 | 512 | 128 | 1 | 121,6 | 4.210,7 | 79,44 | 263,4 | 3,122 | 4 chips, bfp4-packed (d4096: 65,80 tok/s) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0).

## Requisitos de hardware

- VRAM/DRAM: no disponible como VRAM; los pesos ocupan 11,04 GB en BFP4 empaquetado y residen en la memoria del chip Blackhole.
- Acelerador obligatorio: Tenstorrent Blackhole P150 (1 chip) o configuraciones p300 (2 chips) y p300x2 (4 chips).
- No cabe en GPU de consumo: el paquete esta ligado a la pila TT-NN/Tensix y no declara soporte CUDA.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, `tt-model` (Tenstorrent tt-model-manager), SFPI 7.96.0 provisionado por `install.sh`, ttnn 0.83.0.
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`, `tt-model stop`. El tag `vllm` aparece en los metadatos, pero la unica via de servicio documentada es el servidor OpenAI-compatible de `tt-model`.
- Latencia y throughput: ver tabla de la seccion de benchmarks (TTFT 121,6-216,9 ms, generacion 41,10-79,44 tok/s segun configuracion).
- Compilacion inicial: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia al primer arranque.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros bundles de Tenstorrent ni con despliegues equivalentes del modelo Phi-4-reasoning-plus en GPU.

| Aspecto | Phi-4-reasoning-plus-tt-model | Alternativas |
|---|---|---|
| Hardware | Blackhole P150 / p300 / p300x2 | no disponible |
| Pesos | BFP4 empaquetado, 11,04 GB | no disponible |
| Contexto servido | 4.224 tokens | no disponible |
| Licencia | MIT (bundle Apache-2.0) | no disponible |
| Rendimiento | 41,10-79,44 tok/s (OSL 128) | no disponible |

## Limitaciones y advertencias

- El servidor solo atiende una peticion simultanea (`max_num_seqs = 1`), por lo que no es adecuado para cargas concurrentes sin escalado manual.
- La longitud de contexto maxima servida es 4.224 tokens, inferior a la del modelo base original.
- Dependencia fuerte de version exacta de `ttnn` (0.83.0), commits fijados de tensix-runner/tensix-kernels y SFPI 7.96.0; actualizaciones del entorno pueden romper el bundle.
- Requiere hardware Tenstorrent Blackhole y driver TT-KMD >= 2.11; no hay soporte documentado para GPU.
- La primera ejecucion compila kernels por longitud de prompt, con coste de tiempo que no se ha cuantificado.
- Riesgo de alucinacion y sesgos del modelo: no disponible en la informacion del bundle; deben consultarse en la model card de microsoft/Phi-4-reasoning-plus.
- Soporte de idiomas no declarado; no asumir cobertura multilingue sin verificarla contra el modelo base.
- El bundle es un proyecto comunitario independiente, no afiliado a Tenstorrent; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las metricas de rendimiento se han medido en un entorno concreto (QuietBox 2, ttnn 0.83.0); pueden variar con otra configuracion de hardware.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-tt-model
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Activos graficos (lockup): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
