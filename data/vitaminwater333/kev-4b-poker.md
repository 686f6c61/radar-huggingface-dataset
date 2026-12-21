# vitaminwater333/kev-4b-poker

## Resumen

kev-4b-poker es un modelo de decision para No-Limit Texas Hold'em desarrollado por el usuario vitaminwater333. No es un modelo generativo de texto: es un adaptador LoRA (r=16) con una cabeza de prediccion de tipo pointer montado sobre Qwen/Qwen3.5-4B-Base, entrenado a partir del modelo Kev-4B de Jared Palmer. Dado un "spot" de juego (posicion, cartas, board, accion previa, bote y stack efectivo) y una lista de opciones legales, devuelve una distribucion de probabilidad sobre cada opcion en un solo forward pass.

El modelo cubre principalmente cash games 6-max (stacks efectivos de 5 a 100 bb) y juego short-stack 3-handed y heads-up. Su relevancia radica en que consigue precisiones de coincidencia exacta con el solver o con las charts de referencia muy altas (98,2% en push/fold 6-max bajo 15 bb, 92,7% en PokerBench pre-flop y 86,7% en post-flop) con un modelo de 4B de parametros, superando en pre-flop al Llama-3-8B afinado del paper de PokerBench (80,1%) y quedando cerca en post-flop (76,5% frente a 86,7%). El repositorio ocupa 0,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-4B-Base) con adaptador LoRA r=16 sobre todas las capas lineales y cabeza pointer |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA y la cabeza anaden un numero no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors para el adaptador; head.pt (pickle de PyTorch) para la cabeza pointer |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se construye como un adaptador LoRA con rango 16 aplicado a todas las capas lineales, mas una cabeza pointer que proyecta las representaciones hacia las opciones legales del spot. El entrenamiento se realizo en etapas secuenciales partiendo de Kev-4B (Jared Palmer): primero 550.000 spots de PokerBench, despues charts short-stack 3-handed, luego una mezcla stack-aware, charts 6-max de raise/re-shove, charts especificos por asiento y finalmente spots post-flop de solver en short-stack (checkpoint interno kev4b-merged4). Los hiperparametros indicados son lr 2e-5, batch 8, bf16, una epoca por etapa.

La innovacion tecnica principal es el enfoque de clasificacion sobre opciones legales mediante una cabeza pointer: en lugar de generar texto con la accion, el modelo puntua cada opcion disponible en una sola pasada, lo que garantiza que nunca produzca una accion ilegal y permite obtener probabilidades calibradas por opcion. El prompt incluye el stack efectivo (stack-aware prompt), lo que explica la mejora respecto a checkpoints previos que usaban el prompt original de PokerBench.

## Capacidades

- Prediccion de accion game-theory-optimal en spots de No-Limit Texas Hold'em, devolviendo probabilidad por cada opcion legal en un unico forward pass.
- Cobertura de pre-flop y post-flop en cash games 6-max con stacks efectivos de aproximadamente 5 a 100 bb.
- Cobertura de short-stack en 3-handed y heads-up (formato winner takes all, sin antes).
- Soporte de spots con stacks mixtos de 15 a 350 bb en juego simulado (sin test de precision por encima de 100 bb).
- Garantia de legalidad de acciones: al puntuar solo las opciones proporcionadas, no puede emitir movimientos ilegales.
- No genera texto libre ni juega manos completas por si mismo; requiere un motor de juego que construya cada spot.
- No entrenado para full ring (9-10 jugadores), torneos con antes, Limit Hold'em ni Omaha.
- Idioma: ingles unicamente.

## Casos de uso

- Asistente de entrenamiento para jugadores de cash 6-max: el modelo evalua spots concretos (posicion, cartas, board, accion previa, bote y stack) y devuelve la accion recomendada con su probabilidad, util para comparar la decision del jugador con la referencia GTO en rangos de 5 a 100 bb.
- Analisis de manos post-sesion: integrado en un motor de juego que reconstruya cada spot de una mano registrada, permite revisar las decisiones pre-flop y post-flop y detectar desviaciones respecto al solver.
- Estudio de estrategia short-stack (Spin & Go, heads-up): el modelo cubre charts 3-handed y heads-up con 97,0% de coincidencia exacta, adecuado para generar material de estudio y quizzes de push/fold.
- Bot de simulacion para investigacion: al devolver probabilidades por opcion, puede muestrearse a distintas temperaturas para generar oponentes de fuerza controlada en experimentos de auto-juego, como los propios tests del autor con temperaturas 1,5 y 2,0.
- Evaluacion comparativa de modelos de poker: sirve como referencia open source para medir la calidad de otros modelos de decision en PokerBench pre-flop y post-flop con prompt stack-aware.
- Herramienta de formacion para escuelas de poker: puede alimentar ejercicios interactivos donde el alumno elige accion y el modelo muestra la distribucion de probabilidad GTO sobre las opciones legales.
- Integracion en pipelines de analisis de datos de manos: con un motor que parsee historiales, el modelo puede etiquetar decisiones y agregar metricas de desviacion por posicion y profundidad de stack.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). La metrica es coincidencia exacta: la opcion top del modelo coincide con la eleccion del solver o de la chart.

