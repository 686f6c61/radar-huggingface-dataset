# Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder

## Resumen

Muse-Glimmer-1.5-30B-Fable-Coder es un ajuste fino (fine-tune) del modelo base meta-models/Muse-Glimmer-1.5-30B, desarrollado por el usuario Rumiii y publicado en Hugging Face el 27 de diciembre de 2026. Se trata de un modelo multimodal de razonamiento orientado a agentes de programacion, entrenado especificamente para trabajo de ingenieria de software en Python dentro de flujos agenticos.

El modelo combina entrada de texto, imagen y video con salida de texto, y esta disenado para explorar repositorios, razonar sobre el problema y actuar mediante herramientas (tool calling nativo con definiciones compatibles con la API de OpenAI). Incorpora un esfuerzo de razonamiento ajustable por peticion (low, medium, high o xhigh) y devuelve el razonamiento separado de la respuesta final.

Su relevancia actual reside en que ofrece pesos abiertos bajo licencia Apache 2.0 con una arquitectura transformer causal densa de aproximadamente 29.6B parametros (incluido el codificador de vision) y una ventana de contexto de 1M+ tokens segun la especificacion del modelo base, lo que lo hace apto para tareas de agente sobre codebases grandes ejecutandose en infraestructura propia. El ajuste se realizo sobre el dataset nvidia/Open-SWE-Traces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (multimodal) |
| Parametros totales | Aproximadamente 29.6B (incluye el codificador de vision) |
| Parametros activos | No disponible (no es MoE segun la model card) |
| Longitud de contexto | 1M+ tokens (especificacion del modelo base) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

Datos adicionales: pipeline image-text-to-text, precision BF16, tamano del repositorio 61.7 GB, modelo base meta-models/Muse-Glimmer-1.5-30B, dataset de ajuste nvidia/Open-SWE-Traces, 120 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal denso con un codificador de percepcion que permite aceptar entradas multimodales (texto, imagen y video) y producir salida de texto. Con aproximadamente 29.6B parametros totales, incluido el codificador de vision, no es una arquitectura MoE: todos los parametros participan en cada inferencia. El contexto de 1M+ tokens proviene de la especificacion del modelo base meta-models/Muse-Glimmer-1.5-30B, no de una medicion independiente del fine-tune.

El entrenamiento del ajuste se realizo sobre el dataset nvidia/Open-SWE-Traces, orientado a trazas de ingenieria de software agentica. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. La innovacion principal del modelo es su formato propio de razonamiento y llamada a herramientas (parsers muse_glimmer), que separa el razonamiento de la respuesta final y permite ajustar el esfuerzo de razonamiento por peticion, junto con el soporte nativo de tool calling al estilo de OpenAI.

## Capacidades

- Exploracion de repositorios: lista archivos, busca codigo y lee las partes relevantes.
- Depuracion: rastrea un error hasta su causa probable.
- Edicion de codigo: propone y aplica cambios dirigidos a traves de las herramientas del usuario.
- Verificacion: ejecuta tests y reacciona a su salida.
- Trabajo multi-turno: sigue utilizando resultados de herramientas hasta completar la tarea.
- Razonamiento devuelto por separado de la respuesta final (etiquetas think).
- Tool calling nativo con definiciones de herramientas compatibles con la API de OpenAI.
- Esfuerzo de razonamiento ajustable por peticion: low, medium, high o xhigh.
- Entrada multimodal: texto, imagen y video; salida de texto.
- Capacidades multilingues: solo ingles segun la model card.
- Enfoque especifico en Python dentro de flujos agenticos de ingenieria de software.

## Casos de uso

