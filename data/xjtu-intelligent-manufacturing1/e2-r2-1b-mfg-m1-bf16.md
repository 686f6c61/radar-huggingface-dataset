# XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16

## Resumen

E2-R2-1B-MFG-M1-BF16 es un modelo de lenguaje de aproximadamente 996 millones de parámetros desarrollado por XJTU-Intelligent-Manufacturing1 (Universidad Jiaotong de Xi'an, grupo de fabricación inteligente). Se trata de un ajuste por edición de pesos del modelo base E2-R2-1B-Instruct-BF16, orientado a responder preguntas breves en chino sobre mecanizado, sujeción de piezas, inspección y tratamientos térmicos.

El modelo emplea la arquitectura qwen3_5 (etiqueta declarada por el autor, familia Qwen) en formato nativo BF16 con pesos en safetensors. Su interés radica en ser un fine-tuning vertical y ligero (menos de 1.000 millones de parámetros) especializado en dominio industrial, desplegable en GPU de consumo, con licencia Apache 2.0 que permite uso comercial, y con una versión GGUF cuantizada publicada en paralelo para inferencia en local.

Según la model card, las pruebas internas comparan M1 con el modelo original sobre el mismo conjunto de preguntas: en problemas de mecanizado habituales M1 sugiere con más frecuencia qué comprobar primero, pero pierde fiabilidad en configuraciones poco familiares, cálculos dimensionales y decisiones con múltiples restricciones simultáneas. El autor restringe expresamente el uso a aprendizaje y diagnóstico preliminar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5 (etiqueta del autor), multimodal imagen-texto a texto según los tags del Hub |
| Parámetros totales | 996.368.928 (aprox. 1.000 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 nativo (safetensors); el autor publica además una versión GGUF cuantizada en repositorio separado |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF en el repositorio cuantizado |

## Arquitectura y entrenamiento

La model card no documenta detalles de arquitectura ni de entrenamiento. Los metadatos indican que pertenece a la familia qwen3_5 y que el pipeline declarado es text-generation, aunque los tags del Hub incluyen también image-text-to-text. El modelo se obtiene mediante edición de pesos sobre E2-R2-1B-Instruct-BF16, es decir, un ajuste post-entrenamiento del modelo instructivo base, no un entrenamiento desde cero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la metodología (SFT, RLHF, DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. El autor documenta en el repositorio el proceso de modificación de pesos (archivo MODIFICATIONS.md) y los checksums de los ficheros (SHA256SUMS.txt), pero no los hiperparámetros ni los datos utilizados.

## Capacidades

- Generación de texto conversacional en chino, orientada a respuestas breves y directas.
- Conocimiento de dominio mecánico: mecanizado, sujeción de piezas, inspección, tratamientos térmicos (p. ej. temple y revenido) y diagnóstico inicial de problemas de proceso.
- Modo de razonamiento desactivable mediante la plantilla de chat (parámetro `enable_thinking=True/False`), lo que permite respuestas directas sin cadena de pensamiento visible.
- Soporte de plantilla de chat con roles de usuario y asistente (formato estándar de Transformers).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, uso de agentes, visión activa en este ajuste, audio o matemáticas avanzadas.

## Casos de uso

- Asistente de diagnóstico rápido en taller: ante síntomas como vibraciones en interiores de taladros profundos o marcas de mecanizado periódicas, el modelo propone qué comprobar primero (rigidez de la herramienta, voladizo, fijación), adecuado como primera línea de consulta antes de acudir al ingeniero.
- Formación técnica de operarios y aprendices: respuestas breves en chino a preguntas conceptuales sobre procesos, p. ej. por qué se aplica revenido tras el temple, útil como material de estudio o base de un chatbot de formación.
- Base para un RAG interno de documentación de planta: el modelo puede integrarse como generador encima de una base de documentos técnicos, aprovechando su especialización y su tamaño reducido para desplegarse junto al resto del stack.
- Evaluación como punto de partida de fine-tuning: con Apache 2.0 y ~1B de parámetros, sirve como cimiento para ajustar sobre los manuales y procesos propios de una empresa, sin coste de licencia.
- Prototipado de asistentes embebidos en local: su tamaño permite ejecutarlo en portátil o estación de trabajo con GPU de consumo, lo que lo hace adecuado para demos en entorno de planta sin conexión a servicios en la nube.
- Clasificación y enrutado previo de consultas técnicas: como modelo generativo pequeño y rápido puede usarse para resumir o reescribir preguntas de operarios antes de pasarlas a un sistema mayor o a un responsable.
- Revisión preliminar de checklists de proceso: respuestas cortas sobre parámetros y secuencias habituales, siempre con validación posterior por ingeniero cualificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona pruebas cualitativas internas que comparan M1 con el modelo original sobre el mismo conjunto de preguntas, sin métricas cuantitativas ni modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 2 GB para los pesos y aproximadamente 2,5-3 GB en total teniendo en cuenta offloading de activaciones y caché KV; en cuantización de 4 bits (GGUF) puede reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de BF16 (Ampere o posterior). Para servicio concurrente se recomienda A100, H100, L40S o RTX 6000 Ada; para uso individual basta una RTX 4090, RTX 3090 o incluso GPUs de gama media con BF16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4070/4080/4090 y portátiles con GPU moderna; también puede ejecutarse en CPU con la versión GGUF.
- Opciones de despliegue: Transformers (ejemplo de la model card con PyTorch 2.11 y Transformers 5.4.0, `attn_implementation="sdpa"`), llama.cpp/Ollama u otros runtimes compatibles con GGUF a partir del repositorio cuantizado. Compatible con endpoints del Hub (tag `endpoints_compatible`). No se documenta soporte específico de vLLM, TGI ni SGLang.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E2-R2-1B-MFG-M1-BF16 | ~1B | No disponible | Chino | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| E2-R2-1B-Instruct-BF16 (modelo base) | ~1B | No disponible | No disponible | Apache 2.0 (según repositorio base) | Hugging Face |
| Alternativas de ~1B en chino (p. ej. familia Qwen) | ~1B | No disponible en esta ficha | Multilingüe | Variables | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento de M1 con otras alternativas de la misma categoría; la única comparación documentada es cualitativa, contra su propio modelo base.

## Limitaciones y advertencias

- **Fiabilidad limitada:** el propio autor advierte de que M1 responde con menos fiabilidad ante configuraciones poco familiares, cálculos dimensionales y decisiones que combinan varias restricciones simultáneas.
- **Uso restringido por el autor:** destinado a aprendizaje y diagnóstico preliminar; antes de operar equipos o liberar piezas es obligatorio que un ingeniero cualificado verifique los cálculos y decisiones de proceso con los planos y especificaciones vigentes.
- **Idioma:** soporte declarado solo para chino (zh); no se garantiza calidad en castellano ni en otras lenguas.
- **Alucinaciones:** como modelo generativo pequeño y especializado, puede producir respuestas plausibles pero incorrectas sobre parámetros de proceso, cálculos o materiales; requiere validación humana en cualquier flujo industrial.
- **Sesgos:** no hay documentación sobre sesgos. Al estar entrenado para un dominio y un idioma concretos, está sesgado hacia vocabulario, terminología y normativas del entorno chino de fabricación.
- **Contexto:** la longitud de contexto no está publicada, lo que impide planificar aplicaciones que requieran ventanas largas.
- **Licencia:** Apache 2.0 permite uso comercial sin restricciones de licencia, pero la model card impone advertencias de responsabilidad profesional que conviene trasladar a la documentación del producto.
- **Metadatos poco detallados:** no se especifican datos de entrenamiento, versión exacta de arquitectura ni requisitos funcionales comprobados en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16
- Versión GGUF: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-GGUF
- Modelo base: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16
- Notas de versión (MODIFICATIONS.md): https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16/blob/main/MODIFICATIONS.md
- Checksums (SHA256SUMS.txt): https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16/blob/main/LICENSE
- Descarga directa de pesos BF16: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16/resolve/main/model.safetensors?download=true
