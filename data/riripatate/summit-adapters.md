# riripatate/summit-adapters

## Resumen

Summit-adapters es una coleccion de adaptadores LoRA publicada por el usuario riripatate sobre el modelo base Qwen/Qwen3.5-2B. No se trata de un modelo completo, sino de pesos PEFT (Parameter-Efficient Fine-Tuning) que se cargan sobre el modelo base para dotarlo de capacidades especificas de tool calling en entornos on-device. El repositorio contiene 43.646.976 parametros entrenables en formato safetensors, con una version adicional en GGUF, y esta pensado para despliegues ligeros donde el coste de inferencia y la huella de memoria son criticos.

El modelo base declarado es Qwen3.5-2B, un transformer denso de aproximadamente 2.000 millones de parametros desarrollado por el equipo Qwen (Alibaba). Sobre esa base, los adaptadores anaden la logica de invocacion de herramientas, lo que permite construir agentes locales capaces de llamar funciones sin necesidad de un modelo de mayor tamano. La relevancia actual del proyecto radica en su enfoque on-device: adaptadores pequenos que se pueden fusionar o cargar en runtime sobre un modelo de 2B, con soporte declarado para GGUF y por tanto para llama.cpp y Ollama.

La ficha se elabora a partir exclusivamente de los metadatos publicos de Hugging Face, ya que la model card no aporta informacion adicional sobre datos de entrenamiento, benchmarks o composicion del dataset. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones de la licencia distil-labs-rnd-license antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.5-2B |
| Parametros totales | 43.646.976 (adaptadores); modelo base ~2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B; no confirmada en la informacion) |
| Tipos de cuantizacion | safetensors (adaptadores) y GGUF (version cuantizada incluida en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | distil-labs-rnd-license (licencia "other", acceso gated) |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

Los adaptadores siguen el esquema estandar de LoRA implementado en la libreria PEFT: matrices de baja rango inyectadas en las capas del transformer base Qwen3.5-2B, que se entrenan con el modelo base congelado. El numero total de parametros entrenables asciende a 43.646.976, lo que representa aproximadamente un 2 % del tamano del modelo base si se asume un backbone de ~2B. El repositorio incluye tanto los pesos en safetensors como una conversion a GGUF, lo que sugiere que el autor ha preparado el artefacto para inferencia en CPU y GPUs de consumo mediante llama.cpp.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La unica senal sobre el proposito del entrenamiento es el tag `tool-calling`, que indica que los adaptadores fueron ajustados para la invocacion de funciones y el formateo estructurado de llamadas a herramientas. Tampoco se documenta si el entrenamiento se realizo con datos sinteticos generados por un modelo mayor o con trazas reales de agentes.

## Capacidades

- Invocacion de herramientas (tool calling / function calling): capacidad principal declarada mediante el tag correspondiente y el ajuste LoRA.
- Generacion de texto y razonamiento: heredada del modelo base Qwen3.5-2B, no ampliada de forma documentada por los adaptadores.
- Ejecucion on-device: el tamano reducido de los adaptadores y la presencia de GGUF permiten despliegue en dispositivos con recursos limitados.
- Formateo estructurado de salidas para agentes: previsible por el ajuste orientado a tool calling, aunque no se documenta el esquema exacto (JSON, XML, etc.).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles; el modelo base es de texto y los adaptadores no declaran capacidades multimodales.

## Casos de uso

- Agentes locales de automatizacion: los adaptadores permiten que un modelo de 2B invoque funciones del sistema (lectura de ficheros, llamadas HTTP, consultas a bases de datos) en un portatil o mini-PC, sin depender de APIs en la nube. La huella de 43,6 M de parametros adicionales es despreciable frente al backbone.
- Asistentes de escritorio con privacidad estricta: al ejecutarse on-device con llama.cpp u Ollama, los datos del usuario no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Enrutamiento de intenciones en pipelines: el adaptador puede clasificar la peticion del usuario y seleccionar la herramienta adecuada antes de invocar un modelo mayor, reduciendo coste y latencia en arquitecturas de cascada.
- Prototipado rapido de agentes: al ser un adaptador LoRA, se puede cargar y descargar en runtime sobre el mismo backbone para comparar variantes de comportamiento sin duplicar el modelo base en disco.
- Automatizacion de tareas de desarrollo: invocacion de herramientas de build, test o control de versiones desde un agente ligero integrado en el flujo de trabajo local del desarrollador.
- Educacion e investigacion: entorno de bajo coste para estudiar el comportamiento de tool calling en modelos pequenos y comparar el efecto de distintos adaptadores sobre la misma base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Qwen3.5-2B en FP16 ocupa aproximadamente 4 GB; en cuantizacion de 4 bits, alrededor de 1,2-1,5 GB. Los adaptadores anaden unos 87 MB en FP16 (43,6 M de parametros), cantidad despreciable.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM puede ejecutar el modelo base en FP16; con cuantizacion 4-bit cabe en GPUs de 4 GB (GTX 1650, RTX 3050) e incluso en iGPUs recientes. Para mayor throughput, RTX 4090 o A100 no son necesarias por tamano, pero aceleran la generacion.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada de los ultimos cinco anos, y en CPU mediante GGUF.
- Opciones de despliegue: llama.cpp y Ollama para la version GGUF; vLLM o TGI para la version safetensors con PEFT (requiere cargar el adaptador sobre el modelo base); transformers + peft para integracion en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| summit-adapters | 43,6 M (adaptador) + ~2B base | no disponible | LoRA tool calling on-device | distil-labs-rnd-license (gated) | Hugging Face, acceso restringido |
| Qwen3.5-2B (base) | ~2B | no disponible | LLM denso generalista | segun Qwen | Hugging Face |
| Adaptadores LoRA genericos sobre modelos 2B | variable | heredado | fine-tuning especifico | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de modelos directamente equivalentes documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar la licencia distil-labs-rnd-license; no es de uso libre sin revision legal previa.
- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible; es imprescindible leer el texto completo de la licencia antes de integrar el modelo en produccion.
- Dependencia del modelo base: el comportamiento final depende de Qwen3.5-2B; los adaptadores no pueden compensar limitaciones de razonamiento o contexto del backbone.
- Riesgo de alucinacion: inherente a un modelo de 2B, especialmente en tool calling con esquemas complejos o argumentos ambiguos; se recomienda validacion estructural de las llamadas.
- Idiomas no documentados: no se confirma el soporte multilingue ni la calidad en castellano.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la mejora frente al modelo base en tareas de tool calling.
- Sesgos: no documentados; se heredan los del corpus de entrenamiento del modelo base y los del dataset de ajuste, que no se describe.
- Madurez: repositorio con 11 descargas y 0 likes, creado en noviembre de 2026; no hay senales de mantenimiento o comunidad que respalden su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/riripatate/summit-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Libreria PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
