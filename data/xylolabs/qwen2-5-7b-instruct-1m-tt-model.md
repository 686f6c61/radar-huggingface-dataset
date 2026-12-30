# Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model

## Resumen

`Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model` es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo `Qwen/Qwen2.5-7B-Instruct-1M` (7.000 millones de parámetros, ventana de contexto de 1 millón de tokens) sobre aceleradores Blackhole de Tenstorrent, en concreto una única tarjeta `P150`. No es un modelo entrenado desde cero: los pesos provienen del Instruct-1M de Qwen y el aporte de Xylolabs es la cuantización `bfp4-packed` junto con los scripts, el manifiesto y los kernels necesarios para la inferencia en silicio Tenstorrent.

El paquete se distribuye como un *bundle* gestionado por `tt-model-manager`, que levanta un servidor HTTP compatible con la API de OpenAI sobre `ttnn==0.83.0`, con soporte de *tool calling* y ejecución en una sola petición concurrente (`max_num_seqs = 1`). Resulta relevante para desarrolladores que quieran evaluar inferencia de un LLM de 7B con contexto muy largo fuera del ecosistema NVIDIA, en hardware de bajo consumo (75,9 W medidos en la configuración P150) y con pesos empaquetados en 6,27 GB.

La arquitectura subyacente es un transformer decoder-only estándar de Qwen2.5; el bundle no modifica la arquitectura, solo el formato de pesos y el *runtime*. La licencia es Apache-2.0 tanto para los scripts como para los pesos heredados del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), inferencia sobre TT-NN/Tensix |
| Parámetros totales | 7B (modelo base Qwen2.5-7B-Instruct-1M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens en el modelo base; el servidor del bundle limita `max_model_len = 4224` |
| Tipos de cuantización | `bfp4-packed` (4 bits, formato block floating point de Tenstorrent) |
| Idiomas soportados | No disponible en la ficha de HF; el modelo base Qwen2.5-Instruct soporta múltiples idiomas (dato no detallado en esta información) |
| Licencia | Apache-2.0 (scripts y pesos) |
| Formato de pesos | Paquete `bfp4-packed/` (6,27 GB) publicado en el repositorio de pesos asociado |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen2.5-7B-Instruct-1M`, un transformer denso decoder-only de 7.000 millones de parámetros con atención de ventana extendida para alcanzar 1 millón de tokens de contexto. Los detalles de entrenamiento del modelo base (número de tokens, composición del corpus, fases de RLHF/DPO o alineación) no se recogen en la información proporcionada; hay que consultarlos en la model card original de Qwen.

El bundle de Xylolabs no reentrena ni hace *fine-tuning*: convierte los pesos al formato `bfp4-packed` y los sirve mediante `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`) sobre `ttnn==0.83.0`. La primera carga compila kernels TT-NN por longitud de *prompt* en un directorio `.tt-cache`, de modo que las longitudes ya vistas se sirven sin recompilación. El servidor expone un endpoint compatible con OpenAI, admite *tool calling* y en el último *changelog* (2026-12-30) corrige la preservación de tipos en argumentos de herramientas y el streaming de listas.

## Capacidades

- Generación de texto en un formato compatible con la API de OpenAI (endpoint HTTP).
- Razonamiento y *chat* multiturno heredados de Qwen2.5-Instruct.
- *Tool calling* / *function calling*, con la comprobación `tt-model check --tools` incluida en el flujo de arranque.
- Soporte de agentes mediante el servidor HTTP estándar y el patrón de *quickstart* con agentes de código.
- Capacidades multilingües: heredadas del modelo base, aunque no detalladas en esta ficha.
- Ventana de contexto amplia del modelo base (1M), con la salvedad de la limitación del servidor del bundle a 4.224 tokens.
- No se documentan capacidades de visión, audio ni *thinking mode* en esta información.

## Casos de uso

- Evaluación rápida de Qwen2.5-7B-Instruct-1M en hardware Tenstorrent: el paquete permite levantar un servidor compatible con OpenAI en una P150 y medir *throughput* y latencia con cargas reales antes de integrar la placa en producción.
- Prototipado de clientes OpenAI-compatible: cualquier librería que hable con la API de OpenAI (SDKs de Python, LangChain, *clients* propios) puede apuntar al puerto 20000 sin cambiar código, lo que facilita migrar desarrollos de GPU a Blackhole.
- Asistentes con *tool calling* en entornos de bajo consumo: la combinación de 7B cuantizado a 4 bits y 75,9 W permite desplegar un asistente conversacional con herramientas en un nodo local donde una GPU dedicada no es viable.
- Entornos de investigación en silicio abierto: los scripts y kernels publicados permiten auditar y modificar el *runtime* TT-NN y reproducir las métricas del *benchmark* (TTFT, pp, tg, J/tok).
- Servicio de inferencia en *edge*/box local: el QuietBox 2 (4x Blackhole p300c) admite configurar el bundle en 1 o 2 chips; útil para demos y laboratorios sin clúster.
- Validación de cuantización bfp4: investigadores que comparan divergencia KL y precisión de respuestas entre el modelo original y la versión `bfp4-packed` pueden usar este bundle como referencia reproducible.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en QuietBox 2 con `ttnn==0.83.0`, `max_num_seqs = 1`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 118,8 | 4.309,2 | 59,07 | 75,9 | 1,273 | 1 chip bfp4-packed (d4096: 54,72) |
| p300 | 512 | 128 | 1 | 72,2 | 7.088,0 | 77,72 | - | - | 2 chips bfp4-packed (d4096: 70,91) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite al repositorio de pesos para obtener la divergencia KL y la precisión de respuesta.

## Requisitos de hardware

- Acelerador: Blackhole `P150` (un chip) o configuración de dos chips `p300`; medido en QuietBox 2 con 4x Blackhole `p300c`.
- Sistema operativo: Linux x86_64.
- Requisito de software: TT-KMD >= 2.11, `tt-model-manager`, SFPI 7.96.0 (se provisiona automáticamente en el *venv* del bundle si es necesario) y `ttnn==0.83.0`.
- Tamaño de pesos en disco: 6,27 GB (`bfp4-packed/`).
- Consumo: 75,9 W medidos en la configuración p150 con ISL 512 y OSL 128.
- No aplica cuantización alternativa: solo se publica el empaquetado `bfp4-packed`.
- No es compatible con GPU consumer (RTX 4090, etc.) ni con CUDA: el *runtime* es específico de Tenstorrent.
- Despliegue: `tt-model pull` + `tt-model serve --port 20000`, servidor HTTP compatible con OpenAI; no se publican integraciones con vLLM real, llama.cpp, Ollama ni TGI (la etiqueta `vllm` del repositorio no implica inferencia sobre vLLM).
- Rendimiento esperado: con ISL 512, OSL 128 y un usuario, TTFT de 118,8 ms, 4.309 tok/s de prefill y 59,07 tok/s de generación en p150; 72,2 ms, 7.088 tok/s y 77,72 tok/s en p300.
- Primera ejecución: compilación de kernels TT-NN por longitud de *prompt* en `.tt-cache`, con latencia de arranque añadida la primera vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Runtime | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-1M (original) | 7B | 1M | Transformers, vLLM, llama.cpp | GPU NVIDIA/AMD, CPU | Apache-2.0 | HF oficial |
| Xylolabs Qwen2.5-7B-Instruct-1M-tt-model | 7B | 1M (servidor limitado a 4.224) | TT-NN 0.83.0 / tt-model-manager | Blackhole P150 | Apache-2.0 | Bundle HF + pesos separados |
| Qwen2.5-7B-Instruct (no 1M) | 7B | 128K | Transformers, vLLM | GPU NVIDIA/AMD, CPU | Apache-2.0 | HF oficial |
| Xylolabs Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix (pesos) | 7B | 1M | TT-NN | Blackhole | Apache-2.0 | HF |

La diferencia clave frente al modelo base de Qwen no está en el rendimiento del modelo sino en el *target* de hardware: el paquete de Xylolabs solo corre en Blackhole P150/p300. En el ecosistema NVIDIA un Qwen2.5-7B cuantizado a 4 bits (GPTQ/AWQ) suele ocupar ~4-5 GB de VRAM y cabe en una RTX 4090; el bundle de Xylolabs, en cambio, ocupa 6,27 GB y requiere silicio Tenstorrent. No hay datos comparativos de calidad de respuesta en la información disponible más allá del enlace a las métricas de KL del repositorio de pesos.

## Limitaciones y advertencias

- El servidor embebido limita `max_model_len` a 4.224 tokens, muy por debajo del 1M nominal del modelo base: el contexto largo no es utilizable desde este bundle tal como está configurado.
- Solo un usuario concurrente (`max_num_seqs = 1`): no es apto para cargas multiusuario sin colas externas.
- La primera carga compila kernels por longitud de *prompt*; longitudes nuevas en producción provocan pausas no deterministas.
- Solo se soporta Linux x86_64 con Blackhole P150; no hay versión para GPU ni para CPU, por lo que el código cliente debe adaptarse a un endpoint OpenAI-compatible.
- Riesgo de alucinación y sesgos propios de un modelo de 7B: el empaquetado bfp4 añade una degradación de precisión frente a los pesos originales (la model card remite a la divergencia KL del repositorio de pesos, no cuantificada aquí).
- No se documentan idiomas soportados ni evaluaciones específicas de sesgo; el paquete hereda las limitaciones del modelo base.
- Licencia Apache-2.0 en scripts y pesos: permite uso comercial con atribución; el *bundle* incluye `LICENSE` y `NOTICE` con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Proyecto comunitario independiente: la propia ficha indica que no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., cuyas marcas se mencionan solo como referencia.
- Sin datos de *benchmark* estándar publicados sobre esta versión cuantizada; cualquier afirmación de calidad debe validarse localmente.
- Requiere TT-KMD >= 2.11 y `ttnn==0.83.0`: versiones de controlador o librería distintas pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Pesos Tensix: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
