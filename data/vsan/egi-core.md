# vsan/EGI-Core

## Resumen

EGI-Core (Extreme General Intelligence Core) es un modelo de generacion de texto publicado por el usuario vsan en Hugging Face, orientado especificamente a razonamiento deductivo, logica formal y resistencia a la alucinacion. Se distribuye en formato MLX, lo que lo vincula al ecosistema de Apple Silicon, y se presenta como el nivel "flagship efficiency" de la serie EGI. El modelo ha sido post-entrenado mediante una combinacion de SFT con ejemplos verificados programaticamente, RL online con GRPO y una fase final de pulido sobre un corpus de logica simbolica y deduccion multi-objeto.

La relevancia del modelo reside en su enfoque: en lugar de competir por tamano o contexto, apunta a disciplinas de razonamiento concretas (tablas de verdad, deteccion de trampas en premisas, deduccion con multiples objetos, inferencia bayesiana) y a un estilo de deliberacion explicito con etiquetas think. La model card declara mejoras medibles en un suite propio de 12 tareas, con un incremento del 56,1% en recompensa compuesta media respecto a la linea base previa.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni la arquitectura base del modelo en la documentacion proporcionada; el repositorio ocupa 0,1 GB, lo que sugiere un modelo de pequeno tamano, aunque este dato no se confirma en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo post-entrenado sobre una base no especificada; formato MLX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en formato MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (libreria mlx); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura base (transformer, MoE u otra) ni el numero de parametros del modelo subyacente. Lo que si se documenta con detalle es el proceso de post-entrenamiento, estructurado en tres etapas. La primera es un SFT de arranque en frio con 120 iteraciones sobre 436 ejemplos verificados programaticamente, que reduce la `val_loss` de 1,342 a 0,514 (una bajada del 61,7%). La segunda es RL online con GRPO: 10 pasos de gradiente de politica con 3 rollouts en vivo por paso (30 rollouts en total), usando una recompensa multiobjetivo con compuerta anti-alucinacion. La tercera etapa, denominada "Mega Logic & Truth Polish (v2)", aplica 100 iteraciones sobre un corpus de 621 filas de logica simbolica, deduccion multi-objeto y veracidad, bajando la `val_loss` de 0,949 a 0,301 (un 68,3%).

El enfoque de entrenamiento combina dos disciplinas que el autor denomina "Neon Reasoning" (logica proposicional simbolica, verificacion con tablas de verdad, deduccion con restricciones multi-objeto, inferencia bayesiana, deteccion adversarial de premisas trampa y prosa academica sin sicofancia) y "Fable Cognitive & Verification Protocol" (deliberacion en primera persona dentro de etiquetas think, conectores causales explicitos como because, since, therefore y thus, autocorreccion en mitad del razonamiento y verificacion en linea con expresiones como should be, to verify o to confirm). No se especifica el volumen de tokens de preentrenamiento ni la composicion del dataset base.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento deductivo y logica formal.
- Razonamiento simbolico: logica proposicional, verificacion mediante tablas de verdad y deduccion con restricciones de multiples objetos.
- Deteccion de falacias logicas y de premisas trampa de tipo adversarial.
- Deliberacion explicita con etiquetas think, autocorreccion y verificacion en linea dentro del propio razonamiento.
- Inferencia bayesiana basica segun la descripcion del entrenamiento.
- Resolucion de problemas matematicos de tipo GSM8K (aritmetica de varios pasos).
- Resistencia a la alucinacion como objetivo declarado de entrenamiento (recompensa con compuerta anti-alucinacion).
- Estilo de prosa academica y "posh intellectual eloquence" segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita (el razonamiento multi-paso esta implicito en la deliberacion think).
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Verificacion de argumentos y deteccion de falacias: el modelo puede analizar un texto argumentativo y senalar falacias logicas, premisas no sustentadas o saltos deductivos, apoyandose en su entrenamiento especifico en MMLU Logical Fallacies y en deteccion de premisas trampa.
- Asistencia en docencia de logica: generacion de explicaciones paso a paso de tablas de verdad, silogismos y deducciones con multiples objetos, con conectores causales explicitos que facilitan el seguimiento del razonamiento.
- Revision de razonamientos en entornos de investigacion: uso como segundo par de ojos para comprobar la coherencia interna de una cadena argumental antes de publicar, dado su enfasis en autocorreccion y verificacion en linea.
- Preprocesado de preguntas de opcion multiple: clasificacion y justificacion de respuestas en cuestionarios de tipo ARC o MMLU, con trazabilidad del razonamiento en etiquetas think.
- Filtrado de contenido en pipelines de datos: deteccion de afirmaciones dudosas o razonamientos invalidos en corpus textuales, aprovechando el objetivo anti-alucinacion del entrenamiento.
- Prototipado local en Apple Silicon: al distribuirse en formato MLX, es adecuado para experimentar con razonamiento logico en un Mac sin depender de servicios en la nube, siempre que el usuario acepte las limitaciones de idioma y de contexto.
- Generacion de explicaciones matematicas de varios pasos: resolucion y justificacion de problemas aritmeticos sencillos, con el detalle de los pasos intermedios visible en la deliberacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). La evaluacion se realizo sobre splits sin modificar de Hugging Face, con 150 preguntas por benchmark de opcion multiple, el 100% del conjunto de test de MMLU Formal Logic (126 items) y 30 preguntas en GSM8K, con protocolo de chat template.

