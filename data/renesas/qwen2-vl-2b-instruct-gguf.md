# Renesas/Qwen2-VL-2B-Instruct-GGUF

## Resumen

Renesas/Qwen2-VL-2B-Instruct-GGUF es un repositorio de referencia publicado por Renesas Electronics que documenta la ejecución del modelo vision-language Qwen2-VL-2B-Instruct (desarrollado originalmente por Alibaba Qwen) sobre la NPU NPX6 del SoC Renesas R-Car X5H, mediante el SDK NPX_Toolkit (una variante de llama.cpp con backend de NPU). El repositorio no contiene pesos propios: enlaza el GGUF FP16 publicado por ggml-org en un commit concreto, junto con el mmproj del codificador de visión, y aporta instrucciones de despliegue, hashes SHA-256 y métricas de rendimiento medidas en placa.

El interés de esta ficha es doble: por un lado, documenta cómo llevar un VLM de 2.000 millones de parámetros a hardware embebido de automoción/industrial con cuantización W8A8 en tiempo de carga; por otro, sirve como referencia reproducible de rendimiento (prefill y decode) en una NPU de 12 núcleos a 1066 MHz. La licencia del modelo subyacente es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2-VL: ViT para visión + transformer causal para texto) |
| Parametros totales | 2B (modelo base Qwen2-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (en los ejemplos de despliegue se usa `-c 4096`) |
| Tipos de cuantizacion | FP16 (GGUF f16) y W8A8 (cuantización en tiempo de carga con `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16) + mmproj GGUF F16 para el codificador de visión; W8A8 se genera al cargar, sin fichero propio |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2-VL-2B-Instruct, un VLM de la familia Qwen2-VL que combina un codificador de visión (ViT) con un transformer de lenguaje causal de 2B parámetros. En este repositorio, la innovación relevante no está en el entrenamiento del modelo (no se aportan datos sobre tokens, composición del dataset ni etapas de RLHF/DPO) sino en el stack de ejecución: NPX_Toolkit, un fork de llama.cpp con backend para la NPU NPX6 del R-Car X5H, que soporta `llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench` y `llama-mtmd-cli` para entrada multimodal.

La cuantización W8A8 se aplica dinámicamente al cargar el fichero FP16 (`NPX_W8A8=1`), sin necesidad de un GGUF pre-cuantizado. El repositorio incluye el mmproj F16 del codificador de visión, necesario para tareas image-text-to-text, y fija el commit exacto (`bb307c0`) del GGUF de ggml-org con el que se midieron los resultados, junto con sus hashes SHA-256 para verificación de integridad.

## Capacidades

- Generación de texto a partir de imágenes y texto (pipeline `image-text-to-text`).
- Descripción de imágenes y respuesta a preguntas visuales (el ejemplo de la model card usa `--image photo.jpg -p "Describe the image in one sentence."`).
- Razonamiento multimodal básico propio de Qwen2-VL-2B-Instruct.
- Servidor con API compatible con OpenAI mediante `llama-server` de NPX_Toolkit.
- Ejecución en NPU embebida (NPX6, 12 núcleos, 1066 MHz) con precisión FP16 o W8A8.
- Soporte de `llama-bench` para medir prefill y decode en placa.
- Capacidades de tool calling, agentes, thinking mode o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en sistemas embebidos de automoción: el modelo se ejecuta sobre la NPU NPX6 del R-Car X5H con 16,6 tok/s en FP16 y 22,3 tok/s en W8A8 (batch 1), lo que permite descripción de escenas o lectura de señales en un SoC de cabina/ADAS sin depender de la nube.
- Verificación de integridad de despliegue: el repositorio fija commit y SHA-256 del GGUF FP16 y del mmproj, de modo que un pipeline de CI puede comprobar que los pesos desplegados coinciden exactamente con los medidos.
- Benchmarking reproducible en hardware Renesas: los comandos de `llama-bench` incluidos permiten replicar prefill (pp512) y decode (tg64) con y sin caché de 2048 tokens, útil para comparar versiones del SDK o configuraciones de cuantización.
- Servicio local con API OpenAI-compatible: `llama-server` de NPX_Toolkit expone el modelo como endpoint HTTP, lo que facilita integrarlo en aplicaciones de cabina o paneles industriales que ya consumen APIs tipo OpenAI.
- Evaluación de cuantización W8A8 en producción: la model card reporta divergencia KL de 0,0066 y 96,5 % de coincidencia en top token frente a CPU F32, datos que permiten decidir si la ganancia de velocidad (22,3 frente a 16,6 tok/s) compensa la pérdida de precisión.
- Prototipado de asistentes visuales de bajo consumo: con 2B parámetros y contexto configurado a 4096 tokens en los ejemplos, el modelo cabe en los 18 GB de memoria NPU reservados (`NPX_MEMORY_MB=18432`) y sirve para demos de descripción de imágenes en placa.
- Selección de modelo para la plataforma R-Car X5H: el repositorio enlaza el Renesas AI Dashboard, donde se comparan métricas de distintos modelos soportados por NPX_Toolkit.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, tokens por segundo:

| SDK | Precisión | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 16,6 | 1326 | 4,8e-05 | 99,2 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 22,3 | 1201 | 0,0066 | 96,5 % |

Con 2048 tokens ya en caché: FP16 prefill 878 tok/s y decode 13,2 tok/s; W8A8 prefill 833 tok/s y decode 16,6 tok/s. Las métricas de precisión se obtuvieron con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 × 256 tokens). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU NPX6 del SoC Renesas R-Car X5H (12 núcleos, 1066 MHz).
- Memoria NPU: los ejemplos reservan 18.432 MB (`NPX_MEMORY_MB=18432`).
- Precisión: FP16 (GGUF f16) o W8A8 (cuantización al cargar con `NPX_W8A8=1`).
- SDK: `npx-llm-b001-1.0-rc5.tgz`, disponible en el portal seguro de Renesas (requiere login myRenesas), probado con xOS v4.32 y con el driver de NPU cargado.
- Despliegue: `start-llama-cli.sh`, `start-llama-mtmd-cli.sh` (multimodal con `--mmproj`), `start-llama-bench.sh` y `llama-server` (API OpenAI-compatible) incluidos en NPX_Toolkit.
- Opciones de despliegue en GPU/CPU consumer (vLLM, Ollama, llama.cpp estándar): no disponibles en la información proporcionada; el repositorio está orientado exclusivamente a la NPU de Renesas.
- Throughput y latencia: ver tabla de benchmarks (16,6–22,3 tok/s en decode; 1201–1326 tok/s en prefill de 512 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Renesas/Qwen2-VL-2B-Instruct-GGUF | 2B | no disponible | Apache 2.0 | Repositorio de referencia (sin pesos propios) | Métricas medidas en NPU NPX6 del R-Car X5H |
| Qwen/Qwen2-VL-2B-Instruct | 2B | no disponible | Apache 2.0 | Pesos originales en Hugging Face | Modelo base upstream |
| ggml-org/Qwen2-VL-2B-Instruct-GGUF | 2B | no disponible | Apache 2.0 | GGUF FP16 y mmproj F16 | Origen de los pesos usados por Renesas |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de que el GGUF FP16 y el mmproj de ggml-org sigan disponibles en el commit `bb307c0`; conviene fijar y verificar los SHA-256 indicados.
- El SDK NPX_Toolkit se distribuye a través de un portal seguro con login myRenesas, lo que condiciona la reproducibilidad fuera de clientes de Renesas.
- Las métricas de rendimiento corresponden a una configuración concreta (una instancia NPX6, batch 1, xOS v4.32); no son extrapolables a otras configuraciones.
- La cuantización W8A8 reduce la coincidencia de top token al 96,5 % y eleva la divergencia KL a 0,0066 frente a F32; para tareas sensibles a la precisión puede ser preferible FP16.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura de idiomas del modelo base en la documentación aportada.
- El modelo tiene 2B parámetros: su capacidad de razonamiento y conocimiento factual es limitada en comparación con VLM de mayor tamaño.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el uso del SDK y del hardware Renesas puede estar sujeto a condiciones adicionales no detalladas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Qwen2-VL-2B-Instruct-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- GGUF FP16 (ggml-org, commit bb307c0): https://huggingface.co/ggml-org/Qwen2-VL-2B-Instruct-GGUF/blob/bb307c036e8a1ed7b663bbd0c35b41c4c9294cfd/Qwen2-VL-2B-Instruct-f16.gguf
- mmproj visión F16 (ggml-org, commit bb307c0): https://huggingface.co/ggml-org/Qwen2-VL-2B-Instruct-GGUF/blob/bb307c036e8a1ed7b663bbd0c35b41c4c9294cfd/mmproj-Qwen2-VL-2B-Instruct-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de Renesas: https://www.renesas.com/en
- Renesas Electronics (Wikipedia): https://en.wikipedia.org/wiki/Renesas_Electronics
