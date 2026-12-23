# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit

## Resumen

Nemotron-Labs Dory 2.0 4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA Labs, con una arquitectura poco habitual: un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por cada token (modelo "looped"). Esta ficha corresponde a la build cuantizada a 4 bits en formato MLX realizada por NetProjects (Paris Michalas), pensada para ejecutarse en Macs con Apple Silicon.

La relevancia de esta build concreta reside en la tecnica LayerFit, que asigna un ancho de bits distinto a cada capa segun su sensibilidad medida y redondea cada peso en funcion de la importancia de las entradas, manteniendo la maquinaria del bucle a 8 bits. El resultado, con un peso en disco de 2,40 GB, es una fidelidad al modelo original en BF16 notablemente superior a la de una cuantizacion 4 bits estandar del mismo tamano.

El modelo base combina capas recurrentes Gated DeltaProduct con seis capas de atencion, admite contextos validados de hasta 256K tokens, soporta tool calling y tiene el modo de razonamiento activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloque compartido de 24 capas ejecutado de 1 a 4 veces por token (looped model); mezcla de capas recurrentes Gated DeltaProduct y 6 capas de atencion |
| Parametros totales | 4B (segun el nombre del modelo base; recuento de parametros no verificado) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA en el modelo base) |
| Tipos de cuantizacion | 4 bits (esta build, LayerFit con precision mixta); el autor publica tambien builds de 8, 6, 3, 2.5 y 2 bits |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | Safetensors para MLX; requiere `custom_code` (`dory2.py` incluido en el repo) |

## Arquitectura y entrenamiento

Dory 2.0 es un modelo "looped": un unico bloque compartido de 24 capas se aplica entre una y cuatro veces por token, de modo que un mismo checkpoint permite intercambiar velocidad por precision sin cargar un segundo modelo. Dentro del bloque conviven capas recurrentes Gated DeltaProduct con seis capas de atencion clasica, lo que da al modelo un comportamiento hibrido entre atencion completa y estado recurrente. El numero de loops se fija al cargar el modelo (por defecto 2, el valor recomendado por NVIDIA) y no modifica los pesos.

La build de NetProjects aplica LayerFit: cada capa recibe un ancho de bits propio a partir de su sensibilidad medida, y el redondeo de cada peso tiene en cuenta la importancia de las entradas sobre texto de muestra. En un modelo looped, las capas del bloque compartido aprenden de cada pasada del bucle (a 2 y 4 loops), por lo que el redondeo se hace considerando como los loops usan realmente cada peso. La maquinaria del bucle (loop conditioning, entrada y salida del bucle, actualizacion de estado y adaptadores por capa) se mantiene a 8 bits. La receta completa esta en `layerfit-recipe.json` dentro del repo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto (etiquetas think), desactivable mediante `enable_thinking: false` en el chat template.
- Razonamiento matemático y de conocimiento avanzado, con mejora significativa al aumentar el numero de loops (AIME25 pasa de 74,8 a 94,6 entre 1 y 4 loops).
- Soporte de tool calling y function calling; el autor confirma que las llamadas a herramientas funcionan en esta build.
- Razonamiento multi-paso y uso en agentes, con benchmarks reportados en tareas de terminal (Terminal-Bench 2.1) y banca (τ³-Banking).
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de programacion en local para macOS: el modelo soporta tool calling y puede integrarse en un servidor compatible con OpenAI (`mlx_lm.server`) para autocompletado, explicacion de codigo y ejecucion de herramientas desde el editor, todo en el propio Mac sin conexion a la nube.
- Agente de automatizacion de tareas de terminal: los resultados de Terminal-Bench 2.1 (30,8 a 3 loops) indican capacidad para interpretar salidas de comandos y encadenar acciones; encaja en flujos de administracion de sistemas o scripts de CI ejecutados localmente.
- Resolucion de problemas matematicos y razonamiento cientifico: con 4 loops alcanza 94,6 en AIME25 y 75,6 en GPQA, por lo que es util como tutor o verificador de ejercicios en aplicaciones educativas que corren en portatiles Apple Silicon.
- Atencion al cliente y conversaciones multi-turno: la ventana de hasta 256K tokens permite mantener historiales largos y documentacion de producto en contexto sin truncar, con el modo de razonamiento desactivable para reducir latencia en respuestas simples.
- Analisis de documentos extensos en local: informes, contratos o bases de codigo que caben en el contexto de 256K pueden procesarse en un MacBook sin enviar datos a terceros, algo relevante para entornos con requisitos de privacidad.
- Prototipado rapido de agentes con presupuesto de computo ajustado: el ajuste del numero de loops (1 para velocidad, 4 para precision) permite usar el mismo checkpoint en fases de desarrollo y de evaluacion, y la build de 3,1 GB de memoria pico cabe en Macs de 8 GB o mas.
- Clasificacion y extraccion estructurada con llamadas a herramientas: el soporte de function calling facilita pipelines de extraccion de datos que devuelven JSON validado, ejecutables en local con latencias de decenas de tokens por segundo.

## Benchmarks y rendimiento

Resultados del modelo base reportados por NVIDIA en la model card (por numero de loops):

