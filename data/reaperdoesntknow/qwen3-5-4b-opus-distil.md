# reaperdoesntknow/Qwen3.5-4B-Opus-Distil

## Resumen

Qwen3.5-4B-Opus-Distil es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base Qwen3.5-4B, destilado a partir de un modelo de referencia no especificado en la información disponible (el sufijo "Opus-Distil" sugiere una destilación orientada a reproducir el comportamiento de un modelo mayor, pero el autor no detalla la fuente de destilación). El modelo se distribuye exclusivamente en formato GGUF, empaquetado con la herramienta Unsloth, y está etiquetado como vision-language-model, lo que indica capacidades multimodales de imagen y texto.

El modelo resulta relevante para desarrolladores que necesitan un modelo pequeño, ejecutable en hardware de consumo mediante llama.cpp, con soporte multimodal y compatibilidad con endpoints. Su tamaño de 4,2 mil millones de parámetros y su empaquetado en cuantización Q4_K_M lo sitúan en el rango de modelos que caben en GPU de consumo con 8-12 GB de VRAM. La información publicada por el autor es, sin embargo, muy escasa: no se detallan la licencia, los idiomas soportados, la longitud de contexto ni los datos de entrenamiento, lo que limita la evaluación rigurosa antes de un despliegue en producción.

La ficha que sigue recoge únicamente los datos verificables a partir de la información disponible y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y BF16 (mmproj) en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Vision | si (etiqueta vision-language-model, archivo BF16-mmproj) |
| Herramienta de conversion | Unsloth |
| Tamano del repositorio | 3,4 GB |
| Descargas | 2995 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base Qwen3.5-4B, una arquitectura transformer decoder-only de aproximadamente 4,2 mil millones de parámetros. La información disponible no especifica si emplea atención lineal, decodificación especulativa ni otras innovaciones de eficiencia. El autor indica que el ajuste fino y la conversión a GGUF se realizaron con Unsloth, herramienta que optimiza el entrenamiento y la cuantización de modelos de lenguaje.

El nombre "Opus-Distil" sugiere un proceso de destilación de conocimiento desde un modelo mayor (posiblemente un modelo tipo Opus de otro proveedor), pero el autor no documenta la fuente de destilación, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla el proceso de alineación multimodal ni cómo se integró el proyector visual (mmproj) en el pipeline de llama.cpp. Toda esta información debe considerarse no disponible y, por tanto, no verificable.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta conversational).
- Procesamiento multimodal de imagen y texto, con soporte para llama-mtmd-cli y el archivo BF16-mmproj.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite su despliegue tras una API compatible con OpenAI.
- Ejecución mediante llama.cpp, incluyendo llama-cli y llama-mtmd-cli con flag --jinja para plantillas de chat.
- Capacidades de razonamiento, código y matemáticas: no documentadas explícitamente por el autor; no disponible.
- Soporte de tool calling / function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no documentado; no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp en una estación de trabajo o portátil con GPU de consumo, gestionando conversaciones multi-turno en local sin depender de la nube. Su tamaño de 4,2 mil millones de parámetros y la cuantización Q4_K_M lo hacen viable en 8-12 GB de VRAM.
- Análisis de imágenes en local: gracias al proyector multimodal (mmproj) y a llama-mtmd-cli, puede describir imágenes, responder preguntas sobre capturas de pantalla o extraer información de documentos escaneados sin enviar datos a servicios externos.
- Prototipado rápido de aplicaciones con endpoints: al estar etiquetado como endpoints_compatible, puede integrarse tras una API compatible con OpenAI para probar flujos de chat y visión antes de migrar a un modelo mayor.
- Educación y experimentación: su reducido tamaño permite a estudiantes e investigadores ejecutar y modificar el modelo en hardware asequible, sirviendo como banco de pruebas para técnicas de destilación y ajuste fino con Unsloth.
- Automatización de tareas de oficina con imágenes: extracción de texto de facturas, tickets o formularios mediante el pipeline multimodal, con la ventaja de que los datos permanecen en la máquina local.
- Evaluación de modelos destilados: útil para comparar el comportamiento de un modelo pequeño destilado frente a su base Qwen3.5-4B en tareas de conversación y visión, siempre que se validen previamente sus limitaciones.
- Despliegue en dispositivos con recursos limitados: la cuantización Q4_K_M y el formato GGUF permiten ejecutarlo en equipos con GPU modesta o incluso en CPU, aunque con latencia mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación multimodal, ni comparaciones con el modelo base Qwen3.5-4B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con cuantización Q4_K_M (el archivo Q4_K_M del repositorio, junto con el proyector mmproj, ocupa en torno a 3,4 GB en total). En BF16 el modelo completo requeriría del orden de 8-9 GB, aunque el repositorio solo incluye BF16 para el proyector visual.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor throughput. Cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar la versión Q4_K_M.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), Ollama (previa importación del GGUF), y servidores compatibles con endpoints. vLLM y TGI no están documentados para este formato GGUF en la información disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Opus-Distil | 4,2 B | no disponible | si | no disponible | GGUF | Hugging Face |
| Qwen3.5-4B (base) | 4,2 B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen2.5-VL-3B | 3,75 B | 32 K (tipico en la familia Qwen2.5-VL) | si | Apache 2.0 (familia Qwen2.5) | safetensors, GGUF | Hugging Face |
| Llama 3.2 3B Instruct | 3,2 B | 128 K | no | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

Nota: los datos de los modelos comparativos corresponden a sus fichas públicas habituales; la información del modelo evaluado sobre contexto y licencia no está disponible, por lo que la comparación en esos campos es parcial.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor o verificar la licencia del modelo base Qwen3.5-4B antes de un despliegue en producción.
- Idiomas no documentados: se desconoce el soporte real de castellano y de otros idiomas; el ajuste fino podría haber degradado capacidades multilingües del base.
- Sin benchmarks: no hay evidencia publicada de rendimiento en razonamiento, código, matemáticas ni visión, lo que impide validar su calidad frente a alternativas.
- Riesgo de alucinación: como todo modelo de 4 B, es propenso a inventar información, especialmente en tareas de conocimiento factual y en descripciones de imágenes ambiguas.
- Contexto desconocido: no se ha publicado la longitud de contexto, lo que dificulta planificar conversaciones largas o documentos extensos.
- Procedencia de la destilación no documentada: el término "Opus-Distil" no va acompañado de detalles sobre el modelo profesor, lo que impide evaluar posibles sesgos heredados o restricciones de uso derivadas de los términos del modelo fuente.
- Repositorio con muy poca actividad (1 like): no hay comunidad que haya validado el modelo, ni issues resueltos, ni guías de uso más allá del README.
- Formato exclusivamente GGUF: no se ofrecen pesos en safetensors para el modelo ajustado (solo el recuento de parámetros), lo que limita el reentrenamiento o la conversión a otros formatos sin pasar por el GGUF.
- Fecha de creación futura (2026-07-03): la metadata del repositorio indica fechas no convencionales; conviene verificar la integridad y el origen de los archivos antes de confiar en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Opus-Distil
- Unsloth (herramienta de ajuste fino y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Documentación de llama.cpp para modelos multimodales (mtmd): https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
