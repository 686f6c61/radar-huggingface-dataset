# Renesas/Llama-2-7B-chat-GGUF

## Resumen

Renesas/Llama-2-7B-chat-GGUF es un repositorio de referencia publicado por Renesas Electronics para ejecutar el modelo Llama-2-7B-chat de Meta en la NPU NPX6 del SoC Renesas R-Car X5H mediante NPX_Toolkit, un SDK basado en llama.cpp con backend de NPU. El repositorio no contiene pesos propios: enlaza un fichero GGUF FP16 público de `second-state` en un commit concreto y verifica su SHA-256, de modo que las mediciones publicadas corresponden exactamente a esos pesos.

El modelo subyacente es Llama-2-7B-chat, un transformer decoder-only de 7.000 millones de parámetros con 4.096 tokens de contexto, ajustado con instrucciones y RLHF por Meta. La relevancia de esta ficha no está en el modelo en sí, sino en la integración de Renesas: demuestra inferencia de un LLM de 7B en una NPU embebida de 12 núcleos a 1.066 MHz, con 4,04 tok/s en decodificación FP16 y 5,67 tok/s en W8A8, y una divergencia KL de 0,0002 (FP16) y 0,0092 (W8A8) frente a CPU en F32.

Está orientado a desarrolladores de sistemas embebidos y automoción que necesitan ejecutar LLMs en hardware R-Car X5H sin GPU dedicada, usando llama-cli, llama-server con API compatible con OpenAI y llama-bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (configurado con `-c 4096` en los ejemplos) |
| Tipos de cuantizacion | FP16 (fichero GGUF) y W8A8 (cuantizacion en carga con `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | GGUF (FP16); W8A8 se genera al cargar el modelo |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Hardware objetivo | Renesas R-Car X5H, NPU NPX6 (12 nucleos, 1066 MHz) |
| SDK | NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`) |
| Sistema operativo probado | xOS v4.32 |

## Arquitectura y entrenamiento

El modelo subyacente, Llama-2-7B-chat-hf, es un transformer decoder-only de 7.000 millones de parámetros con atención causal estándar y ventana de contexto de 4.096 tokens. La variante chat fue ajustada por Meta con datos de instrucciones y RLHF para conversación multi-turno. Los detalles finos de composición del dataset de entrenamiento no están disponibles en la información proporcionada.

La aportación técnica de este repositorio es la capa de ejecución: NPX_Toolkit es un fork de llama.cpp con backend para la NPU NPX6 del R-Car X5H. Soporta cuantización W8A8 en tiempo de carga desde el GGUF FP16 (`NPX_W8A8=1`), atención flash (`-fa on`), control de memoria de la NPU (`NPX_MEMORY_MB=18432`) y despliegue mediante llama-cli, llama-server (API compatible con OpenAI) y llama-bench. La precisión se valida con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 fragmentos de 256 tokens.

## Capacidades

