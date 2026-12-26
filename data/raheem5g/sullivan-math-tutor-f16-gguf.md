# RAHEEM5g/sullivan-math-tutor-F16-GGUF

## Resumen

Sullivan-math-tutor-F16-GGUF es la conversión a formato GGUF (precisión F16) de un adaptador LoRA denominado sullivan-math-tutor, publicado por el usuario RAHEEM5g. El adaptador original está construido sobre la familia Qwen2 y está orientado a tareas de tutoría matemática en inglés, tal como indican sus etiquetas (qwen2, math tutor, en).

El repositorio no contiene un modelo completo con pesos fusionados, sino únicamente el adaptador LoRA convertido a GGUF mediante el espacio GGUF-my-LoRA de ggml.ai. Por tanto, para usarlo es necesario cargar un modelo base Qwen2 completo en llama.cpp y aplicar el adaptador con la opción `--lora`.

Su relevancia es limitada: el repositorio tiene 0 descargas y 0 likes, se actualizó por última vez el 26 de diciembre de 2026 y no incluye card técnica detallada, benchmarks ni documentación sobre el conjunto de datos de entrenamiento. Está pensado para experimentación con llama.cpp en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base de la familia Qwen2 (transformer decoder-only) |
| Parametros totales | 40.370.176 (según metadatos del Hub; corresponden al adaptador, no al modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen2 utilizado) |
| Tipos de cuantizacion | F16 (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); requiere modelo base GGUF compatible |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre un modelo Qwen2 y posteriormente convertido a GGUF en precisión F16 con el espacio GGUF-my-LoRA de ggml.ai. Las etiquetas del repositorio indican el uso de las librerías Unsloth, TRL y transformers durante el entrenamiento, lo que sugiere un ajuste fino supervisado (SFT) típico de Unsloth con TRL.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá del propio ajuste LoRA orientado a tutoría matemática.

## Capacidades

- Generación de texto en inglés orientada a tutoría matemática (según el nombre y las etiquetas del repositorio).
- Razonamiento matemático paso a paso: presumiblemente el adaptador está entrenado para explicar procedimientos y resolver problemas, aunque no hay documentación que lo detalle.
- Despliegue mediante llama.cpp (CLI y servidor) aplicando el adaptador sobre un modelo base Qwen2.
- Compatibilidad con text-generation-inference y transformers (etiquetas del repositorio).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Tutoría matemática local en inglés: cargar un Qwen2 base en GGUF con llama.cpp y añadir el adaptador con `--lora` para obtener respuestas explicativas sobre problemas matemáticos sin depender de la nube.
- Prototipado de asistentes educativos: integrar el adaptador en un servidor llama-server y consumirlo desde una aplicación web de ejercicios matemáticos para estudiantes angloparlantes.
- Evaluación de adaptadores LoRA en GGUF: usar este repositorio como ejemplo práctico de cómo convertir un LoRA de Unsloth/TRL a GGUF y aplicarlo en llama.cpp.
- Investigación sobre ajuste fino de Qwen2: comparar el comportamiento del adaptador frente al modelo base para medir el efecto del ajuste en tareas matemáticas.
- Despliegue en entornos con recursos limitados: al ser un adaptador F16 de pequeño tamaño (repo de 0,1 GB), puede combinarse con cuantizaciones del modelo base para ejecutarse en CPU o GPU de gama media.
- Generación de explicaciones de ejercicios en pipelines educativos: usar el servidor llama.cpp con el adaptador como servicio interno para generar soluciones comentadas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador F16 ocupa aproximadamente 0,1 GB (tamaño del repositorio), por lo que el requisito real de VRAM depende del modelo base Qwen2 que se utilice.
- Para un Qwen2 de 0,5B a 1,5B en F16 se requieren aproximadamente entre 1 y 3 GB de VRAM; en cuantizaciones Q4_K_M, menos de 1 GB.
- Para Qwen2 de 7B en Q4_K_M se necesitan en torno a 4-5 GB de VRAM, apto para RTX 3060, RTX 4060, RTX 4090 y similares.
- GPU recomendadas: cualquier GPU consumer con suficiente VRAM para el modelo base elegido; en servidor, A100 o H100 si se usa un Qwen2 grande.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server con `--lora`), text-generation-inference y transformers si se usa el adaptador original en formato PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RAHEEM5g/sullivan-math-tutor-F16-GGUF | Adaptador LoRA (40,4 M parámetros en metadatos) | Depende del base | Apache-2.0 | Hugging Face (0 descargas) | Solo adaptador GGUF; requiere Qwen2 base |
| RAHEEM5g/sullivan-math-tutor | Adaptador LoRA original | Depende del base | Apache-2.0 | Hugging Face | Repositorio fuente del adaptador |
| Modelos Qwen2 base (0,5B-7B) | 0,5B a 7B | Hasta 32K en configuraciones estándar | Apache-2.0 en la mayoría de variantes | Hugging Face, Ollama, llama.cpp | Sin ajuste específico de tutoría matemática |

No se dispone de información sobre alternativas específicas de tutoría matemática comparables publicadas en el mismo formato.

## Limitaciones y advertencias

- El repositorio contiene únicamente el adaptador LoRA en GGUF; no es un modelo autónomo y fallará si se intenta usar sin un modelo base Qwen2 compatible.
- No hay documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos o cobertura temática.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en cálculos numéricos complejos; no se han publicado evaluaciones.
- Soporte exclusivo de inglés según la etiqueta de idioma; el rendimiento en castellano no está garantizado.
- El proyecto tiene 0 descargas y 0 likes, sin mantenimiento documentado ni issues conocidas; se recomienda tratar el artefacto como experimental.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen2 elegido use una licencia compatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RAHEEM5g/sullivan-math-tutor-F16-GGUF
- Adaptador original: https://huggingface.co/RAHEEM5g/sullivan-math-tutor
- Espacio GGUF-my-LoRA: https://huggingface.co/spaces/ggml-org/gguf-my-lora
- Documentación de llama.cpp server: https://github.com/ggerganov/llama.cpp/blob/master/examples/server/README.md
