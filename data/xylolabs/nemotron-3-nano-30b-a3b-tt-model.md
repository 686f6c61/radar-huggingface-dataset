# Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model

## Resumen

Nemotron-3-Nano-30B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 de NVIDIA sobre una única chip Blackhole P150 de Tenstorrent. No se trata de un modelo entrenado por Xylolabs, sino de una adaptación de inferencia: los pesos provienen de Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix (a su vez derivado del checkpoint BF16 oficial de NVIDIA) y se sirven mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

El modelo subyacente es un transformer de tipo Mixture-of-Experts con arquitectura híbrida Mamba2, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B). Su relevancia radica en que demuestra la viabilidad de ejecutar un MoE de 30B en hardware acelerador no-GPU (Tenstorrent Blackhole) con cuantización bfp4, alcanzando 115,2 tokens/s de generación y 812,7 tokens/s de prefill en un TT-QuietBox 2 con límite de 125 W.

El paquete está orientado a desarrolladores que quieran servir el modelo en estaciones de trabajo con aceleradores Tenstorrent, no en GPUs convencionales. El contexto por defecto es de 4.224 tokens, ampliable dentro del límite de 32 GB de GDDR6 de la chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mamba2 y capas Mixture-of-Experts |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 4.224 tokens por defecto (ampliable con `--max-seq`, limitado por 32 GB de GDDR6) |
| Tipos de cuantizacion | bfp4 (Block Floating Point de 4 bits) para pesos |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (pesos); scripts y servidor Apache-2.0 |
| Formato de pesos | Pesos empaquetados para Tenstorrent (cargados desde Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 emplea una arquitectura híbrida que combina capas Mamba2 (state space models) con capas de atención y bloques Mixture-of-Experts. Con 30B parámetros totales y 3B activos por token, el coste computacional por token es comparable al de un modelo denso de 3B, lo que explica el rendimiento en hardware de bajo consumo. La model card de este paquete no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de NVIDIA, que no se incluye en la información disponible.

La aportación técnica de Xylolabs es la adaptación a Tenstorrent Blackhole: cuantización bfp4 específica para el formato de bloque Tensix, kernels optimizados (tensix-kernels) y un runner (tensix-runner) que implementa decodificación trazada (*plain traced decode*) con MTP desactivado por defecto. El primer arranque empaqueta las cachés MoE y compila kernels TT-NN; cada nueva longitud de prompt se compila una vez y queda en caché.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy por defecto en dispositivo.
- Soporte de tool calling / function calling: la propia quickstart incluye `tt-model check --tools` para validar esta capacidad.
- Servidor HTTP compatible con la API de OpenAI en el puerto configurable (por defecto 20000), lo que permite integrarlo con clientes y frameworks que hablan el protocolo OpenAI.
- Razonamiento y generación de código heredados del modelo base Nemotron-3-Nano, aunque no se detallan benchmarks en la información disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados en la model card).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en este paquete.

## Casos de uso

- Servicio local de generación de texto en estaciones con acelerador Tenstorrent Blackhole: el paquete expone un endpoint compatible con OpenAI, por lo que se puede conectar directamente a clientes existentes (`openai` SDK, LangChain, etc.) apuntando a `http://localhost:20000`.
- Prototipado de agentes con tool calling en entornos de bajo consumo: con 59,2 W medidos en generación y soporte de function calling, es adecuado para validar flujos de agente en un TT-QuietBox 2 sin depender de una GPU dedicada.
- Evaluación de modelos MoE en hardware no-GPU: útil para investigadores que quieran medir el comportamiento de un MoE 30B-A3B cuantizado a bfp4 frente a la versión BF16 en GPU, con métricas de TTFT y throughput comparables.
- Inferencia interactiva de un solo usuario: con `max_num_seqs: 1` y 115,2 tokens/s de generación, encaja en escenarios de asistente personal o chat local donde la concurrencia no es requisito.
- Generación de código asistida en IDE local: el modelo base está orientado a tareas de texto y código; con un contexto de 4.224 tokens (ampliable) sirve para autocompletado y explicación de fragmentos en un entorno de desarrollo aislado.
- Despliegue en entornos con restricciones de consumo energético: 59,2 W en generación y 0,510 J/token lo hacen apto para laboratorios o aulas donde el presupuesto térmico es limitado.
- Integración en pipelines de CI para pruebas de regresión de prompts: el servidor HTTP y `tt-model check` permiten automatizar comprobaciones de calidad de salida y de tool calling en cada cambio de versión.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los del paquete de despliegue en Blackhole P150 (medidos en un TT-QuietBox 2, batch 1, decodificación trazada sin MTP, ttnn 0.83.0, límite de 125 W):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 630,0 | 812,7 | 115,20 | 59,2 | 0,510 |

Notas del autor: tg128 a profundidad 0; tg512 = 115,93 tok/s; a profundidad 4096 = 113,45 tok/s.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Acelerador: una chip Tenstorrent Blackhole P150 (p300c), con TT-KMD >= 2.11 y ttnn 0.83.0.
- Sistema operativo: Linux x86_64.
- Memoria: 32 GB de GDDR6 en la chip Blackhole, que acotan la longitud máxima de secuencia.
- Consumo medido: 59,2 W en generación con límite de TDP de 125 W en TT-QuietBox 2.
- No cabe en GPU consumer ni en GPUs NVIDIA/AMD convencionales: el paquete está empaquetado para el formato Tensix y no se distribuye en safetensors ni GGUF.
- Despliegue: mediante `tt-model` (tt-model-manager de Tenstorrent), con `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`. No se documenta compatibilidad con vLLM estándar, llama.cpp, Ollama ni TGI, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput: TTFT de 630 ms con ISL 512, prefill de 812,7 tok/s y generación de 115,2 tok/s en el perfil p150.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B-tt-model (este) | 30B totales / 3B activos | 4.224 por defecto (ampliable) | nvidia-nemotron-open-model-license | Tenstorrent Blackhole P150 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | GPU NVIDIA (BF16) |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | Tenstorrent (pesos cuantizados) |

Los tres comparten el mismo modelo base; la diferencia está en el formato de pesos y el runtime. No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo en Blackhole frente a la versión BF16 en GPU.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`): las peticiones HTTP concurrentes se serializan, lo que descarta su uso en producción con múltiples clientes simultáneos.
- Contexto por defecto de 4.224 tokens; ampliarlo consume memoria de los 32 GB de GDDR6 y puede requerir recompilación de kernels.
- Decodificación greedy por defecto, sin muestreo ni MTP activado; la calidad de generación puede diferir de la versión BF16 con decodificación especulativa.
- Primer arranque lento: empaqueta cachés MoE y compila kernels TT-NN; cada nueva longitud de prompt se compila una vez.
- Restricciones de licencia: los pesos están sujetos a la NVIDIA Nemotron Open Model License, que puede imponer condiciones al uso comercial; los scripts y el servidor son Apache-2.0. Es necesario revisar los términos antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; son los heredados del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe sin consultar la model card original de NVIDIA.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Dependencia de versiones concretas: TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0; cambios de versión pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
