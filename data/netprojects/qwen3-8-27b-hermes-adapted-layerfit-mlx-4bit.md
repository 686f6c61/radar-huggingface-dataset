# netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo harness-hub/Qwen3.8-27B-hermes-adapted, una adaptacion del Qwen3.8-27B de Alibaba orientada al agente Hermes. La publica netprojects (Paris Michalas), un tercero no afiliado ni a Alibaba Cloud ni al equipo Qwen ni a harness-hub, y emplea una tecnica propia denominada LayerFit: una busqueda de precision mixta por capa que asigna mas bits a las partes del modelo que mas degradan a baja precision, manteniendo el mismo presupuesto de tamano que una cuantizacion uniforme.

El resultado es un paquete de 16,5 GB en disco pensado para Macs de 32 GB de memoria unificada, con la torre de vision conservada en bf16, una ventana de contexto de 262K tokens y la cabeza de prediccion multi-token (MTP) del modelo incluida en 8 bits para decodificacion especulativa. Los pesos estan en formato MLX estandar, de modo que cargan con mlx-lm, mlx-vlm y LM Studio sin modificaciones.

Su relevancia es practica: permite ejecutar localmente en hardware de consumo Apple un modelo de unos 28.200 millones de parametros con capacidades multimodales (image-text-to-text), tool calling y modo de razonamiento, algo que con cuantizaciones uniformes de 4 bits pierde mas calidad. El autor reporta una mejora de 2,1 puntos en acuerdo top-1 con bf16 y una reduccion del 34% en divergencia KL frente a un 4 bits estandar del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 (tag `qwen3_5`) con atencion lineal en bloques; torre de vision integrada; cabeza MTP |
| Parametros totales | 28.206.101.232 (28,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 4 bits con precision mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits. Otras variantes del autor: 2, 2.5, 3, 6 y 8 bits |
| Idiomas soportados | no disponible (la model card no detalla el reparto por idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 16,5 GB); compatible con mlx-lm, mlx-vlm y LM Studio |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 (identificador de arquitectura `qwen3_5`) con atencion lineal en determinados bloques, torre de vision para entrada de imagen y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa autocontenida. La adaptacion "hermes-adapted" de harness-hub ajusta el modelo base para el agente Hermes, con enfasis declarado en agentes y generacion de codigo.

Sobre esa base, netprojects aplica LayerFit: mide la degradacion de cada componente (bloques MLP, atencion, atencion lineal, embeddings y cabeza de salida) a baja precision y distribuye el presupuesto de bits donde mas contribuye a preservar la salida del bf16. La receta de bits es la hallada para el Qwen3.8-27B base y revalidada sobre este modelo; el detalle exacto esta en `layerfit-recipe.json` del repositorio. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262K tokens.
- Razonamiento con modo thinking activable (la model card menciona etiquetas think; el build supera 2/2 pruebas de thinking).
- Generacion de codigo: el build pasa 3/3 en la prueba combinada de tool call y coding.
- Tool calling y function calling, con soporte declarado para flujos de agente.
- Razonamiento matematico: 45/50 en GSM8K-50 con thinking desactivado.
- Entrada de imagen (pipeline image-text-to-text); la prueba de imagen del build pasa.
- Decodificacion especulativa mediante la cabeza MTP incluida en 8 bits.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac: con 28,2 B de parametros y tool calling verificado, se puede usar como copiloto en el editor o en la terminal para generar, revisar y refactorizar codigo sin enviar datos a la nube, aprovechando que carga en mlx-lm y LM Studio.
- Agente autonomo de multiples pasos: la ventana de 262K tokens permite mantener en contexto el historial completo de herramientas, resultados y ficheros de un flujo de agente largo, y la cabeza MTP acelera la generacion en bucles iterativos.
- Analisis de documentos e imagenes en local: al conservar la torre de vision en bf16, sirve para extraer informacion de capturas, diagramas o documentos escaneados en un portatil Apple sin conexion.
- Razonamiento matematico asistido: con 45/50 en GSM8K-50 en modo sin thinking, es adecuado para resolver problemas aritmeticos y de varios pasos en herramientas educativas o de analisis financiero interno.
- Prototipado de pipelines de IA en Apple Silicon: desarrolladores que quieran validar un flujo de agente o RAG antes de desplegarlo en servidores pueden iterar con este build de 16,5 GB en un Mac de 32 GB y luego mover el mismo modelo a GPU.
- Atencion al cliente y soporte tecnico offline: conversaciones multi-turno con contexto largo y capacidad de invocar funciones (consultar pedidos, abrir tickets) en entornos con requisitos de privacidad que impiden usar APIs externas.
- Investigacion sobre cuantizacion: el repositorio incluye la receta LayerFit y metricas de acuerdo top-1 y KL, lo que lo convierte en un caso de estudio reproducible para comparar precisiones mixtas frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

Datos publicados por el autor para este build concreto:

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 45/50 |
| Tool call y coding (3 pruebas) | 3/3 pass |
| Thinking (2 pruebas) | 2/2 pass |
| Entrada de imagen | pass |

Comparativa de cuantizacion del propio autor (mismo tamano, pesos de lenguaje, frente a su merge bf16):

| Variante | Acuerdo top-1 con bf16 | Error KL |
|---|---|---|
| 4 bits estandar (mismos bits por capa) | 92,6% | 0,0359 |
| LayerFit 4 bits | 94,0% | 0,0238 (34% menor) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks estandar para este build; el autor remite a la model card del modelo base para sus cifras propias.

## Requisitos de hardware

- Memoria: 16,5 GB en disco; pensado para Macs con 32 GB de memoria unificada, dejando margen para macOS y prompts largos (la descarga es como maximo el 60% de la memoria).
- Alternativas del mismo autor segun memoria: 2 bits (9,1 GB, solo texto) para 16 GB; 2,5 bits (11,5 GB) para 16 GB en modo stretch; 3 bits (13,1 GB) para 24 GB; 6 y 8 bits para 48 GB o mas.
- GPU: exclusivamente Apple Silicon (M-series); no esta pensado para CUDA ni ROCm.
- Ajuste en consumer: si, en Macs de 32 GB o superiores. En 16 GB solo mediante los builds de 2 o 2,5 bits.
- Despliegue: mlx-vlm (imagen y texto), mlx-lm (texto) y LM Studio. No aplica vLLM, TGI ni llama.cpp por el formato MLX.
- Truco de memoria: `sudo sysctl iogpu.wired_limit_mb=12800` permite al GPU usar mas memoria en configuraciones stretch.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con MTP deberia reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 4-bit) | 28,2 B | 262K | 4 bits mixta, vision bf16, MTP 8 bits | Apache-2.0 | Hugging Face, 16,5 GB, solo Apple Silicon |
| harness-hub/Qwen3.8-27B-hermes-adapted (base) | 27 B (segun nombre) | no disponible | pesos completos | Apache-2.0 | Hugging Face |
| netprojects LayerFit MLX 6-bit / 8-bit | 28,2 B | 262K | 6 y 8 bits | Apache-2.0 | Hugging Face, para 48 GB o mas |
| Qwen3.8-27B (modelo original de Qwen) | 27 B (segun nombre) | no disponible | pesos completos y cuantizaciones de terceros | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Solo Apple Silicon: el formato MLX no se puede desplegar en GPU NVIDIA o AMD sin reconvertir los pesos.
- Cuantizacion con perdida: aunque LayerFit reduce la divergencia, el acuerdo top-1 con bf16 es del 94,0%, no del 100%; tareas muy sensibles a la precision pueden degradarse.
- Rendimiento medido con muestras pequenas: GSM8K-50 y pruebas de 2 o 3 casos son indicativas, no concluyentes.
- Modelo de terceros: netprojects no esta afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; la calidad del ajuste Hermes depende del modelo base.
- Idiomas no documentados: la model card no detalla el soporte multilingue, por lo que conviene validar el idioma objetivo antes de produccion.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; el modo thinking puede mitigarlo en parte, pero no lo elimina.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar los ficheros LICENSE y NOTICE; LayerFit es una marca registrada de NetProjects, lo que puede afectar al uso del nombre en derivados.
- Contexto de 262K: en un Mac de 32 GB, prompts muy largos reducen el margen de memoria y pueden provocar swap o fallos; el autor recomienda prompts de pocos miles de tokens en configuraciones stretch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Variante 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit
- Variante 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Variante 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Variante 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Variante 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
