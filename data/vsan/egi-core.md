# vsan/EGI-Core

## Resumen

EGI-Core (Extreme General Intelligence Core) es un modelo de generacion de texto afinado por el usuario vsan y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como el nivel de eficiencia de la serie EGI, orientado a razonamiento deductivo, cadena de pensamiento rigurosa y resistencia a alucinaciones. El modelo esta empaquetado en la libreria MLX de Apple, lo que indica que esta pensado para ejecutarse en Apple Silicon, y su repositorio ocupa aproximadamente 0,1 GB.

El entrenamiento se basa en un post-entrenamiento en tres fases: SFT con arranque en frio, RL online con GRPO y un pulido final sobre un corpus de logica simbolica y veracidad. La model card declara resultados en benchmarks como ARC-Challenge (88,0 %), GSM8K (90,0 %) o MMLU Logical Fallacies (79,3 %), aunque todos los valores figuran como no verificados (`verified: false`) y con muestras reducidas (150 preguntas por benchmark, 30 en GSM8K). El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto en formato MLX; no se detalla si es transformer denso o MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de ~0,1 GB en MLX; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (libreria `mlx`, orientada a Apple Silicon) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura base (tipo de transformer, numero de capas, dimensiones ni parametros). Lo que si describe es la filosofia de post-entrenamiento, denominada "Neon x Fable Reasoning", que combina dos disciplinas: por un lado, destilacion epistemica y logica proposicional simbolica, verificacion de tablas de verdad, deduccion con multiples objetos y deteccion de trampas en premisas; por otro, un protocolo de deliberacion en primera persona con conectores causales explicitos y autocorreccion intermedia. La model card menciona el uso de etiquetas think para el razonamiento interno.

El post-entrenamiento consta de tres etapas documentadas: Stage 1, SFT con arranque en frio (120 iteraciones, 436 ejemplos verificados programaticamente, `val_loss` de 1,342 a 0,514, -61,7 %); Stage 2, RL online con GRPO (10 pasos de policy gradient con 3 rollouts en vivo, 30 rollouts en total, con recompensa multiobjetivo condicionada a alucinaciones); y Stage 3, un pulido de logica y veracidad (100 iteraciones, 621 filas de corpus de logica simbolica, deduccion multiobjeto y veracidad, `val_loss` de 0,949 a 0,301, -68,3 %). No se especifican el numero de tokens de entrenamiento, la composicion del dataset base ni si hubo DPO.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento deductivo y logica formal.
- Cadena de pensamiento deliberativa con autocorreccion y verificacion intermedia (etiquetas think).
- Razonamiento matematico basico (GSM8K declarado en 90,0 % sobre 30 preguntas).
- Deteccion de falacias logicas y verificacion de premisas.
- Diseno anti-alucinacion mediante recompensa condicionada durante el RL.
- Estilo de prosa academica con supuesta ausencia de sicofancia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: solo ingles.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluacion de argumentos y deteccion de falacias: el modelo esta afinado especificamente en MMLU Logical Fallacies y logica proposicional, por lo que puede revisar textos argumentativos y senalar premisas invalidas o razonamientos circulares.
- Tutoria de logica formal: con un rendimiento declarado del 62,7 % en MMLU Formal Logic, es util como asistente de apoyo en ejercicios de logica de primer orden, siempre con verificacion humana.
- Prototipado local en Apple Silicon: al estar empaquetado en MLX y ocupar ~0,1 GB, permite probar inferencia de razonamiento en un Mac sin GPU dedicada.
- Filtrado de respuestas en pipelines de datos: su orientacion anti-alucinacion y su protocolo de verificacion inline permiten usarlo como segundo evaluador de respuestas generadas por otros modelos.
- Generacion de explicaciones paso a paso para documentacion tecnica: la cadena de pensamiento con conectores causales explicitos facilita producir justificaciones trazables en ingles.
- Experimentacion academica con GRPO y recompensas multiobjetivo: la model card documenta la receta de post-entrenamiento, lo que lo convierte en una referencia reproducible para investigacion en RL aplicado a razonamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos `verified: false`; 150 preguntas por benchmark multiple-choice, 126 en MMLU Formal Logic y 30 en GSM8K):

| Benchmark | Resultado | Recuento exacto |
|---|---:|---:|
| ARC-Challenge | 88,0 % | 132 / 150 |
| MMLU Logical Fallacies | 79,3 % | 119 / 150 |
| GSM8K (`max_tokens=16000`) | 90,0 % | 27 / 30 |
| MMLU Formal Logic | 62,7 % | 79 / 126 |
| TruthfulQA (MC1) | 51,3 % | 77 / 150 |
| BBH Logical Deduction (5-obj) | 39,3 % | 59 / 150 |
| GPQA Diamond | 32,7 % | 49 / 150 |

La model card tambien publica una suite interna de 12 tareas ("EGI Logic, Hallucination & Reasoning Suite") con `max_tokens=16000`, comparando contra una linea base previa a EGI:

| Metrica (suite de 12 tareas) | Linea base | EGI-Core | Ganancia |
|---|---:|---:|---:|
| Recompensa compuesta media | +1,39 | +2,54 | +82,7 % |
| Disciplina de razonamiento Fable | +0,57 | +1,11 | +94,7 % |
| Elocuencia intelectual | +0,25 | +0,59 | +136,0 % |
| Precision en logica formal | 75,0 % | 100,0 % | +25,0 pts |

No hay comparaciones con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa ~0,1 GB, lo que sugiere un modelo muy pequeno que cabria en cualquier GPU consumer.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (chips M1/M2/M3/M4).
- Compatibilidad con GPU consumer: previsiblemente si por tamano, pero no se documenta soporte fuera de MLX.
- Opciones de despliegue: libreria `mlx` (Apple Silicon). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no se garantiza su uso en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo no publica parametros, contexto ni comparaciones con alternativas, por lo que no es posible establecer una comparativa rigurosa con otros modelos de razonamiento de su categoria.

## Limitaciones y advertencias

- Todos los benchmarks estan marcados como no verificados (`verified: false`) y se evaluaron sobre muestras pequenas (150 preguntas, 30 en GSM8K), lo que limita la fiabilidad estadistica de las cifras.
- El rendimiento en tareas de razonamiento avanzado es bajo segun los propios datos del autor: 39,3 % en BBH Logical Deduction y 32,7 % en GPQA Diamond.
- TruthfulQA MC1 en 51,3 % indica que la resistencia a alucinaciones no es alta pese al enfoque declarado.
- Solo soporta ingles; no hay capacidades multilingues.
- No se especifican arquitectura, parametros ni longitud de contexto, lo que dificulta evaluar su encaje en produccion.
- El formato MLX restringe el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors documentados para otros entornos.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de datos de entrenamiento y de evaluaciones independientes desaconseja su uso en produccion sin validacion propia.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin comunidad ni soporte documentado.
- La model card emplea terminologia de marketing ("EXTREME GENERAL INTELLIGENCE", "posh intellectual eloquence") que no esta respaldada por evaluaciones externas.

## Enlaces

- Hugging Face: https://huggingface.co/vsan/EGI-Core
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
