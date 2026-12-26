# roman220220/Aion-1.0-Instruct-2.3B-gptq-mlx-jang-small

## Resumen

Aion-1.0-Instruct-2.3B-gptq-mlx-jang-small es una conversión cuantizada a MLX del modelo microsoft/Aion-1.0-Instruct-2.3B, publicada por el usuario roman220220 (IPSupport LLC) el 25 de diciembre de 2026. El modelo base es un modelo de lenguaje de 2.300 millones de parámetros orientado a tareas en dispositivo (resúmenes, reescritura, chat y llamadas a herramientas, según la model card), con 32.000 tokens de contexto y soporte para ocho idiomas.

El build emplea cuantización GPTQ con 6 bits en atención y 4 bits en las capas MLP (tamaño de grupo 64), con embedding en 6 bits y redondeo plano. El repositorio ocupa 1,5 GB frente a los 4,6 GB del modelo en BF16. La model card reporta pérdidas de perplejidad inferiores al 1,3 % respecto al BF16 en wikitext-2, código Python y siete idiomas, con una coincidencia del token superior del 92,3 % al 93,8 %.

La relevancia práctica es acotada pero clara: permite ejecutar un modelo de 2.300 millones de parámetros con tool calling en Macs con Apple Silicon, si bien exige un fork no oficial de mlx-lm (ipsupport-llc/mlx-lm), ya que la versión publicada de mlx-lm no puede cargar Aion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base microsoft/Aion-1.0-Instruct-2.3B; la model card menciona ventana deslizante y cache) |
| Parametros totales | No disponible de forma verificada (ID del modelo indica 2.3B; pendiente de verificacion) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.000 tokens (32K), segun la model card |
| Tipos de cuantizacion | GPTQ: 6 bits en atencion, 4 bits en MLP, grupo 64; embedding/output matrix en 6 bits; escalas y sesgos en BF16 |
| Idiomas soportados | Ingles, aleman, espanol, portugues, italiano, frances, chino, japones |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un modelo de texto con ventana deslizante y cache, y que los parametros oficiales son de 2.300 millones. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion propia del modelo base.

Lo que si esta documentado es el proceso de cuantizacion. Se aplico GPTQ con 6 bits para la atencion y 4 bits para el MLP, con grupo de 64. El embedding, que comparte matriz con la salida, se cuantiza a 6 bits con redondeo plano. Las escalas y sesgos se redondean a BF16 (el formato en que los almacena MLX) antes de elegir los codigos, de modo que GPTQ corrige tambien ese redondeo. La calibracion utilizo 384 secuencias de 512 tokens: un cuarto de wikitext-2, un cuarto de codigo Python y la mitad restante de prompts y respuestas humanas en los ocho idiomas del modelo (dataset Aya de CohereLabs).

La conversion a MLX se valido contra el codigo de Transformers de Microsoft sobre los pesos BF16, con 4096 tokens en fp32: divergencia KL de 3e-7, tambien mas alla de la ventana deslizante y a traves de la cache.

## Capacidades

- Generacion de texto, conversacion y chat en modo instruct.
- Resumen y reescritura de texto (tareas destacadas en la model card).
- Tool calling / function calling, que funciona a traves de la API compatible con OpenAI del servidor de mlx-lm.
- Multilinguismo en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Ejecucion de codigo Python basica: la model card indica una prueba de humo con una funcion pequena.
- Aritmetica y respuesta a prompts sencillos en temperatura 0 (prueba de humo de siete prompts).
- Entrada solo de texto: no se declaran capacidades de vision ni audio.
- No se documentan capacidades de agente multietapa ni modo de razonamiento extendido.

## Casos de uso

- Chat local en Mac con Apple Silicon: el modelo en 1,5 GB cabe en memoria unificada junto al resto del sistema y reduce los 4,6 GB del BF16 a un tercio, lo que permite conversaciones en ocho idiomas con 32K de contexto sin GPU dedicada.
- Resumen y reescritura de documentos: la model card lo presenta como modelo para resumen y reescritura en dispositivo; los 32.000 tokens de contexto permiten procesar articulos o informes largos en una sola pasada.
- Llamada a herramientas en asistentes locales: el tool calling funciona a traves de la API compatible con OpenAI del servidor mlx-lm, por lo que encaja en aplicaciones de escritorio que consultan funciones locales o APIs internas.
- Integracion en LLMTray: la pila local de IPSupport (LLMTray, para macOS y Windows) sirve modelos locales con API compatible con OpenAI; este build es una opcion de bajo consumo de memoria para esa pila.
- Traduccion y gestion multilingue: al cubrir ingles, aleman, espanol, portugues, italiano, frances, chino y japones, y mostrar una perdida de perplejidad del 1,3 % en WMT24++ respecto a BF16, es viable para tareas de traduccion y reescritura en varios idiomas.
- Tareas de codigo asistido en repositorios pequenos: la perdida de perplejidad en codigo Python standard es del 0,9 % frente a BF16, lo que lo hace util como autocompletado o generacion de funciones simples, aunque no esta posicionado como agente de codigo de repositorio completo.
- Prototipado de agentes de codigo con IPSupport Code: la documentacion enlaza un agente de codigo que analiza, corrige y prueba repositorios; el modelo puede actuar como componente local, si bien no hay datos de rendimiento especificos en esa tarea.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.); indica explicitamente que las puntuaciones oficiales de Microsoft corresponden al modelo BF16 y que su propia prueba de siete prompts es una prueba de humo, no un benchmark. Lo que si publica son metricas de fidelidad de cuantizacion en 20 secuencias de 512 tokens por conjunto:

