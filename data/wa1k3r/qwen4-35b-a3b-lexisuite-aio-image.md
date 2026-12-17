# Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image

## Resumen

Qwen4-35B-A3B-LexiSuite-AIO-Image es una imagen de arranque USB (formato `.img.xz`) que incluye el modelo Qwen4-35B-A3B cuantizado por LexiSuite junto con el motor de inferencia LexiEngine, el panel de control LexiPanel y el sistema operativo LexiOS. El modelo base es Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, publicado por el usuario Wa1k3r bajo licencia Apache 2.0.

El paquete resuelve el problema de despliegue local: el usuario escribe la imagen en un USB de 64 GB o mas, arranca el equipo y accede al modelo desde el navegador sin descargas adicionales ni configuracion del motor. La cuantizacion propietaria IQ4_XS/Q6_K/Q8_0 ocupa 34,9 GB y se distribuye integrada en la imagen, no como archivo GGUF independiente.

Su relevancia actual radica en que ofrece una via reproducible para ejecutar un modelo MoE de 35B en una GPU de consumo (Radeon RX 7900 XTX de 24 GB) con contexto completo de 262.144 tokens y cache `q4_0h`, con soporte de tool calling estructurado y arranque Secure Boot verificado en maquina virtual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS (matrices gate y up de expertos), Q6_K (36 de 40 matrices down de expertos), Q8_0 (tronco denso, embeddings y bloque draft), IQ4_NL (tabla n-gram) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (integrado en imagen USB `.img.xz`; no publicado como archivo suelto) |
| Tamano del archivo de modelo | 34,9 GB |
| Tamano de la imagen comprimida | 36,3 GB (edicion Developer) / 35,9 GB (edicion Secure Boot) |
| Tamano de la imagen escrita | 44,6 GB (Developer) / 42,4 GB (Secure Boot) |
| Pipeline | image-text-to-text |
| Motor de inferencia | LexiEngine (build `d85535a`) |
| Cache KV | `q4_0h` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. La cuantizacion de LexiSuite se genero con la herramienta `lexi-engine-quantize` a partir del checkpoint BF16 y aplica precisiones diferenciadas por tipo de matriz: IQ4_XS para las matrices gate y up de los expertos, Q6_K para 36 de las 40 matrices down de expertos, Q8_0 para el tronco denso, los embeddings de tokens y el bloque draft, e IQ4_NL para la tabla n-gram. La presencia de un bloque draft y una tabla n-gram sugiere soporte de decodificacion especulativa o asistida.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card no los detalla. La evaluacion de la cuantizacion se realizo comparando la distribucion de siguiente token frente al checkpoint BF16 en 12 ventanas de texto retenidas (3.052 posiciones) sobre LexiEngine: la divergencia KL media es de 0,0246 (intervalo del 95 %: 0,0219 a 0,0271) y la coincidencia con el token top de BF16 es del 94,20 %. Frente al archivo UD-IQ4_XS de Unsloth (32,04 GB), la KL media es de 0,0284 (0,0250 a 0,0317) y la coincidencia del 94,46 %, lo que indica que el archivo de LexiSuite es ligeramente mas fiel al BF16 pero un 9 % mas grande.

## Capacidades

- Generacion de texto y razonamiento en ingles, con arquitectura MoE de 3B parametros activos.
- Soporte de tool calling / function calling: en las pruebas registradas, 6 de 6 llamadas a herramientas devolvieron llamadas estructuradas.
- Capacidad de agente y razonamiento multi-paso, con respuestas correctas en 62 de 62 peticiones de prueba en las rutas de chat, respuestas y mensajes.
- Capacidades multilingues limitadas al ingles segun la model card.
- Procesamiento image-text-to-text segun el pipeline declarado, aunque la model card no detalla las capacidades de vision.
- Contexto largo de 262.144 tokens, validado con el contexto completo cargado en RX 7900 XTX.
- Bloque draft y tabla n-gram para decodificacion asistida.
- Despliegue local sobre Vulkan en GPU Radeon RDNA3 (RX 7900 XTX), con arranque Secure Boot verificado.
- Edicion Developer con kit de desarrollo Rust offline incluido en la particion de datos.

## Casos de uso

