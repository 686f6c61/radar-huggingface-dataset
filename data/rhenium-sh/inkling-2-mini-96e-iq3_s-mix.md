# rhenium-sh/Inkling-2-Mini-96E-IQ3_S-mix

## Resumen

Inkling 2 Mini 96E IQ3_S mix es una version podada y recuantizada en formato GGUF del modelo Inkling 2 Mini, desarrollado originalmente por Thinking Machines. La variante la publica el usuario rhenium-sh y su objetivo es reducir el peso del modelo de 17,5 GB (Q4_K_M) a 9,9 GB para que quepa en GPUs de 12 GB de VRAM, manteniendo la mayor parte de la capacidad del original.

El modelo base es una arquitectura de mezcla de expertos (MoE) con 128 expertos por capa y 8 activos por token, y un total de 19.953.319.680 parametros segun los safetensors del repositorio base. Esta version conserva 96 de los 128 expertos por capa, elimina los 32 menos importantes y recuantiza los tensores de experto a IQ3_S (gate/up) e IQ4_NL (down), dejando el resto de tensores como en el Q4_K_M original.

Es relevante porque demuestra que el podado de expertos guiado por una matriz de importancia permite ejecutar un MoE de ~20B parametros en tarjetas consumer de 12 GB con una perdida de rendimiento medida y acotada (del 85,6% al 76,0% en una bateria de tareas de ingenieria inversa), superando ampliamente a modelos densos de 9-12B que caben en la misma memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, arquitectura llama.cpp `inkling2_loop` |
| Parametros totales | 19.953.319.680 (modelo base); 96 de 128 expertos por capa tras podado |
| Parametros activos | 8 expertos por token |
| Longitud de contexto | Hasta 96k verificado en RTX 4090 (13,1 GiB a 64k, 14,9 GiB a 96k) |
| Tipos de cuantizacion | IQ3_S (gate/up de experto), IQ4_NL (down de experto), resto como Q4_K_M; tipo de fichero declarado IQ3_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: 128 expertos por capa con 8 activos por token, lo que da un total de ~20B parametros con un coste de computo por token mucho menor que un denso equivalente. El autor no documenta los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF o DPO); esa informacion corresponde a Thinking Machines y no aparece en la model card de esta variante.

La innovacion de esta ficha es el proceso de podado y recuantizacion. Partiendo del Q4_K_M de lmstudio-community, se puntua cada experto por su "output energy" (las entradas al cuadrado de la matriz de importancia ponderadas por las normas al cuadrado de las columnas de la proyeccion down del experto), medida mientras el modelo resolvia sesiones de ingenieria inversa con un descompilador. La importancia de un experto se toma como su mayor cuota en cualquier dominio, y se eliminan los 32 menos importantes de cada capa, recortando las filas del router y los sesgos por experto para que coincidan; los pesos restantes se copian byte a byte. Despues se recuantizan los tensores de experto: gate/up a IQ3_S y down a IQ4_NL (las filas down tienen 1.152 pesos de ancho, formato que ningun esquema GGUF de 2 o 3 bits soporta). El resultado requiere una build de llama.cpp con la arquitectura `inkling2_loop` (probado con b12686 en CUDA).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, con soporte de contexto largo (hasta 96k tokens en hardware adecuado).
- Razonamiento agente con uso de herramientas: la evaluacion del autor se hizo con un agente que maneja un descompilador mediante tool calls, con limite de 40 llamadas por tarea.
- Ingenieria inversa asistida: resolucion de crackmes y retos PE (encontrar la clave o serial que acepta un binario).
- Capacidad de seguir instrucciones en tareas de varios pasos con retroalimentacion de herramientas (ejecutar el binario para verificar).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de malware y binarios: el modelo puede pilotar un descompilador o un depurador via tool calling para localizar la comprobacion de licencia o la clave de un binario, verificar la hipotesis ejecutandolo y ajustar la estrategia, gracias a su ventana de contexto de hasta 96k tokens para volcar trazas y pseudocodigo.
- Auditoria de seguridad de software propietario: evaluar la robustez de rutinas de validacion de seriales en entornos controlados, usando el modelo como agente que itera sobre el binario con limite de llamadas a herramientas.
- Asistente de ingenieria inversa en local: desplegado en una estacion de trabajo con RTX 4090 o similar, permite trabajar con binarios sensibles sin enviar datos a la nube, ya que corre integramente en GPU consumer.
- Automatizacion de tareas de reversing en CI: integrar el modelo como paso de un pipeline que analiza artefactos compilados y reporta rutinas sospechosas, aprovechando el soporte de llama.cpp y su bajo requisito de VRAM para runners con GPU de 12-16 GB.
- Prototipado de agentes con tool calling en hardware limitado: sirve como banco de pruebas para disenar flujos de agente multi-paso (planificar, llamar herramienta, leer salida, corregir) sin necesidad de GPUs de datacenter.
- Sustitucion de modelos densos de 9-12B en tareas de razonamiento: para equipos que ya tienen pipelines con Qwen o Gemma de ese tamano, este MoE podado ofrece mejor rendimiento en tareas de razonamiento agentico segun la evaluacion del autor, con un consumo de VRAM comparable.
- Analisis de documentacion tecnica y transcripciones largas: con 64k-96k de contexto puede procesar manuales, logs extensos o transcripciones completas en una sola pasada en una GPU de 16 GB.

