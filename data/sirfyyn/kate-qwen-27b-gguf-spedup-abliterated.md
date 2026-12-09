# sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated

## Resumen

Kate-Qwen-27B-GGUF-SpedUp-Abliterated es una cuantizacion GGUF en formato IQ4_XS de un modelo de lenguaje multimodal de 27.320.697.856 parametros, derivado a su vez del finetune ukisai/Swift-1.5-Qwen3.8-27b. El autor, sirfyyn, publica el modelo como proyecto privado orientado a ejecutar un agente domestico sobre una unica GPU RTX PRO 4500 Blackwell de 32 GB. La particularidad principal es que se ha eliminado la direccion de rechazo (abliteration) de los pesos, de modo que el modelo deja de negarse a peticiones que el original rechazaba por motivos de seguridad.

La ficha tecnica combina tres piezas: el modelo de lenguaje cuantizado a 4 bits con una matriz de importancia propia, una cabeza de borrador DSpine de 16 bloques para decodificacion especulativa (que acelera la generacion hasta 174 tok/s en tareas de agente) y un codificador visual mmproj en BF16 para entrada de imagenes. El autor reporta una mejora de la cuantizacion mediante un proceso de "healing" bloque a bloque contra el BF16 original, con una reduccion del 4,0 % en divergencia KL sobre texto reservado.

Es relevante ahora porque demuestra un flujo completo de cuantizacion, correccion de errores de cuantizacion y aceleracion por decodificacion especulativa sobre hardware de consumo profesional, con licencia abierta swift-open-license-1.0 y pesos redistribuibles en GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen 3.8, 27B), con atencion y DeltaNet segun la model card; decodificacion especulativa con cabeza DSpine |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (principal, 15,48 GB), Q4_K_M (cabeza DSpine), BF16 (mmproj y referencia de healing), Q8_0, Q6_K, Q5_K, Q4_K presentes en tensores mixtos |
| Idiomas soportados | No disponible (la model card menciona tag "german"; no se detalla lista completa) |
| Licencia | swift-open-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parametros derivado de la familia Qwen 3.8, con atencion clasica combinada con capas DeltaNet segun la descripcion del proceso de healing ("attention and DeltaNet together"). Sobre esa base, el autor aplica una ablacion de la direccion de rechazo en los pesos, tecnica que elimina el comportamiento de negativa aprendido durante el alineamiento de seguridad. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica principal es el proceso de "quantization healing": para cada uno de los 64 bloques del decoder se comparan las activaciones del bloque cuantizado y del BF16 sobre 393.216 tokens de texto publico de calibracion (192 secuencias de 2.048 tokens), y se ajustan unicamente la super-escala fp16 de cada super-bloque y la eleccion de redondeo de cada codigo de 4 bits (AdaRound), manteniendo fijos los sub-escalas de 6 bits. El entrenamiento son 600 pasos Adam por grupo de tensores, 28 horas en una RTX PRO 2000 Blackwell de 16 GB, con una reduccion media del error de salida del 11,3 % por bloque y una mejora del 4,0 % en divergencia KL sobre texto reservado. Ademas, se incluye una cabeza DSpine de 16 bloques (Qwen3.8-27B-DSpine-b16, pesos originales de Tencent bajo Apache-2.0, redistribuidos sin cambios) que habilita decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en el estilo de Qwen 3.8.
- Entrada multimodal de imagenes mediante el codificador mmproj (pipeline image-text-to-text).
- Modo "uncensored": no aplica rechazos de seguridad del modelo original.
- Decodificacion especulativa integrada mediante la cabeza DSpine, con aceleracion significativa de la generacion.
- Compatible con llama.cpp y con el motor FLE del autor.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible, aunque el modelo se usa como agente domestico en produccion del autor.
- Capacidades multilingues: no disponibles en detalle (tag "german" presente).

## Casos de uso

