# Xylolabs/Sico-GUI-2B-tt-model

## Resumen

Sico-GUI-2B-tt-model es un paquete de despliegue empaquetado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-2B sobre hardware Tenstorrent Blackhole (chip P150). No se trata de un modelo entrenado desde cero, sino de un fine-tuning del modelo base de Microsoft convertido a un formato de pesos bfp8 (bloque de precisión de 8 bits) y adaptado a los kernels Tensix de Tenstorrent a través de `ttnn==0.83.0`. Incluye un servidor HTTP compatible con la API de OpenAI y scripts de instalación para `tt-model-manager`.

El paquete ocupa 4,45 GB en disco con los pesos bfp8, frente a los aproximadamente 4 GB que ocuparían los pesos fp16 de un modelo de 2B parámetros sin comprimir. El contexto máximo servido es de 4224 tokens y el servidor está limitado a una única petición concurrente (`max_num_seqs = 1`), lo que lo orienta a uso interactivo o de desarrollo local sobre una máquina QuietBox 2 con cuatro Blackhole p300c.

La relevancia de esta ficha radica en que documenta una ruta alternativa de inferencia sobre aceleradores especializados Tensix, no NVIDIA. Los datos de rendimiento publicados muestran hasta 6.554 tokens/s de prefill y 136,8 tokens/s de generación en configuración de dos chips, con 78 ms de TTFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3 de 2B; el paquete no detalla la arquitectura interna) |
| Parametros totales | ~2B (deducido de la denominacion 2B; no se explicitan en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (limite de servido: `max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (bloque de 8 bits, formato Tensix) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (pesos); scripts y manifiesto Apache-2.0 |
| Formato de pesos | binario Tensix/`ttnn` en carpeta `bfp8/`, 4,45 GB; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base microsoft/Sico-GUI-2B pertenece a la familia Qwen3 según las etiquetas publicadas por el autor, lo que apunta a un transformer denso de 2B parámetros. No se ha publicado información sobre la composición del dataset de entrenamiento ni sobre si hubo etapas de RLHF, DPO o instrucción supervisada en el fine-tuning que da lugar a esta variante. Tampoco se detalla el protocolo de cuantización bfp8 empleado más allá de la referencia al repositorio `XylolabsInc/tensix-bfp-gptq`.

La innovación principal del paquete no está en el modelo sino en su adaptación al stack de Tenstorrent. Los pesos se distribuyen en formato bfp8 compatible con los núcleos Tensix y se ejecutan sobre `ttnn==0.83.0` mediante los repositorios `tensix-runner` y `tensix-kernels`. La conversión conserva las capacidades de generación de texto, tool calling (verificado con `tt-model check --tools`) y decodificación de 4224 tokens de contexto, con cuantización a 8 bits que reduce el peso de 4 GB a 4,45 GB en disco (incluyendo el bundle y scripts). No se publican métricas de divergencia KL ni de precisión de respuestas en esta ficha; el autor remite a `Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix` para esos datos.

## Capacidades

- Generación de texto autoregresiva con el modelo base Sico-GUI-2B.
- Tool calling y function calling (probado en el quickstart con `tt-model check --tools`).
- Servidor HTTP compatible con OpenAI en el puerto configurado.
- Razonamiento multi-turno limitado a una sola secuencia activa (`max_num_seqs = 1`).
- Modo texto exclusivamente; las entradas de imagen y audio del modelo base no se enrutan por el endpoint HTTP.
- Ejecución sobre el stack Tenstorrent `ttnn` en hardware Blackhole P150, p300 y p300x2.
- Compatibilidad con `tt-model-manager` para descarga, servicio y parada.

## Casos de uso

- Asistente de desarrollo local sobre QuietBox 2: el modelo se sirve en loopback y se consume desde un IDE o un chatbot, aprovechando la baja latencia de TTFT (78 ms con ISL 512) para respuestas interactivas.
- Prototipado de pipelines de tool calling en entornos sin GPU en línea: el paquete permite validar integraciones con clientes OpenAI sin depender de NVIDIA y con un consumo eléctrico de 63 W en configuración de un chip.
- Generación de código asistida en un entorno air-gapped: los pesos se pueden descargar con `tt-model pull` y servirse sin conexión externa para desarrollos con requisitos de confidencialidad.
- Evaluación comparativa de la inferencia sobre Tensix: los perfiles p150, p300 y p300x2 permiten medir escalado de throughput (102,71, 136,80 y 205,54 tokens/s) y energía por token (0,571, 0,716 y 0,922 J/tok) para caracterizar el hardware.
- Servidor de demostración y pruebas de aceptación en fábrica: el comando `tt-model check` proporciona una verificación rápida de arranque, generación y tool calling antes de exponer el servicio.
- Fine-tuning posterior en la misma máquina: el paquete no entrena, pero se puede usar como modelo de referencia para validar cambios de prompt o adaptaciones ligeras sobre el mismo hardware Blackhole.
- Benchmarking educativo de cuantización bfp8: permite comparar la salida bf16/fp16 del modelo base con la versión bfp8 servida mediante el parche KL reportado en el repositorio companion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conocimiento (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de rendimiento medido sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`) con ISL=512 y OSL=128, un usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 78,9 | 6.493,2 | 102,71 | 63,0 | 0,571 | 1 chip bfp8 (d4096: 101,59) |
| p300 | 512 | 128 | 1 | 78,1 | 6.554,4 | 136,80 | 111,3 | 0,716 | 2 chips bfp8 (d4096: 133,25) |
| p300x2 | 512 | 128 | 1 | 62,0 | 8.253,0 | 205,54 | 200,6 | 0,922 | 4 chips bfp8 (d4096: 197,03) |

## Requisitos de hardware

- VRAM/DRAM de acelerador: 4,45 GB de pesos bfp8; el paquete usa memoria del chip Blackhole, no VRAM de GPU convencional.
- GPU/CPU: este paquete no se ejecuta en GPU NVIDIA; requiere Blackhole P150, p300 o p300c con TT-KMD >= 2.11. No cabe en GPU consumer porque el backend es Tensix, no CUDA.
- Host: Linux x86_64 con Python y el bundle de `tt-model-manager`.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000` y API HTTP compatible con OpenAI. No se distribuye GGUF ni variantes para llama.cpp, vLLM CUDA u Ollama.
- Latencia y throughput: perfil p150: 78,9 ms TTFT, 102,71 tok/s de generación, 63 W; perfil p300: 78,1 ms, 136,80 tok/s, 111,3 W; perfil p300x2: 62,0 ms, 205,54 tok/s, 200,6 W (ISL 512, OSL 128, 1 usuario).
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que aumenta la latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Backend/Disponibilidad | Rendimiento publicado |
|---|---|---|---:|---|---|
| Xylolabs/Sico-GUI-2B-tt-model | ~2B (no confirmado) | 4224 | MIT / Apache-2.0 scripts | ttnn Blackhole P150/p300 | 62–206 tok/s tg según perfil |
| microsoft/Sico-GUI-2B (base) | ~2B (no confirmado) | no disponible | MIT | PyTorch (cuando se sirva) | no disponible |
| Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix | ~2B | no disponible | MIT (pesos) | Tensix / Tenstorrent | KL y accuracy publicados (no en esta ficha) |

La comparativa directa con modelos de referencia como Qwen3-2B u otros 2B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Servidor de un solo usuario (`max_num_seqs = 1`): no sirve para cargas concurrentes ni producción multi-tenant.
- Ventana limitada a 4224 tokens, menor que la de muchos modelos de su familia.
- Modo texto únicamente; las capacidades multimodales del modelo base (imagen y audio) no se exponen vía HTTP.
- Primer arranque con compilación de kernels por longitud de prompt, lo que puede provocar latencias altas en frío.
- Dependencia de hardware propietario (Tenstorrent Blackhole) y de `ttnn==0.83.0`; no es portable a GPU convencional.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe.
- Riesgo de alucinación propio de un modelo de 2B; no hay datos publicados de alineación, RLHF o filtros de seguridad.
- Licencia MIT permite uso comercial de los pesos, pero los scripts y manifiesto del bundle son Apache-2.0 con atribución a Jiyong Youn (hletrd) y Xylolabs Inc.
- Proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas mencionadas pertenecen a su titular.
- Aviso de precisión: el autor remite a la ficha companion para métricas de KL y answer-check accuracy, no incluidas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Pesos Tensix: https://huggingface.co/Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
