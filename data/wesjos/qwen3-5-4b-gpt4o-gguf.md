# wesjos/Qwen3.5-4B-gpt4o-GGUF

## Resumen

wesjos/Qwen3.5-4B-gpt4o-GGUF es un paquete de cuantizacion en formato GGUF derivado de un modelo base Qwen3.5 de 4B parametros, afinado y convertido con la libreria Unsloth para su uso en llama.cpp. El repositorio incluye dos ficheros: un GGUF cuantizado en Q4_K_M para el modelo de lenguaje y un GGUF F16 del proyector multimodal (mmproj), lo que indica que el modelo conserva capacidad vision-lenguaje.

El modelo esta pensado para inferencia local en entornos consumer con llama.cpp, tanto en modo solo texto (`llama-cli`) como multimodal (`llama-mtmd-cli`). El nombre del repositorio sugiere un ajuste fino con datos generados por GPT-4o, aunque el autor no publica detalles del dataset ni del procedimiento de entrenamiento.

A pesar de tener 4.205.751.296 parametros en los metadatos del Hub (aproximadamente 4,2B), el repositorio ocupa 3,4 GB, lo que es coherente con la cuantizacion Q4_K_M del fichero principal. No hay informacion publicada sobre licencia, idiomas soportados, benchmarks ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con proyector multimodal para vision-lenguaje; detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal) y F16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no incluido en el repo) |

## Arquitectura y entrenamiento

La model card indica que el modelo fue afinado y convertido a GGUF usando Unsloth. El tag `vision-language-model` y la presencia del fichero `F16-mmproj.gguf` confirman que se trata de un modelo multimodal con proyector de vision, aunque no se especifica si el backbone es un transformer denso o hibrido, ni la arquitectura exacta del proyector.

No se publican datos sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas. El nombre `gpt4o` sugiere que el ajuste fino se realizo con datos sinteticos generados por GPT-4o, pero esta es una inferencia del nombre y no esta confirmada en la model card. La cuantizacion Q4_K_M es una cuantizacion de 4 bits con mezcla de precision para capas sensibles, estandar en llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles (el unico idioma confirmado por la model card).
- Capacidad multimodal de vision-lenguaje mediante el fichero `F16-mmproj.gguf` y el binario `llama-mtmd-cli`.
- Uso en modo solo texto mediante `llama-cli` con la opcion `--jinja` para plantillas de chat.
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- No se confirma soporte de tool calling, function calling, agentes o multi-step reasoning.
- No se confirma modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Inferencia local en portatil o estacion de trabajo consumer: con Q4_K_M el modelo cabe en tarjetas con 6-8 GB de VRAM y permite ejecutar un asistente conversacional offline sin depender de APIs externas.
- Descripcion de imagenes y VQA basica: usando `llama-mtmd-cli` y el proyector mmproj, se pueden hacer preguntas sobre imagenes locales en un flujo de privacy-preserving sin enviar datos a la nube.
- Prototipado rapido con llama.cpp: la combinacion de GGUF Q4_K_M y `--jinja` permite integrar el modelo en scripts de linea de comandos o servidores locales (`llama-server`) con muy poca friccion.
- Evaluacion de modelos Qwen3.5 ajustados: util para investigadores que quieran comparar el efecto de un ajuste fino con datos sinteticos GPT-4o frente al modelo base.
- Chatbot de escritorio integrado: al ser un GGUF pequeno, se puede empaquetar en aplicaciones de escritorio tipo LM Studio, Jan o Ollama (si se importa el GGUF) para uso personal.
- Extraccion de informacion de imagenes en pipelines locales: por ejemplo, transcribir capturas o clasificar imagenes dentro de un script de automatizacion sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,5-3 GB para el modelo de texto; sumar 1-2 GB adicionales si se carga el proyector mmproj F16 para vision.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; tambien cabe en Apple Silicon con memoria unificada de 8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas de gama media con 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), y potencialmente Ollama o LM Studio importando el GGUF. No se confirma soporte en vLLM o TGI al no haber pesos safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wesjos/Qwen3.5-4B-gpt4o-GGUF | 4,2B | no disponible | no disponible | GGUF (Q4_K_M + mmproj F16) | Ajuste fino con datos GPT-4o segun nombre, multimodal |
| Qwen3.5-4B (base, si existe) | 4B aprox. | no disponible | no disponible | safetensors / GGUF | Modelo base del que deriva; no confirmado en la informacion |
| Otros GGUF Qwen de ~4B en llama.cpp | ~4B | variable | variable | GGUF | Alternativas de la misma familia; no disponibles en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin verificar la licencia del modelo base Qwen3.5 y del ajuste fino.
- Alucinacion: al ser un ajuste fino sobre datos sinteticos (segun el nombre), el riesgo de alucinacion puede ser mayor que en el modelo base; no hay evaluaciones publicadas.
- Idiomas: la model card solo esta en ingles; no se confirma soporte multilingue.
- Contexto: no se publica la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Sin safetensors: al solo ofrecer GGUF, no se puede hacer fine-tuning adicional con frameworks estandar (Unsloth, TRL, etc.) sin reconvertir.
- El proyector multimodal es F16, por lo que ocupa mas memoria que si estuviera cuantizado; en GPUs con poca VRAM conviene cargar solo el modelo de texto.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-GGUF
- Unsloth (herramienta usada para el ajuste y conversion): https://github.com/unslothai/unsloth