- Agente domestico autonomo: el modelo fue disenado para gestionar su propia maquina las 24 horas sobre una GPU de 32 GB, con latencia de 174-187 tok/s en tareas de agente, lo que permite bucles de razonamiento y ejecucion de herramientas sin esperas perceptibles.
- Procesamiento de documentos con imagenes: con el mmproj incluido (`-mm` en llama.cpp) puede responder preguntas sobre capturas, diagramas o formularios; el autor reporta entre 85,8 % y 87,0 % de acierto en 900 preguntas publicas de imagen.
- Generacion de codigo y tareas de sistema: al no rechazar peticiones operativas (administracion de ficheros, scripts de automatizacion), es adecuado para pipelines internos donde un modelo alineado bloquearia tareas legitimas de infraestructura.
- Despliegue en una unica GPU de consumo profesional: el fichero IQ4_XS de 15,48 GB cabe en tarjetas de 24 GB y 32 GB, lo que permite servir el modelo en estaciones de trabajo sin cluster.
- Investigacion sobre cuantizacion: el repositorio incluye la matriz de importancia y las dos versiones (v1 y v2 healed) con hashes SHA-256, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto del healing en calidad.
- Evaluacion de decodificacion especulativa: la cabeza DSpine permite medir el speedup frente a generacion autoregresiva estandar en el mismo hardware.
- Chat conversacional sin filtros: util para investigacion en seguridad, red teaming y estudio de sesgos, dado que el modelo no aplica las negativas del original.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Velocidad en tareas de agente | 174,0 tok/s | FLE Link 0.1.21, GPU de 32 GB |
| Velocidad en produccion del autor | 187,0 tok/s | Setup propio, mismas tareas |
| Acierto en preguntas de imagen | 85,8 % - 87,0 % | 900 preguntas publicas, con mmproj BF16 |
| Divergencia KL (v2 vs v1) | -4,0 % | Texto reservado, healing bloque a bloque |
| Reduccion de error por bloque | 11,3 % de media | 64 bloques del decoder |
| Mejora en tipos de texto | Mejor en 5 de 8, peor en ninguno | Evaluacion del healing |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,5 GB para el fichero IQ4_XS, mas 1,17 GB de la cabeza DSpine y 931 MB del mmproj si se usa vision; en total en torno a 17,6 GB en el peor caso.
- GPU recomendadas: RTX PRO 4500 Blackwell (32 GB, hardware del autor), RTX PRO 2000 Blackwell (16 GB, usada para el healing), cualquier GPU con 24 GB o mas (RTX 4090, RTX 3090, A100 40 GB, H100).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen; en tarjetas de 16 GB solo el modelo de lenguaje, sin vision ni cabeza especulativa simultaneas.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), motor FLE y FLE Link del autor, Ollama (formato GGUF compatible), vLLM y TGI no confirmados para este fichero.
- Latencia y throughput: 174-187 tok/s en tareas de agente segun el autor; el ancho de banda de memoria permitiria unos 50 tok/s sin decodificacion especulativa, por lo que el speedup atribuido a DSpine es de aproximadamente 3,5x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kate-Qwen-27B (este) | 27,3B | no disponible | GGUF IQ4_XS | swift-open-license-1.0 | Abliterado, healing, DSpine, vision |
| Katy-27B-GGUF | 27,3B | no disponible | GGUF | swift-open-license-1.0 | Mismo modelo sin abliterar, referencia del autor |
| ukisai/Swift-1.5-Qwen3.8-27b | 27,3B | no disponible | safetensors | no disponible | Modelo base original |
| Qwen3.8-27B-DSpine-b16 | no disponible | no disponible | GGUF Q4_K_M | Apache-2.0 | Solo cabeza de borrador, no modelo completo |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterado: no rechaza peticiones que el original rechazaba por seguridad. No debe colocarse frente a usuarios que esperan un asistente alineado.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado sin filtro; el autor declara explicitamente que la responsabilidad recae en el usuario.
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar publicados.
- La cuantizacion IQ4_XS introduce perdida de precision frente al BF16, mitigada pero no eliminada por el healing.
- La licencia swift-open-license-1.0 esta etiquetada como "other" en Hugging Face; es necesario revisar el fichero LICENSE antes de uso comercial.
- El contexto maximo no se documenta; no se debe asumir una ventana larga sin verificacion empirica.
- Los idiomas soportados no estan detallados; el tag "german" sugiere soporte parcial, pero no hay evaluacion multilingue.
- El rendimiento reportado (174-187 tok/s) depende del motor FLE y de la cabeza DSpine; con llama.cpp estandar y sin especulacion el throughput cae a unos 50 tok/s.
- Proyecto privado publicado "tal cual", sin garantias de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Katy-27B-GGUF (version sin abliterar): https://huggingface.co/sirfyyn/Katy-27B-GGUF
- Cabeza DSpine: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Tess (otro modelo del autor): https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Repositorio del motor FLE: https://github.com/sirfyyn/FastLocalExperts
- FLE Link: https://flelink.run
- Modelos del autor: https://flelink.run/models/
- Video explicativo de velocidad y DSpine: https://youtu.be/6BXT-xaonhU
- Video del informe de healing v2: https://youtu.be/C-rdeBlBsNo
- Paper de referencia (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
- Paper de referencia (arXiv:2004.10568): https://arxiv.org/abs/2004.10568
