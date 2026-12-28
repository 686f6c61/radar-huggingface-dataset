# Xylolabs/KV1-1.2B-tt-model

## Resumen

KV1-1.2B-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo de texto klein-ml/KV1-1.2B (1.200 millones de parametros) sobre hardware Tenstorrent Blackhole P150 mediante el stack tt-model-manager y el servidor HTTP compatible con OpenAI. No es un modelo nuevo: es un paquete de scripts, manifiesto y pesos precompilados (bfp8, 2,35 GB) que adapta el modelo base a los kernels Tensix de Tenstorrent con ttnn 0.83.0.

El problema que resuelve es de infraestructura: llevar un modelo pequeno de generacion de texto a silicio no-GPU (Blackhole) con un flujo reproducible de un solo comando (`tt-model pull`, `tt-model serve`, `tt-model check`), util para entornos de borde y para quien quiere evaluar inferencia fuera de CUDA. La integracion con vllm y tt-model-catalog/tt-model-cache sugiere compatibilidad con el ecosistema de servicio de Tenstorrent.

Es relevante ahora por su fecha (creado el 21 de diciembre de 2026) y por el perfil de rendimiento publicado: 194,89 tokens/s de generacion y 37,0 ms de TTFT con 1 usuario, ISL 512 y OSL 128 sobre una sola Blackhole con bfp8. El modelo base, KV1-1.2B, incluye un KV cache entrenado de 2 bits que en esta exportacion esta desactivado (`kv1_enabled: false`), por lo que la cache usa BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags apuntan a `lfm2`, familia del modelo base) |
| Parametros totales | 1,2 B (segun nombre del modelo) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (pesos exportados en `bfp8/`, 2,35 GB); KV cache en BF16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia de `other` con nombre `lfm1.0`); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8 (formato Tenstorrent Tensix); pesos en `Xylolabs/KV1-1.2B-Tenstorrent-Tensix` |
| Modelo base | klein-ml/KV1-1.2B |
| Pipeline | text-generation |
| Version de stack | ttnn 0.83.0, tensix-runner y tensix-kernels v0.4.0 |
| Hardware objetivo | 1x Tenstorrent Blackhole P150 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Los tags incluyen `lfm2`, lo que apunta a la familia Liquid AI LFM2, pero no hay especificacion explicita de capas, atencion o tipo de bloque en la informacion proporcionada. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO.

Lo que si se documenta es la ingenieria de despliegue: los pesos se exportan en bfp8 (block floating point de 8 bits) para Tensix, con un tamano de 2,35 GB, sobre un commit fijo (`34cdd8f41fd3`). La ejecucion se apoya en tensix-runner y tensix-kernels, con `install.sh` fijando los commits y aprovisionando SFPI 7.96.0. El modelo base tiene un KV cache entrenado de 2 bits (KV1), pero en esta exportacion esta desactivado; el servidor mantiene claves y valores en BF16 dentro de una ventana de 4.224 tokens. El changelog del 29 de diciembre de 2026 introduce decodificacion con grafo trazado (`traced decode`), que segun el autor multiplica por cuatro la velocidad manteniendo las mismas respuestas, y actualiza tensix-runner y tensix-kernels a v0.4.0.

## Capacidades

- Generacion de texto en modo chat / completado, expuesta mediante servidor HTTP compatible con OpenAI.
- Single-request por diseno (`max_num_seqs = 1`): no hay batching concurrente en el servicio.
- Soporte de tool calling verificado mediante `tt-model check --tools` en el quickstart.
- Ventana efectiva de 4.224 tokens, adecuada para conversaciones cortas o prompts tecnicos de tamano medio.
- Capacidades multilingues no documentadas en la informacion disponible.
- No se mencionan vision, audio, modo de razonamiento explicito ni decodificacion especulativa.

## Casos de uso

- Evaluacion de silicio Blackhole en laboratorio: el bundle permite validar un modelo de 1,2 B sobre una P150 con un flujo de tres comandos, util para equipos que comparan throughput y consumo frente a GPU consumer.
- Prototipos de asistente local en entornos con restricciones de CUDA: el servidor compatible con OpenAI se conecta con clientes existentes sin reescribir la capa de inferencia.
- Pruebas de integracion con tool calling: `tt-model check --tools` sirve como smoke test de function calling en pipelines de CI sobre hardware Tenstorrent.
- Benchmarking de cache KV: las metricas de TTFT (37,0 ms) y tg (194,89 tok/s) con ISL 512 y OSL 128 permiten comparar frente a despliegues GPU con configuraciones equivalentes.
- Analisis de consumo energetico: el perfil registra 54,0 W y 0,262 J/tok, dato directo para estudios de eficiencia por token.
- Servicio de un solo usuario en borde o escritorio: con `max_num_seqs = 1` y 4.224 tokens de ventana encaja en escenarios de asistente personal o generacion bajo demanda.
- Verificacion de portabilidad de pesos: el export bfp8 se puede contrastar con el checkpoint original de klein-ml/KV1-1.2B en un par de prompts para medir deriva de calidad.

