# sigmanih/Qwen3-0.6B-GGUF-Q4_K_S

## Resumen

Qwen3-0.6B-GGUF-Q4_K_S es una cuantización en formato GGUF (tipo Q4_K_S) del modelo Qwen3-0.6B, publicada por el usuario sigmanih a través de su herramienta Sigma Studio. Se trata de una conversión de pesos orientada a inferencia local eficiente, no de un modelo entrenado desde cero: el autor declara como modelo base `sigmanih/Qwen-Qwen3-0.6B`, que a su vez deriva de la familia Qwen3 de Alibaba. El repositorio ocupa 0,5 GB y contiene pesos de aproximadamente 751 millones de parámetros totales según los safetensors del modelo de referencia.

El interés práctico de esta ficha es acotado: es una cuantización de un modelo pequeño (0,6B) pensada para ejecución en CPU, dispositivos de borde y GPUs de gama baja con 6-8 GB de VRAM. La model card reporta una ventana de contexto de 40.960 tokens, 28 capas transformer y una dimensión oculta de 1024, datos coherentes con la arquitectura Qwen3 pequeña. La licencia declarada es "other", con una insignia Apache-2.0 en el README que no coincide con el campo de licencia del repositorio, lo que introduce ambigüedad legal para uso comercial.

La relevancia de esta publicación es limitada: 54 descargas y 1 like en el momento de la consulta, y un conjunto de benchmarks propio (Sigma Studio Training Lab) con solo 100 preguntas evaluadas y resultados mixtos (39% global). No sustituye a la model card oficial de Qwen3-0.6B para decisiones de producción, pero sirve como ejemplo de cuantización Q4_K_S lista para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según campo `base_architecture: qwen3`) |
| Parametros totales | 751.632.384 (según safetensors del modelo base); el autor declara 0,6B activos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (según model card) |
| Tipos de cuantizacion | Q4_K_S (esta publicación); el formato GGUF admite otras variantes no incluidas en este repo |
| Idiomas soportados | en, it (declarados en la model card y en los tags) |
| Licencia | other (el README muestra insignia Apache-2.0, discrepancia no resuelta) |
| Formato de pesos | GGUF (Q4_K_S); el modelo base se distribuye en safetensors |
| Capas transformer | 28 |
| Dimension oculta | 1024 |
| Tamano en disco | 0,44 GB (repo de 0,5 GB) |
| VRAM estimada | ~1,9 GB con offload completo en GPU; ~1,7 GB en RAM para CPU/híbrido |
| Hardware recomendado | GPU con 6-8 GB de VRAM o 16 GB de RAM de sistema |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B: un transformer decoder-only con 28 capas y dimensión oculta de 1024, orientado a generación de texto autoregresiva. Esta publicación no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, fases de RLHF o DPO); la model card se limita a describir el proceso de cuantización y publicación mediante Sigma Studio y SigmaEngine. No se documenta ninguna innovación técnica propia más allá del pipeline de conversión a GGUF Q4_K_S.

El único detalle técnico diferencial que menciona el autor es la existencia de dos modos de ejecución: respuesta directa ("No-Thinking") y razonamiento paso a paso con cadena de pensamiento ("Deep Thinking CoT"), presumiblemente heredados del modelo base Qwen3 y activables mediante etiquetas think. La model card no especifica la plantilla de chat exacta ni los parámetros de muestreo recomendados más allá de temperatura 0,0 y semilla 42 para la evaluación.

## Capacidades

- Generación de texto conversacional multi-turno en inglés e italiano (idiomas declarados).
- Razonamiento de sentido común y científico a nivel básico, con resultados irregulares en las pruebas del autor.
- Generación de código Python, con soporte implícito de pass@1 en HumanEval y MBPP según los benchmarks reportados.
- Razonamiento matemático de nivel escolar (GSM8K) y competición (MATH), con resultados moderados.
- Modo de razonamiento con cadena de pensamiento activable mediante etiquetas think.
- Compatibilidad con llama.cpp y con el ecosistema GGUF (Ollama, LM Studio y derivados, aunque no se listan explícitamente).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni otras modalidades.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: con ~1,9 GB de VRAM o ~1,7 GB de RAM, el modelo cabe en Raspberry Pi de gama alta, mini-PC y móviles con suficiente memoria, permitiendo chat local sin conexión.
- Agentes de voz en tiempo real: la latencia baja del modo "No-Thinking" (sin tokens de razonamiento intermedios) y el tamaño reducido lo hacen apto para pipelines de ASR + LLM + TTS en entornos con presupuesto de cómputo ajustado.
- Clasificación y extracción de información ligera: resúmenes cortos, etiquetado de textos y respuestas a preguntas simples sobre documentos de hasta 40.960 tokens, siempre con validación posterior dado el riesgo de alucinación.
- Prototipado rápido de aplicaciones LLM: al ocupar 0,44 GB en disco y ejecutarse en llama.cpp con `-ngl 99`, sirve para iterar sobre prompts y plantillas de chat antes de migrar a modelos mayores.
- Generación de código asistida en entornos con GPU modesta: útil para autocompletado de funciones Python sencillas, aunque los resultados de HumanEval (43%) y MBPP (44%) desaconsejan su uso en producción sin revisión humana.
- Educación y demostraciones: ejemplo didáctico de cuantización Q4_K_S y de comparación entre modos de razonamiento directo y CoT en un modelo pequeño.
- Filtrado y preprocesado en pipelines de datos: tareas de etiquetado masivo donde el coste por token importa más que la precisión absoluta.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (Sigma Studio Training Lab, temperatura 0,0, semilla 42, 100 preguntas en total). No se han verificado de forma independiente.

