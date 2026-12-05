# rmaapk/NEXIS-4-Base-Model

## Resumen

NEXIS-4-Base-Model es un repositorio publicado por el usuario rmaapk que, pese a su nombre, no contiene un modelo de lenguaje entrenado desde cero, sino un conjunto de materiales del proyecto musical NEXIS-4 junto con una copia cuantizada del modelo Qwen2.5-0.5B-Instruct en formato GGUF (concretamente la variante Q2_K). El componente de texto se utiliza para planificación de letras, secciones de canción y composición, y es exclusivamente textual: no genera audio cantado.

El repositorio declara 630.167.424 parámetros en safetensors, cifra que no coincide con los aproximadamente 494 millones de parámetros del Qwen2.5-0.5B, por lo que probablemente corresponda a algún artefacto auxiliar o a los pesos empaquetados del proyecto. El tamaño total del repositorio es de 57,8 GB, muy superior al de un modelo de 0,5B, lo que sugiere que la mayor parte del espacio la ocupan datos del corpus vectorial y materiales del proyecto (voicebanks, planificación, etc.).

La relevancia de este repositorio es limitada para la comunidad de IA: no aporta un modelo nuevo ni innovaciones arquitectónicas, sino un caso de empaquetado de un modelo pequeño existente dentro de un proyecto creativo. Su interés práctico reside en el uso de un LLM compacto para tareas de planificación creativa y en la política de datos sintéticos para la construcción de voicebanks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 630.167.424 (safetensors declarados); el modelo base Qwen2.5-0.5B tiene ~494M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen2.5-0.5B-Instruct soporta 32.768 tokens en su version original) |
| Tipos de cuantizacion | Q2_K (GGUF); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | BSL 1.1 para materiales originales de RMAA; Apache-2.0 para el GGUF de Qwen |
| Formato de pesos | GGUF (qwen2.5-0.5b-instruct-q2_k.gguf); safetensors declarados en el repo |

## Arquitectura y entrenamiento

El componente de lenguaje es una copia cuantizada a Q2_K del modelo Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 494 millones de parámetros entrenado por Alibaba Qwen. No se ha realizado ningún entrenamiento adicional documentado sobre este modelo: el repositorio lo distribuye tal cual, únicamente en formato GGUF cuantizado a 2 bits. La model card no describe datasets de entrenamiento, procesos de RLHF/DPO ni innovaciones técnicas propias.

El resto del repositorio corresponde a materiales del proyecto NEXIS-4: un corpus vectorial almacenado en `vector/parquet`, políticas de voicebank y planificación de estructura de canciones. La política de voicebank establece que las cuatro identidades de cantante (SOLA, VEXA, LUMEN, KAIYA) deben construirse exclusivamente con datos sintéticos, sin grabaciones humanas ni presets de terceros. La estructura objetivo de canción es Intro → Verse 1 → Chorus 1 → Rap Verse → Chorus 2 → Verse 3 → Chorus 3 → Bridge → Outro, con guitarra excluida del arreglo por defecto.

## Capacidades

- Generación de texto para planificación de letras y secciones de canción.
- Planificación de composición musical (estructura, secciones, orden).
- Razonamiento básico y generación de texto conversacional heredados de Qwen2.5-0.5B-Instruct.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Generación de audio cantado: no soportada explícitamente; el modelo es solo texto.

## Casos de uso

- Planificación de letras de canciones: el modelo puede generar borradores de letras organizados por secciones (verso, estribillo, puente) siguiendo la estructura objetivo del proyecto, gracias a su naturaleza textual y a su tamaño reducido que permite iteración rápida.
- Composición de estructura musical: útil para generar esquemas de secciones y transiciones entre partes de una canción, integrándose en un pipeline creativo donde un humano revisa y ajusta.
- Generación de contenido para proyectos creativos pequeños: al ser un modelo de 0,5B cuantizado a Q2_K, puede ejecutarse en hardware muy modesto, lo que lo hace adecuado para prototipado local sin GPU dedicada.
- Asistencia en la documentación del proyecto: el modelo puede redactar descripciones de secciones, notas de producción o metadatos para el corpus vectorial.
- Clasificación y etiquetado de fragmentos del corpus: con su ventana de contexto (heredada de Qwen2.5) puede procesar fragmentos de texto y asignarles etiquetas de sección o temática.
- Experimentación educativa con cuantización extrema: sirve como ejemplo práctico de cómo un modelo de 0,5B se comporta en Q2_K, útil para estudiar la degradación de calidad en cuantizaciones agresivas.
- Prototipado de pipelines de generación musical asistida por texto: el modelo actúa como planificador textual dentro de un sistema mayor que incluye renderizado de voz y síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q2_K de un modelo de 0,5B ocupa aproximadamente 0,3-0,4 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en prácticamente todas, incluidas GTX 1050 o iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles; para un modelo de este tamaño en Q2_K se espera decodificación de decenas a cientos de tokens por segundo en CPU moderna, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NEXIS-4-Base-Model (Qwen2.5-0.5B Q2_K) | ~494M (630M declarados) | no disponible | BSL 1.1 + Apache-2.0 | GGUF | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~494M | 32.768 tokens | Apache-2.0 | safetensors, GGUF | Hugging Face, Ollama |
| SmolLM2-360M-Instruct | ~360M | 8.192 tokens | Apache-2.0 | safetensors, GGUF | Hugging Face |
| Llama-3.2-1B-Instruct | ~1.2B | 128.000 tokens | Llama 3.2 Community | safetensors, GGUF | Hugging Face |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento comparativo para NEXIS-4-Base-Model porque no publica benchmarks.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado por el autor: es una copia cuantizada de Qwen2.5-0.5B-Instruct, por lo que hereda todas sus limitaciones y sesgos.
- La cuantización Q2_K es extremadamente agresiva y degrada notablemente la calidad de generación frente a Q4_K_M o Q8_0; no se recomienda para producción.
- Riesgo elevado de alucinación y de incoherencias en textos largos debido al tamaño reducido del modelo y a la cuantización a 2 bits.
- La licencia BSL 1.1 cubre solo los materiales originales de RMAA; el GGUF de Qwen queda bajo Apache-2.0, lo que genera una mezcla de licencias que requiere revisión legal antes de uso comercial.
- No se documentan idiomas soportados ni evaluación multilingüe.
- El modelo es solo texto: no genera audio cantado ni voz, pese a la temática del proyecto.
- El tamaño del repositorio (57,8 GB) es desproporcionado para el modelo; la mayor parte corresponde a datos auxiliares que pueden no ser necesarios para usar el componente de texto.
- No hay información sobre el pipeline de inferencia ni sobre el proceso de construcción del corpus vectorial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rmaapk/NEXIS-4-Base-Model
- Corpus vectorial: https://huggingface.co/rmaapk/nexis4/tree/main/vector/parquet
- DOI oficial del corpus: https://doi.org/10.57967/hf/11502
- DOI del modelo: https://doi.org/10.57967/hf/11621
- Modelo base Qwen2.5-0.5B-Instruct-GGUF: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
