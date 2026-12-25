# virtuehearts/CETI-3B-Sovereign

## Resumen

CETI-3B-Sovereign es un modelo de lenguaje de 3.000 millones de parámetros especializado en código, publicado por el usuario virtuehearts bajo la marca darknet.ca Labs (Toronto, Canadá). Se trata de un merge de tres modelos derivados de Qwen2.5-Coder-3B-Instruct: la versión Instruct original, un fine-tune para traducción de lenguaje natural a shell (NL2SH) y un fine-tune destilado de razonamiento tipo Claude Opus. Sobre esa mezcla se añadió un delta LoRA propio entrenado para disciplina en el uso de herramientas (tool calling nativo con marcadores JSON) y se cuantizó a GGUF Q4_K_M.

El modelo resuelve un problema concreto: disponer de un agente de código local, sin nube ni telemetría, ejecutable en una GPU doméstica de 6 GB o incluso en CPU. Es relevante ahora porque el ecosistema de modelos "soberanos" (pesos abiertos, verificables por hash y ejecutables offline) está ganando tracción entre desarrolladores que no quieren depender de APIs cerradas para tareas de programación y automatización.

Arquitectura transformer decoder-only de la familia Qwen2.5, con contexto nativo de 32.768 tokens (el autor documenta ejecuciones a 8.192 tokens), licencia no comercial heredada de Qwen Research, y un único archivo GGUF de 2,10 GB con SHA-256 publicado. El autor no reclama métricas de benchmark del merge: solo el 15/20 del LoRA ingrediente y un smoke test 4/4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en la familia base; el autor documenta ejecución a 8.192 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada) |
| Idiomas soportados | inglés (tag `language: en`) |
| Licencia | Qwen Research License (no comercial); el resto de ingredientes: MIT, Apache-2.0 según su editor |
| Formato de pesos | GGUF (`CETI-3B-Sovereign-Q4_K_M.gguf`, 2.104.941.120 bytes) |

## Arquitectura y entrenamiento

El modelo es un merge TIES (trim density 0.5, sign-elect, disjoint mean, lambda 1.0) construido sobre Qwen/Qwen2.5-Coder-3B-Instruct. Los dos vectores de tarea relativa a la base son westenfelder/Qwen2.5-Coder-3B-Instruct-NL2SH (traducción de lenguaje natural a shell, coeficiente 0.5) y ryzdfm/qwen2.5-coder-3b-claude_opus_4.6-distilled (coder destilado con razonamiento, coeficiente 0.5). Sobre la mezcla se añadió al 100 % el delta de un LoRA propio (CETI tool-calling LoRA run-3, alpha/r = 2) entrenado para imponer disciplina en tool calling con marcadores JSON nativos. Por último, se injertaron en la matriz de embeddings las filas de los marcadores de tool call entrenados (token ids 151657 y 151658). El resultado se convirtió a GGUF f16 y se cuantizó a Q4_K_M con llama.cpp.

Los coeficientes se fijaron a priori, antes de medir el modelo resultante, y el autor publica la receta completa para reproducir los pesos a partir de los ingredientes públicos más su LoRA. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO posteriores al merge: los datos de preentrenamiento y alineamiento de la base Qwen2.5-Coder-3B-Instruct no están documentados en la ficha proporcionada. La innovación destacable del proyecto no es algorítmica, sino de proceso: merge determinista, hash verificable y despliegue estrictamente local.

## Capacidades

- Generación de código y asistencia de programación en inglés, heredada de Qwen2.5-Coder-3B-Instruct.
- Traducción de lenguaje natural a comandos de shell y utilidades de línea de comandos, aportada por el fine-tune NL2SH.
- Razonamiento y planificación de pasos, aportados por el fine-tune destilado de opus.
- Tool calling / function calling nativo con marcadores JSON; el smoke test documenta una llamada parseada por llama-server (`read_file` con `{"path": "config.py"}`).
- Uso como agente local de un solo turno o multi-turno con gestión externa de estado.
- Modo de conversación en chat (plantilla Qwen con `--jinja`) y disciplina de parada limpia en preguntas de código corrientes.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente de código offline: un desarrollador ejecuta el modelo con llama-server en su portátil con GPU de 6 GB para autocompletar, revisar y explicar código sin enviar el repositorio a un proveedor externo.
- Automatización de shell en máquina local: gracias al fine-tune NL2SH, el modelo convierte peticiones en lenguaje natural en comandos de bash, útiles para scripting doméstico o tareas de administración en entornos sin nube.
- Agente local con tool calling: el modelo emite llamadas JSON nativas que un orquestador (el propio proyecto CETI) ejecuta sobre archivos y procesos locales, con lecturas tipo `read_file` ya validadas en el smoke test.
- Integración en pipelines de CI/CD autoalojados: el GGUF puede servirse en un runner con CPU o GPU pequeña para etiquetado de diffs, resúmenes de commits o generación de pruebas, sin coste de API.
- Prototipado de razonamiento paso a paso: el fine-tune destilado de razonamiento permite usar el modelo para descomponer tareas de programación en subtareas, con contexto de hasta 8.192 tokens en la configuración documentada.
- Educación y experimentación en modelos soberanos: el hash SHA-256 publicado y la receta reproducible lo convierten en un objeto de estudio para investigadores interesados en merges TIES y verificación de procedencia de pesos.
- Entornos aislados y regulados: en laboratorios con air-gap o con requisitos de no telemetría, el modelo se descarga una vez, se verifica por hash y se ejecuta indefinidamente sin red.

