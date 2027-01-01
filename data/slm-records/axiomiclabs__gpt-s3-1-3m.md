# SLM-Records/AxiomicLabs__GPT-S3.1-3M

## Resumen

GPT-S3.1-3M es un modelo de lenguaje de 2.973.666 parametros (aproximadamente 3 millones) desarrollado por Axiomic Labs y distribuido en Hugging Face a traves del repositorio SLM-Records/AxiomicLabs__GPT-S3.1-3M. Se trata de un reentrenamiento desde cero de la arquitectura GPT-S3 sobre una nueva mezcla de datos, manteniendo el diseno hibrido de atencion lineal y atencion completa, el tokenizador y el esquema de residuales por atencion. El modelo esta orientado a generacion de texto en ingles con una ventana de contexto de 1.024 tokens.

La relevancia de este lanzamiento radica en su escala: con apenas 2,97 millones de parametros y 26.000 millones de tokens de entrenamiento, compite en la categoria de modelos por debajo de 3 millones de parametros del Open SLM Leaderboard, donde el autor reporta la primera posicion en un indice interno. La arquitectura combina capas Gated DeltaNet-2 (mecanismo de estado lineal con compuertas) con capas de atencion gated GQA, una propuesta poco frecuente en modelos de este tamano que busca reducir el coste cuadratico de la atencion manteniendo capacidad expresiva.

El modelo emplea pesos en formato safetensors, requiere codigo personalizado (`trust_remote_code`) y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet-2 (6 capas) y gated GQA (2 capas), Full Attention Residuals |
| Parametros totales | 2.973.666 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos safetensors; no se documentan versiones GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido en el que las capas de mezcla de tokens alternan entre Gated DeltaNet-2 (GDN-2) y atencion gated GQA. La disposicion de capas es: embedding, seguido de dos bloques repetidos de [GDN-2, GDN-2, GDN-2, gated GQA], y finalmente RMSNorm con cabeza LM atada al embedding. En total hay 8 capas: 6 con GDN-2 y 2 con atencion completa (capas 4 y 8).

Las capas GDN-2 utilizan 3 cabezas de dimension 48, con compuertas de borrado (`b`) y escritura (`w`) por canal, proyecciones de decaimiento de rango completo y de compuerta de salida, convolucion causal corta con kernel 4 y q/k normalizadas en L2. Las capas de atencion emplean 3 cabezas de consulta y 1 cabeza de clave/valor (ratio 3:1) con dimension de cabeza 48, QK-norm y compuerta de salida sigmoide. La codificacion de posicion es RoPE parcial aplicada a 24 de los 48 dims de atencion (theta = 10.000); las capas GDN-2 no necesitan codificacion posicional. La normalizacion es RMSNorm con upcast a float32 y el feed-forward es SwiGLU con dimension intermedia de 352 (factor 2,44x).

Otro componente destacable es el esquema Full Attention Residuals, con 17 agregaciones softmax aprendidas a lo largo de la profundidad, que sustituye el flujo residual convencional por combinaciones ponderadas aprendidas entre estados. El tokenizador es un BPE a nivel de bytes con division de digitos y un vocabulario de 4.096 entradas. El entrenamiento se realizo desde cero con 26.000 millones de tokens mediante la herramienta TrainWork del autor; la model card menciona el uso de Muon en el proceso de optimizacion, aunque no detalla la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Desglose de parametros: embeddings (4.096 x 144, cabeza LM atada) 589.824; bloques GDN-2 (6) 1.007.730; bloques gated GQA (2) 152.256; MLP SwiGLU (8) 1.216.512; RMSNorms por bloque 2.304; Full Attention Residuals (17 puntos) 4.896; RMSNorm final 144.

## Capacidades

- Generacion de texto autoregresiva en ingles, con ventana de contexto de 1.024 tokens.
- Razonamiento basico y resolucion de tareas de conocimiento elemental, evaluado en benchmarks como HellaSwag, ARC y PIQA.
- Aritmetica de baja complejidad, evaluada mediante ArithMark-4 (24,53%), aunque con margen amplio de mejora.
- Tokenizacion con division de digitos y BPE a nivel de bytes, disenada para representar numeros de forma mas fiable que un BPE estandar.
- Capacidades multilingues: solo ingles segun los metadatos del modelo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de arquitecturas hibridas de atencion lineal: el modelo sirve como referencia funcional y reproducible para quien quiera estudiar el comportamiento de Gated DeltaNet-2 en capas intermedias de un modelo pequeno. Su codigo personalizado y su configuracion documentada lo hacen adecuado para experimentos de investigacion en mecanismos de estado lineal.
- Experimentos academicos de escalado de leyes: con 2,97 millones de parametros y 26.000 millones de tokens, permite validar hipotesis sobre la relacion entre tokens por parametro y calidad en regimen de modelos diminutos.
- Generacion de texto en entornos extremadamente restringidos: el peso total en safetensors ocupa menos de 12 MB en float32, por lo que puede ejecutarse en microcontroladores, dispositivos embebidos o entornos sin GPU donde no cabe ningun modelo de cientos de millones de parametros.
- Clasificacion o puntuacion de texto muy corto: con contexto de 1.024 tokens, puede usarse para tareas de completado o discriminacion de fragmentos breves en ingles en pipelines de investigacion.
- Educacion y docencia sobre tokenizacion y modelos de lenguaje: el tokenizador BPE con division de digitos y el desglose detallado de parametros permiten ilustrar conceptos de arquitectura y entrenamiento en cursos tecnicos.
- Baseline para comparativas dentro de la categoria sub-3M: sirve como punto de partida para evaluar mejoras en arquitecturas hibridas o para reproducir los resultados del Open SLM Leaderboard.

