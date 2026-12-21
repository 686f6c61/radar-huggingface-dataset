# Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model

## Resumen

`Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo Qwen2.5-14B-Instruct-1M de Alibaba sobre aceleradores Tenstorrent Blackhole, concretamente en una tarjeta P150, mediante un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación de inferencia: los pesos originales de Qwen2.5-14B-Instruct-1M se cargan en formato `bfp4-packed` (13,76 GB) desde el repositorio `Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix` y se ejecutan con `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`.

El interés de esta ficha radica en que demuestra la viabilidad de servir un modelo de 14.000 millones de parámetros con ventana de contexto de 1 millón de tokens en hardware no NVIDIA, usando cuantización de bloques en punto flotante de 4 bits (bfp4) y el gestor `tt-model-manager` de Tenstorrent. El paquete incluye scripts de instalación, manifiesto y utilidades de línea de comandos (`tt-model pull`, `serve`, `check`, `stop`), lo que reduce la fricción de despliegue en entornos con Blackhole.

Es relevante ahora porque amplía el ecosistema de inferencia más allá de CUDA: ofrece una alternativa verificable en silicio Tenstorrent con métricas publicadas de TTFT, throughput y consumo energético, aunque con restricciones severas de concurrencia (una sola petición simultánea) y de longitud efectiva de contexto (4.224 tokens en la configuración servida).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptado a Tenstorrent Blackhole con kernels TT-NN |
| Parámetros totales | 14.000 millones (14B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens en el modelo base; 4.224 tokens en la configuración servida (`max_model_len = 4224`) |
| Tipos de cuantización | bfp4-packed (block floating point de 4 bits); pesos empaquetados de 13,76 GB |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 (scripts y manifiesto: Apache-2.0; pesos: Apache-2.0 según Qwen/Qwen2.5-14B-Instruct-1M) |
| Formato de pesos | `bfp4-packed/` (formato propietario de Xylolabs para Tenstorrent); el modelo base usa safetensors |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip) o P300 (2 chips) |
| Runtime | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`, `tt-model-manager` |
| Servidor | HTTP compatible con OpenAI, `max_num_seqs = 1` |
| Requisitos del sistema | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct-1M, un transformer decoder-only denso de 14.000 millones de parámetros desarrollado por Alibaba Qwen, ajustado con instrucciones y con extensión de contexto hasta 1 millón de tokens. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos corresponden a la model card original de Qwen y no se reproducen en este bundle.

La innovación técnica de este paquete es de inferencia, no de entrenamiento. Xylolabs compila los pesos a un formato `bfp4-packed` (block floating point de 4 bits) y los ejecuta sobre el stack TT-NN de Tenstorrent mediante `tensix-runner` y `tensix-kernels`. El primer arranque compila kernels TT-NN por cada longitud de prompt en el directorio `.tt-cache`, lo que introduce una latencia inicial de compilación. El servidor expone una API compatible con OpenAI y limita la concurrencia a una única secuencia (`max_num_seqs = 1`).

## Capacidades

- Generación de texto en el modelo base Qwen2.5-14B-Instruct-1M, con soporte de razonamiento, código y matemáticas heredado del modelo original.
- Soporte de tool calling / function calling: el bundle incluye el comando `tt-model check --tools` para verificar esta capacidad.
- Capacidad de contexto largo en el modelo base (hasta 1M tokens), aunque la configuración servida limita `max_model_len` a 4.224 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada para este bundle.
- Servidor HTTP compatible con OpenAI para integración directa con clientes estándar.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de hardware Tenstorrent en laboratorio: el bundle permite medir TTFT, throughput y consumo energético de un modelo de 14B en Blackhole P150/P300 sin depender de CUDA, usando los comandos `tt-model serve` y `tt-model check`.
- Prototipado de asistentes conversacionales de un solo usuario: con `max_num_seqs = 1` y 4.224 tokens de contexto, es adecuado para demos interactivas y pruebas de concepto en entornos de desarrollo con Blackhole.
- Integración con clientes compatibles con OpenAI: al exponer un endpoint HTTP estándar en el puerto 20000, se puede conectar a frameworks que hablen el protocolo OpenAI para pruebas de pipelines de generación de texto.
- Verificación de tool calling en silicio Tenstorrent: el comando `tt-model check --tools` permite validar que el modelo emite llamadas a funciones correctamente antes de integrarlo en un agente.
- Investigación sobre cuantización bfp4: el formato `bfp4-packed` de 13,76 GB permite estudiar el impacto de la cuantización de 4 bits en la calidad de las respuestas (el repositorio de pesos enlaza métricas de divergencia KL y precisión de answer-check).
- Benchmarking comparativo de eficiencia energética: las métricas publicadas (78,1 W y 2,749 J/token en P150) sirven para comparar el coste por token frente a GPUs convencionales en cargas de un solo usuario.
- Despliegue en entornos edge o de laboratorio con restricciones de espacio: el peso empaquetado de 13,76 GB cabe en la memoria de una P150 y evita la necesidad de GPUs de gran formato.

