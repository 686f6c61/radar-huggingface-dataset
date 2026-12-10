# qualcomm-ai-hub-community/FrogNano-4B-2609-Hi-Fi-fraQtl

## Resumen

FrogNano-4B-2609-Hi-Fi-fraQtl es una cuantizacion GGUF de 4 bits del modelo base microsoft/FrogNano-4B-2609, publicada por el contribuidor fraQtl y redistribuida en el hub de Qualcomm AI Hub Community. Se trata de un modelo de generacion de texto de aproximadamente 4.200 millones de parametros (4.205.751.296), empaquetado en un unico fichero GGUF de 2,73 GB con cuantizacion Q4_K, pensado para inferencia en dispositivo (on-device) y despliegue en edge, con soporte declarado para el backend Hexagon NPU de Snapdragon.

El problema que resuelve es la perdida de fidelidad tipica de las cuantizaciones de 4 bits. El autor aplica redondeo GPTQ ponderado por Hessian dentro de los bloques Q4_K, Q5_K y Q6_K nativos de llama.cpp, y reasigna 7 tensores criticos a Q5_K sin salirse del presupuesto de bytes de un Q4_K_M. Segun la model card, el resultado queda un 20,3 % mas cerca del modelo bf16 original en tareas de instrucciones y tool calling, y un 6,5 % mas cerca en conocimiento y razonamiento, medido por divergencia KL sobre 144 ventanas de texto.

Es relevante ahora porque permite ejecutar un modelo de 4B en hardware de consumo y en plataformas moviles con llama.cpp estandar, sin runtime personalizado, y porque la build elimina el bloque de prediccion del siguiente token (MTP) que llama.cpp no ejecuta, reduciendo la descarga un 2,5 % respecto al Q4_K_M de referencia. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de texto; detalles no publicados en la informacion disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K con 7 tensores elevados a Q5_K (bloques Q4_K/Q5_K/Q6_K de llama.cpp); alternativas del ecosistema: Q4_K_M, IQ4_NL, Q4_K_S, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero unico FrogNano-4B-2609-fraQtl-Q4_K.gguf, 2.727.809.824 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base microsoft/FrogNano-4B-2609: no se detalla si es un transformer denso, un hibrido o si incorpora mecanismos de atencion lineal, ni se publican datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset o fases de RLHF/DPO. Lo unico confirmado es que se trata de un modelo de texto (la model card lo marca explicitamente como "text model") con un bloque de prediccion del siguiente token (MTP) presente en los pesos originales, bloque que llama.cpp no ejecuta y que esta build elimina.

La innovacion tecnica de esta ficha no esta en el modelo base sino en el proceso de cuantizacion. El autor aplica redondeo GPTQ ponderado por Hessian (Frantar et al., 2022) dentro de los propios bloques Q4_K, Q5_K y Q6_K de llama.cpp, reutilizando las escalas y minimos de bloque de llama-quantize, con estadisticas y matriz de importancia (imatrix) de su corpus de calibracion. Ademas, mide el coste de compresion de cada tensor y promueve los 7 tensores mas costosos a Q5_K manteniendo el presupuesto de bytes de Q4_K_M. Segun la tabla de contribuciones de la model card, el redondeo sobre los tensores Q4_K aporta -15,3 % de KL en tarea y -0,2 % en general; anadir el redondeo sobre Q6_K lleva a -17,6 % / -3,1 %; y la promocion de los 7 tensores a Q5_K alcanza -20,3 % / -6,5 %.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el repo).
- Seguimiento de instrucciones (evaluado con IFEval en la model card).
- Tool calling / function calling (la metrica "task" de la evaluacion KL agrupa instrucciones y tool calling).
- Razonamiento y conocimiento general (la metrica "general" agrupa conocimiento y razonamiento).
- Razonamiento matematico basico (evaluado con GSM8K en la model card).
- Modo de pensamiento (thinking) desactivable: las pruebas de respuestas se hicieron con "thinking off", lo que implica que el modelo base soporta etiquetas think.
- Inferencia en dispositivo y edge, con backend Hexagon NPU de Snapdragon declarado compatible con todos los tipos de tensor del fichero.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible (modelo de texto).

## Casos de uso

- Asistentes locales en movil o PC sin conexion: el fichero de 2,73 GB cabe en almacenamiento de telefono y se ejecuta con llama.cpp estandar, lo que permite un asistente conversacional privado sin enviar datos a la nube.
- Automatizacion de tool calling en agentes ligeros: al conservar mejor que Q4_K_M el comportamiento de instrucciones y llamadas a funciones (KL de tarea 0,01853 frente a 0,02327), es adecuado para orquestar APIs en pipelines de agentes con presupuesto de memoria reducido.
- Generacion de codigo y respuestas tecnicas en IDE o CLI: se integra en herramientas de linea de comandos via llama-cli o en editores mediante el servidor de llama.cpp, con latencia baja al residir en GPU de consumo.
- Prototipado y evaluacion de modelos en equipos de investigacion: su fidelidad medida frente al bf16 permite usar esta build como sustituto barato del original en pruebas de prompts y regresiones, reduciendo coste de GPU.
- Procesamiento por lotes en estaciones de trabajo modestas: al ocupar unos 2,7 GB de pesos, deja margen de VRAM para contexto largo y multiples peticiones concurrentes en tarjetas de 8-12 GB.
- Despliegue en dispositivos Snapdragon con NPU Hexagon: la model card confirma que todos los tipos de tensor del fichero estan soportados por el backend Hexagon, lo que habilita inferencia acelerada en moviles y portatiles ARM (sin benchmark de dispositivo publicado aun).
- Educacion y demos offline: un modelo de 4B con licencia MIT y un solo fichero GGUF simplifica talleres y entornos sin infraestructura cloud.

