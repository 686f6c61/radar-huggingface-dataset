# poisonxa/PXA-Horizon-16-Qwen4-35B-A3B-GGUF

## Resumen

PXA-Horizon-16-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF en formato PXQN de un modelo MoE de 35.000 millones de parametros con 3.000 millones activos por token, derivado de Swift-Qwen4-35B-A3B-Uncensored-Heretic (a su vez un fine-tune sin censura de Qwen4-35B-A3B). Lo publica el usuario poisonxa / PXA Labs y esta empaquetado especificamente para tarjetas de 16 GB, con un archivo de 24,43 GiB que requiere que el runtime mantenga parte de los expertos en RAM del sistema.

El modelo conserva la cabeza MTP (multi-token prediction) original en el archivo, de modo que el runtime PXA puede usarla para decodificacion especulativa, y anade una funcionalidad opt-in llamada Horizon orientada a contexto muy largo, con soporte declarado de hasta 1.048.576 tokens. La model card reporta una prueba de recuperacion de claves ocultas en ~989.000 tokens superada en su totalidad en P100 16 GB y V100 16 GB.

Su relevancia es acotada pero clara: demuestra inferencia de un MoE de 35B con contexto de un millon de tokens en GPUs de 16 GB mediante cuantizacion agresiva y offload planificado de expertos, a costa de depender exclusivamente del runtime PXA 5.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con cabeza MTP; base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun nombre del modelo |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (funcion Horizon, opt-in, marcada "in testing") |
| Tipos de cuantizacion | PXQN (variante `knap16-H`); no se documentan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (PXQN), archivo unico `Swift-Qwen4-35B-A3B-Uncensored-PXQN-knap16-H.gguf` (26.234.327.168 bytes, 24,43 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo mixture of experts: 35.000 millones de parametros totales con 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye una cabeza MTP (multi-token prediction) que se mantiene en el archivo cuantizado y que el runtime PXA emplea para generar borradores y acelerar la decodificacion de forma especulativa.

El linaje de entrenamiento es en tres capas: Qwen4-35B-A3B como modelo base de Alibaba Cloud, el fine-tune Swift-Qwen4-35B-A3B de UkisAI y la edicion sin censura Heretic de OS-Software. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La intervencion de PXA Labs se limita a la conversion a GGUF y a la cuantizacion PXQN, no a un reentrenamiento.

## Capacidades

- Generacion de texto conversacional en un solo turno y multiturno (pipeline declarado: conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, aunque sin evaluacion publicada en esta ficha.
- Recuperacion de informacion en contexto muy largo: la prueba del autor localiza claves ocultas en ~989.000 tokens y las devuelve correctamente al final de la lectura.
- Decodificacion especulativa mediante la cabeza MTP incluida en el archivo, cuando el runtime la aprovecha.
- Comportamiento menos restrictivo que el modelo original por su condicion de uncensored: rechaza menos peticiones.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con hasta 1.048.576 tokens de contexto, el modelo puede ingerir un codebase o un corpus de documentacion completo y responder preguntas sobre el sin troceado ni recuperacion externa. Es adecuado porque la prueba de recall a ~989.000 tokens fue superada integramente en GPUs de 16 GB.
- Revision de contratos y expedientes largos: permite cargar cientos de paginas y extraer clausulas o datos concretos en una sola pasada, evitando pipelines RAG complejos cuando el documento cabe en contexto.
- Asistente local en estacion de trabajo con GPU de 16 GB: al mantener parte de los expertos en RAM del sistema, el modelo cabe en tarjetas como Tesla P100 16 GB o V100 16 GB, lo que lo hace util en entornos con hardware de datacenter de generacion anterior.
- Generacion de codigo asistida en local: el modelo base Qwen4-35B-A3B esta orientado a codigo; la variante cuantizada permite ejecutarlo sin salida a la nube, con la advertencia de que la cuantizacion puede alterar las salidas respecto a los pesos originales.
- Procesamiento de registros o logs masivos: la ventana de un millon de tokens permite analizar trazas completas de sistemas y localizar eventos correlacionados a lo largo de toda la secuencia.
- Experimentacion en investigacion sobre contexto largo y cuantizacion extrema: el modelo sirve como banco de pruebas reproducible para medir el impacto de PXQN y del offload de expertos en tareas de recuperacion a larga distancia.
- Despliegue conversacional sin filtros editoriales: para casos donde se necesita un modelo que no aplique rechazos por contenido, bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son la prueba de contexto largo del autor:

| Prueba | Hardware | Resultado | Tiempo de lectura | Velocidad posterior |
|---|---|---|---|---|
| Recall de claves ocultas en ~989.000 tokens | Tesla P100 16 GB | Todas las claves encontradas | ~18 minutos | 35 tokens/s |
| Recall de claves ocultas en ~989.000 tokens | Tesla V100 16 GB | Todas las claves encontradas | ~9 minutos | 44 tokens/s |

## Requisitos de hardware

- VRAM: el archivo pesa 24,43 GiB, por encima de una tarjeta de 16 GB; el runtime PXA reparte parte de los expertos en RAM del sistema y planifica ese offload automaticamente al arrancar. No se indica la RAM del sistema necesaria.
- GPU recomendadas por el autor: Tesla P100 16 GB o Tesla V100 16 GB. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el autor solo cita tarjetas de datacenter de 16 GB.
- Opciones de despliegue: exclusivamente PXA 5.1 o superior. La model card indica explicitamente que otras builds no pueden cargar archivos PXQN, por lo que vLLM, llama.cpp, Ollama o TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: 35 tokens/s en P100 16 GB y 44 tokens/s en V100 16 GB tras la lectura inicial en la prueba de ~989.000 tokens; el tiempo de lectura fue de ~18 y ~9 minutos respectivamente.
- Configuracion de contexto largo: activar Advanced > Horizon > Long memory en PXA Control, fijar el contexto en la pagina de lanzamiento y arrancar el modelo; el autor recomienda empezar por 128K.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables (ni Qwen4-35B-A3B original, ni otros MoE de ~35B, ni otras cuantizaciones del mismo base) con parametros, contexto, rendimiento o licencia verificables para construir una comparativa.

## Limitaciones y advertencias

- Modelo uncensored: derivado de una edicion sin censura, rechaza menos peticiones que el original; la responsabilidad de uso recae en el operador.
- Dependencia total del runtime: solo PXA 5.1 o superior carga archivos PXQN; no hay portabilidad a llama.cpp, vLLM u otros motores.
- Cuantizacion agresiva: el autor advierte de que la cuantizacion puede cambiar las salidas respecto a los pesos originales; solo se ejecutaron la prueba de recall de contexto largo y comprobaciones basicas.
- Horizon en estado "in testing": la funcionalidad de contexto largo es opt-in y experimental en PXA 5.1.
- Coste de lectura en contexto largo: una lectura completa de un millon de tokens tarda varios minutos (9 a 18 minutos en las pruebas del autor) antes de empezar a generar.
- Requiere offload a RAM: el archivo supera los 16 GB de la GPU, por lo que parte de los expertos se ejecuta desde memoria del sistema, con impacto en latencia.
- Idiomas soportados no documentados.
- Sin evaluacion en benchmarks estandar: no hay datos de MMLU, HumanEval ni GSM8K que permitan estimar la perdida de calidad frente al modelo original.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache-2.0 con avisos de terceros (Qwen4-35B-A3B es Copyright 2026 Alibaba Cloud); revisar `LICENSE` y `THIRD-PARTY-NOTICES` antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/poisonxa/PXA-Horizon-16-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
