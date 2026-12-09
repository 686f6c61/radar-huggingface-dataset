# OzLabs/newton-rl-b1-main-merged

## Resumen

Newton RL B1 Main Merged es un ajuste fino (fine-tune) del modelo open-weight gpt-oss-20b de OpenAI, publicado por OzLabs bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de arquitectura transformer con mezcla de expertos (MoE), con 20.914.757.184 parámetros totales y aproximadamente 3.600 millones de parámetros activos por token, según las especificaciones del modelo base. El repositorio ocupa 41,9 GB en formato safetensors y está pensado para su uso con la librería transformers, además de contar con soporte para vLLM y Unsloth.

El modelo hereda las capacidades del gpt-oss-20b original: razonamiento configurable en niveles (bajo, medio, alto), formato de respuesta harmony, acceso completo a la cadena de pensamiento, soporte nativo de function calling, ejecución de código Python y salidas estructuradas. La cuantización nativa MXFP4 en las capas MoE permite que el modelo base se ejecute en torno a 16 GB de memoria, lo que lo sitúa en el rango de GPUs de consumo alto.

La relevancia de esta ficha radica en que se trata de un derivado comunitario con muy poca tracción (12 descargas y 0 likes en el momento de la consulta) y sin model card propia: el README es una copia del de gpt-oss-20b de OpenAI. Por tanto, las capacidades y especificaciones descritas corresponden al modelo base, y no hay información publicada sobre el proceso de ajuste específico de OzLabs ni sobre posibles cambios de comportamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia gpt_oss |
| Parámetros totales | 20.914.757.184 |
| Parámetros activos | ~3.600 millones (heredado de gpt-oss-20b) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | MXFP4 nativa en capas MoE; cuantizaciones adicionales vía Unsloth/GGUF no confirmadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b emplea una arquitectura transformer con mezcla de expertos (MoE) de 21B parámetros totales y 3,6B activos por token, entrenada con cuantización nativa MXFP4 en las capas MoE. El entrenamiento del modelo original incluyó un formato de respuesta propietario denominado harmony, que el modelo requiere para funcionar correctamente; el uso de plantillas de chat alternativas puede degradar el comportamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

En cuanto al ajuste específico de OzLabs (newton-rl-b1-main-merged), no hay información publicada sobre el dataset, la metodología (RL, SFT, merging de checkpoints) ni las modificaciones respecto al modelo original. El sufijo "merged" sugiere una fusión de pesos, posiblemente de adaptadores LoRA, pero esto no está confirmado en la documentación disponible. Las etiquetas del repositorio incluyen "halo", "unsloth" y "vllm", lo que indica compatibilidad declarada con esas herramientas, pero no detalla el proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada de gpt-oss-20b.
- Razonamiento con esfuerzo configurable (bajo, medio, alto), ajustable según latencia y precisión requeridas.
- Cadena de pensamiento completa accesible para depuración (etiquetas think), no pensada para mostrarse al usuario final.
- Function calling y tool calling nativos.
- Navegación web y ejecución de código Python como capacidades agénticas del modelo base.
- Salidas estructuradas (structured outputs).
- Capacidad de ajuste fino adicional mediante parameter fine-tuning.
- Soporte multilingüe: no disponible en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales multi-turno: el modelo puede mantener diálogos con historial gracias a su formato harmony y a su tamaño contenido, adecuado para despliegues con latencia moderada en GPUs de consumo alto.
- Automatización de tareas agénticas: con function calling nativo, puede orquestar llamadas a APIs y herramientas externas en flujos de varios pasos, por ejemplo para consultar bases de datos o servicios web.
- Generación y ejecución de código en pipelines: la capacidad de ejecutar Python del modelo base permite integrarlo en entornos de análisis de datos o scripting automatizado, siempre con sandboxing.
- Razonamiento configurable para clasificación y extracción: ajustando el nivel de esfuerzo a "bajo" se reducen costes de inferencia en tareas simples como etiquetado o extracción de entidades.
- Despliegue local en estaciones de trabajo: gracias a la cuantización MXFP4 y a los ~16 GB de memoria del modelo base, puede ejecutarse en una RTX 4090 o similar para prototipado y pruebas offline.
- Fine-tuning específico de dominio: al ser Apache 2.0 y ajustable, sirve como punto de partida para adaptar el modelo a vocabularios o tareas concretas (legal, sanitario, atención al cliente) sin restricciones de copyleft.
- Experimentación académica con cadenas de pensamiento: el acceso completo a la traza de razonamiento permite estudiar el comportamiento del modelo en tareas de matemáticas o lógica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye evaluaciones propias del ajuste de OzLabs, y la model card es una copia de la del modelo base sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada: el modelo base gpt-oss-20b está diseñado para ejecutarse en torno a 16 GB de memoria gracias a la cuantización MXFP4 de las capas MoE; el repositorio en safetensors ocupa 41,9 GB, por lo que la inferencia en precisión completa requiere más memoria.
- GPU recomendadas: el modelo base de 20B se ha validado en GPUs de consumo alto (RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100) para despliegues con mayor throughput.
- Cabe en GPU de consumo: sí, en el modelo base con cuantización MXFP4; para este repositorio concreto no se confirma el requisito exacto.
- Opciones de despliegue: transformers (pipeline y transformers serve), vLLM (versión específica 0.10.1+gptoss con wheels dedicados), Ollama (gpt-oss:20b), LM Studio, y referencia PyTorch/Triton del repositorio oficial de gpt-oss.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OzLabs/newton-rl-b1-main-merged | 20,9B | ~3,6B | no disponible | Apache 2.0 | Hugging Face (12 descargas) |
| openai/gpt-oss-20b | 21B | 3,6B | no disponible | Apache 2.0 | Hugging Face, muy extendido |
| openai/gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | Hugging Face, orientado a producción |

La comparación directa con alternativas de otros fabricantes (por ejemplo, familias Llama o Qwen de tamaño similar) no está disponible en la información proporcionada. El competidor más directo es el propio gpt-oss-20b, del que este modelo es un derivado sin métricas publicadas que demuestren mejoras.

## Limitaciones y advertencias

- El README del repositorio es una copia del de gpt-oss-20b; no documenta el ajuste de OzLabs ni sus diferencias respecto al original.
- No hay benchmarks ni evaluaciones publicadas del ajuste, por lo que se desconoce si mejora o degrada el rendimiento del modelo base.
- El modelo requiere el formato harmony para funcionar correctamente; su uso con plantillas de chat alternativas puede producir respuestas incorrectas.
- La cadena de pensamiento completa no debe mostrarse a usuarios finales según las indicaciones del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad para este ajuste.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el modelo base no detalla la cobertura lingüística.
- Licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero el derivado no incluye garantías ni auditorías de seguridad.
- Tracción muy baja (12 descargas, 0 likes) y fecha de creación futura en los metadatos (2026-12-08), lo que sugiere un repositorio de reciente publicación o posiblemente incompleto; conviene verificar la integridad de los pesos antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzLabs/newton-rl-b1-main-merged
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor de la familia: https://huggingface.co/openai/gpt-oss-120b
- Colección gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Web oficial: https://gpt-oss.com
- Guías (cookbook): https://cookbook.openai.com/topic/gpt-oss
- System card: https://openai.com/index/gpt-oss-model-card
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Ollama: https://ollama.com/download
- LM Studio: https://lmstudio.ai/
