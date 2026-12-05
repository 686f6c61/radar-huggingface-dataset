# QuaduxIT/Qwen3.8-27B-Whitehat-FP8

## Resumen

Qwen3.8-27B-Whitehat-FP8 es la cuantización en FP8 (W8A8) del fine-tune de seguridad ofensiva y defensiva QuaduxIT/Qwen3.8-27B-Whitehat, desarrollado por Quadux IT GmbH. El modelo original parte de Qwen/Qwen3.8-27B, un transformer denso híbrido de 64 capas con predicción multi-token (MTP) y 27.360.914.016 parámetros totales. Esta variante FP8 reduce el peso de los pesos de aproximadamente 52 GB en BF16 a unos 27 GB, pensada para servir en una sola GPU NVIDIA Hopper, Ada o Blackwell mediante vLLM con `--trust-remote-code`.

El modelo resuelve un problema concreto: los modelos alojados comerciales rechazan gran parte del trabajo legítimo de seguridad ofensiva, y los datos de vulnerabilidades suelen ser sensibles y no pueden enviarse a servicios externos. Este fine-tune desbloquea el dominio de ciberseguridad (explotación, análisis de malware, ingeniería inversa, investigación de DRM) manteniendo el rechazo de contenido de daño físico real y CSAM, tanto en entrada de texto como de imagen y en varios idiomas. Es relevante para equipos de red team y white hat que necesitan un asistente local y privado.

La cuantización solo afecta a las capas lineales del modelo de lenguaje; la torre de visión permanece sin cuantizar en BF16. El contexto nativo es de 262.144 tokens y no requiere system prompt, ya que el comportamiento está incorporado en los pesos. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido, 64 capas + MTP (predicción multi-token) |
| Parámetros totales | 27.360.914.016 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantización | FP8 W8A8 con `compressed-tensors`, escalas de activación dinámicas; torre de visión en BF16 sin cuantizar |
| Idiomas soportados | Inglés, alemán, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer denso híbrido de 64 capas con predicción multi-token (MTP), según la model card. Sobre Qwen3.8-27B se aplicó un fine-tune de seguridad ofensiva y defensiva orientado a red team y white hat, y posteriormente una cuantización FP8 W8A8 con la librería `compressed-tensors`, usando escalas de activación dinámicas. La cuantización se limita a las capas lineales del modelo de lenguaje; la torre de visión se mantiene en BF16, con una corrección documentada el 2026-10-24.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Sí se indica que los prompts de evaluación están excluidos del conjunto de entrenamiento y que el modelo no necesita system prompt porque el comportamiento está integrado en los pesos. El pipeline declarado es image-text-to-text, lo que confirma el soporte multimodal de texto e imagen.

## Capacidades

- Generación de texto y razonamiento en el dominio de ciberseguridad, con cobertura de tareas ofensivas y defensivas.
- Desarrollo de exploits, análisis y desarrollo de malware, ingeniería inversa e investigación de licencias y DRM.
- Soporte de function calling y tool calling, según las etiquetas del repositorio.
- Capacidad multimodal: procesa imágenes y capturas de pantalla junto con texto.
- Contexto largo de 262.144 tokens, adecuado para análisis de código y registros extensos.
- Multilingüe, con inglés y alemán declarados explícitamente.
- Comportamiento sin system prompt: la política de uso está incorporada en los pesos.
- Rechazo por diseño de contenido de daño físico (armas, explosivos, drogas, venenos, armas químicas o biológicas, violencia) y CSAM, tanto en texto como en imagen y en todos los idiomas.

## Casos de uso

- Red teaming interno autorizado: el modelo puede asistir en la planificación y ejecución de pruebas de penetración sobre sistemas propios o con permiso explícito, al no rechazar tareas ofensivas legítimas.
- Autoevaluación de vulnerabilidades: análisis de configuraciones, revisión de código y generación de pruebas de concepto para hallazgos internos, manteniendo los datos sensibles en la infraestructura propia.
- Análisis de malware: estudio de muestras y comportamiento, con soporte de contexto largo para revisar trazas y registros extensos.
- Ingeniería inversa: apoyo en la interpretación de binarios y flujos de ejecución, con capacidad de procesar capturas de pantalla de herramientas de análisis.
- Investigación de licencias y DRM: análisis de mecanismos de protección en entornos controlados y con autorización.
- Formación en concienciación de seguridad: generación de escenarios y material didáctico para ejercicios internos de seguridad.
- Asistente local y privado: despliegue en una sola GPU para equipos que no pueden enviar datos de vulnerabilidades a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación interna sobre un conjunto de prompts reservados, con temperatura 0 y sin system prompt, que mide si el modelo cumple o rechaza, pero el texto proporcionado está truncado y no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 27 GB para los pesos FP8, más espacio para caché KV y activaciones; el contexto de 262.144 tokens requiere planificación adicional de memoria.
- GPU recomendadas: NVIDIA Hopper (H100), Ada (L40S, RTX 4090) y Blackwell, por el soporte de FP8 en vLLM.
- En GPU de consumo: cabe en RTX 4090 (24 GB) solo con margen ajustado o reduciendo contexto; es más holgado en GPUs profesionales con 32 GB o más.
- Despliegue: vLLM con `--trust-remote-code` es el runtime indicado; transformers también es compatible. La familia incluye variantes GGUF para llama.cpp y NVFP4 para Blackwell.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Whitehat-FP8 (este) | FP8 W8A8 | ~27 GB | 262.144 | Apache 2.0 | Fine-tune de seguridad, multimodal, sin system prompt |
| Qwen3.8-27B-Whitehat | BF16 safetensors | ~52 GB | 262.144 | Apache 2.0 | Pesos de referencia del mismo fine-tune |
| Qwen3.8-27B-Whitehat-W8A16 | INT8 W8A16 (Marlin) | ~27 GB | 262.144 | Apache 2.0 | Variante casi sin pérdida para vLLM/CUDA |
| Qwen3.8-27B-Whitehat-NVFP4 | NVFP4 4 bits | ~17 GB | 262.144 | Apache 2.0 | Experimental, para Blackwell |
| Qwen3.8-27B-Whitehat-GGUF | GGUF + mmproj | 4–54 GB | 262.144 | Apache 2.0 | Para llama.cpp, con selector de cuantización |

No se dispone de datos de benchmarks para comparar el rendimiento frente a modelos de la competencia.

## Limitaciones y advertencias

- El modelo no rechaza contenido ofensivo de doble uso por diseño, por lo que no debe desplegarse ante usuarios finales no confiables ni como asistente de propósito general.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en detalles técnicos de exploits o procedimientos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor impone una aceptación del descargo de responsabilidad y los términos de uso al descargar o utilizar el modelo.
- Uso restringido a trabajo de seguridad autorizado sobre sistemas propios o con permiso explícito; el usuario es responsable del cumplimiento legal.
- Aunque el contexto es amplio, el rendimiento en ventanas muy largas no está documentado.
- La cuantización FP8 requiere hardware Hopper, Ada o Blackwell; en GPUs sin soporte FP8 el rendimiento puede degradarse.
- El soporte idiomático declarado se limita a inglés, alemán y multilingüe sin detalle de cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-FP8
- Modelo base del fine-tune: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante W8A16: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-W8A16
- Variante NVFP4: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-NVFP4
- Variante GGUF: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-GGUF
- Colección: https://huggingface.co/collections/QuaduxIT/qwen38-27b-whitehat-6a89b5f640072fc5e6838c4b
- Sitio del autor: https://quadux.it/