## Benchmarks y rendimiento

El autor no ha publicado mediciones del merge. Los únicos números disponibles son:

| Prueba | Resultado | Ámbito |
|---|---|---|
| LoRA run-3 sobre base, suite tool calling 20 tareas | 15/20, cero fallos de parseo | Ingrediente, no el merge |
| Smoke test de release (llama.cpp, ctx 4096, temp 0) | 4/4 PASS (carga, chat, tool call, parada limpia) | Merge, 2026-12-25 |
| Benchmarks estándar (MMLU, HumanEval, GSM8K…) | no disponible | — |

El autor indica explícitamente que la medición del merge está pendiente y que no reclamará puntuación hasta disponer del recibo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB en Q4_K_M (archivo de 2,10 GB más overhead de contexto KV para 8.192 tokens).
- Cabe holgadamente en GPU de consumo: RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070, RTX 4090; el autor cita "una GPU de 6 GB clase RTX" como mínimo.
- Ejecución en CPU viable con llama.cpp, con throughput dependiente del número de núcleos y del ancho de banda de memoria (no publicado).
- Despliegue: llama.cpp (`llama-cli`, `llama-server --jinja`); también es compatible con cualquier runtime GGUF estándar (Ollama, LM Studio, text-generation-webui), aunque el autor solo documenta llama.cpp.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.
- Contexto de ejecución documentado: 8.192 tokens, aunque la arquitectura base soporta hasta 32.768.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CETI-3B-Sovereign (este) | 3B | 32.768 nativos; 8.192 documentados | Qwen Research (no comercial) | Merge TIES con tool calling nativo; GGUF Q4_K_M |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | 32.768 | Qwen Research (no comercial) | Base directa del merge; sin tool markers integrados del autor |
| westenfelder/Qwen2.5-Coder-3B-Instruct-NL2SH | 3B | 32.768 | MIT | Fine-tune especializado en NL→shell; roza un solo dominio |
| ryzdfm/qwen2.5-coder-3b-claude_opus_4.6-distilled | 3B | no disponible | Apache-2.0 según su editor | Fine-tune destilado; no comparable en tool calling nativo |

No hay comparación de rendimiento numérica frente a otros modelos porque el merge no tiene mediciones publicadas.

## Limitaciones y advertencias

- Licencia no comercial: la Qwen Research License impide el uso comercial sin acuerdo con Alibaba Cloud; cualquier producto que use estos pesos requiere licencia adicional.
- El autor no ha medido el merge frente a la base: no hay evidencia publicada de que el merge supere a Qwen2.5-Coder-3B-Instruct en ninguna tarea; los 15/20 son del ingrediente LoRA, no del modelo final.
- Riesgo de alucinación y de comandos destructivos: al generar shell, un comando mal construido puede ejecutar operaciones peligrosas; se recomienda sandbox y confirmación humana en producción.
- Idioma único: el modelo solo está etiquetado para inglés, por lo que prompts y respuestas en castellano pueden degradarse.
- Tamaño reducido: 3B limita la profundidad de razonamiento frente a modelos de 7B-70B en refactorizaciones complejas o repositorios grandes.
- Proyecto experimental: 0 descargas y 0 likes en Hugging Face en el momento del análisis, autor único, sin proceso de QA externo ni releases estables.
- Huella del merge: al combinar tres derivados con herramientas nativas injertadas en embeddings, no existe documentación sobre cómo afecta a la degradación de capacidades generales de la base; conviene validar en la propia carga de trabajo.
- Sin garantías de reproducibilidad de terceros aún: la receta está publicada pero no se reportan reproducciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/virtuehearts/CETI-3B-Sovereign
- Licencia: https://huggingface.co/virtuehearts/CETI-3B-Sovereign/blob/main/LICENSE
- Base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Ingrediente NL2SH: https://huggingface.co/westenfelder/Qwen2.5-Coder-3B-Instruct-NL2SH
- Ingrediente destilado de razonamiento: https://huggingface.co/ryzdfm/qwen2.5-coder-3b-claude_opus_4.6-distilled
- Código del proyecto: https://github.com/virtuehearts/ceti-node
- Sitio del proyecto: https://darknet.ca
- Producto CETI: https://ceti.darknet.ca
