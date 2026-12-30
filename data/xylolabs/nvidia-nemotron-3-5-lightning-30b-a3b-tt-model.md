# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model

## Resumen

Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model es un paquete de despliegue, no un modelo nuevo: dibuja sobre nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (arquitectura MoE de 30B parametros totales con 3B activos) para ejecutarlo en aceleradores Tenstorrent Blackhole, concretamente en una chip P150. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y combina runtime (tensix-runner, tensix-kernels sobre ttnn 0.83.0) con pesos preempaquetados en formato bfp4-packed de 19,55 GB.

La relevancia radica en que demuestra inferencia de un MoE de 30B en silicio no-GPU con un servidor HTTP compatible con la API de OpenAI, un solo request concurrente (max_num_seqs = 1) y una ventana de 4.224 tokens. El modelo base soporta modo pensamiento (etiquetas think), desactivado por defecto y activable via chat_template_kwargs, ademas de tool calling.

El bundle se instala con tt-model, requiere Linux x86_64, Blackhole P150 y TT-KMD >= 2.11, y esta orientado a evaluacion y desarrollo en hardware Tenstorrent mas que a produccion de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base NVIDIA Nemotron 3.5 Lightning; runtime Tensix sobre ttnn 0.83.0) |
| Parametros totales | 30B (segun nomenclatura 30B-A3B del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 4.224 tokens en servidor (max_model_len = 4224); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp4-packed (formato block floating point 4 bits de Tenstorrent); pesos en 19,55 GB |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 para los pesos (heredada del modelo base); codigo del bundle Apache-2.0 |
| Formato de pesos | bfp4-packed (carpeta bfp4-packed/, commit dab1728c9554); base en BF16 |

## Arquitectura y entrenamiento

El modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 es un transformer de tipo mixture-of-experts con 30B parametros totales y 3B activos por token, lo que reduce el coste computacional por paso frente a un denso de 30B. Los detalles de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

Este repositorio de Xylolabs no entrena ni afina el modelo: lo empaqueta para Tenstorrent Blackhole. El runtime usa tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos convertidos a bfp4-packed (4 bits en formato block floating point) y caches locales de MoE que se empaquetan en el primer arranque, junto con compilacion de kernels TT-NN por longitud de prompt. Expone un servidor HTTP compatible con OpenAI con max_num_seqs = 1, soporte de tool calling y streaming (correccion publicada el 2026-12-30).

## Capacidades

- Generacion de texto autoregresiva con el modelo base Nemotron 3.5 Lightning.
- Modo pensamiento (etiquetas think) desactivado por defecto; se activa con "chat_template_kwargs": {"enable_thinking": true}.
- Tool calling y function calling, verificable con tt-model check --tools.
- Streaming de respuestas (corregido en la version del 2026-12-30).
- Razonamiento multi-paso via modo pensamiento.
- Servidor HTTP compatible con la API de OpenAI en el puerto configurable (ejemplo: 20000).
- Sin capacidades de vision ni audio documentadas.
- Idiomas y calidad multilingue no disponibles.

## Casos de uso

- Evaluacion de hardware Tenstorrent Blackhole: ejecutar un MoE de 30B en una chip P150 (67,4 W, 91,09 tok/s de generacion) para medir viabilidad de despliegue fuera de GPU.
- Asistentes de codigo para agentes: el modelo expone tool calling y streaming, por lo que puede integrarse como backend local en agentes de edicion o automatizacion de tareas con un request concurrente.
- Desarrollo y prototipado offline en QuietBox 2: entorno local con 4x Blackhole p300c (180 W TDP) para experimentar con razonamiento en modo pensamiento sin dependencia de nube.
- Investigacion en cuantizacion bfp4: comparar fidelidad (KL divergence y answer-check accuracy, publicados en el repo de pesos) frente al modelo base BF16 para validar formatos de baja precision en Tenstorrent.
- Servicio de bajo consumo energetico: profilado a 0,690 J/token en P150 y 0,977 J/token en p300, adecuado para cargas interactivas de un solo usuario donde la eficiencia energetica prima sobre el throughput.
- Pruebas de compatibilidad con clientes OpenAI: usar el endpoint compatible para validar prompts, herramientas y streaming de aplicaciones existentes antes de migrar a GPU o silicio Tenstorrent.

## Benchmarks y rendimiento

Datos de rendimiento del bundle medidos en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 598,9 | 854,9 | 91,09 | 67,4 | 0,690 | 1 chip bfp4-packed (d4096: 89,80) |
| p300 | 512 | 128 | 1 | 500,8 | 1.022,4 | 110,59 | 113,5 | 0,977 | 2 chips bfp4-packed (d4096: 110,94) |
| p300x2 | 512 | 128 | 1 | 477,9 | 1.071,3 | 130,11 | 199,9 | 1,388 | 4 chips bfp4-packed (d4096: 128,05) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el repositorio de pesos remite a KL divergence y answer-check accuracy.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole P150 (1 chip) para el perfil base; p300 (2 chips) y p300x2 (4 chips) para los perfiles ampliados.
- Sistema: Linux x86_64, TT-KMD >= 2.11, tt-model-manager; SFPI 7.96.0 se instala en el venv del bundle si falta.
- Memoria: pesos bfp4-packed de 19,55 GB cargados desde Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix.
- VRAM estimada: no aplica (hardware Tenstorrent, no GPU).
- GPU recomendadas: no aplica a este bundle; para el modelo base en GPU no hay datos en la informacion proporcionada.
- Despliegue: tt-model pull / serve / check / stop; servidor HTTP compatible con OpenAI; max_num_seqs = 1 y max_model_len = 4224.
- Latencia y throughput: TTFT 477,9-598,9 ms con ISL 512 y OSL 128 a un usuario; generacion 91,09-130,11 tok/s segun numero de chips.
- Primer arranque: empaqueta caches locales de MoE y compila kernels TT-NN por longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model | 30B totales, 3B activos | 4.224 en servidor | openmdw-1.1 (pesos) + Apache-2.0 (codigo) | Blackhole P150/p300 | 91,09-130,11 tok/s tg, 0,690-1,388 J/tok |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales, 3B activos | no disponible | openmdw-1.1 | GPU (no detallado) | no disponible |
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix | 30B totales, 3B activos | no disponible | openmdw-1.1 | Tenstorrent | KL divergence y answer-check accuracy (no detallados) |

No hay datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo request concurrente (max_num_seqs = 1): no apto para cargas multi-usuario simultaneas.
- Ventana efectiva limitada a 4.224 tokens en el servidor, muy por debajo del contexto nativo tipico de modelos de este tamano.
- Requiere hardware Tenstorrent Blackhole especifico (P150/p300) y TT-KMD >= 2.11; no es portable a GPU sin usar el modelo base.
- El primer arranque compila kernels TT-NN por longitud de prompt y empaqueta caches, lo que anade latencia inicial.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no disponibles; redaccion y calidad multilingue sin garantia documentada.
- Licencia openmdw-1.1 con terminos propios (LICENSE-MODEL) que deben revisarse antes de uso comercial; el codigo del bundle es Apache-2.0.
- Proyecto comunitario no afiliado ni respaldado por Tenstorrent; las marcas citadas pertenecen a Tenstorrent Inc.
- Cambios recientes (2026-12-30) en tool calls y streams: es necesario volver a descargar el bundle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guia de despliegue (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-tt-model/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
