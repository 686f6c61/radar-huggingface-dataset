# zeekay/zen7-cyber-35b-a3b-loop-lora

## Resumen

Zen 7 Cyber 35B-A3B · LoRA and recurrence adapters (edicion de investigacion de Zach Kelling, `zeekay`) es un paquete de adaptadores publicado en Hugging Face para el modelo base `zenlm/zen7-cyber-35b-a3b-loop-lora`, un modelo de generacion de texto de la familia Zen 7 orientado a ciberseguridad y AppSec. El repositorio no contiene los pesos base: solo incluye dos ficheros de adaptadores (un LoRA y un adaptador de recurrencia) que suman 44.592.110 bytes y que deben aplicarse sobre una revision concreta del modelo padre.

El nombre del modelo indica una arquitectura de tipo transformer con bucle (looped transformer) y un diseno mixto de mezcla de expertos con 35B parametros totales y 3B activos (notacion A3B), aunque el autor no detalla las especificaciones en la model card. El paquete esta pensado para ejecutarse con la libreria MLX (Apple Silicon), en el ecosistema de Zen LM y Hanzo AI.

Su relevancia es acotada: es una edicion personal de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks propios declarados y con procedencia que el propio autor califica de verificacion pendiente en formato emparejado. Resulta util como referencia de tecnicas de adaptacion LoRA combinadas con adaptadores de recurrencia, no como artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) y mezcla de expertos, segun etiquetas y nomenclatura; no detallada en la model card |
| Parametros totales | 35B (segun el nombre del modelo base); no disponible en la model card |
| Parametros activos | 3B (segun la notacion A3B del nombre); no disponible en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este repositorio; el padre declarado se referencia como Zen 7 MLX 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador); el adaptador de recurrencia se atribuye a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT |
| Formato de pesos | safetensors (`adapters.safetensors`, `loop_adapter_mlx.safetensors`) |
| Tamano del repositorio | 0.0 GB declarado; 44.592.110 bytes entre los dos adaptadores |
| Libreria | mlx |
| Pipeline | text-generation |
| Modelo base | zenlm/zen7-cyber-35b-a3b-loop-lora (finetune) |

## Arquitectura y entrenamiento

El paquete distribuye dos adaptadores sobre un modelo base etiquetado como `looped-transformer`: un adaptador LoRA (`adapters.safetensors`, 20.076.542 bytes) y un adaptador de recurrencia (`loop_adapter_mlx.safetensors`, 24.515.568 bytes). La configuracion de cada uno esta en `adapter_config.json` y `loop_adapter_mlx.json`, respectivamente. La model card no describe la arquitectura interna del modelo base, el numero de capas, las dimensiones ocultas ni el mecanismo de bucle mas alla de la etiqueta. El nombre indica 35B parametros totales y 3B activos, coherente con un diseno MoE, pero no se confirma en la documentacion.