| Benchmark | Aciertos / Total | Precision |
|---|---|---|
| ARC-Challenge | 3 / 9 | 33% |
| BIG-Bench Hard | 3 / 7 | 43% |
| GPQA | 0 / 9 | 0% |
| GSM8K | 7 / 9 | 78% |
| HellaSwag | 3 / 9 | 33% |
| HumanEval | 3 / 7 | 43% |
| MATH | 4 / 9 | 44% |
| MBPP | 4 / 9 | 44% |
| MMLU | 4 / 14 | 29% |
| MMLU-Pro | 0 / 9 | 0% |
| TruthfulQA | 8 / 9 | 89% |
| Total agregado | 39 / 100 | 39% |

Comparación de modos de ejecución según el autor:

| Modo | Precision | Preguntas superadas |
|---|---|---|
| No-Thinking (respuesta directa) | 43,9% | 25 / 57 |
| Deep Thinking (CoT) | 32,6% | 14 / 43 |

Throughput agregado medido en una NVIDIA GeForce RTX 5070 Ti (15,9 GB VRAM) durante la evaluación: 446,3 tok/s con varias peticiones en vuelo. El autor advierte explícitamente que no es una cifra de un solo stream ni extrapolable a otro hardware.

## Requisitos de hardware

- VRAM estimada: ~1,9 GB con offload completo en GPU; ~1,7 GB de RAM en modo CPU o híbrido.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 5070 Ti según la máquina de publicación); también A100 o H100, aunque sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna con 4 GB o más, y en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli -hf sigmanih/Qwen-Qwen3-0.6B-GGUF-Q4_K_S -ngl 99`), Sigma Studio (herramienta del autor), y por compatibilidad de formato GGUF, previsiblemente Ollama y LM Studio, aunque no se documentan explícitamente.
- Throughput: 446,3 tok/s agregados en RTX 5070 Ti con peticiones concurrentes según el autor; no hay datos de latencia por token ni de un solo stream.
- Almacenamiento: 0,44 GB en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-GGUF-Q4_K_S (esta ficha) | ~0,75B | 40.960 | other (README indica Apache-2.0) | GGUF Q4_K_S | Cuantización de terceros, benchmarks propios de 100 preguntas |
| Qwen3-0.6B (original, Alibaba) | ~0,75B | 40.960 | Apache-2.0 (según familia Qwen3) | safetensors | Modelo oficial, sin cuantizar, con model card completa |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 | Apache-2.0 | safetensors, GGUF | Alternativa de generación anterior, ampliamente soportada |
| Llama 3.2 1B Instruct | ~1,2B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Mayor tamaño y contexto, licencia con restricciones |

No se dispone de benchmarks independientes que permitan comparar el rendimiento de esta cuantización con las alternativas en igualdad de condiciones; los datos del autor no son directamente trasladables a otras evaluaciones.

## Limitaciones y advertencias

- Ambigüedad de licencia: el campo del repositorio indica "other" mientras el README muestra una insignia Apache-2.0. Antes de uso comercial debe verificarse la licencia del modelo base Qwen3-0.6B original y la del repositorio `sigmanih/Qwen-Qwen3-0.6B`.
- Modelo de terceros no oficial: no lo publica Alibaba ni el equipo de Qwen; la cuantización puede introducir degradaciones respecto al modelo original en safetensors.
- Riesgo de alucinación elevado: MMLU 29%, MMLU-Pro 0% y GPQA 0% en la evaluación del autor indican conocimiento factual y razonamiento avanzado muy limitados.
- Cobertura de idiomas restringida a inglés e italiano según la model card; el castellano no está declarado como soportado.
- Benchmarks poco fiables: 100 preguntas en total, varias suites con 7-9 ítems, sin intervalos de confianza ni evaluación independiente; el 89% en TruthfulQA con solo 9 preguntas no es estadísticamente significativo.
- El modo CoT empeora el resultado agregado (-11,3 puntos porcentuales) según el propio autor, lo que sugiere que el razonamiento extendido no está bien calibrado en este tamaño.
- No se documenta soporte de tool calling, agentes ni multimodalidad; no debe asumirse por herencia de la familia Qwen3.
- Throughput de 446,3 tok/s corresponde a concurrencia agregada en una RTX 5070 Ti; no debe citarse como velocidad de un solo usuario.
- Contexto de 40.960 tokens declarado por el autor: no verificado en esta publicación, y en modelos de 0,6B la calidad decae notablemente en ventanas largas.
- Fecha de creación del repositorio (2026-08-24) y actualización (2026-11-02) según los metadatos de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sigmanih/Qwen3-0.6B-GGUF-Q4_K_S
- Modelo base declarado: https://huggingface.co/sigmanih/Qwen-Qwen3-0.6B
- Repositorio Sigma Studio (herramienta del autor): https://github.com/Sigmanih/SigmaStudio
- Perfil del autor en Hugging Face: https://huggingface.co/sigmanih
- Licencia Apache-2.0 referenciada en el README: https://opensource.org/licenses/Apache-2.0
