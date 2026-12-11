# Polydim-Einsof/qwen3-1.7b-pmtp

## Resumen

qwen3-1.7b-pmtp es un artefacto publicado por el usuario Polydim-Einsof sobre el modelo base Qwen/Qwen3-1.7B de Alibaba Qwen. Segun la model card, no se trata de un ajuste fino convencional ni de un adaptador PEFT al uso, sino de un "Continuous Stiefel Procrustes Projector" que contiene matrices de proyeccion isometrica (`pmtp_projection` y `stiefel_matrix`) destinadas a un protocolo propietario denominado PMTP (Phantom Memory Transfer Protocol). El autor declara explicitamente `peft_loadable: false`, es decir, el repositorio no es cargable como adaptador LoRA estandar.

El modelo hereda la arquitectura y el conocimiento del Qwen3-1.7B subyacente, un transformer denso de 1.700 millones de parametros con modo de razonamiento (etiquetas think) y ventana de contexto nativa de 32.768 tokens ampliable. Sin embargo, el repositorio en si solo aporta un fichero safetensors de 0,2 GB con matrices de proyeccion ortogonal, no pesos completos del modelo.

La relevancia de esta publicacion es marginal y experimental: cero descargas y cero likes en el momento de la consulta, licencia "other" sin texto publico y una terminologia (telepatia de memoria compartida, "sovereign compute nodes", ALADIN:9999) que no se corresponde con ningun estandar conocido de la comunidad. Debe tratarse como un experimento de investigacion sin validacion externa, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B); el repositorio contiene matrices de proyeccion Stiefel, no pesos del modelo |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el artefacto publicado ocupa 0,2 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-1.7B, ampliable a 131.072 con YaRN (segun especificaciones del modelo base) |
| Tipos de cuantizacion | no disponible para este repositorio; el modelo base admite GGUF, AWQ, GPTQ y bitsandbytes |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen3 soporta mas de 100 idiomas |
| Licencia | other (texto de licencia no publicado) |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors` con la clave `pmtp_projection`) |

## Arquitectura y entrenamiento

El repositorio no documenta un proceso de entrenamiento en el sentido habitual. La model card describe una "retraccion polar de orden 4" que garantiza una invariancia de variedad ||W^T W - I_k||_F <= 1e-15, es decir, que las matrices almacenadas son ortogonales hasta precision de maquina. Se incluye ademas un paquete Python denominado `qlora_2027_core/`, sin documentacion publica sobre su contenido ni su funcionamiento.

No hay informacion sobre volumen de tokens, composicion del dataset, RLHF, DPO ni ninguna otra fase de alineamiento especifica de este artefacto. Cualquier capacidad de generacion de texto procede integramente del Qwen3-1.7B base, que fue entrenado por Alibaba Qwen con un pipeline no detallado en esta ficha. El protocolo PMTP ("zero-copy shared memory", puerto ALADIN:9999) no esta especificado tecnicamente ni respaldado por un paper, y la afirmacion de "zero-token telepathy" no tiene definicion operativa verificable.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del Qwen3-1.7B base.
- Razonamiento en modo thinking mediante etiquetas think, activable o desactivable en el modelo base.
- Generacion de codigo y matematicas a nivel de un modelo de 1.700 millones de parametros.
- Soporte multilingue amplio (el modelo base cubre mas de 100 idiomas).
- Tool calling y function calling segun las capacidades del Qwen3 base.
- Capacidades especificas del artefacto: proyeccion isometrica de representaciones latentes hacia un espacio compartido, segun la model card; sin validacion independiente.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre alineamiento de representaciones latentes: el artefacto podria usarse para experimentar con proyecciones ortogonales entre espacios ocultos de distintos modelos, aunque requiere implementar el protocolo PMTP por cuenta propia.
- Estudio de tecnicas de retraccion en variedades de Stiefel: las matrices publicadas son un ejemplo concreto de proyeccion ortogonal a precision de maquina, util como material didactico o de referencia.
- Despliegue del modelo base Qwen3-1.7B en entornos con recursos limitados: al ser un modelo de 1.700 millones de parametros, cabe en GPU de consumo y sirve para generacion de texto, resumen y clasificacion en local.
- Prototipado de asistentes conversacionales en castellano: el Qwen3 base ofrece calidad razonable para un modelo de su tamano y contexto de 32.000 tokens.
- Generacion de codigo en pipelines de integracion continua: el modelo base soporta tool calling y puede integrarse en flujos automatizados, siempre que se use el checkpoint oficial de Qwen y no este artefacto.
- Educacion e investigacion academica sobre protocolos de memoria compartida entre procesos: el repositorio menciona un bus PMTP sobre memoria compartida zero-copy, que puede servir como punto de partida para reproducir o criticar el diseno.
- Evaluacion de riesgos de artefactos no verificados: util como caso de estudio de publicaciones con terminologia no estandar y ausencia de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica. Tampoco se aportan comparaciones con el modelo base Qwen3-1.7B ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para el modelo base Qwen3-1.7B: unos 3,5 GB en FP16, 2 GB en cuantizacion de 8 bits y 1,2 GB en 4 bits.
- El artefacto en si (0,2 GB de matrices de proyeccion) no requiere GPU para almacenarse, pero su uso conjunto con el modelo base si.
- GPU recomendadas para el modelo base: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A10, L4, A100 y H100; cualquier GPU con 4 GB o mas puede ejecutar la version cuantizada.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas en FP16 y en tarjetas de 4 GB con cuantizacion de 4 bits.
- Opciones de despliegue del modelo base: vLLM, llama.cpp, Ollama, TGI, SGLang y transformers con bitsandbytes.
- Latencia y throughput: no disponibles para este artefacto; el modelo base Qwen3-1.7B ofrece decenas de tokens por segundo en GPU de consumo, pero no se aportan cifras oficiales en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3-1.7b-pmtp (este) | 1.700 M (base) + matrices de proyeccion | 32.768 (base) | other, sin texto | 0 descargas, sin validacion | Artefacto experimental, no es un adaptador PEFT |
| Qwen/Qwen3-1.7B | 1.700 M | 32.768 | Apache 2.0 | Amplia, con benchmarks publicos | Modelo base oficial, recomendado para produccion |
| Llama 3.2 1B Instruct | 1.200 M | 128.000 | Llama 3.2 Community License | Amplia | Alternativa de Meta con contexto mayor y licencia con restricciones |
| Gemma 2 2B Instruct | 2.600 M | 8.192 | Gemma Terms of Use | Amplia | Alternativa de Google, contexto mas corto |

## Limitaciones y advertencias

- La model card emplea terminologia no estandar ("telepatia de memoria compartida", "nodos de computo soberanos", "ALADIN:9999") sin definicion tecnica ni paper de respaldo; no debe interpretarse como una capacidad verificada.
- El repositorio no es cargable como adaptador PEFT (`peft_loadable: false`); intentar cargarlo con `PeftModel.from_pretrained` fallara.
- No hay benchmarks, evaluaciones independientes ni descargas que permitan estimar su calidad real.
- La licencia "other" no tiene texto publico, lo que impide determinar si el uso comercial esta permitido.
- El artefacto no incluye los pesos del modelo base; para generar texto hay que descargar Qwen3-1.7B por separado y aplicar las matrices manualmente.
- Riesgo de alucinacion y sesgos: los del Qwen3-1.7B base, no evaluados en esta publicacion; el modelo base puede presentar sesgos de genero, culturales y linguisticos.
- El paquete `qlora_2027_core/` incluido no esta documentado; ejecutar codigo de un repositorio sin auditoria en produccion es un riesgo de seguridad.
- No se recomienda su uso en produccion ni en investigacion que requiera resultados reproducibles sin una revision previa del codigo y de las matrices.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Polydim-Einsof/qwen3-1.7b-pmtp
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio oficial de Qwen3 (GitHub): https://github.com/QwenLM/Qwen3
- Blog tecnico de Qwen3: https://qwenlm.github.io/blog/qwen3/
- No se han encontrado papers, demos ni repositorios adicionales asociados al protocolo PMTP en la informacion proporcionada.
