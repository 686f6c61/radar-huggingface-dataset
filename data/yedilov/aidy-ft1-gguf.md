# Yedilov/aidy-ft1-gguf

## Resumen

Aidy ft1 es un ajuste fino mediante LoRA del modelo Qwen3.5-2B, fusionado y cuantizado a Q4_K_M en formato GGUF, desarrollado por el usuario Yedilov. No se trata de un modelo de propósito general, sino de un componente especializado: el analizador de comandos offline del asistente de voz Aidy para Windows. Su función es mapear un único comando de voz en inglés a una única acción de escritorio, respondiendo con una línea corta con el formato `tool arg1|arg2` que la aplicación restringe mediante una gramática GBNF.

El modelo resuelve un problema muy concreto de ingeniería de producto: la interpretación local y de baja latencia de comandos de voz sin depender de la nube. Cuando la petición excede sus capacidades, el modelo responde con la etiqueta `needs_cloud`, delegando en el asistente online. La relevancia de esta ficha es acotada: documenta un artefacto de inferencia empaquetado para llama.cpp, no un modelo entrenado desde cero ni un modelo conversacional autónomo.

Con 1.881.825.088 parámetros reales en safetensors (el nombre comercial es 2B) y un fichero GGUF de 1.285.207.680 bytes, el modelo está pensado exclusivamente para ejecutarse dentro de Aidy, con el system prompt y la gramática con los que fue entrenado. El autor advierte explícitamente de que, fuera de ese entorno, no funciona como modelo de chat general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B); ajuste fino LoRA fusionado |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `ft1-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-2B, un transformer decoder-only del que esta ficha no dispone de detalles internos (número de capas, cabezas, dimensión oculta ni mecanismos de atención específicos); esos datos deben consultarse en la model card del modelo base. Sobre esa base se aplicó un ajuste fino LoRA orientado a una tarea de clasificación y generación estructurada: dado un comando de voz en inglés, producir una llamada a herramienta con el formato `tool arg1|arg2` o la etiqueta `needs_cloud`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable no está en el modelo sino en el sistema que lo envuelve: el uso de una gramática GBNF en llama.cpp para restringir la salida a un espacio de acciones válido, lo que reduce drásticamente las alucinaciones de formato. El autor indica además que Aidy valida cada respuesta y solicita confirmación antes de ejecutar acciones de riesgo. El modelo se distribuye ya fusionado y cuantizado, sin adaptadores LoRA separados.

## Capacidades

- Interpretación de comandos de voz en inglés y mapeo a acciones de escritorio concretas.
- Generación de llamadas a herramienta en formato `tool arg1|arg2`, restringidas por gramática GBNF.
- Emisión de la etiqueta `needs_cloud` para delegar peticiones fuera de su alcance en el asistente online.
- Respuestas de una sola línea, orientadas a baja latencia y a un consumo mínimo de tokens.
- No soporta conversación multi-turno general, razonamiento libre, código, matemáticas ni visión.
- No se documenta soporte de agentes multi-paso, tool calling genérico ni capacidades multilingües más allá del inglés.
- No dispone de modo de razonamiento explícito ni de etiquetas think documentadas.

## Casos de uso

- Control por voz de acciones de escritorio en Windows: el modelo traduce "abre el navegador" o "sube el volumen" a una llamada `tool arg` que Aidy ejecuta tras validarla, aprovechando su formato de salida restringido por gramática.
- Asistente de voz totalmente offline: al ejecutarse en llama.cpp local, permite que las funciones básicas del asistente funcionen sin conexión ni envío de audio a servidores externos.
- Enrutamiento entre procesamiento local y en la nube: la etiqueta `needs_cloud` actúa como clasificador de derivación, de modo que solo las peticiones complejas llegan al asistente online, reduciendo costes y latencia.
- Prototipado de interfaces de voz con gramáticas restringidas: sirve como ejemplo de referencia para quien quiera construir un parser de comandos con GBNF sobre un modelo pequeño.
- Integración en aplicaciones de accesibilidad: permite a usuarios con movilidad reducida ejecutar acciones del sistema mediante voz con confirmación previa de acciones de riesgo.
- Evaluación de despliegue de modelos de ~2B en CPU: al estar cuantizado a Q4_K_M y pesar 1,3 GB, es un caso práctico para medir latencia de llama-server en equipos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del fichero (1,3 GB en Q4_K_M) se puede estimar un consumo de memoria en torno a 1,5-2 GB incluyendo overhead del runtime.
- GPU recomendadas: no especificadas por el autor; cualquier GPU consumer con 4 GB o más de VRAM debería poder alojarlo, aunque no hay datos de rendimiento publicados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server`, que es el único entorno soportado según el autor; no se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Aidy ft1 (este modelo) | 1,88 B | no disponible | GGUF Q4_K_M | Apache-2.0 | Parser de comandos de voz para una app concreta |
| Qwen3.5-2B (base) | ~2 B | no disponible | safetensors, GGUF | Apache-2.0 | Modelo generalista conversacional |
| Otros fine-tunes de Qwen para function calling | no disponible | no disponible | no disponible | no disponible | No disponible |

La comparación relevante es con su modelo base: Aidy ft1 hereda la arquitectura y licencia de Qwen3.5-2B, pero sacrifica la generalidad conversacional a cambio de precisión en un dominio muy estrecho. No se dispone de información sobre alternativas equivalentes de parser de comandos de voz en formato GGUF.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo no es un chat general: fuera del system prompt y la gramática con los que fue entrenado, su comportamiento no es fiable.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Depende de una gramática GBNF y de validación externa en Aidy; sin ese envoltorio, el formato de salida puede degradarse.
- Riesgo de alucinación en la selección de herramienta o argumentos si el comando de voz es ambiguo; el sistema mitiga esto con confirmación antes de acciones de riesgo.
- No se documentan sesgos específicos, pero al derivar de un modelo generalista puede heredar los del modelo base.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo está diseñado para ejecutarse solo dentro de Aidy.
- No hay datos publicados de benchmarks, contexto máximo ni rendimiento, lo que dificulta evaluar su idoneidad fuera del caso de uso previsto.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción fuera del proyecto original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yedilov/aidy-ft1-gguf
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
