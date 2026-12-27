# Renesas/MiniCPM-V-2.6-GGUF

## Resumen

Renesas/MiniCPM-V-2.6-GGUF es una redistribución en formato GGUF del modelo visión-lenguaje MiniCPM-V 2.6 de OpenBMB, empaquetada y validada para ejecutarse en la NPU NPX6 del SoC Renesas R-Car X5H mediante el SDK NPX_Toolkit (una bifurcación de llama.cpp con backend para NPU). El modelo original combina un codificador visual SigLIP y un LLM basado en Qwen2 con 7.612.763.648 parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de ~8B parámetros.

El repositorio aporta un fichero W8A8 (Q8_0 con escalado por fila y `ffn_down` en F16) construido a partir del GGUF FP16 de openbmb/MiniCPM-V-2_6-gguf, junto con mediciones reproducibles de rendimiento y divergencia KL frente a una referencia CPU en F32. Es relevante porque demuestra la portabilidad de un VLM de ~8B a aceleradores NPU embebidos con cuantización de 8 bits y degradación mínima de calidad (KL 0.01).

La licencia es Apache 2.0, heredada del modelo base, aunque el modelo upstream está restringido (gated) y exige aceptar sus términos antes del uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (codificador visual + LLM transformer denso); pesos en formato GGML/GGUF |
| Parametros totales | 7.612.763.648 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuración de ejemplo del SDK (`-c 4096`); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | FP16 (F16) y W8A8 (Q8_0 con escalado por fila, `ffn_down=f16`); vision encoder (mmproj) en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base con acceso restringido) |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF para el codificador visual |

## Arquitectura y entrenamiento

La ficha de Renesas no documenta la arquitectura interna ni el proceso de entrenamiento; describe únicamente el empaquetado y la ejecución sobre hardware. Según la información disponible, MiniCPM-V 2.6 es un modelo visión-lenguaje de 7.612.763.648 parámetros que procesa imagen y texto y genera texto, con un codificador visual separado que en llama.cpp se carga como fichero `mmproj` independiente.

