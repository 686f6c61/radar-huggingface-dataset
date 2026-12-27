# theekshanaviduranga/studybloom-al2027-gguf

## Resumen

studybloom-al2027-gguf es un checkpoint en formato GGUF publicado por el usuario theekshanaviduranga el 27 de diciembre de 2026. Según la model card, el modelo fue afinado y convertido a GGUF con Unsloth, y el archivo distribuido se llama `Qwen2.5-3B-Instruct.Q4_K_M.gguf`, lo que indica que la base es Qwen2.5-3B-Instruct de Alibaba (arquitectura Qwen2, transformer denso de 3.085.938.688 parámetros según los metadatos del Hub) cuantizada en Q4_K_M.

El interés principal reside en su uso como modelo conversacional de pequeño tamaño (3B) ejecutable en CPU y GPU de consumo mediante llama.cpp y Ollama, con cuantización de 4 bits que reduce el repositorio a 1,9 GB. La información publicada es muy escasa: no incluye licencia declarada, idiomas, pipeline, datos de entrenamiento del ajuste fino ni resultados de benchmarks.

Al tratarse de un ajuste fino comunitario con etiquetas `endpoints_compatible`, `conversational` y `region:us`, el modelo es relevante para quien busque un LLM compacto y desplegable localmente, pero no hay evidencia publicada que permita evaluar su calidad frente al modelo base ni frente a otras alternativas de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, según el tag `qwen2` y el nombre de archivo `Qwen2.5-3B-Instruct`) |
| Parametros totales | 3.085.938.688 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo publicado: `Qwen2.5-3B-Instruct.Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (convertido mediante Unsloth), compatible con llama.cpp y Ollama |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento. Los únicos indicios son el tag `qwen2`, el nombre del archivo GGUF (`Qwen2.5-3B-Instruct.Q4_K_M.gguf`) y la declaración de que el modelo fue afinado y convertido a GGUF con Unsloth. Esto apunta a un ajuste fino sobre Qwen2.5-3B-Instruct, un transformer denso de aproximadamente 3,09 mil millones de parámetros, cuantizado posteriormente a Q4_K_M.

No se han publicado detalles sobre el dataset de ajuste fino, el número de tokens utilizados, si hubo RLHF/DPO o técnicas concretas más allá del uso de Unsloth para el entrenamiento (LoRA/QLoRA) y la conversión a GGUF. Tampoco se documenta la longitud de contexto heredada del modelo base. La model card incluye un `Modelfile` para Ollama y dos comandos de ejemplo con `llama-cli` y `llama-mtmd-cli`, ambos con la opción `--jinja` para activar la plantilla de chat. La presencia de `llama-mtmd-cli` es genérica en la plantilla de la card; un modelo Qwen2.5-3B-Instruct es de texto, sin capacidades multimodales documentadas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de la base instruct.
- Razonamiento, código y matemáticas: no hay datos publicados de evaluación para este checkpoint concreto, por lo que no puede confirmarse el rendimiento en estas tareas.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- Compatible con endpoints compatibles con OpenAI (tag `endpoints_compatible`), lo que facilita su integración mediante API.
- Soporte de tool calling / function calling: no confirmado en la card, aunque la base Qwen2.5-Instruct lo soporta; el ajuste fino puede haberlo alterado.
- Capacidades multilingües: no disponible; la card no lista idiomas.
- Capacidades especiales (thinking mode, visión, audio): no documentadas; un modelo basado en Qwen2.5-3B-Instruct es de texto.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede servir como chatbot personal en portátil o estación de trabajo sin GPU, ejecutando el GGUF Q4_K_M (1,9 GB) con llama.cpp u Ollama, útil para entornos con requisitos de privacidad.
- Prototipado de aplicaciones con API OpenAI-compatible: gracias al tag `endpoints_compatible`, puede desplegarse en servidores locales y consumirse desde clientes que hablan el protocolo de OpenAI para pruebas de integración.
- Generación de texto y resúmenes en pipelines ligeros: con 3B parámetros y cuantización de 4 bits, es adecuado para tareas de redacción corta, clasificación simple o reformulación en entornos con recursos limitados.
- Educación y estudio (por el nombre `studybloom` del checkpoint): podría emplearse como tutor de bajo coste, aunque sin evaluación publicada no se puede garantizar su calidad como asistente educativo.
- Despliegue en dispositivos de borde (edge): el repositorio de 1,9 GB permite alojarlo en Raspberry Pi 5, mini-PCs o portátiles modestos, respondiendo preguntas simples o filtrando contenido.
- Fine-tuning posterior: al estar en GGUF y haber sido afinado con Unsloth, sirve como punto de partida o como peso base para nuevas iteraciones de ajuste en documentación o dominios específicos.

Estos escenarios son hipótesis razonables basadas en el tamaño y formato; la model card no documenta ninguna aplicación validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en Q4_K_M (tamaño real del repositorio), más overhead de contexto y KV cache; para contextos largos puede necesitar 2-3 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB de VRAM o más puede ejecutarlo (RTX 3050, GTX 1660, RTX 3060, RTX 4060, RTX 4090, Apple Silicon con 8 GB unificados). No es necesario A100 ni H100.
- Cabe en GPU consumer: sí, en la mayoría de GPU con al menos 4 GB de VRAM; también funciona completamente en CPU dado su tamaño.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja` según la card), Ollama (incluye `Modelfile`), y cualquier servidor compatible con GGUF que acepte endpoints OpenAI; vLLM y TGI suelen trabajar con safetensors, no con GGUF, por lo que no son la primera opción.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| studybloom-al2027-gguf | ~3,09 B | No disponible | No disponible | No disponible | HF (GGUF Q4_K_M) |
| Qwen2.5-3B-Instruct | ~3,09 B | 32 768 tokens (según la familia base en documentación pública) | Benchmarks publicados en la card oficial del modelo base | Qwen Research / Apache-2.0 según el checkpoint (verificar) | HF (safetensors y GGUF) |
| Llama 3.2 3B Instruct | ~3,2 B | 128 000 tokens (familia base) | Publicados en blog oficial de Meta | Llama 3.2 Community License | HF y Meta |

