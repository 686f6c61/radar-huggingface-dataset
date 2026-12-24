# neronain/Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4

## Resumen

Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4 es un modelo multimodal de tipo imagen-texto a texto, derivado de NVIDIA Nemotron-3.5-Bolt-74B-A9B, adaptado al tailandes por iApp Technology (OpenThai 2.1 Bolt) y ajustado posteriormente por el usuario neronain para tareas de ciberseguridad con enfoque "Thai-first". El modelo combina arquitectura hibrida Mamba-2/Transformer con mezcla de expertos latente (MoE): 74.000 millones de parametros totales y aproximadamente 9.000 millones activos por token, con un codificador de vision RADIO. Esta disenado para trabajo de seguridad autorizado: planificacion de pruebas de penetracion, analisis de incidentes, endurecimiento de sistemas, estandares de seguridad y normativa tailandesa de ciberseguridad y proteccion de datos.

Su relevancia actual radica en dos aspectos. Por un lado, es un checkpoint NVFP4 autocontenido de 47,0 GB que ya incorpora el ajuste fino en los pesos, por lo que no requiere descargar el modelo base ni adaptadores. Por otro lado, esta validado para ejecutarse con vLLM en una unica NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), lo que permite servir un modelo de 74B con ventana de contexto de 131.072 tokens (ampliable a 262.144) en hardware de escritorio de NVIDIA. El modo de razonamiento esta desactivado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / Transformer con mezcla de expertos latente (MoE); codificador de vision RADIO |
| Parametros totales | 74B (74.000 millones) |
| Parametros activos | ~9B activos por token |
| Longitud de contexto | 131.072 tokens por defecto; hasta 262.144 tokens (tambien probado) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados y compartidos; FP8 en proyecciones de entrada/salida de Mamba, q/k/v/o de atencion y LM head; BF16 en proyecciones latentes, router, embeddings y torre de vision; etiquetado como "8-bit" y "modelopt" en los tags |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | OpenMDW-1.1 (etiqueta `license: other`) |
| Formato de pesos | Safetensors (repo de 47,0 GB); cargable en vLLM con `--trust-remote-code` |

## Arquitectura y entrenamiento

El modelo sigue la linea de NVIDIA Nemotron-3.5-Bolt-74B-A9B, una arquitectura hibrida que combina capas Mamba-2 con capas de atencion Transformer y una mezcla de expertos latente. El modelo tiene 74B de parametros totales, de los que unos 9B se activan por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. Para entrada de imagen incorpora un codificador de vision RADIO con proyecciones en BF16.

Los detalles del proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card indica que el modelo recibe entrenamiento especifico para trabajo de seguridad autorizado y para tener en cuenta el contexto y la autorizacion de la tarea, lo que sugiere un ajuste fino orientado a esa materia sobre el modelo OpenThai 2.1 Bolt, pero no se documentan hiperparametros ni fases de entrenamiento. La precision efectiva es mixta: NVFP4 en los expertos, FP8 en varias proyecciones y BF16 en embeddings, router, proyecciones latentes y torre de vision.

## Capacidades

- Generacion de texto y razonamiento en tailandes e ingles, con modo de razonamiento opcional (desactivado por defecto y activable mediante parser de razonamiento en vLLM).
- Comprension multimodal imagen-texto: acepta imagenes como entrada gracias al pipeline `image-text-to-text` y al codificador de vision RADIO.
- Asistencia en ciberseguridad: planificacion de pruebas de penetracion, analisis de incidentes, endurecimiento de sistemas, interpretacion de estandares de seguridad y explicacion de normativa tailandesa de ciberseguridad y proteccion de datos.
- Soporte de tool calling y function calling, con parser `qwen3_coder` en la configuracion de vLLM.
- Capacidad de proceso en varios pasos y uso como agente dentro de flujos con herramientas externas.
- Contexto largo: 128K por defecto y hasta 256K, adecuado para analisis de registros, informes o documentacion extensa.
- Compatibilidad con API OpenAI mediante el servidor vLLM.

## Casos de uso

