# Saucee/saphire-v3

## Resumen

Saphire V3 es un proyecto de investigacion abierto del autor Saucee, presentado como el tercer modelo de la saga Saphire. A diferencia de Saphire V1/V2, que se hospedaban dentro del repositorio `Saucee/saphire-2.6b` sobre el modelo donante LiquidAI/LFM2.5-2.6B, V3 se concibe como un build independiente con pesos propios, repositorio propio y un sistema de evaluacion ciego propio (devband-v3 con 920 items y panel-v3 sellado con 1.540 items).

El estado declarado del repositorio es "foundations phase" a fecha de 2026-12-20: se han completado 20 agentes de investigacion independientes y existen documentos de diseno (charter, foundations, presupuesto, diez memorandos de ideacion y diez memorandos de investigacion de segunda ola con sondas en CPU), pero **no hay pesos publicados todavia**. El modelo se plantea como un small language model experimental sobre la linea del donante LFM2.5-2.6B, salvo que una puerta de rebase indique lo contrario.

La relevancia de V3 es fundamentalmente metodologica: propone un diseno con interfaz de bucle (supervision intermedia de profundidad), topologia con giro de Mobius, geometria de gradiente PassAdam, recompensas de proceso definidas por verificador, un "organo" de autoverificacion y puertas de avance pre-registradas con numeros honestos. Es, por tanto, un objeto de estudio para investigadores de arquitecturas recurrentes/looped y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformers) y topologia con giro de Mobius; linea donante LFM2.5-2.6B (sujeta a puerta de rebase) |
| Parametros totales | no disponible (no hay pesos publicados; se menciona el donante LFM2.5-2.6B como referencia) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | no disponible (la model card no declara licencia) |
| Formato de pesos | no disponible (los pesos aun no se han publicado) |

## Arquitectura y entrenamiento

V3 se describe como un small language model basado en "looped transformers", es decir, transformers con iteraciones repetidas de un mismo bloque en lugar de una pila estrictamente secuencial. La propuesta anade una "interfaz de bucle" con supervision intermedia de profundidad, una topologia con giro de Mobius y una geometria de gradiente denominada PassAdam. El entrenamiento previsto incorpora recompensas de proceso definidas por un verificador, un organo de autoverificacion y una fase de evaluacion ciega con conjuntos devband-v3 (920 items) y panel-v3 sellado (1.540 items).

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Los documentos de investigacion citados (R1-R10) cubren ciencia de bucles, objetivo de topologia, recompensas de proceso con verificador, cirugia de interpretabilidad, ciencia de evaluacion, generadores de self-play, bucles de serving, habilidades en espacio de pesos, calendario de escalado y escaneo de frontera, pero su contenido tecnico detallado no esta incluido en la informacion disponible.

## Capacidades

- Generacion de texto: no verificable, no hay pesos ni pipeline declarado.
- Razonamiento y matematicas: el diseno menciona supervision intermedia de profundidad y recompensas de proceso, pero no hay resultados que confirmen capacidades.
- Codigo: no disponible.
- Vision y audio: no disponible; la model card no menciona modalidades adicionales.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: el diseno contempla un organo de autoverificacion y bucles iterativos, pero no hay evidencia empirica publicada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales: modo de bucle iterativo por diseno y topologia con giro de Mobius; sin resultados publicados.

## Casos de uso

