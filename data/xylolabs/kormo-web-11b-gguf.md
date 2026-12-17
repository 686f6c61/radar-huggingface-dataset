# Xylolabs/KORMo-Web-11B-GGUF

## Resumen

KORMo-Web-11B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal KORMo-Web-11B, desarrollado por KORMo-VL y convertida a GGUF por Xylolabs. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) orientado a tareas de agente web y GUI (gui-agent, web-agent), capaz de procesar capturas de pantalla o paginas renderizadas junto con instrucciones de texto para interactuar con interfaces. El modelo base tiene 10.756.624.384 parametros (aproximadamente 11B) y soporta coreano e ingles.

La relevancia de esta publicacion reside en que permite ejecutar el modelo en llama.cpp sobre CUDA, Metal o CPU, lo que habilita el despliegue local de un agente web multimodal en GPUs de consumo de 24 GB o en Apple Silicon, con una ventana de contexto de hasta 32K tokens. Incluye un parche especifico (`llava-onevision.patch`) necesario para el proyector de vision, ya que el llama.cpp estandar solo ejecuta el modelo de texto.

El repositorio ofrece ocho niveles de cuantizacion (desde Q8_0 hasta IQ3_M) con metricas de divergencia KL y precision top-1 frente a BF16, lo que permite elegir el compromiso entre tamano y fidelidad de forma informada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje; el proyector de vision requiere el parche llava-onevision para llama.cpp) |
| Parametros totales | 10.756.624.384 (~11B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K tokens (segun la model card, con Q8_0 en 24 GB+) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M (imatrix) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars mmproj F16/Q8_0 e imatrix |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base KORMo-Web-11B en la informacion proporcionada. Por los metadatos y la model card se deduce que es un modelo multimodal de tipo vision-lenguaje con un proyector de vision compatible con la familia llava-onevision, dado que el parche necesario para llama.cpp se denomina `llava-onevision.patch`. El modelo base tiene 10.756.624.384 parametros.

La conversion a GGUF la realiza Xylolabs, que genera cuantizaciones con imatrix (`KORMo-Web-11B.imatrix.gguf`, 13.23 MB) y un proyector multimodal separado (`mmproj-KORMo-Web-11B-F16.gguf` y `mmproj-KORMo-Web-11B-Q8_0.gguf`). No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo incorpora un modo de razonamiento (thinking) activado por defecto, que puede desactivarse mediante el parametro `enable_thinking` en la plantilla de chat.

## Capacidades

- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): interpretacion de capturas de pantalla y paginas web renderizadas.
- Agente web y GUI (gui-agent, web-agent): interaccion con interfaces, identificacion de elementos y planificacion de acciones sobre paginas.
- Modo de razonamiento (thinking) activado por defecto; desactivable para respuestas directas.
- Conversacion multi-turno (tag conversational).
- Soporte de plantilla de chat con Jinja (`--jinja`).
- Capacidades multilingues limitadas a coreano e ingles.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.
- No se menciona soporte de audio en la informacion disponible.

## Casos de uso