| Benchmark | 1 loop | 2 loops | 3 loops | 4 loops |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | 30,1 |
| HLE | 8,5 | 13,7 | 15,7 | 15,8 |
| GPQA | 65,7 | 72,5 | 74,6 | 75,6 |
| AIME25 | 74,8 | 91,4 | 93,2 | 94,6 |
| AIME26 | 72,8 | 89,6 | 91,4 | 93,4 |
| IMO-AnswerBench | 59,2 | 76,6 | 81,4 | 82 |

Fidelidad de la cuantizacion frente al BF16 original (medida por NetProjects sobre 8.192 posiciones de tokens no usadas en la creacion de las builds):

| Build | Tamano | Mismo siguiente token (2 loops) | Mismo siguiente token (4 loops) | KL (2 loops) | KL (4 loops) | Velocidad (2 loops) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3% | 98,1% | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendada) | 3,41 GB | 96,3% | 96,2% | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit (esta build) | 2,40 GB | 90,1% | 90,5% | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 4-bit estandar, mismo tamano | 2,42 GB | 86,9% | 87,3% | 0,081 | 0,079 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit | 1,91 GB | 79,7% | 79,6% | 0,258 | 0,266 | 129 tok/s | 2,6 GB |
| 2,5-bit LayerFit TCQ | 1,55 GB | 80,7% | 81,2% | 0,192 | 0,189 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2% | 75,7% | 0,350 | 0,344 | 107 tok/s | 2,0 GB |

Mediciones realizadas en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026; la velocidad corresponde a una peticion generando 128 tokens.

## Requisitos de hardware

- Memoria pico de 3,1 GB en inferencia a 2 loops segun las mediciones del autor, lo que permite ejecutarla en Macs con 8 GB de memoria unificada o mas.
- Disenada exclusivamente para Apple Silicon mediante MLX; no es ejecutable en GPU NVIDIA/AMD con este formato.
- Velocidad medida: 116 tok/s a 2 loops en un MacBook Pro M5 Max (128 GB) generando 128 tokens. No hay datos de latencia para otros chips.
- Despliegue mediante `mlx-lm==0.32.2` (CLI `mlx_lm.generate` o servidor compatible con OpenAI `mlx_lm.server`); requiere `--trust-remote-code` para cargar `dory2.py`.
- El numero de loops se controla con la variable de entorno `DORY2_LOOPS`, el parametro `n_recurrent_loops` en Python o `model.set_loops(n)` entre peticiones (reiniciando la cache de prompt).
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta build; el autor enlaza ficheros GGUF desde la model card de la build de 6 bits, pero no se detallan en la informacion disponible.

## Comparativa con modelos similares

No hay datos de modelos comparables de la misma categoria (modelos looped de 4B) en la informacion proporcionada. La comparativa disponible es entre las propias builds de cuantizacion del mismo modelo:

| Build | Tamano | Fidelidad (mismo token, 2 loops) | KL (2 loops) | Velocidad | Memoria pico |
|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3% | 0,002 | 77 tok/s | 5,1 GB |
| 6-bit (recomendada por el autor) | 3,41 GB | 96,3% | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit (esta) | 2,40 GB | 90,1% | 0,051 | 116 tok/s | 3,1 GB |
| 4-bit estandar | 2,42 GB | 86,9% | 0,081 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit | 1,91 GB | 79,7% | 0,258 | 129 tok/s | 2,6 GB |

Frente a la build de 6 bits, esta de 4 bits ofrece un 32% mas de velocidad y ahorra 1 GB de memoria pico a cambio de bajar del 96,3% al 90,1% de coincidencia con el original y de multiplicar por 8,5 el KL. Frente a la cuantizacion 4 bits estandar del mismo tamano, LayerFit reduce el KL de 0,081 a 0,051 y sube la coincidencia del 86,9% al 90,1%.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la documentacion; los benchmarks de HLE (15,8 a 4 loops) sugieren un rendimiento limitado en tareas de conocimiento muy dificiles, lo que aconseja verificacion en dominios especializados.
- El modelo base es de 4B parametros; a pesar de los buenos resultados en matematicas, su rendimiento en conocimiento general y tareas de conocimiento profesional (GDPval 943 Elo a 4 loops) queda por debajo de modelos mucho mayores.
- La cuantizacion a 4 bits introduce una divergencia medible frente al BF16 (KL 0,051 a 2 loops); para tareas sensibles a la precision exacta se recomienda la build de 6 u 8 bits.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; el campo `license` aparece como `other`, por lo que no es una licencia permisiva estandar como Apache 2.0 o MIT.
- Requiere `trust_remote_code` por el codigo personalizado `dory2.py` incluido en el repo; conviene auditar dicho fichero antes de ejecutarlo en entornos de produccion.
- El modelo tiene el modo de razonamiento activado por defecto, lo que aumenta el consumo de tokens y la latencia si no se desactiva explicitamente.
- Cambiar el numero de loops entre peticiones obliga a reiniciar la cache de prompt.
- La build es exclusiva para Apple Silicon (MLX); no es portable a otros backends sin conversion.
- El autor declara no estar afiliado a NVIDIA; la build es una cuantizacion de terceros y no cuenta con soporte oficial del fabricante.
- Idiomas soportados no documentados; no se garantiza un comportamiento fiable fuera del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build de 6 bits (recomendada por el autor, con enlaces a BF16 y GGUF): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build de 3 bits LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build de 2,5 bits LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Build de 2 bits LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Repositorio de la receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio del autor (NetProjects): https://netprojects.com