- Generación de texto conversacional multi-turno (variante chat con ajuste por instrucciones y RLHF).
- Razonamiento básico y respuesta a preguntas en inglés (idiomas soportados no documentados en el repositorio).
- Generación de código y matemáticas a nivel de un modelo de 7B de la familia Llama 2.
- Ejecución en NPU embebida mediante llama.cpp con backend NPX, sin GPU dedicada.
- Servidor HTTP con API compatible con OpenAI (`llama-server`) para integración en aplicaciones.
- Benchmarking integrado con `llama-bench` (prefill y decode).
- Soporte de cuantización W8A8 en carga para reducir huella de memoria y aumentar throughput.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia en sistemas embebidos de automoción: ejecutar un asistente conversacional dentro del SoC R-Car X5H usando la NPU NPX6, sin GPU externa, con 4,04 tok/s en FP16 o 5,67 tok/s en W8A8 a batch 1.
- Asistente de voz o texto en cabina: integrar `llama-server` con su API compatible con OpenAI para conectar el modelo a una capa de ASR/TTS y gestionar diálogos multi-turno con contexto de hasta 4.096 tokens.
- Validación de precisión en hardware: usar `llama-perplexity --kl-divergence` frente a CPU F32 para verificar que la cuantización W8A8 (KL 0,0092, 95,1 % de mismo top token) es aceptable antes de desplegar en producción.
- Benchmarking de plataformas: emplear `llama-bench` con los comandos documentados (pp512, tg64, con y sin 2.048 tokens en caché) para comparar rendimiento entre revisiones del SDK o configuraciones de cuantización.
- Prototipado de aplicaciones LLM en el borde: desarrollar y probar prompts y flujos con `llama-cli` en la placa antes de portar la lógica a un servicio final.
- Evaluación comparativa de NPUs: usar las cifras publicadas (prefill 233 tok/s FP16, 276 tok/s W8A8; decode 4,04 y 5,67 tok/s) como referencia frente a otras plataformas en el Renesas AI Dashboard.
- Generación de texto offline en dispositivos con conectividad limitada: el modelo corre localmente en la NPU, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Rendimiento medido en una instancia de NPU NPX6 (12 núcleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | KL divergence vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,04 | 233 | 0,0002 | 99,2 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,67 | 276 | 0,0092 | 95,1 % |

Con 2.048 tokens ya en caché:

| SDK | Precision | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 172 | 2,02 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 191 | 2,35 |

Mediciones realizadas con `llama-bench` (pp512 y tg64) y `llama-perplexity --kl-divergence` sobre 6 x 256 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Renesas R-Car X5H con NPU NPX6 (12 núcleos, 1066 MHz). No es un modelo pensado para GPU de escritorio ni servidor.
- Memoria de NPU: los ejemplos usan `NPX_MEMORY_MB=18432` (18 GB) para el modelo de 7B en FP16 con contexto de 4.096 tokens.
- Precisión y memoria: FP16 requiere el doble de memoria que W8A8; W8A8 se obtiene cuantizando el GGUF FP16 al cargar (`NPX_W8A8=1`).
- Sistema operativo: xOS v4.32, con el driver de la NPU cargado antes de ejecutar.
- Despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`), disponible en el portal seguro de Renesas (requiere login myRenesas).
- Herramientas incluidas: `start-llama-cli.sh`, `start-llama-server.sh` (API compatible con OpenAI) y `start-llama-bench.sh`.
- Throughput estimado: 4,04 tok/s (decode FP16) y 5,67 tok/s (decode W8A8) a batch 1; prefill de 233 y 276 tok/s respectivamente para 512 tokens.
- No cabe en GPU consumer: el repositorio no documenta despliegue en CUDA, ROCm ni Metal; el GGUF FP16 sí podría ejecutarse con llama.cpp estándar en GPU, pero no es el caso de uso documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Renesas/Llama-2-7B-chat-GGUF (este) | 7B | 4.096 | Llama 2 Community License | Repositorio de referencia con SDK propietario (portal Renesas) | Pesos enlazados desde second-state; mediciones en NPU NPX6 |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | Llama 2 Community License | Hugging Face (gated) | Modelo upstream en FP16/BF16; sin backend NPU |
| second-state/Llama-2-7B-Chat-GGUF | 7B | 4.096 | Llama 2 Community License | Hugging Face (público) | Fichero GGUF FP16 usado por este repositorio (commit `064fe43`) |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community License | Hugging Face (gated) | Alternativa más reciente con contexto mucho mayor; no soportada por NPX_Toolkit según la información disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de un fichero GGUF alojado en `second-state/Llama-2-7B-Chat-GGUF` en un commit concreto; si ese fichero cambia o desaparece, la reproducibilidad se rompe.
- El modelo upstream está gated: es necesario aceptar los términos de Llama 2 en la página de Meta antes de usar los pesos, y esa obligación se extiende al fichero enlazado.
- Licencia Llama 2 Community License: restricciones para uso comercial (umbral de 700 millones de usuarios mensuales activos, atribución obligatoria, políticas de uso aceptable). Revisar antes de desplegar en producto.
- El SDK NPX_Toolkit se distribuye por portal seguro con login myRenesas; no es de descarga abierta.
- Rendimiento bajo: 4,04 tok/s en FP16 y 5,67 tok/s en W8A8 a batch 1, y 2,02 / 2,35 tok/s con 2.048 tokens en caché. No apto para cargas interactivas de baja latencia.
- La cuantización W8A8 reduce la fidelidad: 95,1 % de mismo top token y KL 0,0092 frente a CPU F32, con mayor riesgo de desviación en tareas sensibles.
- Modelo de 7B de 2023: calidad inferior a modelos actuales de tamaño similar; riesgo de alucinación y de sesgos propios de Llama 2.
- Idiomas soportados no documentados en el repositorio; el modelo base está orientado principalmente al inglés.
- Contexto limitado a 4.096 tokens; no adecuado para documentos largos ni conversaciones extensas sin estrategias de resumen.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.
- Requiere hardware R-Car X5H con xOS v4.32 y driver de NPU; no hay soporte documentado para otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Llama-2-7B-chat-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Fichero GGUF FP16 (second-state, commit `064fe43`): https://huggingface.co/second-state/Llama-2-7B-Chat-GGUF/blob/064fe43ea8c1e1f93477ef4a170bdc2b244ef02c/Llama-2-7b-chat-hf-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (requiere login myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Web de Renesas: https://www.renesas.com/en
- Productos de Renesas: https://www.renesas.com/en/products
- Microcontroladores y microprocesadores de Renesas: https://www.renesas.com/en/products/microcontrollers-microprocessors