## Benchmarks y rendimiento

Evaluacion del autor sobre 125 tareas de ingenieria inversa no vistas (110 crackmes y 15 ejecuciones de tres retos PE), resueltas por un agente que maneja el descompilador Rhenium, con las mismas semillas de muestreo, limite de 40 llamadas a herramientas y 20 minutos por ejecucion, 2 slots paralelos de 48k de contexto:

| Modelo | Resueltas | Perplejidad en transcripciones de agente reservadas |
|---|---|---|
| Inkling 2 Mini Q4_K_M (origen, 17,5 GB) | 107/125 (85,6%) | linea base |
| Este fichero (9,9 GB) | 95/125 (76,0%) | +3,8% |

Comparativa con modelos que caben en la misma memoria, sobre las primeras 50 tareas y con el muestreo recomendado por cada fabricante:

| Modelo | Resueltas |
|---|---|
| Este fichero | 35/50 |
| Qwen3.5-9B Q4_K_M (thinking, temperatura 1.0, presence penalty 1.5) | 3/50 |
| Gemma 4 12B QAT Q4_0 (temperatura 1.0, top-k 64) | 2/50 |

Segun el autor, todas las tareas que resolvio cualquiera de los dos modelos menores las resolvio tambien este fichero (McNemar p < 10⁻⁹ en ambos casos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM medida en RTX 4090 con un slot, KV cache f16 y flash attention: 11,3 GiB a 32k, 12,2 GiB a 48k, 13,1 GiB a 64k y 14,9 GiB a 96k de contexto.
- Coste por token adicional de contexto: aproximadamente 57 KiB.
- Tarjeta de 12 GB: cabe un contexto de ~32k, justo y solo si la GPU no esta ademas alimentando el monitor.
- Tarjeta de 16 GB: cabe hasta 96k de contexto.
- GPU de datacenter (A100, H100): sobradas para contexto completo y varios slots en paralelo, aunque el modelo esta pensado para consumer.
- Despliegue: llama.cpp con build que soporte `inkling2_loop` (probado con b12686 en CUDA). No se indica compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la eval del autor | Licencia | Formato |
|---|---|---|---|---|---|
| Este fichero (Inkling 2 Mini 96E IQ3_S mix) | ~20B totales, MoE 8 activos | hasta 96k | 35/50 (y 95/125) | Apache 2.0 | GGUF |
| Inkling 2 Mini Q4_K_M | ~20B totales, MoE 8 activos | hasta 96k | 107/125 (85,6%) | Apache 2.0 | GGUF |
| Qwen3.5-9B Q4_K_M | 9B densos | no disponible | 3/50 | no disponible | GGUF |
| Gemma 4 12B QAT Q4_0 | 12B densos | no disponible | 2/50 | no disponible | GGUF |

La comparativa se limita a los datos publicados por el autor; no hay cifras de benchmarks estandar para contrastar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El podado elimina 32 de 128 expertos por capa: la perdida medida es de 9,6 puntos porcentuales en la bateria del autor (85,6% a 76,0%) y de +3,8% de perplejidad, pero el impacto puede ser mayor en dominios no representados en el conjunto de evaluacion (reversing con descompilador).
- La evaluacion es de un solo autor, con un unico benchmark propietario (Rhenium) y sin resultados en benchmarks academicos; la comparacion con Qwen y Gemma usa solo 50 tareas.
- Requiere una build especifica de llama.cpp con la arquitectura `inkling2_loop`; otras herramientas (vLLM, TGI, Ollama) no estan validadas segun la informacion disponible.
- En tarjetas de 12 GB el contexto queda limitado a ~32k y muy ajustado; con la GPU gestionando la pantalla puede no caber.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un buen rendimiento en castellano.
- Licencia Apache 2.0, que permite uso comercial, pero el autor solo declara los cambios realizados (podado, recuantizacion, metadatos) y remite a la licencia del modelo original; conviene verificar las condiciones del modelo base antes de un despliegue en produccion.
- El modelo esta pensado para tareas de ingenieria inversa y seguridad ofensiva; su uso debe limitarse a entornos autorizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rhenium-sh/Inkling-2-Mini-96E-IQ3_S-mix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante IQ3_S con todos los expertos: https://huggingface.co/rhenium-sh/Inkling-2-Mini-IQ3_S-mix
- GGUF Q4_K_M de origen: https://huggingface.co/lmstudio-community/Inkling-2-Mini-GGUF