| Test | Kev-4B (inicio) | kev-4b-poker | kev-4b-pokerbench |
|---|---|---|---|
| 6-max pre-flop push/fold, menos de 15 bb (2.000 spots) | - | 98,2% | 77,0% |
| Short-stack pre-flop, 3-handed y heads-up (2.000 spots) | - | 97,0% | 63,3% |
| 6-max raise/re-shove/fold, 12-40 bb (2.000 spots) | - | 97,2% | 82,2% |
| PokerBench pre-flop (1.000 spots) | 45,8% | 92,7% | 91,7% |
| PokerBench post-flop (10.000 spots) | 44,4% | 86,7% | 88,1% |

Como referencia, el Llama-3-8B afinado del paper de PokerBench obtiene 80,1% en pre-flop y 76,5% en post-flop. Las filas de PokerBench de kev-4b-poker usan un prompt que declara el stack efectivo (100 bb), mientras que las filas de Kev-4B y kev-4b-pokerbench usan el prompt original de PokerBench.

Juego simulado (6-max duplicado, cada reparto repetido seis veces para que el modelo ocupe cada asiento; oponentes son modelos Kev-4B muestreados a temperatura 1,5 y 2,0, con aproximadamente 79% y 74% de acuerdo con el solver, mas un bot tight-aggressive basado en reglas):

| Stacks | Manos | Win rate |
|---|---|---|
| 100 bb en todos los asientos | 9.000 | +6,8 ± 7,1 bb/100 |
| Mixtos 15-350 bb por asiento | 8.952 | +12,7 ± 5,1 bb/100 |

El margen indicado es un error estandar; otros checkpoints del mismo proyecto quedan dentro de esas barras de error.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un adaptador LoRA sobre un modelo base de 4B, la inferencia requiere cargar el modelo base Qwen/Qwen3.5-4B-Base completo; en bf16 serian aproximadamente 8 GB de pesos mas overhead de activaciones y KV cache, y en cuantizacion de 8 o 4 bits podria reducirse a rangos de 4-6 GB, aunque el autor no publica cifras ni versiones cuantizadas.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, cabe en GPUs consumer con 8-12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano de 4B del modelo base, aunque no hay confirmacion oficial ni cuantizaciones publicadas.
- Opciones de despliegue: el autor proporciona una ruta de inferencia via `kev.predictors.LocalPredictor` del repositorio github.com/jaredpalmer/kev (con `uv sync`), apuntando al repo de Hugging Face o a una carpeta local. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo resuelve cada spot en un unico forward pass, lo que sugiere baja latencia por decision, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PokerBench pre-flop | PokerBench post-flop | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kev-4b-poker | Base 4B + LoRA r=16 | No disponible | 92,7% | 86,7% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Llama-3-8B afinado (paper PokerBench) | 8B | No disponible en la informacion | 80,1% | 76,5% | Licencia Llama 3 | No disponible en la informacion |
| kev-4b-pokerbench | Base 4B + LoRA | No disponible | 91,7% | 88,1% | No disponible en la informacion | Hugging Face |
| Kev-4B (inicio) | 4B | No disponible | 45,8% | 44,4% | No disponible en la informacion | Hugging Face (jaredpalmer/kev-4b) |

Nota: kev-4b-poker supera a kev-4b-pokerbench en pre-flop (92,7% frente a 91,7%) y en las charts de push/fold y short-stack, mientras que kev-4b-pokerbench es ligeramente superior en post-flop (88,1% frente a 86,7%). Frente al Llama-3-8B del paper de PokerBench, kev-4b-poker mejora en pre-flop y post-flop con la mitad de parametros base.

## Limitaciones y advertencias

- No es un modelo de texto: no genera lenguaje ni juega manos completas; necesita un motor de juego externo que construya cada spot y las opciones legales.
- Cobertura limitada: no entrenado para full ring (9-10 jugadores), torneos con antes, Limit Hold'em ni Omaha.
- Sin test de precision por encima de 100 bb de stack efectivo; el rendimiento en stacks mixtos de 15-350 bb solo se evaluo en juego simulado.
- Solo ingles: los prompts y formatos de spot estan en ingles.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; las cifras de push/fold y short-stack provienen de datasets propios, no de un benchmark publico independiente.
- El juego simulado muestra intervalos de confianza amplios (+6,8 ± 7,1 bb/100 a 100 bb), por lo que la ventaja frente a los oponentes no es concluyente estadisticamente en ese escenario.
- `head.pt` es un pickle de PyTorch: debe cargarse con una version reciente de PyTorch (con `weights_only=True` por defecto) y solo desde fuentes de confianza.
- Licencia Apache 2.0 en el repositorio del adaptador; conviene verificar las condiciones de la licencia del modelo base Qwen/Qwen3.5-4B-Base antes de uso comercial.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de decisiones suboptimas fuera de la distribucion de spots de entrenamiento (por ejemplo, formatos no cubiertos o prompts mal formados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitaminwater333/kev-4b-poker
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo Kev-4B de Jared Palmer: https://huggingface.co/jaredpalmer/kev-4b
- Repositorio de codigo del proyecto: https://github.com/vitaminwater333/kev-4b-poker
- Repositorio del framework Kev: https://github.com/jaredpalmer/kev
- Dataset PokerBench: https://huggingface.co/datasets/RZ412/PokerBench