## Benchmarks y rendimiento

La información proporcionada incluye métricas de rendimiento de inferencia, no benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de calidad en la información disponible.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 236,5 | 2.164,6 | 27,75 | 78,1 | 2,749 | 1 chip bfp4-packed (d4096: 25,73) |
| p300 | 512 | 128 | 1 | 297,2 | 1.722,5 | 36,61 | - | - | 2 chips bfp4-packed (d4096: 33,21) |

Medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). Para métricas de divergencia KL y precisión de answer-check, el autor remite al repositorio `Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix`.

## Requisitos de hardware

- VRAM equivalente: los pesos `bfp4-packed` ocupan 13,76 GB; el modelo se ejecuta en memoria del acelerador Blackhole, no en VRAM de GPU.
- GPU recomendadas: no aplica; el bundle está diseñado para Tenstorrent Blackhole P150 (1 chip) o P300 (2 chips). No se ha validado en GPUs NVIDIA o AMD según la información disponible.
- ¿Cabe en GPU de consumo? No disponible; el paquete no está orientado a GPUs de consumo.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), con servidor HTTP compatible con OpenAI en el puerto 20000. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle (aunque la etiqueta `vllm` aparece en los tags, la documentación describe el servidor propio de `tt-model`).
- Latencia y throughput: TTFT de 236,5 ms en P150 y 297,2 ms en P300 para ISL 512 / OSL 128; throughput de generación de 27,75 tok/s (P150) y 36,61 tok/s (P300); consumo de 78,1 W y 2,749 J/token en P150.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (instalado por `install.sh` si es necesario), `ttnn==0.83.0`.
- Latencia de arranque: el primer lanzamiento compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model | 14B | 4.224 tokens servidos (1M en base) | Blackhole P150/P300 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-14B-Instruct-1M | 14B | 1M tokens | GPU NVIDIA/AMD (CUDA/ROCm) | Apache-2.0 | Hugging Face, modelo base oficial |
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix | 14B | No disponible | Blackhole | Apache-2.0 | Hugging Face, pesos bfp4-packed |

La comparativa se limita al mismo modelo base y a su variante de pesos; no se dispone de datos de rendimiento de calidad (benchmarks) para comparar con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Concurrencia limitada: el servidor OpenAI solo admite una petición simultánea (`max_num_seqs = 1`), lo que lo descarta para cargas de producción multiusuario.
- Contexto efectivo reducido: aunque el modelo base soporta 1M tokens, la configuración servida limita `max_model_len` a 4.224 tokens.
- Latencia de compilación inicial: el primer arranque compila kernels TT-NN por cada longitud de prompt en `.tt-cache`, lo que puede introducir esperas en el primer uso.
- Dependencia de hardware específico: requiere Blackhole P150/P300, TT-KMD >= 2.11 y SFPI 7.96.0; no es portable a GPUs convencionales sin adaptación.
- Idiomas soportados no documentados en este bundle; deben consultarse en la model card de Qwen/Qwen2.5-14B-Instruct-1M.
- Riesgo de alucinación y sesgos: heredados del modelo base Qwen2.5-14B-Instruct-1M; no se documentan análisis específicos en este bundle.
- Licencia: Apache-2.0 para scripts y pesos, con aviso de trademarks de Tenstorrent Inc.; el proyecto es independiente y no está afiliado ni patrocinado por Tenstorrent.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente o de nicho; conviene validar la reproducibilidad de las métricas antes de adoptarlo en producción.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/ec82aea4c15adb1bafce0ca986583ecf6501dc75
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/b77bc8545e3ad25f0e968d4dc9c00fe55fbcf2ff
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
