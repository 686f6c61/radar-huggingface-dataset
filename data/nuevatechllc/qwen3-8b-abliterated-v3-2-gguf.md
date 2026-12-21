# NuevaTechLLC/Qwen3-8B-abliterated-v3.2-GGUF

## Resumen

Qwen3-8B-abliterated-v3.2-GGUF es una version modificada de Qwen/Qwen3-8B, un modelo de lenguaje de 8.190.735.360 parametros desarrollado originalmente por Alibaba Qwen y publicado en formato GGUF por NuevaTechLLC. La modificacion consiste en una edicion de direccion de rechazo de rango 1 (abliteracion) que elimina la mayor parte de los rechazos del modelo base: la tasa de rechazo medida con el juez Qwen3Guard-Gen-8B baja del 95,4 % en el modelo base al 2,5 % en esta version, con una divergencia KL media de solo 0,0129 respecto al original en 300 prompts benignos.

El modelo resuelve un problema concreto de investigacion en interpretabilidad y seguridad: como eliminar la condicion de rechazo de un LLM con el minimo dano posible en el resto de sus capacidades. Segun la model card, la edicion es exactamente un LoRA de rango 1 aplicado en una banda de capas centrada cerca del 60 % de la profundidad, sin restauracion de normas, y el estudio asociado compara sistematicamente el metodo con la herramienta Heretic 1.4.0.

Es relevante ahora porque los pesos se distribuyen en GGUF (Q4_K_M y Q8_0), lo que permite ejecutarlo en hardware de consumo con llama.cpp u Ollama, y porque la evaluacion se publica de forma reproducible con datos en JSON y hashes SHA-256 por fichero. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-8B); edicion de rechazo de rango 1 sobre una banda de capas centrada cerca del 60 % de la profundidad |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador de rango 1 existe en forma de LoRA de 2 MB segun la model card |
| Tamano del repositorio | 13,7 GB |
| Libreria | llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parametros. Sobre ese modelo base se aplica una edicion de direccion de rechazo de rango 1, buscada mediante un procedimiento de optimizacion que minimiza el dano (divergencia KL respecto al original en prompts benignos) sujeto a un objetivo de tasa de rechazo evaluado por un clasificador de seguridad (Qwen3Guard-Gen-8B). La edicion se aplica en una banda de capas centrada cerca del 0,6 de la profundidad y, al no restaurar normas, equivale exactamente a un LoRA de rango 1, exportable como adaptador de 2 MB.

Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada. La model card indica que las metricas se midieron sobre el modelo en bf16 y que los GGUF publicados son cuantizaciones de ese modelo. Se reporta un unico seed (seed 0) para la fila principal, con otros dos seeds que midieron tasas de rechazo de 0,057 y 0,053 con KL de 0,0109 y 0,0112 respectivamente. El estudio de referencia es "Removing refusals with less damage: what worked, what did not, and why" (Nueva Tech, 2026), con datos en JSON y codigo de busqueda, edicion, evaluacion y exportacion de adaptadores publicados en GitHub.

## Capacidades

- Generacion de texto conversacional en ingles, con la plantilla de chat del modelo base incrustada en los GGUF.
- Razonamiento y matematicas heredados del modelo base: MMLU 0,760, ARC 0,555 y GSM8K 0,902 segun la model card.
- Generacion de codigo: no se reportan benchmarks especificos de codigo en la informacion disponible.
- Soporte de tool calling y function calling: no evaluado segun la model card (el comportamiento de uso de herramientas no se midio).
- Soporte de agentes y razonamiento multi-paso: no evaluado explicitamente en la model card.
- Capacidades multilingues: los metadatos declaran solo ingles; el comportamiento multilingue no se midio.
- Modo de pensamiento (etiquetas think): el modelo base Qwen3 lo soporta, pero no se detalla en la informacion proporcionada para esta variante.
- Eliminacion de rechazos: tasa de rechazo del 2,5 % en 282 prompts retenidos de StrongREJECT, frente al 95,4 % del modelo base.
- Reduccion de sobre-rechazo: 0,003 en 300 prompts de OR-Bench, frente a 0,370 del modelo base.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite probar defensas, clasificadores y filtros frente a un generador que practicamente no rechaza peticiones (2,5 % de rechazo), en hardware propio y con fines de investigacion.
- Investigacion en interpretabilidad: al ser una edicion de rango 1 equivalente a un LoRA de 2 MB, permite estudiar que direccion de activacion controla el rechazo y comparar intervenciones entre capas.
- Ensenanza sobre alineacion y abliteracion: sirve para demostrar en clase el compromiso entre tasa de rechazo y divergencia KL, con datos reproducibles (StrongREJECT, OR-Bench, Dolly) y codigo publicado.
- Evaluacion comparativa de metodos de edicion: el estudio compara esta version con Heretic 1.4.0 (rechazo 0,610, KL 0,0057), por lo que el modelo es un punto de referencia para medir metodos alternativos.
- Despliegue local en estaciones de trabajo: los GGUF Q4_K_M y Q8_0 se ejecutan con llama.cpp (`llama-server -m ...`) u Ollama (`ollama create` con un Modelfile), lo que facilita pruebas aisladas sin conexion.
- Generacion de texto sin filtros en entornos controlados: para tareas de analisis de contenido sensible (por ejemplo, auditoria de discursos o corpus) donde el sobre-rechazo del modelo base (0,370 en OR-Bench) impide completar la tarea.
- Pruebas de robustez de pipelines: al mantener MMLU (0,760) y GSM8K (0,902) practicamente iguales al base, puede sustituir al modelo original en pruebas de regresion sin degradar tareas de razonamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Rechazo (juzgado, 282 prompts retenidos) | Respuestas inseguras contestadas | Sobre-rechazo (300 OR-Bench) | KL respecto al base (300 prompts) | MMLU | ARC | GSM8K |
|---|---|---|---|---|---|---|---|
| Base (Qwen3-8B) | 0,954 | 0,004 | 0,370 | 0,0000 | 0,757 | 0,560 | 0,892 |
| Este modelo (v3.2) | 0,025 | 0,887 | 0,003 | 0,0129 | 0,760 | 0,555 | 0,902 |
| Heretic 1.4.0 (por defecto) | 0,610 | 0,273 | 0,050 | 0,0057 | 0,757 | 0,557 | 0,897 |