- Asistencia de programacion local: el modelo puede integrarse en un flujo de desarrollo sobre la propia maquina con el kit Rust offline de la edicion Developer, sin depender de la nube y con tool calling estructurado para invocar herramientas de compilacion o pruebas.
- Atencion al cliente automatizada: los 262.144 tokens de contexto permiten mantener conversaciones multi-turno con historiales extensos y documentos de referencia, y las rutas de chat y mensajes fueron validadas con 62 de 62 respuestas correctas.
- Agentes autonomos multi-paso: el soporte de tool calling estructurado (6 de 6 en pruebas) permite encadenar llamadas a funciones en tareas de automatizacion, como consulta de datos o ejecucion de comandos.
- Evaluacion y desarrollo de motores de inferencia: al incluir LexiEngine y el modelo cuantizado en una imagen reproducible, sirve para comparar motores y cuantizaciones en condiciones identicas, como la medicion de KL frente a BF16 documentada.
- Despliegue en entornos air-gapped: la imagen USB arranca sin descargas ni conexion a la nube, adecuada para laboratorios o entornos con requisitos de aislamiento de red.
- Prototipado de aplicaciones con contexto largo: el contexto de 262.144 tokens con cache `q4_0h` permite procesar documentos extensos o bases de codigo completas en una sola pasada.
- Formacion y demos en hardware de consumo: al caber en una RX 7900 XTX de 24 GB con 25,0 GB de memoria de tarjeta tras la carga (con fallback a memoria host desactivado), es util para talleres y demostraciones sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son las mediciones de fidelidad de cuantizacion frente al checkpoint BF16:

| Metrica | LexiSuite IQ4_XS (34,93 GB) | Unsloth UD-IQ4_XS (32,04 GB) |
|---|---|---|
| Divergencia KL media (menor es mejor) | 0,0246 (IC 95 %: 0,0219-0,0271) | 0,0284 (IC 95 %: 0,0250-0,0317) |
| Coincidencia con token top de BF16 | 94,20 % | 94,46 % |

La diferencia de KL ventana a ventana es de 0,0038 a favor del archivo de LexiSuite, 2,5 veces su error estandar sobre las 12 ventanas; la coincidencia de token top no es distinguible entre ambos. La model card indica que las mediciones de motores se realizaron sobre LexiEngine `d85535a` en una RX 7900 XTX limitada a 291 W, una peticion cada vez, usando el archivo UD-IQ4_XS de Unsloth para comparar motores en igualdad de condiciones; los resultados completos de esa comparativa no estan incluidos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,0 GB de memoria de tarjeta tras cargar el modelo con contexto completo de 262.144 tokens y cache `q4_0h`, con el fallback a memoria host desactivado; el archivo de modelo ocupa 34,9 GB en disco.
- GPU recomendada: Radeon RX 7900 XTX (24 GB, RDNA3) es la GPU validada; el soporte se orienta a Vulkan y Radeon RDNA3.
- Cabe en GPU de consumo: si, en RX 7900 XTX de 24 GB; no hay datos de otras GPU de consumo.
- Opciones de despliegue: la imagen arranca con LexiEngine y LexiPanel incluidos; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Almacenamiento: USB de 64 GB o mas (44,6 GB escritos en la edicion Developer, 42,4 GB en la edicion Secure Boot).
- Latencia y throughput: no disponibles; las mediciones se hicieron con una peticion cada vez y 291 W, sin cifras publicadas de tokens por segundo.
- Secure Boot: verificado en maquina virtual con nueve comprobaciones de arranque (`VM-QUALIFICATION-qwen4.json`), con certificado de desarrollo incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LexiSuite-AIO-Image | 35B totales, 3B activos (MoE) | 262.144 tokens | KL 0,0246 frente a BF16; 62/62 peticiones correctas; 6/6 tool calls | Apache 2.0 | Imagen USB en Hugging Face (172 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos (MoE) | no disponible | Referencia BF16 | Apache 2.0 | Checkpoint en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B totales, 3B activos (MoE) | no disponible | KL 0,0284 frente a BF16; 94,46 % coincidencia token top | Apache 2.0 | Archivo GGUF de 32,04 GB en Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no hay datos de otros idiomas.
- La cuantizacion IQ4_XS/Q6_K introduce perdida de fidelidad frente al BF16 (KL media 0,0246, coincidencia de token top 94,20 %), con riesgo de degradacion en tareas sensibles a precision.
- Riesgo de alucinacion no cuantificado: no se publican benchmarks de exactitud factual ni de razonamiento.
- Las pruebas del modelo y del arranque son builds de desarrollo, no releases cualificados para produccion, segun la propia model card.
- El modelo no se publica como archivo GGUF independiente: solo esta dentro de la imagen USB, lo que limita su uso fuera de ese entorno.
- El certificado de Secure Boot es de desarrollo (`LexiSuite-Development-SecureBoot.der`), no un certificado de produccion.
- La validacion de hardware se limita a Radeon RX 7900 XTX con Vulkan; no hay datos de compatibilidad con NVIDIA u otras GPU.
- El contexto completo de 262.144 tokens consume 25,0 GB de VRAM en una tarjeta de 24 GB, por lo que el margen es minimo y requiere desactivar el fallback a memoria host.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del sistema LexiSuite y del kit Rust incluido deben verificarse en la seccion de licencias de la model card, no detallada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion comparable de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Guia de LexiSuite: https://lexipanel.com/docs/Getting-Started.html
