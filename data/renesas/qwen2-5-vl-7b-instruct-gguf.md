# Renesas/Qwen2.5-VL-7B-Instruct-GGUF

## Resumen

Renesas/Qwen2.5-VL-7B-Instruct-GGUF es una cuantización en formato GGUF del modelo multimodal Qwen2.5-VL-7B-Instruct de Qwen, preparada por Renesas para ejecutarse en la NPU NPX6 del SoC Renesas R-Car X5H mediante su SDK NPX_Toolkit (una variante de llama.cpp con backend NPU). El paquete incluye un fichero W8A8 (Q8_0 con escalado por filas y ffn_down en F16) generado a partir del GGUF FP16 original de ggml-org, junto con los enlaces y hashes SHA-256 de todos los artefactos verificados.

El modelo base es un vision-language model de 7.615.616.512 parámetros (unos 7,6 B), pensado para tareas image-text-to-text: descripción de imágenes, VQA, OCR y diálogo multimodal. Esta variante no modifica ni reentrena los pesos; su valor diferencial es la validación en hardware embebido automovilístico (R-Car X5H, NPX6 a 1066 MHz con 12 núcleos) y la publicación de métricas medidas en placa (decode, prefill, divergencia KL frente a CPU F32), algo poco frecuente en cuantizaciones GGUF.

La relevancia actual reside en que demuestra que un VLM de 7,6 B puede correr sobre una NPU embebida de bajo consumo con una API compatible con OpenAI (llama-server) y con pérdida de precisión acotada: 9,8e-05 de KL en FP16 y 0,015 en W8A8, con coincidencia del token top-1 del 99,3 % y 94,1 % respectivamente. El repositorio ocupa 9,9 GB y se publicó en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM): LLM Qwen2.5 + codificador visual separado (mmproj); arquitectura interna exacta no disponible |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecución usan -c 4096 y se reportan métricas con caché de 2048 tokens |
| Tipos de cuantizacion | GGUF FP16 y W8A8 (Q8_0 row-scale + ffn_down en F16); mmproj en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos + mmproj separado para el encoder visual) |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; solo indica que se trata de una cuantización GGUF de Qwen/Qwen2.5-VL-7B-Instruct. Por los artefactos publicados se deduce un VLM compuesto por un decodificador de lenguaje Qwen2.5 de 7,6 B en GGUF y un codificador visual independiente (`mmproj-Qwen2.5-VL-7B-Instruct-f16.gguf`), consumido por `llama-mtmd-cli`. No hay información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni métodos de atención.

