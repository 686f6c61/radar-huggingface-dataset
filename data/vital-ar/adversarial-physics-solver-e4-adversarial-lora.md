# vital-ar/adversarial-physics-solver-e4-adversarial-lora

## Resumen

E4a Solver LoRA es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base CohereLabs/tiny-aya-global, un transformer denso de 3,35B parametros en FP16. Lo desarrolla el usuario vital-ar dentro del proyecto Adversarial Physics Solver–Verifier (Track 1: Data-Scarce University Physics), un marco de trabajo que empareja un Solver con un Verifier para resolver problemas de fisica universitaria en contextos de escasez de datos. El adaptador esta disenado para resolver problemas de fisica en el turno 0 y para revisar derivaciones cuando recibe directivas autocontenidas de tipo challenge procedentes del Verifier E4b, sin repetir errores previos.

El modelo aborda un problema concreto: la resolucion multi-turno de problemas de fisica con pistas correctivas, en dominios como electromagnetismo, mecanica, fisica moderna, optica, relatividad y termodinamica. Se entrena con 1444 ejemplos que incluyen 763 turnos 0, 340 turnos 1 con una pista y 341 turnos 2 con dos pistas, mayoritariamente de literatura curada (1418) y en menor medida de PhysGym (26). La relevancia actual es metodologica: documenta de forma transparente un caso de fallo (0% de acierto en los splits limpios) y sirve como referencia para investigadores que trabajan en evaluacion adversarial y verificacion de razonamiento fisico.

El adaptador se publica bajo licencia CC-BY-NC-4.0 y solo admite ingles segun la model card. El repositorio ocupa 0,1 GB y acumula 47 descargas en el momento de la consulta. El checkpoint seleccionado es el final, con una perdida de entrenamiento de 0,4349 tras 364 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base CohereLabs/tiny-aya-global) con adaptador LoRA |
| Parametros totales | 3,35B (modelo base en FP16); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de transformers) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CohereLabs/tiny-aya-global, un transformer denso de 3,35B parametros en FP16. El entrenamiento usa LoRA con rango 16 y alpha 32, con `completion_only_loss=true`, semilla 42 y 364 pasos. La configuracion reportada en la model card incluye una tasa de aprendizaje de 0,0002, entre 4 y 10 epocas segun la version, y una perdida final de entrenamiento de 0,4349. El framework empleado es AlignTune 0.1.32, con utilidades de CuratorKIT y AuditKIT para filtrado y auditoria de datos.

Los datos de entrenamiento provienen del dataset vital-ar/physics-solver-e4-adversarial, con 1444 ejemplos filtrados por separacion estricta (MiniLM < 0,80) frente a los splits limpios de validacion y test. La composicion por turnos es 763 de turno 0, 340 de turno 1 y 341 de turno 2. Por dominio: mecanica 770, electromagnetismo 300, fisica moderna 128, relatividad 108, optica 72 y termodinamica 66. La generacion y filtrado de datos se hizo exclusivamente con CohereForAI/aya-expanse-8b, mientras que el entrenamiento y la recoleccion de fallos usaron tiny-aya-global. El adaptador extiende las derivaciones de turno 0 de la version E3 con intentos validos cosechados de tiny-aya-global, soluciones alternativas de aya-expanse-8b y trayectorias correctivas de turnos 1 y 2.

## Capacidades