## Benchmarks y rendimiento

El autor publica un unico perfil medido sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con 1 chip bfp8:

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 37.0 | 13.841,5 | 194,89 | 54.0 | 0,262 | 205,82 tok/s sobre 512 tokens nuevos |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La model card remite la precision a la ficha de `Xylolabs/KV1-1.2B-Tenstorrent-Tensix`, sin cifras en el texto.

## Requisitos de hardware

- Hardware objetivo: 1x Tenstorrent Blackhole P150 (Blackhole p300c de QuietBox 2 en las mediciones).
- Memoria: pesos bfp8 de 2,35 GB; no es un modelo basado en GPU, por lo que la VRAM estimada no aplica; el equivalente en memoria del dispositivo es el propio paquete de pesos.
- No cabe en GPU consumer por diseno: requiere unidad Tenstorrent Blackhole.
- Sistema: Linux x86_64 con TT-KMD >= 2.11 y `tt-model` (tt-model-manager).
- Compilacion inicial: los kernels TT-NN se compilan en el primer arranque; el segundo arranque tardo 33 segundos en 4 nucleos de un Ryzen 9 9950X.
- Opciones de despliegue: `tt-model serve` con servidor HTTP compatible con OpenAI en el puerto 20000; el tag `vllm` indica integracion con ese ecosistema, no hay opciones llama.cpp/Ollama/TGI documentadas.
- Latencia y throughput medidos: TTFT 37,0 ms, 194,89 tok/s de generacion, 205,82 tok/s sobre 512 tokens nuevos, 54,0 W, 0,262 J/tok.

## Comparativa con modelos similares

No dispongo de datos de rendimiento de otros modelos de tamano equivalente sobre Blackhole P150 para comparar. Comparativa de referencia con el modelo base y un bloque de contexto:

| Aspecto | KV1-1.2B-tt-model | klein-ml/KV1-1.2B (base) | Modelos 1-2 B en GPU consumer |
|---|---|---|---|
| Parametros | 1,2 B | 1,2 B | ~1-2 B (no disponible) |
| Contexto | 4.224 | no disponible | 4k-32k tipico (no disponible) |
| Hardware | Blackhole P150 | indefinido | CUDA |
| Cuantizacion | bfp8 | no disponible | GGUF 4-8 bits |
| KV cache 2 bits | desactivada (`kv1_enabled: false`) | soportada | no aplica |
| Licencia | lfm1.0 + scripts Apache-2.0 | lfm1.0 | variable |
| Throughput publicado | 194,89 tok/s (1 usuario) | no disponible | no disponible |

Para modelos concurrentes de la misma categoria (p. ej. Llama 3.2 1B, Qwen2.5 1.5B, Gemma 2 2B) no hay cifras de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo usuario por instancia (`max_num_seqs = 1`): no sirve para cargas concurrentes; hay que replicar procesos para escalar.
- Ventana de 4.224 tokens: insuficiente para documentos largos o historicos extensos.
- KV cache en BF16 con la acceleration de 2 bits del modelo base desactivada; se pierde la compresion de contexto del checkpoint original.
- Licencia lfm1.0 (categoria `other`): revisar `LICENSE-MODEL` antes de uso comercial o redistribucion; los scripts y el manifiesto son Apache-2.0, pero los pesos siguen la licencia del modelo base.
- Rigidez de hardware: requiere Blackhole P150, TT-KMD >= 2.11, Linux x86_64 y ttnn 0.83.0; no hay ruta documentada para GPU CUDA o CPU.
- Dependencia de commits fijados: tensix-runner y tensix-kernels deben coincidir con los que fija `install.sh`; versiones distintas pueden romper el bundle.
- Primer arranque lento por compilacion de kernels TT-NN (despues, ~33 s de carga en el entorno medido).
- No hay datos de sesgos, idiomas soportados ni tasas de alucinacion en la informacion disponible; como todo modelo de 1,2 B, la fiabilidad en tareas de razonamiento prolongado es menor que la de modelos mas grandes.
- La model card indica explicitamente que es un proyecto comunitario independiente y no esta afiliado a Tenstorrent Inc.
- El benchmark reproducido se midio en QuietBox 2 con 4x p300c y perfil de 1 chip; el perfil no debe extrapolarse a configuraciones multi-chip sin medir.
- Sin descargas ni likes en el momento de la ficha (0/0): ecosistema muy nuevo, poca validacion independiente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Xylolabs/KV1-1.2B-tt-model
- Pesos en Tensix: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Licencia de pesos: https://huggingface.co/Xylolabs/KV1-1.2B-tt-model/blob/main/LICENSE-MODEL
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/kv1-1.2b-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
