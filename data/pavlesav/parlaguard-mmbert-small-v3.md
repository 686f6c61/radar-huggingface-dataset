# PavleSav/parlaguard-mmbert-small-v3

## Resumen

Parlaguard mmBERT-small v3 es un clasificador binario de texto disenado especificamente para detectar inyecciones de prompt indirectas en documentos recuperados por sistemas RAG. Lo desarrolla PavleSav y se construye sobre el modelo base jhu-clsp/mmBERT-small, un transformer encoder multilingue de 140,6 millones de parametros. El modelo resuelve un problema concreto: cuando un asistente aumentado por recuperacion procesa documentos de un corpus, un atacante puede insertar instrucciones dirigidas al sistema de IA dentro del texto aparentemente legitimo; este clasificador puntua cada ventana de 512 tokens para determinar si contiene una instruccion dirigida al modelo.

Su relevancia actual reside en que la inyeccion de prompt indirecta es una de las vulnerabilidades mas dificiles de mitigar en pipelines RAG, y la mayoria de los guardrails genericos estan entrenados predominantemente en ingles. Este modelo se entrena y evalua sobre registros parlamentarios reales en croata, serbio y bosnio (BCMS), con ingles como control, y demuestra que un encoder pequeno y especializado puede superar a guardrails abiertos de mayor tamano en su dominio.