| Texto | PPL BF16 | PPL este build | KL | Mismo token superior |
|---|---|---|---|---|
| wikitext-2 | 8.310 | 8.420 (+1,3 %) | 0,0244 | 92,3 % |
| Codigo Python | 5.528 | 5.578 (+0,9 %) | 0,0207 | 93,8 % |
| Siete idiomas (WMT24++) | 15.025 | 15.220 (+1,3 %) | 0,0206 | 92,3 % |

Como referencia, el autor indica que un redondeo plano con MLP de 4 bits, incluso con atencion y embedding de 8 bits, degrada la perplejidad un 10,9 %, 8,6 % y 6,3 % en esos mismos conjuntos, con KL entre 0,12 y 0,15.

Validacion del port MLX frente al codigo de Transformers en fp32 con 4096 tokens: KL de 3e-7.

## Requisitos de hardware

- Tamano del repositorio: 1,5 GB, frente a 4,6 GB del modelo en BF16.
- VRAM/memoria estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,5 GB, pero el autor no indica el pico de memoria con cache de contexto de 32K.
- GPU recomendadas: no disponible. El formato es MLX, orientado a Apple Silicon; no se indica soporte en GPU NVIDIA o AMD para este repositorio concreto.
- Encaje en GPU de consumo: no confirmado. La documentacion habla de uso en dispositivo y de macOS, pero tambien menciona LLMTray para Windows sin detallar el backend.
- Opciones de despliegue: mlx-lm (requiere el fork ipsupport-llc/mlx-lm, rama main), servidor `mlx_lm.server` con API compatible con OpenAI. El autor enlaza ademas una version GGUF (Aion-1.0-Instruct-2.3B-GGUF-jang-imatrix) para otras herramientas.
- Latencia y throughput: no medidos; la model card indica que la velocidad en Mac aun no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-gptq-mlx-jang-small (este) | 2,3B (indicado en ID) | MLX safetensors, 1,5 GB | 32K | MIT | GPTQ 6/4 bits, PPL +0,9 % a +1,3 % vs BF16 |
| Aion-1.0-Instruct-2.3B-gptq-mlx-jang | 2,3B | MLX safetensors, 2,1 GB | 32K | MIT | Misma familia, el autor declara perdida no medible respecto a BF16 |
| Aion-1.0-Instruct-2.3B-GGUF-jang-imatrix | 2,3B | GGUF | 32K | MIT | Conversion GGUF para herramientas tipo llama.cpp |
| microsoft/Aion-1.0-Instruct-2.3B | 2,3B | BF16, 4,6 GB | 32K | MIT | Modelo base oficial; las puntuaciones de Microsoft son sobre BF16 |

No se dispone de datos para comparar contra modelos de otras familias del mismo tamano.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion; no hay evaluaciones de seguridad publicadas.
- Requiere un fork no oficial de mlx-lm (ipsupport-llc/mlx-lm, rama main): la version publicada de mlx-lm no puede cargar Aion.
- El paquete es texto unicamente; no soporta vision, audio ni modalidades adicionales.
- La evaluacion es de fidelidad de cuantizacion, no de calidad en tareas: la prueba de siete prompts es una prueba de humo y no mide MMLU, HumanEval u otros benchmarks.
- No hay mediciones de latencia ni throughput en Mac.
- El alcance del recuento de parametros es no verificado, por lo que el tamano de pesos y la VRAM no deben inferirse a partir de el.
- El repositorio contiene una conversion de un modelo de terceros proporcionada "tal cual", sin garantia; IPSupport LLC no entreno el modelo y declara no ser responsable de sus salidas ni del uso que se le de.
- Aunque la licencia es MIT, el usuario debe cumplir tambien los terminos del modelo base.
- La fecha de creacion es del 25 de diciembre de 2026 y el repositorio presenta cero descargas y cero likes, sin historial de uso.

## Enlaces

- Repositorio: https://huggingface.co/roman220220/Aion-1.0-Instruct-2.3B-gptq-mlx-jang-small
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Version de 2,1 GB: https://huggingface.co/roman220220/Aion-1.0-Instruct-2.3B-gptq-mlx-jang
- Version GGUF: https://huggingface.co/roman220220/Aion-1.0-Instruct-2.3B-GGUF-jang-imatrix
- Fork de mlx-lm: https://github.com/ipsupport-llc/mlx-lm
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary/tree/main/aion-quant
- Dataset de calibracion (Aya): https://huggingface.co/datasets/CohereLabs/aya_dataset
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
