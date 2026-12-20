# Xylolabs/KORMo-Web-11B-GGUF

## Resumen

KORMo-Web-11B-GGUF es la version cuantizada en formato GGUF de KORMo-Web-11B, un modelo multimodal de tipo imagen-texto a texto desarrollado por KORMo-VL y empaquetado por Xylolabs para su ejecucion con llama.cpp. Esta orientado a tareas de agente web y agente de interfaz grafica (GUI-agent, web-agent), es decir, a interpretar capturas de pantalla o paginas y actuar sobre ellas de forma conversacional. El modelo base cuenta con 10.756.624.384 parametros (aproximadamente 11B) y soporta los idiomas coreano e ingles.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de vision-lenguaje de 11B en hardware local mediante llama.cpp (CUDA, Metal o CPU), con cuantizaciones que van desde Q8_0 (11,44 GB) hasta IQ3_M (4,98 GB), acompanadas de tablas de divergencia KL y acuerdo top-1 frente al modelo BF16 de referencia. El repositorio ocupa 97,2 GB e incluye sidecars para el proyector de vision (`mmproj-KORMo-Web-11B-Q8_0.gguf`, 592,85 MB), una matriz de importancia (`KORMo-Web-11B.imatrix.gguf`, 13,23 MB) y un parche de llama.cpp para habilitar el proyector visual.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para integraciones de agentes que necesitan razonamiento visual sobre interfaces, con un modo de pensamiento activado por defecto que puede desactivarse mediante parametros de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal imagen-texto a texto; el repositorio indica que el modelo de texto se ejecuta con llama.cpp y el proyector de vision requiere el parche `llava-onevision.patch`) |
| Parametros totales | 10.756.624.384 (aproximadamente 11B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecar `mmproj` en GGUF Q8_0 para el proyector de vision |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base KORMo-Web-11B en la informacion proporcionada. Los metadatos indican que es un modelo multimodal de pipeline `image-text-to-text` con aproximadamente 10,76 mil millones de parametros, y que su proyector de vision se integra en llama.cpp mediante un parche denominado `llava-onevision.patch`, lo que sugiere un componente de proyeccion visual compatible con la familia LLaVA-OneVision. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica de esta publicacion es la conversion a GGUF y la cuantizacion del modelo base, con evaluacion cuantitativa de la perdida de fidelidad frente a BF16. El autor publica tablas de divergencia KL y acuerdo top-1 sobre WikiText-2, sobre un conjunto de chat y sobre un conjunto held-out, ademas de una matriz de importancia (`imatrix`) para las cuantizaciones de tipo IQ. El modelo incorpora un modo de razonamiento ("thinking") activado por defecto, que puede desactivarse pasando `enable_thinking: false` en los kwargs de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagenes y capturas de pantalla (pipeline `image-text-to-text`), orientada a interpretar paginas web e interfaces graficas.
- Razonamiento visual para tareas de agente web y agente GUI.
- Modo de pensamiento (etiquetas think) activado por defecto, desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- Ejecucion con llama.cpp en CUDA, Metal y CPU, con soporte de `llama-server` y `llama-mtmd-cli`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de plantilla de chat mediante `--jinja`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, audio ni agentes multi-paso mas alla de la orientacion declarada a agentes web/GUI.

## Casos de uso

- Automatizacion de navegacion web: el modelo puede recibir una captura de una pagina y describir o interpretar su contenido gracias a su pipeline imagen-texto, integrándose en un bucle de agente que decide la siguiente accion sobre la interfaz.
- Agentes de interfaz grafica (GUI-agent): analizar pantallas de aplicaciones de escritorio o moviles para localizar elementos y guiar interacciones, aprovechando el contexto de 32.768 tokens para mantener el historial de acciones.
- Asistencia a usuarios en coreano e ingles: atender consultas sobre contenido visual (documentos, capturas, paginas) en ambos idiomas soportados.
- Despliegue local en estaciones de trabajo: ejecutar el modelo con llama.cpp en GPU consumer o CPU usando cuantizaciones Q4_K_M (6,56 GB) o IQ4_XS (5,90 GB) para tareas de vision-lenguaje sin depender de la nube.
- Procesamiento por lotes de capturas de pantalla: describir o clasificar imagenes con `llama-mtmd-cli` en pipelines offline, usando Q8_0 (11,44 GB) cuando se requiere maxima fidelidad frente a BF16.
- Prototipado de agentes web en entornos con recursos limitados: emplear IQ3_M (4,98 GB) para pruebas rapidas, asumiendo una caida de acuerdo top-1 hasta el 87,25% en WikiText-2.
- Servidor de inferencia multimodal: exponer el modelo con `llama-server --mmproj ... --jinja -ngl 99 -c 32768` para aplicaciones que envian imagenes y prompts de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 11,44 GB | 0,001357 | 98,30% | 0,004699 | 98,40% | 0,000973 | 98,52% |
| Q6_K | 8,83 GB | 0,002771 | 97,58% | 0,006418 † | 97,77% | 0,002077 | 97,82% |
| Q5_K_M | 7,66 GB | 0,006964 | 95,99% | 0,010319 † | 96,52% | 0,004865 | 96,88% |
| Q4_K_M | 6,56 GB | 0,016915 | 94,06% | 0,028158 † | 94,45% | 0,013323 | 94,48% |
| Q4_K_S | 6,23 GB | 0,022264 | 93,11% | 0,034518 † | 93,80% | 0,017122 | 93,84% |
| IQ4_XS | 5,90 GB | 0,027927 | 92,33% | 0,042670 † | 92,99% | 0,021583 | 92,86% |
| Q3_K_M | 5,31 GB | 0,051346 | 89,69% | 0,070909 † | 90,91% | 0,038036 | 90,66% |
| IQ3_M | 4,98 GB | 0,085897 | 87,25% | 0,127902 † | 87,67% | 0,067227 | 88,11% |

† El texto de calibracion de estos ficheros comparte formulaciones con el texto de prueba de chat (aproximadamente el 1% de sus ventanas de 48 caracteres), por lo que su KL de chat resulta optimista; el autor recomienda compararlos en WikiText-2 y held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,98 GB (IQ3_M) y 11,44 GB (Q8_0) solo para los pesos; hay que sumar el proyector de vision (`mmproj-KORMo-Web-11B-Q8_0.gguf`, 592,85 MB) y la cache KV para el contexto configurado (hasta 32.768 tokens).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El ejemplo de ejecucion usa `-ngl 99` para descargar todas las capas en GPU, compatible con CUDA y Metal.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M (6,56 GB), Q4_K_S (6,23 GB), IQ4_XS (5,90 GB), Q3_K_M (5,31 GB) o IQ3_M (4,98 GB); las cuantizaciones Q8_0 y Q6_K requieren alrededor de 11,44 GB y 8,83 GB de pesos.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-mtmd-cli`), con el parche `llava-onevision.patch` aplicado sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333` para habilitar el proyector de vision. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos comparativos |
|---|---|---|---|---|---|
| KORMo-Web-11B-GGUF | 10,76B | 32.768 tokens | Apache 2.0 | GGUF | Tablas KL/top-1 frente a BF16 |
| KORMo-Web-11B (base) | 10,76B | no disponible | Apache 2.0 | no disponible | Modelo de referencia BF16 |
| Alternativas de vision-lenguaje de ~11B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; al tratarse de un modelo de vision-lenguaje orientado a agentes, la interpretacion de capturas puede ser erronea y conviene validar las acciones propuestas.
- Limitaciones de idioma: solo se declaran coreano e ingles; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el parche `llava-onevision.patch` se distribuye bajo la licencia MIT de llama.cpp.
- Caveats de produccion: el proyector de vision requiere aplicar un parche sobre un commit concreto de llama.cpp (`e4b620af19f02960dea7a3a81de7c5805aa3a333`), lo que puede complicar el mantenimiento al actualizar llama.cpp. El modelo piensa por defecto, lo que incrementa la latencia salvo que se desactive `enable_thinking`. Las cuantizaciones Q6_K y Q5_K_M presentan KL de chat optimista por solapamiento de calibracion, segun el propio autor. Las cuantizaciones IQ3_M y Q3_K_M pierden mas de un 10% de acuerdo top-1 frente a BF16 en WikiText-2.
- El repositorio ocupa 97,2 GB, por lo que la descarga completa requiere espacio en disco considerable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kormo-web-11b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche de vision: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/resolve/main/llava-onevision.patch
- Repositorio de Xylolabs (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