- Correccion de bugs en proyectos Python: el modelo explora el repositorio con las herramientas de lectura, localiza la causa del fallo y propone un parche dirigido, verificandolo despues con la ejecucion de tests.
- Explicacion de codebases desconocidas: dado un repositorio nuevo, el agente lista archivos, busca simbolos y lee las secciones relevantes para responder preguntas sobre la arquitectura o el flujo de control.
- Escritura y ejecucion de tests: el modelo puede generar pruebas y ejecutarlas mediante una herramienta de shell, reaccionando a los resultados antes de cerrar la tarea.
- Asistente de programacion interactivo en IDE: integrado como backend de un asistente con herramientas de shell, lectura y edicion, mantiene conversaciones multi-turno con contexto de 1M+ tokens.
- Backend de frameworks de agentes de codigo: al soportar tool calling nativo y devolver el razonamiento separado, encaja en orquestadores externos que requieren control fino del esfuerzo de razonamiento (low a xhigh) segun la dificultad de la tarea.
- Herramientas internas de desarrollo en infraestructura privada: sus pesos abiertos bajo Apache 2.0 permiten desplegarlo en servidores propios con vLLM sin dependencia de APIs externas.
- Punto de partida para fine-tuning adicional: al estar publicado en safetensors y transformers, sirve como base para especializaciones adicionales en dominios concretos de software engineering.
- Investigacion sobre ingenieria de software agentica: su entrenamiento sobre nvidia/Open-SWE-Traces lo hace util para experimentos sobre trazado de herramientas y verificacion de cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos suman aproximadamente 59.2 GB (29.6B parametros en BF16), por lo que se requiere del orden de 60-70 GB de memoria considerando la cache KV. No se han publicado cifras oficiales de VRAM en la documentacion disponible.
- GPU recomendadas: no disponible de forma explicita; por el tamano en BF16 encaja en GPU de centro de datos como A100/H100 con al menos 80 GB de memoria.
- Cabe en GPU de consumo: no en BF16 con los pesos completos; la model card no publica cuantizaciones (GGUF, AWQ, GPTQ) oficiales.
- Opciones de despliegue: vLLM es la opcion recomendada por el autor (docker vllm/vllm-openai:muse-glimmer-15), con --enable-auto-tool-choice, --tool-call-parser muse_glimmer y --reasoning-parser muse_glimmer. Tambien es compatible con la libreria transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 61.7 GB, coherente con pesos en BF16 y ficheros asociados.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el propio modelo base meta-models/Muse-Glimmer-1.5-30B comparte arquitectura transformer densa de ~29.6B parametros y contexto de 1M+, mientras que este fine-tune anade especializacion en agentes de programacion Python sobre nvidia/Open-SWE-Traces.

| Modelo | Parametros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-Coder | ~29.6B (incluye vision) | 1M+ (base) | Agente de codigo Python | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B | ~29.6B (incluye vision) | 1M+ | Modelo multimodal general | No disponible en la informacion |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta entrenado y documentado para ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion en tareas de codigo y razonamiento; la model card no reporta tasas de error.
- El ajuste esta orientado a Python especificamente, por lo que el rendimiento fuera de ese lenguaje no esta documentado.
- La ventana de contexto de 1M+ tokens proviene de la especificacion del modelo base, no de una verificacion independiente del fine-tune; el consumo de memoria con contextos muy largos puede ser elevado.
- Uso fuera de alcance declarado por el autor: ejecucion desatendida con acceso a sistemas de produccion o secretos, software de seguridad critica sin revision experta, decisiones legales, medicas o financieras, y cualquier uso prohibido por la licencia o por la politica de uso del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite tambien a la Usage Policy del modelo base, que debe respetarse en produccion.
- El ejemplo de agente de la model card recomienda ejecutar en un sandbox o contenedor y solicitar aprobacion humana antes de cada comando.
- Datos del repositorio muy recientes (creado el 27 de diciembre de 2026, 120 descargas); no hay evidencia publicada sobre estabilidad en produccion a gran escala.
- El recuento de parametros de la plataforma esta sin verificar, por lo que el tamano de ~29.6B proviene de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Autor: https://huggingface.co/Rumiii
- Dataset de ajuste: nvidia/Open-SWE-Traces (referenciado en la model card; sin URL directa en la informacion disponible)
- Imagen incluida en la model card: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/86MFopd4fb4Ml2cnXsFOR.png
- Documentacion de vLLM para muse_glimmer: disponible en la model card mediante la imagen docker vllm/vllm-openai:muse-glimmer-15 (sin URL explicita en la informacion disponible)
