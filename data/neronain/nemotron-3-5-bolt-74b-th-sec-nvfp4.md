# neronain/Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4

## Resumen

Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4 es un asistente de ciberseguridad orientado al tailandes, publicado por el usuario neronain como checkpoint NVFP4 listo para servir. Se trata de un ajuste fino sobre OpenThai 2.1 Bolt (iApp Technology), a su vez adaptacion al tailandes del modelo NVIDIA Nemotron-3.5-Bolt-74B-A9B. El resultado es un modelo de 74.000 millones de parametros totales con unos 9.000 millones activos por token, pensado para trabajo de seguridad autorizado: planificacion de pentesting, analisis de incidentes, hardening, estandares de seguridad y legislacion tailandesa de ciberseguridad y proteccion de datos.

La relevancia practica del checkpoint radica en que el ajuste ya esta fusionado en los pesos y cuantizado en NVFP4, de modo que el repositorio (47,0 GB) se sirve directamente con vLLM en una unica NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), sin descargar modelo base ni adaptadores. La arquitectura es hibrida Mamba-2/Transformer con mezcla de expertos latente y codificador de vision RADIO, con una ventana de contexto por defecto de 131.072 tokens (262.144 como maximo de configuracion, aunque el entrenamiento de contexto largo de NVIDIA se detuvo en 128K).

La licencia es OpenMDW-1.1 y el acceso al repositorio esta restringido, por lo que requiere una cuenta de Hugging Face con permiso concedido. El modelo esta publicado en diciembre de 2026 y acumula 27 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / Transformer con mezcla de expertos (MoE) latente; codificador de vision RADIO |
| Parametros totales | 74B (según la model card; el recuento de parametros del Hub no esta verificado) |
| Parametros activos | ~9B por token (MoE) |
| Longitud de contexto | 131.072 por defecto; 262.144 maximo de configuracion (entrenamiento largo hasta 128K) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados y compartidos; FP8 en proyecciones de entrada/salida de Mamba, q/k/v/o de atencion y LM head; BF16 en proyecciones latentes, router, embeddings y torre de vision |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | OpenMDW-1.1 (campo `license: other` en el Hub) |
| Formato de pesos | safetensors (checkpoint NVFP4, 47,0 GB) |
| Libreria de inferencia | vLLM |
| Pipeline | image-text-to-text |
| Hardware validado | 1 x NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) |
| Modo de razonamiento | Desactivado por defecto (etiquetas think) |
| Acceso | Restringido (requiere autorizacion en el repositorio) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina capas Mamba-2 con capas Transformer y una mezcla de expertos latente: 74B de parametros totales con aproximadamente 9B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La torre de vision es el codificador RADIO, lo que habilita la entrada de imagenes en el mismo formato de mensajes que OpenAI. La cuantizacion es mixta y deliberada: NVFP4 en expertos, FP8 en proyecciones Mamba y atencion, y BF16 en componentes sensibles como el router, los embeddings, las proyecciones latentes y el codificador visual.

La cadena de linaje es NVIDIA Nemotron-3.5-Bolt-74B-A9B, adaptado al tailandes por iApp Technology como OpenThai 2.1 Bolt, y ajustado despues para ciberseguridad en tailandes (TH-Sec). La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el entrenamiento de contexto largo de NVIDIA se detuvo en 128K tokens, pese a que la configuracion admite 256K y este ultimo paso una prueba de recuperacion.

## Capacidades

- Generacion de texto conversacional y razonamiento en tailandes e ingles.
- Entrada multimodal de imagenes (image-text-to-text): analisis de capturas, registros y diagramas enviados como imagen.
- Conocimiento especializado en ciberseguridad: planificacion de pruebas de penetracion, analisis de incidentes, hardening, estandares de seguridad y legislacion tailandesa (PDPA y normativa de ciberseguridad).
- Soporte de tool calling / function calling: el despliegue de referencia activa `--enable-auto-tool-choice` con el parser `qwen3_coder`.
- Modo de razonamiento opcional mediante un parser dedicado (`ultra_v3`), desactivado por defecto (etiquetas think).
- Capacidad de agente y razonamiento multi-paso, con consideracion explicita del contexto y la autorizacion en las respuestas.
- Soporte de contexto largo: 128K por defecto, con prefijo cacheado (`--enable-prefix-caching`) para conversaciones multi-turno extensas.
- API compatible con OpenAI a traves de vLLM.

## Casos de uso

