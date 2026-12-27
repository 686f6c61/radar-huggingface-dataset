# PorsukR/P220X-ThaiOCR-9B

## Resumen

P220X-ThaiOCR-9B es un modelo vision-lenguaje de 9.653.104.368 parámetros (9B, pesos BF16) desarrollado por Porsuk Rungarunsrisuk como ajuste fino de Qwen/Qwen3.5-9B. Está especializado en OCR de documentos tailandeses: texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos. Convierte páginas en texto plano, Markdown o tablas HTML, y responde preguntas sobre el contenido del documento (información clave, clasificación, gráficos, diagramas) sin reglas por plantilla.

Su relevancia radica en que, según la evaluación publicada por el autor, prácticamente iguala a GPT-6.1 Sol en ThaiOCRBench (0,733 frente a 0,738) y supera a todos los demás modelos abiertos probados, incluidos Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2, con un tamaño de solo 9B. Frente al modelo anterior del mismo autor (P220-ThaiOCR-9B), reduce un 66 % los errores de carácter en manuscrito y un 61 % en texto impreso. La versión BF16 soporta 32.768 tokens de contexto según el comando de despliegue recomendado, y está distribuida con licencia Apache-2.0 en cinco variantes (BF16, FP8, W4A16, NVFP4 y GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basado en Qwen/Qwen3.5-9B (riftags: qwen3_5, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE; no disponible en la documentación) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | BF16; FP8; INT4 weight-only (W4A16); NVFP4; GGUF BF16, Q8_0, Q4_K_M, Q3_K_M y Q2_K |
| Idiomas soportados | Tailandés y inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF; variantes FP8, W4A16 y NVFP4 en formatos propios de vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (Apache-2.0), un modelo multimodal image-text-to-text de la familia Qwen 3.5, sobre el que se ha realizado un ajuste fino supervisado especializado en OCR tailandés. La receta de entrenamiento, denominada por el autor «Read -> Reject -> Reward», consta de un ajuste fino híbrido multietapa con LoRA en capas seleccionadas, un paso de Unlikelihood (UL) contra lecturas erróneas casi correctas (near-miss misreadings) y, finalmente, aprendizaje por refuerzo con GRPO, tras lo cual las actualizaciones se fusionan en los pesos finales.

El modelo se entrenó y evaluó con el modo de razonamiento desactivado (thinking off): la plantilla de chat incluida desactiva las etiquetas think por defecto. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento ni sobre la composición exacta del conjunto de datos. Las variantes cuantizadas se generaron a partir de los pesos BF16 priorizando la calidad de OCR en tailandés: los GGUF de 4, 3 y 2 bits usan un imatrix construido con texto OCR tailandés, W4A16 y NVFP4 se calibraron sobre el mismo texto, y FP8 y GGUF Q8_0 no requieren calibración.

## Capacidades

- Reconocimiento de texto manuscrito e impreso en tailandés, con conversión a texto plano, Markdown o tablas HTML.
- Comprensión de documentos: formularios, recibos, PDF gubernamentales, escaneos, tablas y gráficos.
- Preguntas y respuestas sobre documentos: extracción de información clave, clasificación y descripción de diagramas.
- Procesamiento sin reglas por plantilla: funciona con indicaciones en lenguaje natural.
- Razonamiento multimodal conversacional en tailandés e inglés (pipeline image-text-to-text).
- Modo de razonamiento (etiquetas think) desactivado por defecto en la plantilla de chat incluida.
- Soporte de despliegue compatible con la API de OpenAI (vLLM) y con llama.cpp/Ollama mediante GGUF.
- Soporte de tool calling y de flujos agénticos: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de documentos administrativos tailandeses: el modelo convierte escaneos y PDF gubernamentales en texto o Markdown estructurado, aprovechando que está entrenado específicamente para esta tipología documental y evita reglas manuales por plantilla.
- Extracción de datos de recibos y facturas para contabilidad: dados sus resultados de CER en textos impresos (0,28 % en BF16 según el autor), es adecuado para pipelines de extracción de campos con precisión a nivel de carácter.
- Reconocimiento de manuscrito en formularios y actas: su ventaja declarada es un 66 % menos de errores de carácter en manuscrito frente a la versión 9B anterior, con CER del 5,73 % en BF16 (frente a 9,76 % de GPT-6.1 Sol), lo que reduce la revisión manual en formularios rellenados a mano.
- Clasificación y enrutamiento de documentos: mediante preguntas en lenguaje natural («¿de qué tipo es este documento?», «¿cuál es la fecha de emisión?»), se puede integrar en sistemas de gestión documental para enrutar páginas sin plantillas específicas.
- Conversión de tablas a formato estructurado: genera tablas Markdown o HTML a partir de páginas escaneadas, útil para alimentar bases de datos o hojas de cálculo desde informes y extractos.
- Despliegue en infraestructura mixta: con variantes GGUF (Q4_K_M de 6,7 GB) se puede ejecutar en CPU, Mac u Ollama para lotes en local, mientras que FP8, W4A16 o NVFP4 se destinan a servidores con GPU NVIDIA para volúmenes mayores.
- Asistencia en la revisión de contratos en tailandés: preguntas sobre cláusulas concretas en documentos de contexto largo, usando la ventana de 32.768 tokens para páginas completas o múltiples páginas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (sin verificación independiente).

| Benchmark | Métrica | P220X-ThaiOCR-9B | GPT-6.1 Sol |
|---|---|---|---|
| ThaiOCRBench (13 tareas, 2.808 ítems) | Puntuación media | 0,733 | 0,738 |
| Manuscrito | CER | 5,73 % | 9,76 % |
| Texto impreso | CER | 0,28 % | 0,31 % |
| Manuscrito, GGUF Q4_K_M | CER | 6,13 % | 9,76 % |
| Texto impreso, GGUF Q4_K_M | CER | 0,33 % | 0,31 % |

Según la model card, el modelo obtiene la mejor puntuación en ThaiOCRBench entre los modelos abiertos probados (incluidos Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2) y puntúa por encima de GPT-6.1 Sol en 4 de las 5 tareas de transcripción y con menor CER en los 6 conjuntos de prueba de CER. También declara respecto a P220-ThaiOCR-9B: 66 % menos errores de carácter en manuscrito, 61 % menos en texto impreso y 61 % menos en el conjunto openthaigpt, con un 5 % más de media en ThaiOCRBench.

Condiciones de evaluación declaradas: todos los modelos abiertos se ejecutaron en el mismo hardware y con el mismo código de puntuación; GPT-6.1 Sol y GPT-6 Luna se invocaron por API con las mismas imágenes y prompts; GPT-6.1 Sol se ejecutó con razonamiento bajo (low) y el resto con razonamiento desactivado; en ThaiOCRBench, 15 de los 2.808 ítems fueron filtrados por la API de Luna y puntúan 0. Para CER, los conjuntos de imágenes de texto (ocr_th, iapp, openthaigpt) usan el prompt OCR plano, y las páginas PDF usan un prompt de página a JSON. Typhoon OCR 7B y Typhoon OCR 2 2B se evaluaron con sus prompts oficiales y ajustes propios.

No se han publicado en la información disponible resultados individuales por tarea de ThaiOCRBench, ni MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 19,3 GB de pesos (tamaño del repositorio), por lo que necesita del orden de 20-24 GB de VRAM más el espacio para activaciones y KV cache; W4A16 y NVFP4 reducen los pesos a aproximadamente la cuarta parte (unos 5 GB); GGUF Q4_K_M ocupa 6,7 GB.
- GPU recomendadas:
  - NVIDIA Blackwell: variante NVFP4.
  - NVIDIA Ada / Hopper (p. ej., RTX 4090, L40S, H100): variante FP8.
  - NVIDIA Ampere (p. ej., A100, A6000): variante W4A16.
  - CPU, Mac u Ollama: GGUF Q4_K_M (Q3_K_M o Q2_K para menos memoria).
- GPU de consumo: la versión BF16 completa no cabe en GPU consumer de 16 GB; Q4_K_M (6,7 GB) o Q3_K_M/Q2_K sí caben en tarjetas de 8 GB o superiores, así como en CPU y Apple Silicon.
- Opciones de despliegue: vLLM (en el ejemplo: `vllm serve PorsukR/P220X-ThaiOCR-9B --max-model-len 32768`), transformers, llama.cpp y Ollama mediante GGUF; la API de vLLM es compatible con OpenAI.
- Versiones probadas: vLLM 0.33.0 y transformers 5.17.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | ThaiOCRBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P220X-ThaiOCR-9B | 9B | Abierto (pesos) | 0,733 | Apache-2.0 | Hugging Face, 5 variantes cuantizadas |
| GPT-6.1 Sol | No disponible | Cerrado (API) | 0,738 | Propietaria | API |
| Qwen3.6-35B-A3B | 35B (MoE, A3B según nombre) | Abierto | Por debajo de P220X según el autor; cifra no disponible | No disponible | Hugging Face |
| OpenThai 2.0 27B | 27B | Abierto | Por debajo de P220X según el autor; cifra no disponible | No disponible | Hugging Face |
| Typhoon OCR 2 | 2B | Abierto | Por debajo de P220X según el autor; cifra no disponible | No disponible | Hugging Face |
| P220-ThaiOCR-9B | 9B | Abierto | Media 5 % inferior a P220X según el autor | Apache-2.0 | Hugging Face |

Nota: las puntuaciones de los modelos abiertos comparados no figuran en la información proporcionada; solo se declara que P220X queda por encima de todos ellos.

## Limitaciones y advertencias

- Idiomas: solo tailandés e inglés; no se declara soporte para otros idiomas.
- Modo de razonamiento: el modelo se entrenó y evaluó con las etiquetas think desactivadas; no hay evidencia de funcionamiento correcto con razonamiento activado.
- Alucinación: como todo modelo generativo aplicado a OCR, puede añadir o resumir texto no presente; el autor recomienda un prompt explícito que prohíbe resumir, omitir o explicar.
- Sesgos: no se ha publicado información sobre sesgos del modelo ni sobre la composición del dataset de entrenamiento.
- Benchmark: los resultados de ThaiOCRBench proceden de la evaluación del propio autor, con 15 de 2.808 ítems anulados en el modelo comparado por filtrado de la API; no hay verificación independiente.
- Licencia: Apache-2.0, permite uso comercial; conviene verificar las obligaciones de atribución del modelo base Qwen/Qwen3.5-9B.
- Dependencias de versión: el ejemplo probado usa vLLM 0.33.0 y transformers 5.17.0; versiones anteriores pueden no soportar la arquitectura qwen3_5.
- Despliegue FP8/W4A16/NVFP4: requieren GPU NVIDIA de generación compatible; NVFP4 está limitado a Blackwell.
- Adopción: el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe aún validación de la comunidad.
- Dato de contexto: los 32.768 tokens provienen del comando de despliegue de la model card, no de una especificación oficial del modelo base en la información disponible.

## Enlaces

- [Hugging Face: PorsukR/P220X-ThaiOCR-9B](https://huggingface.co/PorsukR/P220X-ThaiOCR-9B)
- [Modelo base: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Variante FP8](https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-FP8)
- [Variante W4A16](https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-W4A16)
- [Variante NVFP4](https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-NVFP4)
- [Variante GGUF](https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-GGUF)
- [Dataset ThaiOCRBench](https://huggingface.co/datasets/typhoon-ai/ThaiOCRBench)