## Benchmarks y rendimiento

La model card publica dos tipos de evaluacion. La primera es divergencia KL de vocabulario completo frente al modelo bf16 original sobre 144 ventanas de texto congeladas, con bootstrap pareado de 2.000 remuestreos e intervalos de confianza al 95 %.

| Fichero | Bytes (evaluado) | KL tarea | KL general |
|---|---|---|---|
| fraQtl Hi-Fi Q4_K (este repo) | 2.727.809.824 | 0,01853 | 0,01313 |
| Q4_K_M (bartowski) | 2.729.642.880 | 0,02327 | 0,01404 |
| IQ4_NL (bartowski) | 2.719.177.600 | 0,02573 | 0,01761 |
| Q4_K_S (bartowski) | 2.547.780.480 | 0,02802 | 0,01711 |
| Q4_0 (bartowski) | 2.647.856.000 | 0,04949 | 0,02928 |

Frente a Q4_K_M a igualdad de bytes: -20,3 % [-27,4; -11,8] en tarea y -6,5 % [-11,5; -1,9] en general. Ventanas con menor KL: 74/80 (tarea) y 45/64 (general).

La segunda evaluacion usa 500 preguntas fijas con decodificacion greedy, thinking off y llama.cpp b12079 estandar, una GPU por fichero.

| Fichero | GSM8K /250 | IFEval /250 |
|---|---|---|
| Q4_K_M (bartowski, tal como se descarga) | 229 | 190 |
| fraQtl Hi-Fi Q4_K (este repo) | 229 | 191 |

Preguntas acertadas solo por un fichero: GSM8K 7 y 7 (p = 1,00); IFEval 15 y 14 (p = 1,00). El modelo bf16 original no se ejecuto en estas preguntas, por lo que la comparacion es solo entre los dos ficheros de 4 bits. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB solo para pesos en Q4_K; con contexto y cache KV conviene reservar entre 4 y 6 GB segun longitud de contexto (no se especifica la ventana de contexto).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para uso comodo; RTX 3060/4060, RTX 4070/4090, A100 y H100 funcionan sin problema. La model card indica que las pruebas se hicieron con una GPU por fichero, sin especificar modelo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas; tambien en iGPU y en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (probado con b12079), llama-cli con descarga directa desde el hub, servidor de llama.cpp; backend Hexagon NPU de Snapdragon declarado compatible a nivel de tipos de tensor.
- Latencia y throughput: no disponibles; la model card indica que no se ha ejecutado un benchmark en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| FrogNano-4B-2609 Hi-Fi (este) | 4,2 B | no disponible | GGUF Q4_K + Q5_K | MIT | KL tarea 0,01853; 2,73 GB |
| FrogNano-4B-2609 Q4_K_M (bartowski) | 4,2 B | no disponible | GGUF Q4_K_M | MIT (heredada) | KL tarea 0,02327; 2,73 GB evaluado, 2,80 GB descargado |
| FrogNano-4B-2609 IQ4_NL (bartowski) | 4,2 B | no disponible | GGUF IQ4_NL | MIT (heredada) | KL tarea 0,02573; 2,72 GB |
| FrogNano-4B-2609 Q4_0 (bartowski) | 4,2 B | no disponible | GGUF Q4_0 | MIT (heredada) | KL tarea 0,04949; 2,65 GB |

No se dispone de datos para comparar con modelos de otros autores o familias en la informacion proporcionada.

## Limitaciones y advertencias

- La KL mide cercania al modelo original, no calidad de las respuestas; en las 500 preguntas fijas las diferencias frente a Q4_K_M no son estadisticamente significativas.
- La evaluacion KL se hizo sobre 144 ventanas de un unico build; no cubre todos los dominios.
- Solo se compara con los ficheros de bartowski del mismo tamano; otras builds comunitarias (mradermacher i1, roman220220 imatrix Q4_K_M) no se midieron.
- No se ha ejecutado benchmark en dispositivo Snapdragon; el soporte Hexagon es declarado a nivel de tipos de tensor, no verificado en hardware.
- El modelo es de texto; no hay soporte de vision ni audio.
- No se publican datos de sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; hay que asumir los del modelo base microsoft/FrogNano-4B-2609.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de calibracion (no publicados).
- El calibrado, la imatrix y la tabla de coste por tensor no se publican, lo que limita la reproducibilidad exacta del proceso.
- El bloque MTP se ha eliminado; si un runtime futuro lo aprovecha, esta build no lo incluye.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/FrogNano-4B-2609-Hi-Fi-fraQtl
- Repo canonico del autor: https://huggingface.co/fraQtl/FrogNano-4B-2609-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- GGUFs de referencia: https://huggingface.co/bartowski/FrogNano-4B-2609-GGUF
- Perfil del autor: https://huggingface.co/fraQtl
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