## Benchmarks y rendimiento

La model card incluye una evaluacion interna reducida frente a su predecesor en la categoria de menos de 3 millones de parametros del Open SLM Leaderboard:

| Modelo | Parametros | Int Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-S3.1-3M | 2,97M | 7,83 | 28,25% | 38,09% | 22,61% | 59,19% | 24,53% |
| GPT-S3-3M | 2,97M | 6,22 | 27,71% | 34,55% | 23,12% | 57,13% | 25,34% |

El autor afirma que GPT-S3.1-3M ocupa la primera posicion en la categoria <3m del Open SLM Leaderboard, aunque ese ranking es un espacio mantenido por el propio autor del modelo y no una evaluacion independiente. No hay resultados publicados de MMLU, GSM8K ni HumanEval para este modelo.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo en float32 ocupa aproximadamente 11,9 MB de pesos (2.973.666 x 4 bytes), mas el estado de caché y sobrecostes de ejecucion. En la practica cabe con holgura en cualquier GPU con al menos 1 GB de memoria libre.
- GPU recomendadas: cualquier GPU moderna sirve; no hay requisitos especificos. Funciona igualmente en CPU, dado el tamano ridiculo de los pesos.
- Cabe en GPU consumer: si, en cualquier tarjeta consumer, incluidas iGPU y dispositivos integrados. Tambien cabe en Raspberry Pi o en microcontroladores con suficiente RAM.
- Opciones de despliegue: la model card indica `transformers` como libreria y requiere codigo personalizado (`custom_code`), por lo que la carga debe hacerse con `trust_remote_code=True`. No hay conversion documentada a GGUF, por lo que no se garantiza el funcionamiento en llama.cpp u Ollama sin llevar a cabo una conversion manual del codigo personalizado. vLLM y TGI tampoco soportan, por defecto, esta arquitectura hibrida personalizada.
- Latencia y throughput: no disponible. Dada la escala de 3 millones de parametros, en una CPU moderna se puede esperar una generacion del orden de multiples cientos a miles de tokens por segundo, pero no existen mediciones oficiales publicadas.

## Comparativa con modelos similares

No hay muchos modelos publicados en la categoria sub-3M, y los que existen rara vez reportan benchmarks comparables. Se incluye la comparativa con el antecesor directo y referencias de la misma escala.

| Modelo | Parametros | Contexto | Int Index | HellaSwag | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| GPT-S3.1-3M | 2,97M | 1.024 | 7,83 | 28,25% | Apache 2.0 | Hugging Face (SLM-Records) |
| GPT-S3-3M | 2,97M | 1.024 | 6,22 | 27,71% | No disponible | Hugging Face (AxiomicLabs) |
| Modelos comparables en la categoria <3m | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos de terceros no esta disponible en la informacion proporcionada. La diferencia entre GPT-S3.1-3M y GPT-S3-3M se concentra en el Indice Interno (+1,61 puntos), HellaSwag (+0,54 puntos) y ARC-Easy (+3,54 puntos), con una ligera caida en ARC-Challenge (-0,51) y ArithMark-4 (-0,81).

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en ingles; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Ventana de contexto muy reducida (1.024 tokens), lo que impide tareas de comprension de documentos largos, conversaciones multi-turno extensas o RAG con muchos pasajes.
- Rendimiento absoluto bajo: los valores de HellaSwag (28,25%) y ARC-Challenge (22,61%) indican que el modelo apenas supera el azar en varias tareas de conocimiento, por lo que no es fiable para uso en produccion.
- Riesgo elevado de alucinacion y de generacion de contenido incoherente, habitual en modelos de este tamano entrenados sobre un numero limitado de tokens.
- Requiere codigo personalizado (`trust_remote_code=True`) para su carga, con los riesgos de seguridad que implica ejecutar codigo del repositorio remoto.
- No hay conversion o soporte documentado para llama.cpp, Ollama, vLLM ni TGI, por lo que el despliegue en infraestructura estandar puede requerir trabajo adicional de integracion.
- Los resultados del leaderboard citados proceden de una evaluacion mantenida por el propio autor, no de un benchmark independiente; deben interpretarse con cautela.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, senal de que no existe una comunidad que haya validado el modelo.
- La licencia Apache 2.0 permite uso comercial, aunque la utilidad practica del modelo en produccion es cuestionable debido a su calidad absoluta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__GPT-S3.1-3M
- Open SLM Leaderboard (espacio del autor): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Repositorio del autor en Hugging Face: https://huggingface.co/AxiomicLabs
- Repositorio SLM-Records: https://huggingface.co/SLM-Records