- Generacion de texto y razonamiento paso a paso en problemas de fisica universitaria, con instruccion explicita de gobernar ecuaciones, sustituciones algebraicas y unidades SI.
- Resolucion multi-turno condicionada por pistas: acepta directivas challenge autocontenidas del Verifier y revisa la derivacion sin repetir errores previos.
- Cobertura de seis dominios fisicos: mecanica, electromagnetismo, fisica moderna, relatividad, optica y termodinamica.
- Formato de respuesta estructurado con linea final prefijada por ANSWER:.
- Capacidad de correccion iterativa en turnos 1 y 2 a partir de pistas correctivas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al bucle Solver–Verifier del proyecto.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en evaluacion adversarial de razonamiento fisico: el adaptador sirve como Solver de referencia en experimentos que miden la capacidad de un Verifier para corregir derivaciones erroneas mediante pistas autocontenidas.
- Generacion de trayectorias sinteticas de fisica para aumentacion de datos: dado que produce derivaciones paso a paso en seis dominios, puede usarse para poblar datasets de entrenamiento, siempre que se filtre la calidad con un Verifier.
- Estudio de fallos y degeneracion en modelos pequenos: la model card documenta tasas de sentinel y degeneracion del 63,16% y 36,84% en validacion, lo que convierte al modelo en un caso de analisis de modos de fallo.
- Reproduccion de experimentos del proyecto Adversarial Physics Solver–Verifier: util para replicar las tablas del repositorio GitHub y comparar configuraciones de entrenamiento.
- Prototipado de pipelines Solver–Verifier en entornos academicos con presupuesto de computo limitado: el modelo base de 3,35B permite iterar en una sola GPU consumer.
- Docencia e investigacion sobre alineacion y SFT: el adaptador ilustra el efecto de hiperparametros y composicion de datos en tareas de razonamiento con escasez de datos.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a los splits limpios (separacion coseno < 0,80) y muestran un rendimiento nulo en acierto global:

| Split limpio | Acierto global | Acierto textbook | Sentinel % | Degenerado % | SHA-256 AuditKIT |
|---|---|---|---|---|---|
| validation (n=38) | 0,00% (0/38) | N/A (solo PhysGym) | 63,16% | 36,84% | ae55f7a7347cf5f7 |
| test (n=37) | 0,00% (0/37) | N/A (solo PhysGym) | 59,46% | 40,54% | fc8d4ca448a6440c |

El conjunto duro de evaluacion YimengChen/PhysGym (38 problemas) se mantiene en 0/38 en todas las ejecuciones. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB para el modelo base en FP16 (3,35B parametros); el adaptador LoRA anade una cantidad marginal.
- Con cuantizacion a 4 bits, la VRAM puede reducirse a unos 2-3 GB, aunque la model card no documenta cuantizaciones probadas.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en FP16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con PEFT (documentado en la model card), vLLM con soporte LoRA, TGI y llama.cpp tras conversion a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vital-ar/adversarial-physics-solver-e4-adversarial-lora | 3,35B + LoRA r=16 | no disponible | SFT multi-turno con pistas para fisica | CC-BY-NC-4.0 | Hugging Face |
| CohereLabs/tiny-aya-global (base) | 3,35B | no disponible | Modelo generalista multilingue | no disponible en la informacion | Hugging Face |
| CohereForAI/aya-expanse-8b | 8B | no disponible | Modelo generalista usado para generacion de datos | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros y enfoque.

## Limitaciones y advertencias

- Rendimiento nulo en los splits limpios: 0,00% de acierto global en validacion (0/38) y test (0/37), y 0/38 en PhysGym.
- Alta tasa de respuestas degeneradas (36,84% en validacion, 40,54% en test) y de sentinel (63,16% y 59,46% respectivamente), lo que indica inestabilidad en la generacion.
- Riesgo elevado de alucinacion en derivaciones fisicas, dado que el modelo no supera ninguna evaluacion limpia.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de idioma: solo ingles segun la model card, a pesar de que el modelo base tiny-aya-global es multilingue.
- Restriccion de licencia: CC-BY-NC-4.0 prohibe el uso comercial.
- No apto para produccion en tareas de fisica sin un Verifier externo y validacion humana.
- El adaptador depende del modelo base CohereLabs/tiny-aya-global; cambios en el base pueden alterar el comportamiento.
- La model card no documenta cuantizaciones probadas ni latencias, lo que limita la planificacion de despliegue.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/vital-ar/adversarial-physics-solver-e4-adversarial-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e4-adversarial
- Dataset PhysGym: https://huggingface.co/YimengChen/PhysGym
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Coleccion de modelos: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