La procedencia declarada apunta al modelo fundacional Zen 7 35B-A3B en el commit `c93e56b88723044caa5fb44d752795e41f7a0cc8` y al dataset, configuraciones y runner `hanzoai/zen-agentic-dataset` en el commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`. La model card original identifica el modelo padre como Zen 7 MLX 3-bit en la revision `0616102dbedf4746b6f5174344029de1a59f9a6e` y advierte de que una revision posterior del mismo repositorio puede contener pesos distintos. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco hay benchmarks independientes del modelo combinado: el autor indica explicitamente que el paquete no incluye ninguno. La verificacion de ficheros se remite a `SHA256SUMS`, y la certificacion en formato emparejado figura como no verificada.

## Capacidades

- Generacion de texto en tarea de `text-generation`; las capacidades concretas del modelo base no estan documentadas en la model card.
- Orientacion a ciberseguridad y AppSec segun las etiquetas `cyber` y `appsec` del repositorio.
- Adaptacion mediante LoRA sobre el modelo base, con un adaptador adicional de recurrencia para el mecanismo de bucle.
- Ejecucion en el stack MLX, orientado a Apple Silicon.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas, vision o capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Investigacion de tecnicas de adaptacion LoRA sobre transformers con bucle: el repositorio permite reproducir la aplicacion combinada de un LoRA y un adaptador de recurrencia sobre la revision exacta del modelo padre, util para estudiar el efecto del bucle en modelos MoE.
- Prototipado en Apple Silicon: al estar empaquetado para MLX, se puede cargar en equipos con chip de Apple para experimentos de generacion de texto sin depender de CUDA.
- Evaluacion comparativa de adaptadores de recurrencia frente al modelo base: usando los commits declarados (`c93e56b8...` y `0616102d...`) como referencia fija para medir diferencias de calidad.
- Analisis de seguridad asistido en entornos de laboratorio: las etiquetas `cyber` y `appsec` sugieren uso para tareas de revision de codigo y analisis de vulnerabilidades, siempre con validacion manual y sin exponer datos sensibles.
- Generacion de texto en tareas internas de investigacion: con un modelo de 35B totales y 3B activos, el coste de inferencia por token es bajo en comparacion con modelos densos del mismo tamano, si se confirma la arquitectura MoE.
- Integracion en pipelines de experimentacion con adaptadores MLX: sirve como componente de pruebas para validar el formato safetensors y la carga de adaptadores en herramientas propias.
- Reproduccion y auditoria de procedencia: el repositorio documenta commits y sumas SHA256, lo que permite como caso de uso auditar la trazabilidad de un modelo derivado antes de reutilizarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que el paquete no incluye ningun benchmark independiente para el modelo combinado.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 35B parametros totales y pesos en 3-bit (revision padre referenciada como Zen 7 MLX 3-bit), la huella aproximada rondaria los 15 GB en pesos, mas overhead de contexto y activaciones, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles. El paquete esta en formato MLX, orientado a Apple Silicon (chips M1/M2/M3/M4 en configuraciones con memoria unificada amplia).
- Compatibilidad con GPU de consumo: no confirmada. En NVIDIA (RTX 4090, 24 GB) seria necesario el modelo base en un formato distinto de MLX y su cuantizacion adecuada.
- Opciones de despliegue: MLX es la libreria declarada. vLLM, llama.cpp, Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen7-cyber-35b-a3b-loop-lora | 35B totales / 3B activos (segun nombre) | no disponible | sin benchmarks publicados | Apache-2.0 (adaptador) | Hugging Face, 0 descargas, 0 likes |
| zenlm/zen7-cyber-35b-a3b-loop-lora | igual al padre declarado | no disponible | no disponible | no disponible | Hugging Face |
| zenlm/zen7-35b-a3b-mlx-3bit | 35B-A3B segun nombre | no disponible | no disponible | no disponible | Hugging Face, revision `0616102d...` |
| sliderforthewin/Looped-Zen 7 35B-A3B | 35B-A3B segun nombre | no disponible | no disponible | MIT (adaptador de recurrencia) | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a procedencia, licencia y disponibilidad.

## Limitaciones y advertencias

- Repositorio sin pesos base: solo contiene adaptadores; no es ejecutable por si mismo sin descargar el modelo padre en la revision correcta.
- Procedencia sensible a la revision: el autor advierte de que una revision posterior del repositorio padre puede contener pesos distintos; hay que resolver el commit exacto antes de aplicar los adaptadores.
- Certificacion en formato emparejado no verificada, segun la propia model card.
- Ausencia de benchmarks: no hay evidencia publicada de calidad del modelo combinado.
- Ausencia de fichero LICENSE independiente en el repositorio; los terminos quedan en la declaracion de metadatos (Apache-2.0) y en la atribucion al adaptador de recurrencia bajo MIT.
- Idiomas soportados no declarados, con el riesgo de comportamiento degradado en castellano o en idiomas distintos del de entrenamiento.
- Sesgos y riesgo de alucinacion: no cuantificados ni documentados; en tareas de seguridad cualquier salida debe validarse manualmente.
- Uso en produccion no recomendado: 0 descargas, 0 likes y caracter de edicion personal de investigacion.
- El modelo esta etiquetado en el ambito de ciberseguridad y AppSec; habria que revisar politicas de uso responsable antes de despliegues reales.

## Enlaces

- Repositorio: https://huggingface.co/zeekay/zen7-cyber-35b-a3b-loop-lora
- Modelo base canonico: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora
- Modelo fundacional referenciado (Zen 7 MLX 3-bit): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Dataset y runner: `hanzoai/zen-agentic-dataset`, commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`
- Sumas de verificacion: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/SHA256SUMS
- Aviso de atribucion: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/NOTICE
- Adaptador de recurrencia origen: `sliderforthewin/Looped-Zen 7 35B-A3B` (MIT)
- Sitios del autor y organizaciones: https://zeekay.io, https://blog.zeekay.io, https://zenlm.io, https://hanzo.ai, https://zoo.ngo
