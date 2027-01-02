# nore7uela/Qwen3.5_0.8B_CompactArithmetic_In-Dev

## Resumen

Qwen3.5_0.8B_CompactArithmetic_In-Dev es un ajuste fino (finetune) experimental del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario nore7uela en el Hub de Hugging Face. El modelo se presenta como una version "in-dev" (en desarrollo) modificada mediante la herramienta GraftLab, orientada a mejorar el rendimiento en aritmetica de numeros enteros con respuestas de solo numero.

Segun la model card del autor, el finetune eleva el acierto aritmetico de forma sustancial frente al modelo base: en una evaluacion de 600 problemas fijos (sumas de hasta 5 digitos y productos de 2 por 3 digitos, con respuesta numerica, una unica ejecucion), el modelo original acerto 338 y este modelo 588, mientras que el modelo original Qwen3.5-9B acerto 586. El tamano de pesos es reducido (873.438.784 parametros, aproximadamente 0,87B), lo que lo situa en el segmento de modelos muy pequenos y desplegables en hardware modesto.

La relevancia de esta ficha es principalmente tecnica: muestra un caso de ajuste quirurgico de capacidades aritmeticas en un modelo multimodal de menos de mil millones de parametros, aunque su estado "in-dev", la ausencia de evaluacion de alineacion y las limitaciones reportadas por el propio autor impiden considerarlo listo para produccion sin validaciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), derivado de Qwen/Qwen3.5-0.8B; detalles internos no disponibles |
| Parametros totales | 873.438.784 (aproximadamente 0,87B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo es un finetune del modelo base Qwen/Qwen3.5-0.8B, tal como indican los metadatos del Hub (base_model_relation: finetune). El autor senala que el punto de partida no fue el modelo original, sino que una operacion anterior ya lo habia modificado, y que las puntuaciones se comparan contra ese base derivado. Las modificaciones se realizaron con GraftLab, una herramienta del autor documentada en su repositorio de GitHub, y el proceso paso a paso se describe en un archivo OPERATION_CARD.md dentro del repositorio del modelo.

No se proporcionan datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO para este ajuste. La evaluacion reportada se realizo sobre los pesos no cuantizados y con puntuacion automatica por reglas ("rule") en varios pools propios (dev, held_out, full.next, full.parity, full.science, final.task, final.next, final.parity, final.science). Como innovacion tecnica documentada, destaca el uso de GraftLab para ejecutar operaciones sucesivas y medir ganancias con cotas inferiores estadisticas; no se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline image-text-to-text y etiqueta conversational), con plantilla de chat aplicable mediante apply_chat_template.
- Aritmetica de enteros con respuesta de solo numero: sumas de hasta 5 digitos y multiplicaciones de 2 por 3 digitos, con mejoras reportadas en los pools dev, held_out, full.next, full.science, final.task, final.next y final.science.
- Soporte de modo sin razonamiento explicito: el ejemplo de uso desactiva el pensamiento con enable_thinking=False; la model card no entra en detalles del modo con razonamiento.
- Capacidad multimodal por herencia del modelo base (pipeline image-text-to-text), aunque no se documentan evaluaciones especificas de vision en esta version.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponibles (idiomas no declarados en el Hub).

## Casos de uso

- Calculo aritmetico determinista en pipelines internos: el modelo puede usarse como filtro o calculadora para sumas y productos de magnitudes pequenas con respuesta numerica unica, aprovechando la ganancia medida en los pools final.task (0,614 a 0,975) y final.next (0,971 a 1,000).
- Validacion cruzada de resultados aritmeticos en lotes de datos: para conjuntos con operaciones de hasta 5 digitos en sumas y 2 por 3 digitos en productos, puede actuar como comprobador barato frente a una hoja de calculo o script, al caber en hardware muy modesto.
- Prototipado de asistentes conversacionales ligeros: al mantener el pipeline image-text-to-text y la plantilla de chat del modelo base, sirve para pruebas de integracion en transformers con peticiones simples, aunque sin garantias de calidad general.
- Investigacion sobre ajuste quirurgico de capacidades: es un caso reproducible para estudiar como un finetune de bajo coste modifica una habilidad concreta (aritmetica) en un modelo de menos de 1B, con las mediciones por pools y cotas inferiores que publica el autor.
- Evaluacion de tecnicas de medicion con pools ocultos: el autor documenta pools dev, held_out y final con tamanos y metodologia, lo que permite reutilizar el esquema de evaluacion por reglas en otros experimentos.
- Despliegue en entornos con restricciones de memoria: con aproximadamente 0,87B de parametros y pesos en safetensors, es candidato para pruebas en GPU de consumo o CPU, siempre que no se requiera calidad general alta ni alineacion verificada.