- Automatizacion de navegacion web: el modelo puede recibir una captura de pantalla de una pagina y una instruccion en lenguaje natural para identificar el siguiente elemento a pulsar o el campo a rellenar, integrándose en un bucle de agente que ejecuta acciones sobre el navegador.
- Testing automatizado de interfaces: analizar capturas de pantalla de una aplicacion web para detectar regresiones visuales o elementos mal renderizados, aprovechando la ventana de 32K tokens para incluir contexto adicional de la pagina.
- Asistentes de accesibilidad para usuarios coreanos o angloparlantes: describir el contenido de una pantalla o pagina y guiar al usuario paso a paso mediante instrucciones en coreano o ingles.
- Extraccion estructurada de informacion de paginas renderizadas: dado que procesa imagenes y texto, puede extraer datos de tablas o formularios que no estan disponibles en el HTML plano, como graficos o componentes dinamicos.
- Agentes de automatizacion de tareas administrativas en portales web: rellenar formularios y navegar flujos multi-paso, con el modo thinking activado para planificar secuencias de acciones complejas.
- Despliegue local en estaciones de trabajo o portatiles Apple Silicon: al ejecutarse en llama.cpp con cuantizaciones Q4_K_M (6.56 GB) o Q5_K_M (7.66 GB), permite prototipar agentes web sin depender de APIs externas ni enviar capturas de pantalla a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a equipos de investigacion seleccionar el nivel de cuantizacion adecuado segun sus requisitos de precision y memoria.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a BF16 (divergencia KL y precision top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 11.44 GB | 0.001357 | 98.30% | 0.004699 | 98.40% | 0.000973 | 98.52% |
| Q6_K | 8.83 GB | 0.002771 | 97.58% | 0.006418 | 97.77% | 0.002077 | 97.82% |
| Q5_K_M | 7.66 GB | 0.006964 | 95.99% | 0.010319 | 96.52% | 0.004865 | 96.88% |
| Q4_K_M | 6.56 GB | 0.016915 | 94.06% | 0.028158 | 94.45% | 0.013323 | 94.48% |
| Q4_K_S | 6.23 GB | 0.022264 | 93.11% | 0.034518 | 93.80% | 0.017122 | 93.84% |
| IQ4_XS | 5.90 GB | 0.027927 | 92.33% | 0.042670 | 92.99% | 0.021583 | 92.86% |
| Q3_K_M | 5.31 GB | 0.051346 | 89.69% | 0.070909 | 90.91% | 0.038036 | 90.66% |
| IQ3_M | 4.98 GB | 0.085897 | 87.25% | 0.127902 | 87.67% | 0.067227 | 88.11% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 GB (IQ3_M, 4.98 GB de pesos) y 11.4 GB (Q8_0, 11.44 GB de pesos), mas el proyector multimodal (mmproj F16 o Q8_0, 592.85 MB) y el espacio para la cache KV segun el contexto.
- GPU recomendadas: segun la model card, cabe en GPUs de 24 GB o superiores y en Apple Silicon Macs con hasta 32K de contexto usando Q8_0 (11.4 GB). No se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: si cabe, dado que la model card indica compatibilidad con GPUs de 24 GB o mas (por ejemplo, RTX 3090, RTX 4090, RTX A5000) y con Apple Silicon Macs. Las cuantizaciones Q4_K_M (6.56 GB) o Q5_K_M (7.66 GB) podrian caber en GPUs de 8-12 GB, aunque la model card no lo confirma explicitamente.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli) sobre CUDA, Metal o CPU. Requiere aplicar `llava-onevision.patch` al commit `e4b620af19f02960dea7a3a81de7c5805aa3a333` de llama.cpp para el proyector de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Los unicos datos de referencia son las metricas internas de fidelidad de cuantizacion frente a BF16 mostradas en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KORMo-Web-11B-GGUF | ~11B | hasta 32K | metricas KL/top-1 frente a BF16 (ver tabla) | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; al ser un modelo orientado a agentes web sobre imagenes, existe riesgo de identificar erroneamente elementos de la interfaz o inventar acciones.
- Limitaciones de idioma: solo soporta coreano e ingles; el castellano no esta soportado de forma declarada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia. El parche `llava-onevision.patch` esta bajo la licencia MIT de llama.cpp.
- El modelo piensa por defecto: es necesario usar `--chat-template-kwargs '{"enable_thinking":false}'` para obtener respuestas directas, lo que anade latencia y tokens de salida si no se desactiva.
- Requiere un parche no estandar de llama.cpp (`llava-onevision.patch`) aplicado a un commit concreto (`e4b620af19f02960dea7a3a81de7c5805aa3a333`); versiones posteriores de llama.cpp podrian no ser compatibles sin adaptacion.
- El repositorio ocupa 97.2 GB en total, aunque cada archivo de cuantizacion individual es mucho menor; descargar solo el archivo deseado.
- La cuantizacion IQ3_M reduce la precision top-1 hasta 87.25% en WikiText-2, lo que puede degradar tareas de agente que requieran alta fidelidad.
- No se dispone de informacion sobre el proceso de entrenamiento del modelo base, lo que dificulta evaluar sus sesgos y su comportamiento fuera de los dominios de agente web/GUI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Parche llama-onevision: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/resolve/main/llava-onevision.patch
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/blob/main/LICENSE