- Planificacion de pruebas de penetracion: el modelo puede redactar un plan estructurado (fases, alcance, herramientas, criterios de exito) a partir del contexto y la autorizacion declarados, apoyandose en la ventana de 128K para adjuntar informes previos y documentacion de la organizacion.
- Analisis de incidentes y triaje de registros: con 131.072 tokens de contexto puede ingerir volcados de registros o alertas y resumir cronologia, indicadores de compromiso y pasos de contencion, en tailandes o en ingles.
- Guia de endurecimiento de sistemas: genera listas de comprobacion y comandos de configuracion para servidores y aplicaciones, con soporte de function calling para invocar herramientas de validacion desde un flujo automatizado.
- Consulta de normativa tailandesa de ciberseguridad y proteccion de datos: responde preguntas sobre requisitos legales en tailandes, util para equipos legales y de cumplimiento que trabajan en ese idioma.
- Apoyo en formacion y CTF: ayuda a explicar vulnerabilidades y tecnicas dentro de un entorno de entrenamiento o competicion autorizado, con el modo de razonamiento activado cuando se necesita una explicacion paso a paso.
- Asistente interno de operaciones de seguridad: integrado tras la API compatible con OpenAI de vLLM, puede atender consultas repetitivas de un equipo SOC en una red interna, con la clave de API y el enlace restringido a 127.0.0.1 o a la red local.
- Analisis de capturas o documentacion escaneada: la entrada de imagen permite incorporar diagramas de red o capturas de pantalla en el diagnostico, siempre que la tarea lo requiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el servidor necesita unos 73 GB libres en el pool de memoria unificada de la DGX Spark; el repo pesa 47,0 GB en disco y la imagen de vLLM otros 29 GB (unos 76 GB de descarga total en la primera puesta en marcha).
- GPU recomendada: 1 x NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), unica configuracion validada por el autor.
- GPU de consumo: no hay datos sobre ejecucion en RTX 4090 u otras tarjetas consumer; el formato NVFP4 y el tamano de pesos hacen poco probable su ejecucion en GPU consumer sin mas validacion.
- Despliegue: vLLM con la imagen comunitaria `eugr/spark-vllm:nightly-20261211` (arm64, sm_121), `--tensor-parallel-size 1`, `--max-model-len 131072`, backend Mamba `flashinfer`, backend de atencion `FLASHINFER`, `--enable-prefix-caching`, `--gpu-memory-utilization 0.6`, `--trust-remote-code`. Con esas opciones vLLM informa de una cache KV de unos 1,56 millones de tokens, suficiente para aproximadamente 12 peticiones simultaneas a 128K.
- Latencia y throughput: no disponibles. El primer arranque tarda varios minutos por la compilacion de nucleos; los arranques posteriores reutilizan la cache y tardan unos 3 minutos.
- Descarga inicial: en una DGX Spark con linea de ~180 Mbps, pesos e imagen tardaron unos 45 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Precision / formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4 | 74B totales, ~9B activos | 131.072 (hasta 262.144) | OpenMDW-1.1 | NVFP4/FP8/BF16, safetensors | Hugging Face publico |
| OpenThai 2.1 Nemotron-3.5-Bolt-74B-A9B-NVFP4 (modelo base) | 74B totales, ~9B activos | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | NVFP4, safetensors | Hugging Face publico |
| NVIDIA Nemotron-3.5-Bolt-74B-A9B (origen de la linea) | 74B totales, ~9B activos | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo ni de otros modelos de ciberseguridad en tailandes en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance de uso restringido: la model card indica explicitamente que el modelo esta destinado solo a trabajo de seguridad autorizado (pruebas contratadas, red team con alcance acordado, CTF, formacion, operaciones de seguridad y defensa de sistemas propios o administrados). El usuario es responsable del cumplimiento legal y de los terminos de su encargo.
- Idiomas limitados a tailandes e ingles; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinacion: como cualquier modelo generativo de 74B, puede producir contenido plausibly incorrecto en analisis de incidentes, normativa o comandos tecnicos; se recomienda verificacion humana, especialmente en ambito legal y de seguridad.
- Sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible.
- Licencia OpenMDW-1.1: las condiciones concretas para uso comercial no estan detalladas en la informacion proporcionada; debe consultarse el texto en openmdw.ai antes de un despliegue en produccion.
- Sin validacion fuera de la DGX Spark: el autor solo ha probado el modelo en esa plataforma, con una imagen comunitaria de vLLM; otros entornos y versiones de vLLM no estan validados.
- Servidor sin autenticacion por defecto: la configuracion de arranque escucha en 0.0.0.0 sin contrasena; en redes compartidas debe restringirse a 127.0.0.1 o anadir `--api-key`.
- El modelo usa `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; debe revisarse antes de su uso en entornos sensibles.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano exacto de los pesos ni la VRAM necesaria.
- Tamano de repositorio de 47,0 GB y ~76 GB de descarga total en el primer despliegue, lo que exige planificar el espacio en disco.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/neronain/Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4
- Modelo base (OpenThai 2.1 Bolt): https://huggingface.co/iapp/OpenThai2.1-Nemotron-3.5-Bolt-74B-A9B-NVFP4
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Imagen de vLLM para DGX Spark: `eugr/spark-vllm:nightly-20261211` (Docker)