El proceso de cuantización sí está documentado: el W8A8 se genera desde el GGUF FP16 con el comando `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, es decir, cuantización de 8 bits con escalado por fila en las matrices de pesos y manteniendo la capa `ffn_down` en F16. No hay datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text, pipeline `image-text-to-text`).
- Descripción de imágenes y respuesta a preguntas visuales: el SDK incluye `start-llama-mtmd-cli.sh` con el argumento `--image` y `--mmproj` para inferencia multimodal.
- Conversación multiturno (tag `conversational`).
- Ejecución en NPU con backend NPX mediante el SDK NPX_Toolkit (llama-cli, llama-server con API compatible con OpenAI, llama-bench).
- Tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible (no se listan idiomas).
- Modo de razonamiento explícito, visión de vídeo, audio: no disponible en la información proporcionada.

## Casos de uso

- Descripción y etiquetado automático de imágenes en sistemas embebidos: el modelo se ejecuta en la NPU NPX6 del R-Car X5H con el codificador visual como `mmproj`, permitiendo prefill de 266 tok/s (FP16) o 277 tok/s (W8A8) para prompts de 512 tokens y respuestas cortas generadas a 4.70-7.00 tok/s.
- Asistencia visual en automoción o industrial con presupuesto térmico limitado: al ejecutarse sobre una NPU de 12 núcleos a 1066 MHz con 18.432 MB reservados (`NPX_MEMORY_MB=18432`), encaja en plataformas R-Car sin GPU dedicada.
- Servicio de inferencia multimodal compatible con OpenAI: el SDK arranca `llama-server` con API compatible con OpenAI, lo que permite integrar el VLM en aplicaciones existentes que ya consumen ese contrato.
- Evaluación de precisión de cuantización en producción: el repositorio publica divergencia KL frente a CPU F32 (4.7e-05 en FP16, 0.01 en W8A8) y coincidencia de token top (99.6% y 95.3%), lo que permite decidir entre ambas variantes con datos objetivos.
- Procesamiento de documentos con contexto de 4K tokens: con 4096 tokens de ventana configurada se pueden analizar capturas, páginas escaneadas o tablas junto a instrucciones de texto moderadas.
- Banco de pruebas de rendimiento en NPU: los comandos de `llama-bench` documentados (pp512, tg64, y con 2048 tokens en caché) permiten reproducir y comparar rendimiento entre precisiones y configuraciones de memoria.
- Prototipado de asistentes visuales en el borde: la combinación de GGUF + llama.cpp con backend NPU permite iterar sobre un VLM de ~7.6B parámetros sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento y fidelidad numérica en la NPU NPX6 del R-Car X5H (una instancia, 12 núcleos a 1066 MHz, batch 1):

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4.70 | 266 | 4.7e-05 | 99.6% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 7.00 | 277 | 0.01 | 95.3% |

Con 2048 tokens ya en caché: FP16 prefill 220 y decode 4.16 tok/s; W8A8 prefill 232 y decode 5.85 tok/s. La divergencia KL se midió con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens.

## Requisitos de hardware

- VRAM/NPU: no se indica huella de memoria por precisión, pero los ejemplos del SDK reservan `NPX_MEMORY_MB=18432` (18 GB) para ejecutar el modelo con contexto de 4096 tokens y `-fa on`.
- Hardware objetivo: NPU NPX6 del Renesas R-Car X5H (12 núcleos, 1066 MHz). Requiere cargar el driver de NPU y xOS v4.32 para el SDK `npx-llm-b001-1.0-rc5.tgz`.
- GPU consumer: no disponible en la información proporcionada; el repositorio está orientado a la NPU de Renesas, aunque el formato GGUF es compatible con llama.cpp en CPU/GPU.
- Despliegue: NPX_Toolkit (llama-cli, llama-mtmd-cli para multimodal, llama-server con API compatible con OpenAI, llama-bench). El SDK se obtiene en el portal seguro de Renesas con login myRenesas.
- Latencia y throughput: 4.70 tok/s (FP16) y 7.00 tok/s (W8A8) en decode; prefill de 266 y 277 tok/s respectivamente con prompt de 512 tokens.
- Tamaño del repositorio: 9.9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Renesas/MiniCPM-V-2.6-GGUF | 7.612.763.648 | 4096 (configuración del SDK) | Apache 2.0 | GGUF en HF; SDK NPX con login | Añade fichero W8A8 y métricas en NPU NPX6 |
| openbmb/MiniCPM-V-2_6 | 7.612.763.648 (modelo base) | no disponible | Apache 2.0, gated | HF con aceptación de términos | Fuente de los pesos FP16 y del mmproj |
| openbmb/MiniCPM-V-2_6-gguf | 7.612.763.648 (modelo base) | no disponible | Apache 2.0 (heredada) | GGUF F16 y mmproj F16 en HF | Incluye los ficheros FP16 referenciados en el commit `48fe643` |

No se dispone de datos de rendimiento de otros modelos en la información proporcionada para comparar calidad ni velocidad.

## Limitaciones y advertencias

- El modelo upstream `openbmb/MiniCPM-V-2_6` está restringido (gated): hay que aceptar sus términos en la página de Hugging Face antes de usar los ficheros enlazados, que también quedan sujetos a esos términos.
- La cuantización W8A8 introduce degradación medible: KL de 0.01 frente a F32 y 95.3% de coincidencia de token top, frente a 99.6% en FP16. Para tareas sensibles a la precisión, conviene validar con FP16.
- Throughput de decode bajo en NPU (4.70-7.00 tok/s a batch 1), adecuado para respuestas cortas pero no para generación extensa interactiva.
- El SDK `npx-llm-b001-1.0-rc5.tgz` se distribuye por portal seguro con login myRenesas; no es de descarga abierta y está probado sobre xOS v4.32 y R-Car X5H concretos.
- No hay datos sobre sesgos, tasas de alucinación, idiomas cubiertos ni evaluación de seguridad en la información proporcionada.
- El contexto de ejemplo es 4096 tokens; no se documenta si el modelo soporta ventanas mayores en esta configuración.
- Las métricas publicadas son de rendimiento y fidelidad numérica, no de calidad de tarea; no sustituyen a una evaluación propia.
- El repositorio tiene 151 descargas y 0 likes, por lo que hay poca validación comunitaria acumulada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/MiniCPM-V-2.6-GGUF
- Modelo base upstream: https://huggingface.co/openbmb/MiniCPM-V-2_6
- GGUF FP16 upstream (commit `48fe643`): https://huggingface.co/openbmb/MiniCPM-V-2_6-gguf/blob/48fe6436abf57b3df6ec34f73cdc1fb4b740acb0/ggml-model-f16.gguf
- mmproj F16 upstream (commit `48fe643`): https://huggingface.co/openbmb/MiniCPM-V-2_6-gguf/blob/48fe6436abf57b3df6ec34f73cdc1fb4b740acb0/mmproj-model-f16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guía de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de descarga del SDK (requiere login myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
