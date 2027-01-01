# zooai/zen6-nano-9b

## Resumen

Zen 6 Nano 9B (edición Zoo) es una distribucion GGUF cuantizada del modelo multimodal `zenlm/zen6-nano-9b`, publicada por `zooai` bajo el paraguas de Zoo Labs Foundation. El paquete esta orientado a investigacion abierta en DeAI y DeSci, y deriva del modelo maestro de Zen LM mediante un ajuste fino sobre el checkpoint original. Cubre la tarea `image-text-to-text`, por lo que acepta imagenes y texto como entrada y produce texto.

La caracteristica tecnica mas distintiva es el formato de cuantizacion `PTQ1_0` (ternario, 1,75 bits por peso), aplicado a 202 de las 427 tensores del modelo de lenguaje; los 225 tensores restantes se mantienen en FP32. El paquete incluye dos proyectores de vision alternativos (BF16 y Q8_0) y un cabezal borrador independiente `DFlash2-Q8_0` para decodificacion especulativa. El repositorio completo ocupa 5.117.656.224 bytes repartidos en cuatro ficheros.

El modelo esta etiquetado para casos de uso agenticos: soporta `tool calling`, integracion con MCP y razonamiento multivuelta. Aunque el nombre comercial habla de 9B, los metadatos del Hub registran 1.470.621.184 parametros en los pesos completos, una discrepancia que conviene tener en cuenta al planificar despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 1.470.621.184 segun metadatos del Hub (el nombre comercial indica 9B); 427 tensores en el fichero de lenguaje |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PTQ1_0 ternario a 1,75 bpw (202 tensores) + FP32 (225 tensores); proyectores de vision en BF16 y Q8_0; borrador en Q8_0; existe paquete MLX en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp y runtimes compatibles) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la estructura de distribucion: un fichero de lenguaje `zen6-nano-9b-PTQ1_0.gguf` de 1.997.487.200 bytes, dos proyectores de vision (`mmproj-BF16` de 921.705.056 bytes y `mmproj-Q8_0` de 624.229.856 bytes) y un borrador especulativo `DFlash2-Q8_0` de 1.574.234.112 bytes.

La innovacion tecnica principal es la cuantizacion ternaria `PTQ1_0` a 1,75 bits por peso, que requiere un runtime con soporte explicito para ese formato. El borrador `DFlash2` habilita decodificacion especulativa: se ejecuta un modelo pequeno para proponer tokens y el modelo principal los verifica, lo que reduce la latencia en generacion autoregresiva. La model card advierte de que la certificacion de formato emparejado (paired-format) permanece sin verificar.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Comprension de imagenes: entrada `image-text-to-text` con proyector de vision configurable.
- `tool calling` y `function calling`, con etiqueta explicita en la model card.
- Integracion con MCP (Model Context Protocol) para conectar herramientas externas.
- Flujos agenticos y razonamiento en varios pasos.
- Decodificacion especulativa con el borrador `DFlash2` incluido.
- Idiomas soportados: no disponibles; la model card no los enumera.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede recibir capturas o fotos de producto junto al texto del usuario y responder en conversaciones multi-turno. La ventana de contexto no esta documentada, por lo que hay que medirla antes de fijar politicas de truncado.
- Agentes con herramientas via MCP: al estar etiquetado como `mcp` y `tool-calling`, encaja en orquestadores que exponen funciones (busqueda, calculo, consultas a APIs) y requieren que el modelo decida que herramienta invocar en cada paso.
- Automatizacion de back office con documentos escaneados: el proyector de vision permite extraer informacion de imagenes y combinarla con texto para clasificar tickets, facturas o formularios.
- Generacion asistida de codigo en pipelines: el soporte de `tool calling` facilita integrarlo en flujos de CI/CD como asistente de revision o generador de parches, siempre que se valide la salida con tests.
- Investigacion federada en DeAI/DeSci: la distribucion esta pensada para investigacion colectiva en `zoo.network`, con pesos abiertos y verificacion por SHA256SUMS para reproducir experimentos.
- Despliegue en hardware modesto: el formato ternario a 1,75 bpw reduce el fichero de lenguaje a unos 2 GB, lo que permite ejecutar el modelo en GPUs de consumo y en portatiles con llama.cpp.
- Prototipado multimodal en local: combinando el proyector Q8_0 (624 MB) con el modelo de lenguaje se obtiene un stack completo de vision-lenguaje por debajo de 3 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un `eval_report.json` incluido en el repositorio, pero no se han facilitado sus cifras.

## Requisitos de hardware

- VRAM estimada: el fichero de lenguaje ocupa unos 2,0 GB; con proyector Q8_0 el total ronda 2,6 GB de pesos, y con el borrador especulativo se anaden 1,57 GB. En la practica, entre 4 y 6 GB de VRAM para inferencia comoda, segun contexto y overhead del runtime.
- GPU recomendadas: GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090; en datacenter, A100, H100 y L4 son sobredimensionadas pero validas para servir en lote.
- Cabe en GPU de consumo: si, con holgura en tarjetas de 8 GB o mas; en 6 GB conviene usar el proyector Q8_0 y prescindir del borrador.
- Opciones de despliegue: llama.cpp y runtimes derivados (Ollama, LM Studio) que soporten `PTQ1_0`; el paquete MLX de 4 bits cubre Apple Silicon. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles. El borrador `DFlash2` esta disenado para mejorar la latencia mediante decodificacion especulativa, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zooai/zen6-nano-9b (esta ficha) | 1,47B en metadatos Hub | No disponible | GGUF ternario PTQ1_0 | Apache-2.0 | Multimodal, tool calling, MCP, borrador DFlash2 |
| zenlm/zen6-nano-9b | No disponible | No disponible | Pesos completos | Apache-2.0 | Modelo base del que deriva esta cuantizacion |
| zenlm/zen6-nano-9b-mlx | No disponible | No disponible | MLX 4 bits | Apache-2.0 | Variante para Apple Silicon |

No se dispone de datos de rendimiento para comparar con alternativas de terceros de la misma categoria.

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre indica 9B, pero los metadatos del Hub registran 1,47B parametros completos; conviene verificarlo antes de dimensionar infraestructura.
- Formato no estandar: `PTQ1_0` solo funciona en runtimes con soporte explicito; fuera de ellos el fichero de lenguaje no carga.
- La model card declara que la certificacion de formato emparejado no esta verificada.
- Riesgo de alucinacion: no hay benchmarks publicados que permitan estimar la fiabilidad; en tareas de extraccion de informacion conviene validar la salida.
- Idiomas soportados no documentados: no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0: permisiva para uso comercial, pero deben respetarse las atribuciones del fichero NOTICE y el aviso de Zoo Labs Foundation.
- El modelo es una distribucion de investigacion (DeAI/DeSci); no hay garantias de soporte ni de mantenimiento continuo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zooai/zen6-nano-9b
- Modelo base: https://huggingface.co/zenlm/zen6-nano-9b
- Variante MLX: https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Checksums: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/NOTICE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red Zoo: https://zoo.network
