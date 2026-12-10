# Pan-Wang-123456/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es un espejo de respaldo del repositorio SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, publicado por el usuario Pan-Wang-123456. Se trata de una cuantizacion GGUF en formato UD-Q4_K_M de un modelo de la familia Qwen4 con arquitectura MoE (35B de parametros totales, 3B activos segun la nomenclatura A3B), sometido a un proceso de abliteration que elimina las direcciones de rechazo del espacio de activaciones. El repositorio incluye tambien un proyector multimodal mmproj-BF16.gguf, lo que indica capacidad de vision.

El paquete esta pensado para inferencia local con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) en hardware de consumo, ya que los 23,66 GB del primer shard del Q4_K_M caben en GPUs con 24 GB de VRAM. La licencia declarada es Apache 2.0, heredada del modelo base segun el autor del espejo.

La relevancia practica es limitada: cero descargas y cero likes en el momento de la ficha, y el propio README aclara que es una copia de seguridad de otro repositorio. No se publican datos de benchmarks ni composicion del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (inferida de la nomenclatura A3B); detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); el nombre comercial indica 35B, discrepancia no aclarada |
| Parametros activos | 3B (segun nomenclatura A3B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (unico incluido en este espejo); otros niveles en el repositorio de origen |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en dos shards) + mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que sugiere el nombre: un modelo Qwen4 con mezcla de expertos de aproximadamente 35B parametros totales y 3B activos por token. El modelo base habria sido entrenado por el equipo Qwen (Alibaba), pero no se aportan datos sobre numero de tokens, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas concretas.

La modificacion "abliterated" consiste en la supresion de la direccion de rechazo en el espacio de activaciones, una tecnica de edicion de pesos que reduce las negativas del modelo a responder determinadas peticiones. No se documenta el procedimiento exacto, el conjunto de datos usado para calcular la direccion ni el impacto medido sobre capacidades. La cuantizacion UD (Unsloth Dynamic) aplica precision mixta por capas, aunque el autor no publica la tabla de bits por tensor.

## Capacidades

- Generacion de texto conversacional en formato chat, segun el tag "conversational".
- Razonamiento y codigo: capacidades esperables de la familia Qwen4, no verificadas en la informacion disponible.
- Vision: el repositorio incluye mmproj-BF16.gguf, lo que habilita entrada de imagenes en llama.cpp con el binario adecuado.
- Tool calling / function calling: no documentado.
- Modo agente y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base Qwen suele cubrir chino e ingles, pero no se confirma aqui.
- Modo thinking: no documentado.
- Comportamiento sin rechazos: consecuencia esperada de la abliteration, sin evaluacion publicada.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de 24 GB: cargar los dos shards Q4_K_M con llama.cpp u Ollama permite ejecutar un MoE de 35B con solo 3B activos, manteniendo velocidad de decodificacion alta pese al tamano del modelo.
- Prototipado de asistentes conversacionales sin censura para investigacion sobre alineacion: util para estudiar como cambia el comportamiento de un modelo abliterated frente al original en tareas de red teaming controlado.
- Procesamiento de imagenes en local: con el proyector mmproj se pueden hacer preguntas sobre capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Despliegue en entornos air-gapped: al ser GGUF y Apache 2.0, se puede empaquetar en un servidor sin conexion para tareas de generacion de texto internas.
- Evaluacion comparativa de cuantizaciones: el espejo sirve para reproducir resultados del repositorio de origen y contrastar UD-Q4_K_M con otros niveles descargados aparte.
- Base para fine-tuning ligero o experimentos de edicion de pesos: disponer de los pesos cuantizados y del proyector permite analizar el efecto de la abliteration sobre las activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los 23,66 GB del primer shard mas los 11,52 GB del segundo suman 35,18 GB en disco; en inferencia con llama.cpp el MoE puede mantener parte de los expertos en RAM, por lo que se estima un minimo de 24 GB de VRAM con offload parcial a memoria del sistema.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) con offload parcial; A100 40/80 GB, H100 o RTX 6000 Ada para carga completa en VRAM.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con offload; en GPUs de 16 GB o menos requerira descarga de capas a RAM y perdera throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y servidores compatibles con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con la API de endpoints de Hugging Face.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos se espera una decodificacion notablemente mas rapida que un denso de 35B, pero no hay mediciones publicadas.
- Vision: requiere cargar mmproj-BF16.gguf (0,90 GB adicionales) con el flag correspondiente en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF (este) | 35B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | GGUF, espejo de respaldo |
| Modelo base Qwen4-35B-A3B (original) | 35B / 3B activos | no disponible | no disponible | no disponible en la informacion |
| Otras cuantizaciones del mismo modelo (SC117) | 35B / 3B activos | no disponible | Apache 2.0 | GGUF, repositorio de origen |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo: puede generar contenido danino, ilegal o inseguro sin filtros. No apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion no evaluado; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Discrepancia entre el nombre (35B) y el recuento real de parametros del safetensors (56,4B): conviene verificar el modelo base antes de asumir capacidades.
- Repositorio espejo con cero descargas y creado en 2026-12-10: no hay garantia de mantenimiento, integridad de los shards ni soporte del autor original.
- La licencia Apache 2.0 se declara heredada, pero el modelo base Qwen4 podria tener terminos adicionales; verificar en el repositorio de origen antes de uso comercial.
- Idiomas y contexto no documentados: no asumir soporte multilingue ni ventanas largas sin probarlo.
- El proyector de vision es BF16 y anade 0,90 GB; en GPUs justas de VRAM puede provocar OOM al combinarlo con el Q4_K_M.
- No se documenta el proceso de abliteration ni su impacto en tareas de razonamiento, codigo o matematicas.

## Enlaces

- Repositorio de este espejo: https://huggingface.co/Pan-Wang-123456/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio de origen: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Commit de origen: 57285de72954480f6d2a9016670fc8376ce8c4ab
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
