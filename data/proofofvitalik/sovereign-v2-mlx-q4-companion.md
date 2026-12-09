# proofofvitalik/Sovereign-V2-MLX-Q4-Companion

## Resumen

Sovereign-V2-MLX-Q4-Companion es una cuantizacion en 4 bits del modelo heretic-org/Qwen3.8-27B-heretic-ara, publicada por el usuario proofofvitalik y empaquetada especificamente para Apple Silicon mediante la libreria MLX. El modelo base pertenece a la familia Qwen3.5 (segun el tag `qwen3_5`), tiene 26.895.993.856 parametros reales segun los pesos safetensors y conserva las capacidades multimodales del original, ya que el pipeline declarado es image-text-to-text (vision y lenguaje).

El objetivo del autor es ofrecer una variante lista para ejecutarse en Macs con LM Studio y MLX, con pesos en 4 bits que reducen el repositorio a unos 16,9 GB, un tamano manejable en equipos con memoria unificada de 24-32 GB. Es una publicacion de nicho (35 descargas, 1 like en el momento de la consulta) y de acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.

La relevancia practica es doble: por un lado, demuestra el flujo de cuantizacion MLX Q4 sobre un modelo de ~27B con vision; por otro, el modelo base es una variante "heretic" (sin alineamiento de rechazo) del Qwen3.8-27B, lo que condiciona su comportamiento y sus riesgos en produccion. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, segun tag `qwen3_5`); detalles exactos no disponibles |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX Q4); otras variantes no disponibles |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 16,9 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5` y del pipeline image-text-to-text, que implica un codificador visual acoplado a un decoder de lenguaje. El modelo base es heretic-org/Qwen3.8-27B-heretic-ara, una variante "heretic" (tipicamente obtenida mediante tecnicas de ablacion o fine-tuning que eliminan el comportamiento de rechazo) del Qwen3.8-27B. No se han publicado en la informacion proporcionada datos sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas del modelo original.

La aportacion de esta ficha concreta es la cuantizacion: el autor ha convertido los pesos a 4 bits con MLX, lo que reduce el peso del repositorio a 16,9 GB y permite ejecucion en memoria unificada de Apple Silicon. No hay informacion sobre calibracion, grupo de cuantizacion ni perdida de calidad medida tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Comprension de imagenes y texto combinados (image-text-to-text): descripcion, respuesta a preguntas visuales y razonamiento sobre capturas o documentos.
- Tool use / function calling, segun el tag `tool-use`.
- Capacidades multilingues limitadas a ingles y ruso segun la model card.
- Ejecucion nativa en Apple Silicon mediante MLX, con integracion en LM Studio.
- No se documentan en la informacion disponible modos de razonamiento explicito (thinking), audio ni otras modalidades.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con LM Studio sobre memoria unificada para conversaciones privadas sin enviar datos a la nube, aprovechando la cuantizacion Q4 de 16,9 GB.
- Analisis de documentos escaneados: al ser image-text-to-text, puede recibir capturas o imagenes de facturas, formularios o articulos y extraer informacion estructurada en local.
- Automatizacion de soporte tecnico en ruso e ingles: conversaciones multi-turno con contexto conversacional para equipos que atienden a ambos idiomas.
- Prototipado de agentes con tool calling: integrar el modelo en un bucle de agente que llame a APIs locales (ficheros, shell, busquedas) durante el desarrollo en estaciones Mac.
- Investigacion sobre alineamiento y comportamiento "heretic": comparar respuestas de esta variante sin rechazo frente al Qwen3.8-27B original en tareas de evaluacion de seguridad.
- Generacion asistida de codigo y explicaciones tecnicas en entornos de desarrollo con GPU integrada, sin depender de servidores externos.
- Demos de vision por computador en local: clasificacion y descripcion de imagenes en aplicaciones de escritorio para macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos en 4 bits ocupan aproximadamente 16,9 GB, por lo que se recomienda al menos 24 GB de memoria unificada para dejar margen al contexto y al codificador visual; 32 GB o mas es lo aconsejable para contextos largos.
- GPU recomendadas: Apple Silicon (series M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). No esta pensado para CUDA; el formato MLX no se ejecuta de forma nativa en GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 24 GB o superior. No es adecuado para GPUs de consumo con 8-12 GB de VRAM por el tamano del modelo.
- Opciones de despliegue: MLX (libreria nativa), LM Studio (integracion declarada en los tags). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign-V2-MLX-Q4-Companion | ~26,9B | No disponible | Texto + imagen | Apache 2.0 | Gated en HF, solo MLX |
| heretic-org/Qwen3.8-27B-heretic-ara (base) | ~27B | No disponible | Texto + imagen | No disponible | HF (modelo base) |
| Qwen3.8-27B (original, referencia) | ~27B | No disponible | Texto + imagen | No disponible | HF |

La comparativa se limita al modelo base y a su referencia original porque la informacion proporcionada no incluye datos de rendimiento ni de contexto de alternativas de la misma categoria. No se dispone de cifras de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de descargar.
- Modelo "heretic": el fine-tuning del base elimina o reduce el comportamiento de rechazo, por lo que puede generar contenido que un modelo alineado rechazaria; no es recomendable para aplicaciones orientadas al publico sin filtros adicionales.
- Idiomas limitados a ingles y ruso; el castellano no esta declarado como soportado y su calidad no esta garantizada.
- Cuantizacion Q4: puede degradar el razonamiento complejo, las matematicas y la fidelidad en tareas de vision respecto a los pesos originales; no se documenta la perdida medida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de benchmarks publicados.
- Formato MLX exclusivo: no es portable a CUDA ni a otros runtimes sin reconversion.
- Publicacion de nicho con muy pocas descargas (35) y un unico like; no hay evidencia de validacion por terceros.
- Verificar la compatibilidad de la licencia Apache 2.0 declarada con las condiciones del modelo base antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/proofofvitalik/Sovereign-V2-MLX-Q4-Companion
- Modelo base: https://huggingface.co/heretic-org/Qwen3.8-27B-heretic-ara
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- LM Studio: https://lmstudio.ai/