## Benchmarks y rendimiento

Resultados reportados por el autor (puntuacion por reglas, pesos sin cuantizar, pools propios del experimento):

| Pool | Items | Base | Editado | Cota inferior de la ganancia | Registro |
|---|---|---|---|---|---|
| dev | 120 | 0,608 | 0,992 | +0,283 a 0,99 | R19 |
| held_out | 300 | 0,610 | 0,983 | +0,310 a 0,99 | R22 |
| full.next | 120 | 0,983 | 1,000 | +0,000 a 0,975 | R23 |
| full.parity | 120 | 0,575 | 0,575 | +0,000 a 0,975 | R23 |
| full.science | 120 | 0,783 | 0,817 | -0,017 a 0,975 | R23 |
| final.task | 360 | 0,614 | 0,975 | +0,319 a 0,95 | R25 |
| final.next | 240 | 0,971 | 1,000 | +0,008 a 0,975 | R25 |
| final.parity | 240 | 0,500 | 0,500 | +0,000 a 0,975 | R25 |
| final.science | 240 | 0,846 | 0,875 | +0,000 a 0,975 | R25 |

Ademas, en una evaluacion de 600 problemas fijos (sumas de hasta 5 digitos y productos de 2 por 3 digitos, respuesta de solo numero, una unica ejecucion): modelo original 0.8B con 338 aciertos, este modelo con 588 aciertos y Qwen3.5-9B original con 586 aciertos. El autor indica que el modelo no alcanza la habilidad general del 9B, que queda por detras en productos de 3 por 3 digitos y sumas de tres numeros, y que los problemas de enunciado (word problems) no mejoraron. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 873.438.784 parametros y pesos safetensors en un repositorio de 1,8 GB, la huella ronda el orden de 1,8 GB en precision de almacenamiento y puede reducirse con cuantizacion, aunque el autor no publica cifras ni formatos cuantizados.
- GPU recomendadas: no disponibles; por tamano es compatible con GPU de consumo y probablemente con CPU, sin datos de latencia publicados.
- Cabe en GPU de consumo: si, por el tamano de parametros; el autor no especifica modelos concretos.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y AutoTokenizer (ejemplo oficial en la model card con apply_chat_template y generate); etiqueta endpoints_compatible en el Hub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento aritmetico (600 fijos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5_0.8B_CompactArithmetic_In-Dev | 873.438.784 | no disponible | 588/600 | apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B (metadatos del base no disponibles) | no disponible | 338/600 | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.5-9B (original) | 9B (aproximado por nombre) | no disponible | 586/600 | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Estado "in-dev": el propio autor lo marca como en desarrollo; no hay benchmark de alineacion seleccionado para la tarea.
- Evaluacion limitada: solo se probaron los pools de la tabla de puntuaciones y sobre pesos sin cuantizar; el efecto de la cuantizacion no esta medido.
- Integridad del protocolo de evaluacion: el autor reconoce que el scorer no se ejecuto bajo su propio usuario del sistema, por lo que los elementos ocultos eran legibles en esa maquina.
- Regresiones y carencias: no mejora en productos de 3 por 3 digitos ni en sumas de tres numeros; los problemas de enunciado no mejoran; full.parity y final.parity no muestran ganancia (0,575 y 0,500); full.science presenta una cota inferior negativa (-0,017).
- Habilidad general: el modelo no iguala la capacidad general de Qwen3.5-9B pese a empatar en la prueba aritmetica concreta.
- Alucinacion y sesgos: no hay informacion sobre sesgos ni tasas de alucinacion en la documentacion disponible; el uso como calculadora exige respuestas numericas verificadas por reglas.
- Idiomas y contexto: no declarados, por lo que no se garantiza soporte multilingue ni ventanas de contexto largas.
- Licencia: apache-2.0 en los metadatos, pero no se documentan obligaciones adicionales ni la licencia del modelo base en la informacion disponible.
- Reutilizacion en produccion: con 0 descargas, 0 likes y un historial de una sola ejecucion en la prueba de 600 problemas, se recomienda validacion propia antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/nore7uela/Qwen3.5_0.8B_CompactArithmetic_In-Dev
- Repositorio GraftLab: https://github.com/NoahOrejuela/GraftLab
- Writeup del experimento aritmetico: https://github.com/NoahOrejuela/GraftLab/blob/main/writeups/arithmetic-0.8b.md
- Modelo base: Qwen/Qwen3.5-0.8B (referenciado en los metadatos del Hub; enlace directo no proporcionado en la informacion disponible)