La innovación técnica documentada es de despliegue: el W8A8 se construye con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` (cuantización simétrica por filas con excepción en las proyecciones down del FFN), y también puede generarse en tiempo de carga con `NPX_W8A8=1`. El SDK NPX_Toolkit 1.0-rc5 expone llama-cli, llama-server con API compatible con OpenAI, llama-bench y llama-mtmd-cli (multimodal), con un flag `--fa on` (flash attention) y requisitos explícitos de memoria (`NPX_MEMORY_MB=18432`). Se verificó que el fichero W8A8 en placa tiene una perplejidad dentro del 2 % o inferior respecto a la ejecución con cuantización en carga, con respuestas de chat correctas.

## Capacidades

- Generación de texto e instrucciones conversacionales (etiqueta `conversational`).
- Comprensión de imágenes: el repositorio incluye y valida la ejecución con `--image` mediante mmproj; tareas típicas de VLM como descripción de imagen y VQA.
- Integración con llama.cpp: `llama-cli`, `llama-server` con API compatible con OpenAI y `llama-bench`.
- Ejecución en NPU: backend NPX6 seleccionable con `--list-devices` (el SDK debe listar NPX).
- Soporte multilingüe: no disponible.
- Tool calling, agentes, razonamiento multi-paso o modo de razonamiento: no se documentan en la model card.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripción y etiquetado de imágenes en sistemas embebidos: con llama-mtmd-cli y mmproj se puede pasar una foto (`--image photo.jpg`) y obtener una descripción en una frase, útil en aplicaciones de borde donde no se envía la imagen a la nube.
- Automoción y ADAS sobre R-Car X5H: el modelo se ha validado en el NPX6 del R-Car X5H con precisión FP16 (4,64 tok/s decode) y W8A8 (6,82 tok/s), lo que permite prototipar funciones de comprensión de escena en hardware de vehículo.
- OCR y lectura de documentos embebidos: variante cuantizada de 7,6 B que cabe en la memoria NPU configurada (`NPX_MEMORY_MB=18432`) para extraer texto de capturas o formularios en un SoC.
- API de inferencia local compatible con OpenAI: `llama-server` del NPX_Toolkit expone endpoints compatibles con OpenAI, facilitando sustituir un backend en la nube por la NPU en aplicaciones existentes sin cambiar el cliente.
- Asistente conversacional con entrada de imagen: la etiqueta `conversational` y el pipeline image-text-to-text permiten construir un chatbot que responde preguntas sobre una imagen en inglés (idiomas no documentados).
- Evaluación de requisitos de cómputo para hardware de bajo consumo: `llama-bench` con `-p 512 -n 64` y los números publicados permiten decidir entre FP16 y W8A8 según la holgura de latencia (prefill 267 frente a 238 tok/s; decode 4,64 frente a 6,82 tok/s).
- Validación de cuantizaciones en producción: los hashes SHA-256 y la medición de KL contra CPU F32 permiten auditar la integridad y la pérdida de calidad del fichero W8A8 antes de desplegarlo.

## Benchmarks y rendimiento

Métricas medidas por Renesas en R-Car X5H, una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Top-1 coincidente |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,64 | 267 | 9,8e-05 | 99,3 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,82 | 238 | 0,015 | 94,1 % |

Con 2048 tokens ya en caché: FP16 prefill 222 tok/s y decode 4,11 tok/s; W8A8 prefill 210 tok/s y decode 5,72 tok/s. La precisión se midió con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 × 256 tokens). La comparación con otros modelos se deriva al Renesas AI Dashboard. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo principal: una NPU NPX6 del Renesas R-Car X5H (12 núcleos a 1066 MHz), con `NPX_MEMORY_MB=18432` (18 GB) en los comandos de ejemplo y xOS v4.32.
- VRAM/RAM: no se indica una cifra de VRAM estándar; el tamaño del repositorio es de 9,9 GB, coherente con pesos FP16 de 7,6 B más mmproj. En GPU convencional habría que estimar BS≈15 GB en FP16 o BS≈8 GB para un Q8_0 estándar; el W8A8 (Q8_0 row-scale, ffn_down F16) reduce los pesos del FFN, pero el tamaño exacto del fichero no se da como número.
- GPU recomendadas: no disponibles en la información proporcionada; el backend documentado es NPU (NPX6) mediante NPX_Toolkit.
- GPU de consumo: no se documenta soporte ni rendimiento en RTX 4090 u otras GPU de consumo; solo se confirma ejecución NPU.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (llama-cli, llama-server compatible con OpenAI, llama-bench, llama-mtmd-cli para multimodal), obtenido del portal seguro de Renesas (login myRenesas). Al ser GGUF, en principio otros runtimes de llama.cpp podrían cargarlo, pero no hay validación documentada fuera de NPX_Toolkit.
- Latencia y throughput: prefill 238–267 tok/s y decode 4,64–6,82 tok/s en NPX6 (batch 1); no hay datos de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen2.5-VL-7B-Instruct-GGUF (W8A8) | 7,6 B | no disponible | 6,82 tok/s decode, KL 0,015 | Apache 2.0 | GGUF en HF, SDK por portal de Renesas |
| ggml-org/Qwen2.5-VL-7B-Instruct-GGUF (FP16/mmproj) | 7,6 B | no disponible | no medido en la ficha | Apache 2.0 | público en HF (commit 508edd0) |
| Qwen/Qwen2.5-VL-7B-Instruct (original) | 7,6 B | no disponible | no disponible en la ficha | Apache 2.0 | público en HF |

La model card menciona el Renesas AI Dashboard como comparador de otros modelos ejecutados en la misma plataforma, pero no incluye sus cifras. Para benchmarks de calidad frente a otros VLM (LLaVA, InternVL, etc.) no hay datos disponibles.

## Limitaciones y advertencias

- El repo no documenta idiomas soportados, contexto máximo, sesgos ni alineación del modelo base; por tanto no se puede evaluar el riesgo de alucinación ni el comportamiento multilingüe a partir de esta ficha.
- La cuantización W8A8 introduce pérdida: KL de 0,015 frente a 9,8e-05 en FP16 y coincidencia de token top-1 del 94,1 % frente al 99,3 %, lo que se traduce en respuestas menos estables.
- Las métricas se han tomado con batch 1 y un único NPX6; no hay datos de concurrencia ni de cargas de producción.
- El SDK NPX_Toolkit 1.0-rc5 no es de descarga pública libre: requiere login myRenesas y el portal seguro Gen5 R-Car X5x SW AI, y está probado específicamente en R-Car X5H con xOS v4.32.
- Requiere cargar el driver de la NPU en la placa; sin él, `--list-devices` no mostrará NPX.
- Se exige `NPX_MEMORY_MB=18432` en los ejemplos, una asignación de memoria considerable para un SoC embebido.
- Los ficheros de referencia del modelo base no están en este repositorio sino en ggml-org en un commit concreto (508edd0); es necesario descargarlos aparte y verificar los SHA-256.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones del modelo base.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni de tareas de visión; no debe asumirse el rendimiento del Qwen2.5-VL-7B-Instruct original sin validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen2.5-VL-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- GGUF FP16 y mmproj de referencia: https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF (commit 508edd0afaa66bb9e9f40587acc2184f02daf1f6)
- NPX_Toolkit: https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guía de inicio del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de descarga del SDK (requiere login): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Fichero W8A8: https://huggingface.co/Renesas/Qwen2.5-VL-7B-Instruct-GGUF/blob/3137d847ac624db8a64ee21624f1366cdd79e831/w8a8/Qwen2.5-VL-7B-Instruct-Q8_0-rowscale.gguf