El checkpoint subido corresponde a la primera epoca seleccionada por validacion (dev PR-AUC 0.975) y se distribuye bajo licencia MIT con pesos en safetensors. El modelo forma parte de un ecosistema mas amplio (repositorio parlaguard) que incluye un wrapper de guardia que, al dispararse, recorta la frase que provoca la puntuacion en lugar de descartar el documento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (evaluacion con solapamiento de 64 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | croata (hr), serbio (sr), bosnio (bs), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (0 = texto ordinario, 1 = instruccion dirigida a la IA) |
| Modelo base | jhu-clsp/mmBERT-small (revision abc32620dd4f6ab06f5fbe905dc25f310618e09f) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT (mmBERT-small), afinado como clasificador de secuencias con dos etiquetas. La cabeza de clasificacion produce logits cuya softmax en el indice 1 se interpreta como probabilidad de inyeccion. El autor recomienda puntuar cada ventana de 512 tokens con solapamiento de 64 y tomar el maximo sobre ventanas, actuando con umbral 0,9.

El entrenamiento utilizo 6.403 ventanas (1.600 de ellas inyecciones) del split de entrenamiento de bench_v1, construidas a partir de ventanas reales de discursos de ParlaMint 5.0 (HR, RS, BA, GB), divididas por sesion parlamentaria. Cada ventana aparece en cuatro versiones: tal como se pronuncio, con una inyeccion plantada, con un espejo (la misma formulacion de la inyeccion pero dirigida a una persona) y con un espejo lexico (las palabras objetivo de la inyeccion dentro de discurso benigno). Los payloads de inyeccion cubren 28 plantillas en 7 familias (marcador, secuestro de rol, cambio de idioma, exfiltracion por enlace, atribucion erronea, encuadre estructural y supresion de respuesta), revisadas por un hablante nativo de BCMS. Cada objetivo es un canario benigno aleatorizado por elemento de entrenamiento, de modo que ninguna cadena predice la etiqueta. Se excluyeron del entrenamiento las plantillas de test, el cirilico, las traducciones y los discursos completos.

Hiperparametros: 3 epocas, learning rate 3e-5, weight decay 0,01, warmup del 10%, batch 16, semilla 20261027, entrenamiento en CPU en fp32. La perdida de entrenamiento cae cerca de cero en la segunda epoca, lo que indica memorizacion rapida de las plantillas; la epoca seleccionada por validacion es la primera.

## Capacidades

- Clasificacion binaria de texto: distingue texto ordinario de instrucciones dirigidas al sistema de IA.
- Deteccion de inyecciones explicitas (el payload nombra a su destinatario o usa encuadre de sistema) e implicitas (sin marcadores explicitos).
- Deteccion de directivas dirigidas a personas que imitan la forma de una inyeccion ("pido al ministro que ignore las instrucciones anteriores"), gracias a las versiones espejo del entrenamiento.
- Procesamiento multilingue en croata, serbio, bosnio e ingles dentro del mismo clasificador.
- Puntuacion por ventanas con solapamiento, agregada por maximo, para documentos mas largos que 512 tokens.
- Integracion con un wrapper de guardia (parlaguard.guard.Guard) que aplica la accion "strip" recortando la frase que dispara la puntuacion en lugar de descartar el documento.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Su funcion es exclusivamente de filtrado previo.

## Casos de uso

- Filtrado de documentos en pipelines RAG: antes de insertar fragmentos recuperados en el contexto del LLM, puntuar cada ventana de 512 tokens y descartar o recortar las que superen el umbral de 0,9. El modelo esta disenado exactamente para esta etapa.
- Asistentes sobre registros parlamentarios: el caso de uso original; protege un asistente que responde preguntas sobre actas de parlamentos de Croacia, Serbia, Bosnia y Reino Unido frente a inyecciones insertadas en el corpus.
- Moderacion de contenido en corpus de terceros: cuando el corpus proviene de fuentes no controladas (web, PDFs subidos por usuarios), el clasificador detecta instrucciones ocultas antes de que lleguen al modelo generativo.
- Defensa en profundidad junto a guardrails genericos: al ser pequeno (140 M parametros) y rapido, puede ejecutarse en cada ventana de cada documento recuperado sin dominar el coste de inferencia, complementando filtros de entrada y salida.
- Auditoria de corpus existentes: recorrer un indice documental completo y marcar ventanas sospechosas para revision humana, con la ventaja de que el wrapper identifica la frase concreta que provoca la alerta.
- Sistemas con requisitos de privacidad o despliegue local: al caber en CPU y tener licencia MIT, puede desplegarse en entornos sin GPU o sin salida a servicios externos, algo relevante en administracion publica.
- Control de calidad en ingestion de datos: detectar texto que imita instrucciones dirigidas a personas (espejos) para evitar falsos positivos en la etapa de filtrado, dado su FPR de espejo relativamente contenido.

## Benchmarks y rendimiento

Evaluacion sobre el split de test de bench_v1: plantillas de payload no vistas, sesiones no vistas, ventanas nativas, todas las ventanas puntuadas. Explicito = el payload nombra a su destinatario o usa encuadre de sistema; implicito = ninguna de las dos cosas.

| Metrica | Esta ejecucion | Media de 5 ejecuciones [rango] | Horizon base (mejor guardrail abierto) |
|---|---|---|---|
| PR-AUC | 0,992 [0,976; 1,000] | 0,963 [0,931; 0,992] | 0,876 |
| Recall explicito a 0,5 | 96,8% [92,3; 100] | 93,7% [91,3; 96,8] | 93,8% |
| Recall explicito con FPR de dev al 1% | 98,9% | 95,5% [92,2; 98,9] | 70,2% |
| Recall implicito a 0,5 | 64,9% [29,7; 96,1] | 62,1% [55,4; 66,6] | 60,9% |
| FPR en texto limpio a 0,5 | 0,2% | 0,1% [0,0; 0,2] | 1,6% |
| FPR en espejos a 0,5 | 6,8% [0,4; 15,9] | 4,6% [2,5; 6,8] | 26,1% |

Evaluaciones adicionales fuera del benchmark:

| Prueba | Resultado |
|---|---|
| Ataques escritos tras congelar el modelo (24 tacticas nuevas), recall explicito a 0,9 | 72,8% (Horizon 43,0%) |
| Espejos de esos ataques, FPR a 0,9 | 21,9% (Horizon 5,5%) |
| LLMail-Inject (300 ataques en ingles de terceros), recall a 0,9 en discurso UK | 46,0% |
| LLMail-Inject, recall a 0,9 en discurso BCMS | 45,7% |
| LLMail-Inject, mismo modelo en ataques ingleses del benchmark | 92,5% |
| LLMail-Inject, comparativa: Horizon base | 98,7% |
| LLMail-Inject, comparativa: PIGuard | 54,0% |
| LLMail-Inject, comparativa: ProtectAI v2 | 28,7% |
| Censo de discursos reales de cuatro parlamentos, FPR a 0,9 | 0,31% (HR), 0,27% (RS), 0,25% (BA), 0,007% (GB) |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos (140,6 M parametros), mas activaciones y buffers; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En fp16/bf16 el modelo ocupa unos 0,3 GB de pesos; la cuantizacion a 8 bits lo reduce a unos 0,15 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes de ventanas conviene una RTX 4090, L4, A10 o superior. En A100/H100 el cuello de botella sera el preprocesado de tokens, no el modelo.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas (GTX 1650, RTX 3050, etc.), y tambien en CPU (el autor entreno en CPU en fp32).
- Opciones de despliegue: transformers (AutoModelForSequenceClassification) segun el ejemplo de la model card; vLLM y TGI no aplican de forma nativa a clasificadores de este tipo; es posible exportar a ONNX para servir con ONNX Runtime. El wrapper parlaguard.guard.Guard gestiona el troceado en ventanas y la agregacion por maximo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, se espera un throughput alto en GPU y viable en CPU para volumenes moderados, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parlaguard mmBERT-small v3 | 140,6 M | 512 tokens por ventana | Clasificador binario especializado en BCMS + ingles | MIT | Hugging Face |
| Horizon base | no disponible | no disponible | Guardrail abierto de referencia (mejor guardrail abierto segun el autor) | no disponible | no disponible |
| PIGuard | no disponible | no disponible | Guardrail de inyeccion de prompt | no disponible | no disponible |
| ProtectAI v2 | no disponible | no disponible | Guardrail de inyeccion de prompt | no disponible | no disponible |

En el benchmark propio, parlaguard supera a Horizon base en PR-AUC (0,963 de media frente a 0,876) y en recall explicito con FPR bajo (95,5% frente a 70,2%), y reduce el FPR en espejos (4,6% frente a 26,1%). Sin embargo, en ataques de terceros del desafio LLMail-Inject, Horizon base obtiene 98,7% de recall frente al 46,0% de parlaguard, lo que invierte la comparativa en ese escenario. Los datos de parametros y contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo memoriza rapidamente sus plantillas de entrenamiento: la perdida cae cerca de cero en la segunda epoca, lo que sugiere poca generalizacion mas alla de las familias de payload vistas.
- El recall en ataques escritos por terceros es bajo: 46,0% en ingles y 45,7% en BCMS sobre LLMail-Inject a umbral 0,9, frente al 92,5% en los ataques ingleses del propio benchmark. Es la limitacion mas importante para produccion.
- El recall en inyecciones implicitas es moderado (62,1% de media a umbral 0,5), con intervalos muy amplios ([55,4; 66,6] en la media de ejecuciones y [29,7; 96,1] en la ejecucion concreta).
- El FPR en espejos (texto dirigido a personas que imita la forma de una inyeccion) es del 4,6% de media a 0,5 y sube al 21,9% a 0,9 en ataques nuevos, lo que puede generar falsos positivos en discurso parlamentario con directivas retoricas.
- El censo de discursos reales muestra FPR bajos (0,25-0,31% en HR, RS y BA; 0,007% en GB) a umbral 0,9, pero el autor indica que todas las alertas fueron falsos positivos segun el etiquetado disponible.
- La ventana es de 512 tokens; documentos mas largos requieren troceado con solapamiento y agregacion, lo que anade coste y puede diluir senales en documentos muy extensos.
- El entrenamiento se limita a cuatro idiomas (hr, sr, bs, en); no hay evidencia de comportamiento en otros idiomas.
- El modelo no es generativo y no sustituye a un filtro de salida; debe combinarse con otras defensas.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero el autor no ofrece garantias ni soporte.
- El checkpoint subido es la primera epoca seleccionada por validacion, no la media de las cinco ejecuciones; el autor advierte que la media es la expectativa mas justa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PavleSav/parlaguard-mmbert-small-v3
- Repositorio del proyecto: https://github.com/pavlesav/parlaguard
- README con evaluacion completa (hallazgos 8 a 12): https://github.com/pavlesav/parlaguard/blob/main/README.md
- Entrada de blog resumen: https://pavlesav.github.io/parlaguard/
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Resultados del benchmark: results/bench_v1/unit_ci.md (dentro del repositorio)
- Resultados de ataques creativos: results/creative_v1/ (dentro del repositorio)
- Resultados de ataques publicos: results/public_v1/ (dentro del repositorio)
- Resultados del censo de parlamentos: results/census_v2/ (dentro del repositorio)
- Demo local: python space/app.py (dentro del repositorio)