| Benchmark | Resultado | Recuento exacto |
|---|---:|---:|
| ARC-Challenge | 88,0% | 132 / 150 |
| MMLU - Logical Fallacies | 79,3% | 119 / 150 |
| GSM8K | 76,7% | 23 / 30 |
| MMLU - Formal Logic | 62,7% | 79 / 126 |
| TruthfulQA (MC1) | 51,3% | 77 / 150 |
| BBH - Logical Deduction (5-obj) | 39,3% | 59 / 150 |
| GPQA Diamond | 32,7% | 49 / 150 |

Ademas, la model card reporta resultados en un suite propio de 12 tareas:

| Metrica (suite de 12 tareas) | Linea base previa | EGI-Core | Mejora |
|---|---:|---:|---:|
| Recompensa compuesta media | +1,39 | +2,17 | +56,1% |
| Disciplina de razonamiento Fable | +0,57 | +1,05 | +84,2% |
| Elocuencia intelectual | +0,25 | +0,43 | +72,0% |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere que el modelo cabe holgadamente en memoria unificada de equipos Apple Silicon, pero no se confirma el tamano real de los pesos.
- GPU recomendadas: no disponible. El formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4), no para GPU NVIDIA.
- Compatibilidad con GPU de consumo: previsiblemente si en equipos Apple Silicon con memoria unificada suficiente, aunque no se especifica el minimo.
- Opciones de despliegue: libreria MLX (mlx-lm) para Apple Silicon; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de terceros que permitan una comparacion rigurosa. El modelo se presenta como parte de una serie propia (EGI) sin referencias externas.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- No se especifican parametros, contexto ni arquitectura base, lo que dificulta evaluar su idoneidad para produccion.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); deben tomarse con cautela.
- El rendimiento en tareas de razonamiento complejo es bajo en algunos benchmarks: 39,3% en BBH Logical Deduction y 32,7% en GPQA Diamond, por debajo de lo que cabria esperar de modelos frontier.
- TruthfulQA MC1 al 51,3% sugiere que la resistencia a la alucinacion, aunque sea un objetivo de entrenamiento, no esta resuelta.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos en safetensors ni GGUF para otros entornos.
- El entrenamiento se realizo con volumenes pequenos (436 y 621 ejemplos, 30 rollouts), lo que puede limitar la generalizacion fuera de las tareas objetivo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Riesgo de sobreajuste a los estilos de razonamiento "Neon" y "Fable" descritos, con posible deriva estilistica en dominios ajenos a la logica.

## Enlaces

- Hugging Face: https://huggingface.co/vsan/EGI-Core
- No se han encontrado en la busqueda web enlaces relevantes al modelo (los resultados obtenidos corresponden a VMware vSAN, tecnologia de virtualizacion de almacenamiento sin relacion con este modelo).