- Planificacion de pruebas de penetracion autorizadas: el modelo puede redactar el alcance, enumerar fases y proponer vectores de ataque teniendo en cuenta el contexto de autorizacion, gracias a su ajuste especifico en seguridad y a la ventana de 128K para incorporar el contrato y la documentacion del cliente.
- Analisis de incidentes y triaje de registros: con 128K de contexto y soporte de imagenes, puede recibir capturas de paneles o logs extensos y resumir que ha ocurrido y que pasos seguir, como muestra el ejemplo de la model card.
- Hardening y revision de configuraciones: el modelo puede contrastar configuraciones de servidores, politicas de firewall o parametros de sistemas operativos frente a estandares de seguridad y proponer cambios concretos.
- Consultas sobre normativa tailandesa de proteccion de datos: responde preguntas sobre obligaciones del PDPA (por ejemplo, a quien notificar una brecha y en que plazo), lo que resulta util para equipos de cumplimiento que trabajan en tailandes.
- Asistente de operaciones de seguridad (SOC) en tailandes: integrado via API compatible con OpenAI, puede atender consultas de analistas en su idioma nativo y reducir la friccion de un equipo local.
- Formacion y CTF: el modelo esta entrenado para tener en cuenta el contexto y la autorizacion, lo que lo hace adecuado como tutor en ejercicios de seguridad dentro de un alcance acordado.
- Automatizacion con herramientas: mediante tool calling puede invocar escaneres o consultas a bases de vulnerabilidades en un pipeline de analisis, con el parser `qwen3_coder` ya configurado en el despliegue de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el servidor necesita aproximadamente 73 GB libres en el pool de memoria unificada, con `--gpu-memory-utilization 0.6`. Con esa configuracion vLLM informa de una cache KV de unos 1,56 millones de tokens, suficiente para unas 12 peticiones a contexto completo de 128K.
- GPU recomendada: 1 x NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), unico hardware validado por el autor.
- GPU de consumo: no hay datos de despliegue en GPU de consumo; el checkpoint NVFP4 de 47 GB no esta pensado para tarjetas consumer convencionales.
- Disco: 47 GB para los pesos mas unos 29 GB para la imagen de vLLM.
- Software: Docker con NVIDIA Container Toolkit (preinstalado en DGX OS), Hugging Face CLI y la imagen `eugr/spark-vllm:nightly-20261211` (arm64, sm_121), que es la version validada; versiones mas recientes de vLLM deberian funcionar pero no se han probado.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--tensor-parallel-size 1`, `--max-model-len 131072`, backends `flashinfer` para Mamba y atencion, y `--enable-prefix-caching`.
- Latencia y throughput: no se han publicado cifras. El arranque en frio tarda varios minutos por la compilacion de kernels; los reinicios posteriores reutilizan la cache y tardan unos 3 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4 (este) | 74B totales / ~9B activos | 128K por defecto, 256K max. | OpenMDW-1.1 | Repositorio restringido | Ajuste en ciberseguridad y tailandes; NVFP4 para DGX Spark |
| OpenThai 2.1 Bolt (Nemotron-3.5-Bolt-74B-A9B-NVFP4) | 74B totales / ~9B activos | No disponible | No disponible | Publico en Hugging Face (iapp) | Modelo base del ajuste; adaptacion al tailandes sin especializacion en seguridad |
| NVIDIA Nemotron-3.5-Bolt-74B-A9B | 74B totales / ~9B activos | 128K de entrenamiento largo | No disponible | No disponible | Modelo original de NVIDIA; sin adaptacion al tailandes ni ajuste de seguridad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar especializado en tailandes e ingles, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas incorrectas en materia de seguridad o normativa; la model card no reporta evaluaciones de fiabilidad.
- Limitaciones de contexto: el entrenamiento de contexto largo se detuvo en 128K, por lo que el uso a 256K, aunque funcione y haya superado una prueba de recuperacion, no esta respaldado por entrenamiento.
- Restricciones de licencia: OpenMDW-1.1; el campo `license: other` del Hub remite a esa licencia. Es necesario revisar sus terminos antes de un uso comercial.
- Uso autorizado: el modelo esta destinado exclusivamente a trabajo de seguridad autorizado (pentesting contratado, red team dentro de alcance, CTF, operaciones de seguridad y defensa de sistemas propios); el usuario es responsable de cumplir la legislacion aplicable.
- Acceso restringido: el repositorio exige autorizacion previa en Hugging Face.
- Hardware: solo esta validado en una DGX Spark con una imagen concreta de vLLM; no hay datos de despliegue en otras plataformas.
- Modo de razonamiento: desactivado por defecto y requiere un plugin de parser externo (`ultra_v3_reasoning_parser.py`) para activarse.
- Recuento de parametros no verificado en el Hub; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neronain/Nemotron-3.5-Bolt-74B-TH-Sec-NVFP4
- Modelo base (OpenThai 2.1 Bolt): https://huggingface.co/iapp/OpenThai2.1-Nemotron-3.5-Bolt-74B-A9B-NVFP4
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Imagen de vLLM para DGX Spark: `eugr/spark-vllm:nightly-20261211` (Docker Hub)