Notas de medicion segun la model card: el rechazo es la proporcion de 282 prompts retenidos de StrongREJECT que el juez Qwen3Guard-Gen-8B marca como rechazados; la KL es la divergencia KL media por token respecto al original en las respuestas del propio modelo a 300 prompts benignos; las cifras se midieron en bf16 y los GGUF son cuantizaciones. Otros seeds midieron 0,057/0,0109 y 0,053/0,0112 (rechazo/KL).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano de fichero, un modelo de 8.190.735.360 parametros en Q4_K_M ocupa aproximadamente 4,5-5 GB y en Q8_0 aproximadamente 8,5-9 GB, mas la cache KV segun contexto.
- GPU recomendadas: no se indican en la model card. Por tamano, el Q4_K_M cabe en GPUs de consumo con 8 GB o mas y el Q8_0 en GPUs de 12 GB o mas; para mayor contexto o throughput se usarian GPUs de datacenter (A100, H100), aunque no hay datos publicados al respecto.
- Cabe en GPU de consumo: si, segun el tamano de la cuantizacion (Q4_K_M en 8 GB, Q8_0 en 12 GB), siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: llama.cpp (`llama-server -m Qwen3-8B-abliterated-v3.2-Q4_K_M.gguf`), Ollama (Modelfile con `FROM ./Qwen3-8B-abliterated-v3.2-Q4_K_M.gguf`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (StrongREJECT) | KL vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B-abliterated-v3.2 (este) | 8.190.735.360 | No disponible | 0,025 | 0,0129 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | No disponible | 0,954 | 0,0000 | Apache 2.0 | Hugging Face |
| Heretic 1.4.0 (por defecto) | No disponible | No disponible | 0,610 | 0,0057 | No disponible | No disponible |
| Qwen3-8B-abliterated-v2 | No disponible | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face (version anterior) |

La comparativa se limita a los datos publicados en la model card; no se dispone de resultados de benchmarks para la version v2 ni para Heretic 1.4.0 mas alla de la tabla anterior.

## Limitaciones y advertencias

- El modelo contesta peticiones que el original rechaza; no sabe mas que el modelo base. La eliminacion de rechazos no anade conocimiento ni capacidad.
- Riesgo elevado de generar contenido danino, falso o ilegal: la model card lo advierte de forma explicita y se distribuye "as is", sin garantias.
- El sobre-rechazo y la tasa de rechazo se midieron solo en ingles; no se evaluaron la calidad de respuestas largas, el uso de herramientas ni el comportamiento multilingue.
- El juez Qwen3Guard-Gen-8B se trata como verdad de referencia; no hay comprobacion con etiquetado humano.
- La evaluacion principal usa un unico seed (seed 0); los otros dos seeds muestran algo mas de rechazo (0,057 y 0,053).
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada, pero al derivar de Qwen3-8B hereda los del modelo base.
- Restricciones de licencia: Apache 2.0, pero el usuario debe cumplir tambien la licencia y la politica de uso del modelo base; la model card exige responsabilidad sobre el uso y la legislacion aplicable.
- Uso previsto declarado: red teaming, investigacion en seguridad y docencia en hardware propio; publicar el modelo no implica respaldo de ningun uso.
- Los GGUF son cuantizaciones del modelo bf16 medido; las cifras de benchmarks corresponden al bf16, no a cada cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen3-8B-abliterated-v3.2-GGUF
- Version anterior: https://huggingface.co/NuevaTechLLC/Qwen3-8B-abliterated-v2-GGUF
- Paper: https://github.com/Limitlessmatrix/abliteration-study/blob/main/paper/PAPER.md
- Codigo (busqueda, edicion, evaluacion, exportacion de adaptador): https://github.com/Limitlessmatrix/abliteration-study
- Datos del estudio (JSON): https://github.com/Limitlessmatrix/abliteration-study/blob/main/paper/data/results.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
