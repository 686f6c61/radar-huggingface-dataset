# Xylolabs/Gemma-4-E2B-DX-M1

## Resumen

Gemma-4-E2B-DX-M1 es una cuantización INT8 en formato DXNN v9 del modelo multimodal google/gemma-4-E2B-it, empaquetada por Xylolabs para ejecutarse sobre las NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. No es un modelo nuevo, sino un artefacto de despliegue: redistribuye los grafos del decodificador de texto (334 grafos), del codificador de visión (114 grafos, 157 MiB) y del codificador de audio Conformer (123 grafos, 286 MiB) para que corran en la NPU, mientras que embeddings, normalizaciones, atención y muestreo permanecen en el host.

El modelo base es un transformer multimodal de la familia Gemma 4 con variante E2B (orientada a eficiencia) y ajuste instruccional, capaz de procesar entradas de imagen y texto. Este paquete resuelve un problema concreto de despliegue: llevar un VLM de tamaño pequeño a hardware de borde con aceleración NPU de bajo consumo, con una huella residente de 2,14 GiB en la tarjeta DX-M1.

Su relevancia es práctica para integradores de sistemas embebidos y edge AI que necesitan inferencia multimodal local sin GPU, con un rendimiento medido de 12,02 tok/s en decodificación y un TTFT de 483,2 ms para prefills de 128 tokens. El repositorio ocupa 8,9 GB y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + codificador de visión + codificador de audio Conformer), cuantizado a INT8 en formato DXNN v9 |
| Parametros totales | no disponible (la variante E2B del modelo base no publica el recuento exacto en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explícita; los ejemplos de uso emplean `--ctx 320` |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | DXNN v9 (grafos compilados para NPU DX-M1) + `pack/tokenizer.json`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo base: parte de google/gemma-4-E2B-it (commit `4adf15748de9`) y lo compila en grafos DXNN v9 para la NPU DEEPX DX-M1. La arquitectura subyacente es un transformer multimodal con tres componentes diferenciados: un decodificador de texto (334 grafos), un codificador de visión (114 grafos, 157 MiB) y un codificador de audio Conformer (123 grafos, 286 MiB). La partición de cómputo es híbrida: los grafos pesados se ejecutan en la NPU y las operaciones de embeddings, normalizaciones, atención y muestreo se quedan en el host.

La cuantización es INT8 y se valida frente a PyTorch FP32 con métricas de divergencia: KL de 0,07926 y top-1 del 89,41 % en WikiText-2 (4.088 filas), y KL de 0,03073 y top-1 del 93,33 % en un conjunto de 8 prompts de chat (270 filas). En una comprobación codiciosa de 33 elementos, el modelo acierta 30/33, igual que la referencia BF16. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que el paquete es una redistribución cuantizada y no documenta el proceso de entrenamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional en modo chat, con ajuste instruccional heredado del modelo base.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), mediante el codificador de visión empaquetado en `vision/`.
- Procesamiento de audio mediante el codificador Conformer empaquetado en `audio/`, con tokens de inserción dedicados (`--splice-token 258880` para visión y `258881` para audio).
- Inferencia multimodal con prefill por lotes y decodificación codiciosa sobre NPU.
- Ejecución en hardware de borde sin GPU, con runtime abierto `dx-open-runtime` sobre Linux (`/dev/dxrt0`).
- Soporte de cuantización INT8 con fidelidad medida frente a FP32 y BF16.
- No se documenta soporte de tool calling, function calling, agentes o modos de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente multimodal en dispositivos de borde: el paquete permite ejecutar un VLM completo (texto, imagen y audio) sobre una NPU DX-M1 con 2,14 GiB de memoria residente, adecuado para equipos embebidos sin GPU dedicada.
- Inspección visual en línea de producción: el codificador de visión procesa imágenes de 448x448 en 251 ms de tiempo NPU, lo que permite clasificación o descripción de piezas en cadenas de montaje con latencia acotada.
- Transcripción y comprensión de audio en local: el codificador Conformer se ejecuta en 42-125 ms de tiempo NPU, útil para asistentes de voz o análisis de llamadas en entornos con requisitos de privacidad.
- Chat de atención al cliente en kioscos o terminales: con 12,02 tok/s de decodificación y TTFT de 483,2 ms para 128 tokens, es viable para respuestas conversacionales de longitud moderada en terminales interactivas.
- Análisis documental con imágenes en dispositivos médicos o industriales: la combinación de entrada de imagen y texto permite extraer información de formularios o etiquetas sin enviar datos a la nube.
- Prototipado de pipelines VLM en hardware NPU: el runtime abierto y el formato DXNN permiten evaluar el rendimiento real de un VLM cuantizado antes de comprometerse con una plataforma de despliegue.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dx_open_vlm`:

| Metrica | Valor |
|---|---|
| Memoria residente DX-M1 | 2,14 GiB decodificación / 2,68 GiB con prefill `S = 16` |
| TTFT con prefill por lotes (128 tokens) | 483,2 ms |
| Velocidad de decodificación | 12,02 tok/s solo decodificación (11,93 tok/s con prefill) |
| WikiText-2 KL / top-1 vs FP32 (4.088 filas) | 0,07926 / 89,41 % |
| Chat de 8 prompts KL / top-1 vs FP32 (270 filas) | 0,03073 / 93,33 % |
| Comprobación codiciosa de 33 elementos | 30/33 (BF16: 30/33) |
| Codificador de visión (448x448, 114 grafos) | 251 ms NPU / 3,87-4,74 s wall (cos 0,997-0,998) |
| Codificador de audio (123 grafos) | 42-125 ms NPU / 164-474 ms wall (cos 0,977-0,992) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con PCIe Gen3 x4 y firmware 2.7.6; memoria residente de 2,14 GiB en decodificación y 2,68 GiB con prefill `S = 16`.
- No requiere GPU; el cómputo pesado se descarga a la NPU y las operaciones auxiliares (embeddings, normas, atención, muestreo) se ejecutan en CPU host.
- Host de referencia: Ryzen 5 9600X; el runtime requiere Linux con acceso a `/dev/dxrt0`.
- Despliegue mediante `dx_open_vlm` del proyecto `dx-open-runtime`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Descarga del paquete con `hf download Xylolabs/Gemma-4-E2B-DEEPX --local-dir gemma4-e2b-dxm1` (repositorio de 8,9 GB).
- Throughput medido: 12,02 tok/s en decodificación; TTFT de 483,2 ms para 128 tokens con prefill por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-DX-M1 (este paquete) | no disponible (variante E2B) | no disponible | 12,02 tok/s en DX-M1; 30/33 en comprobación codiciosa | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| google/gemma-4-E2B-it (modelo base) | no disponible (variante E2B) | no disponible | Referencia FP32/BF16 del paquete | Apache 2.0 | Hugging Face |
| Otras cuantizaciones INT8 de Gemma 4 E2B | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros fabricantes o con otros formatos de cuantización.

## Limitaciones y advertencias

- Es un artefacto de despliegue específico para NPU DEEPX DX-M1: no es ejecutable en GPU ni en CPU convencional sin el runtime `dx-open-runtime` y el hardware correspondiente.
- La cuantización INT8 introduce divergencia frente a FP32: top-1 del 89,41 % en WikiText-2 y del 93,33 % en chat, con KL de 0,07926 y 0,03073 respectivamente; en producción conviene validar la tarea concreta.
- La comprobación codiciosa de 33 elementos acierta 30/33, igual que BF16, pero la muestra es pequeña y no cubre todos los dominios.
- El contexto efectivo no está documentado; los ejemplos usan `--ctx 320`, por lo que no debe asumirse una ventana larga sin verificación.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos en la información disponible.
- La licencia Apache 2.0 se hereda del modelo base, pero el enlace de licencia apunta a los términos de Gemma 4 de Google; conviene revisar ambos documentos antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Gemma-4-E2B-DX-M1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks del paquete: BENCHMARKS.md (referenciado en la model card)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