La comparativa se apoya en las familias base conocidas; el checkpoint concreto de theekshanaviduranga no tiene benchmarks ni licencia declarados, por lo que no es comparable en rendimiento con las alternativas base.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: la ausencia de licencia impide asumir uso comercial libre. Debería verificarse la licencia heredada de Qwen2.5-3B-Instruct, pero legalmente conviene tratar el checkpoint como sin licencia explícita y contactar al autor antes de un uso en producción.
- Sin benchmarks ni datos de entrenamiento: no hay evidencia del efecto del ajuste fino sobre las capacidades del modelo base. Puede haber regresión en código, matemáticas o tool calling.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; el ajuste fino comunitario puede agravarlo si el dataset es pequeño o sesgado.
- Longitud de contexto no documentada: aunque el base soporte 32K, no hay confirmación de que el ajuste respete dicha ventana.
- Idiomas no listados: se desconoce si mantiene el soporte multilingüe del base.
- Cuantización Q4_K_M: introduce cierta pérdida de precisión respecto a safetensors en fp16/bf16, más apreciable en tareas de razonamiento.
- Repositorio recién publicado (descargas y likes a cero en la fecha de creación): no hay comunidad que haya validado el checkpoint.
- Tags que mencionan `llama-mtmd-cli` en la card: son texto genérico de la plantilla de Unsloth, no indican capacidades multimodales; un Qwen2.5-3B-Instruct es solo texto.

## Enlaces

- Hugging Face: https://huggingface.co/theekshanaviduranga/studybloom-al2027-gguf
- Unsloth (herramienta empleada para el ajuste y la conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF referenciado en la card): https://github.com/ggml-org/llama.cpp

No se han encontrado en la búsqueda web otros enlaces específicos de este checkpoint (papers, blogs, demos).