- Investigacion academica sobre transformers con bucle: V3 sirve como caso de estudio reproducible para analizar si la iteracion de bloques con supervision intermedia de profundidad mejora la eficiencia por parametro frente a transformers apilados convencionales.
- Estudio de topologias no triviales: la propuesta de giro de Mobius permite experimentar con conexiones cruzadas entre capas y medir su efecto sobre el flujo de gradiente y la estabilidad del entrenamiento.
- Analisis de optimizadores alternativos: PassAdam se puede comparar frente a AdamW en un mismo presupuesto de computo usando los memorandos y sondas publicados.
- Recompensas de proceso con verificador: el diseno de verifier-defined process rewards es aplicable a pipelines de RL para tareas con verificacion automatica (matematicas, codigo, puzzles), y V3 documenta su integracion.
- Evaluacion ciega y metodologia de benchmarks: los conjuntos devband-v3 (920 items) y panel-v3 (1.540 items) con puertas pre-registradas sirven como plantilla para disenar evaluaciones sin fuga de datos.
- Reproduccion de la linea donante LFM2.5-2.6B: el repositorio permite rastrear como un small model de ~2,6 B se adapta a un esquema de bucle, util para equipos que quieran partir de un donante ya entrenado.
- Formacion de investigadores: los diez memorandos de ideacion y los diez de investigacion constituyen material didactico sobre diseno de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio se encuentra en fase de fundamentos y no contiene pesos ni evaluaciones ejecutadas; los conjuntos devband-v3 y panel-v3 estan definidos pero sin resultados publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no haber pesos ni tamano final confirmado, no se puede calcular. Como referencia, el donante LFM2.5-2.6B implicaria del orden de 5-6 GB en FP16 y 2-3 GB en cuantizacion de 4 bits, pero V3 podria diferir.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no verificable; dependeria del tamano final, que no esta publicado.
- Opciones de despliegue: no disponibles; no hay pesos en safetensors, GGUF ni ningun otro formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saphire V3 | no disponible (donante LFM2.5-2.6B) | no disponible | sin resultados | no disponible | solo documentacion, sin pesos |
| Saphire V1/V2 (`Saucee/saphire-2.6b`) | ~2,6 B (donante LFM2.5-2.6B) | no disponible | no disponible | no disponible | pesos en Hugging Face |
| Ruby (`Saucee/ruby-1.5b`) | ~1,5 B | no disponible | no disponible | no disponible | pesos en Hugging Face |
| LiquidAI LFM2.5-2.6B (donante) | ~2,6 B | no disponible | no disponible | no disponible | pesos en Hugging Face |

La comparativa se limita a la linea del propio autor y al donante; no se dispone de datos de rendimiento ni de contexto para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No existen pesos publicados: el repositorio solo contiene documentacion de diseno y memorandos de investigacion; no es utilizable para inferencia.
- Estado "research-in-progress": el propio autor lo etiqueta como fase de fundamentos, con puertas de avance pre-registradas que pueden no superarse.
- Licencia no declarada: no se especifican terminos de uso, por lo que no se puede asumir uso comercial permitido.
- Idiomas no declarados: no hay garantia de soporte multilingue ni de espanol.
- Arquitectura no validada: las propuestas de bucle, topologia de Mobius, PassAdam y recompensas de proceso son disenos, no resultados empiricos.
- Riesgo de alucinacion y sesgos: no evaluables sin pesos ni evaluaciones publicadas.
- Posible dependencia del donante: el propio texto condiciona el diseno a una "rebase gate" sobre LFM2.5-2.6B, lo que introduce incertidumbre sobre el tamano y la arquitectura finales.
- Fecha de creacion futura (2026-12-20) y cero descargas: el proyecto es muy reciente y sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face de Saphire V3: https://huggingface.co/Saucee/saphire-v3
- Saphire V1/V2 (donde se alojan V1/v0.1 y V2): https://huggingface.co/Saucee/saphire-2.6b
- Dataset del programa: https://huggingface.co/datasets/Saucee/saphire-curriculum
- Modelo previo Ruby: https://huggingface.co/Saucee/ruby-1.5b
- Documentos citados en el repositorio (no enlazados de forma individual): `docs/CHARTER.md`, `docs/FOUNDATIONS.md`, `docs/TLDR_COMBINED_RESEARCH.md`, `docs/BUDGET.md`, `docs/proposals/V3-01…10.md`, `docs/research/R1…R10.md`
