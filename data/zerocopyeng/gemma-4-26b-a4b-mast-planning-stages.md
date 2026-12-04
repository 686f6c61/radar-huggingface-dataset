# zerocopyeng/gemma-4-26b-a4b-mast-planning-stages

## Resumen

Este repositorio contiene una coleccion de adaptadores LoRA (PEFT) entrenados sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer Mixture-of-Experts de Google con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. Los adaptadores estan especializados en planificacion de emplazamientos de estaciones base de telefonia movil (mast planning) y se desarrollaron para la competicion White Circle Halo, pista `ft-gemma`, bajo la direccion del equipo de @RaulMalik.

El modelo resuelve un problema de optimizacion combinatoria con restricciones: dado un escenario de red (terreno, demanda, normas del cliente), producir un plan de desplazamiento de antenas que maximice una funcion de puntuacion normalizada. Los adaptadores se entrenaron combinando supervisado sobre datos generados por un profesor (16.000 y 40.000 filas) con refinamiento por GRPO (Group Relative Policy Optimization) en pasos cortos, y se evaluan con una metrica propia donde 0 corresponde a un plan aleatorio y 1 a la busqueda de referencia del autor.

La relevancia de esta ficha es doble: por un lado documenta una receta reproducible de ajuste fino con LoRA y GRPO para un dominio vertical de telecomunicaciones; por otro, sirve como referencia de como estructurar experimentos ablativos (rutas de entrenamiento, numero de pasos, presencia o ausencia de verificacion de restricciones) sobre un modelo base MoE de gran tamano. El repositorio pesa 0,7 GB y no contiene los pesos fusionados, solo los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Gemma 4 26B-A4B); adaptadores LoRA sobre proyecciones de atencion |
| Parametros totales | 26B (modelo base); adaptadores LoRA de rango 64 (tamano no disponible en detalle) |
| Parametros activos | ~4B (modelo base, segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Gemma 4 con 26B parametros totales y ~4B activos. Sobre el se aplican adaptadores LoRA de rango 64 unicamente en las proyecciones de atencion del modelo de lenguaje, entrenados con la herramienta Halo 1.3.0 en modo "reasoning off". El entrenamiento sigue dos rutas: `route1` parte de 16.000 filas de profesor y 733 pasos de SFT, seguida de dos fases de GRPO (24 y 36 pasos); `route2` parte de 40.000 filas y 1.292 pasos de SFT, seguida de 36 pasos de GRPO. Existe ademas una rama `restrictions` que compara GRPO con y sin verificacion de las reglas del cliente, y un experimento `from-base/grpo-200` que aplica 200 pasos de GRPO directamente sobre el modelo base sin SFT previo.

La innovacion metodologica es la combinacion de SFT con datos de profesor y GRPO de pocos pasos para tareas de planificacion con recompensa verificable, ademas de la fusion secuencial de adaptadores (`merge_peft_adapters.py --streaming`) o su combinacion en un unico adaptador (`ranplan.combine_adapters`). La evaluacion usa 600 episodios (200 escenarios x 3), temperatura 1.0, seis ejecuciones de simulador y restricciones aplicadas.

## Capacidades

- Planificacion de emplazamientos de estaciones base de telefonia movil con restricciones del cliente.
- Razonamiento multi-paso orientado a optimizacion combinatoria (el plan se construye por etapas).
- Tool use / function calling, segun la etiqueta `tool-use` del repositorio.
- Ajuste fino eficiente en parametros: los adaptadores son pequenos y se pueden fusionar o combinar.
- Reproducibilidad de experimentos: cada carpeta corresponde a una ejecucion concreta con su puntuacion.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Planificacion de redes moviles: dado un escenario con terreno y demanda, generar un plan de emplazamiento de antenas que maximice cobertura y cumplimiento normativo; el adaptador `route1/3-grpo-36` alcanza 0,831 en held-out.
- Evaluacion de politicas de cumplimiento: usar la rama `restrictions` para comparar el efecto de verificar las reglas del cliente durante el entrenamiento (0,803 con verificacion frente a 0,793 sin ella).
- Generacion de datos sinteticos de planificacion: el adaptador SFT (`route1/1-sft`) sirve como profesor para generar planes candidatos en nuevos escenarios.
- Investigacion en RLHF/GRPO: el repositorio documenta pasos, filas y puntuaciones, lo que permite reproducir y extender la receta sobre otros dominios verticales.
- Integracion en pipelines de simulacion: los adaptadores se pueden cargar con PEFT sobre el modelo base y consultar mediante tool calling dentro de un bucle de optimizacion.
- Benchmarking interno de modelos MoE: comparar el rendimiento de Gemma 4 26B-A4B con y sin ajuste en una tarea de planificacion con recompensa verificable.

## Benchmarks y rendimiento

Puntuacion normalizada de plan (0 = plan aleatorio, 1 = busqueda de referencia), evaluada en 600 episodios:

| Carpeta | Ejecucion | Held-out | Sitios nuevos |
|---|---|---|---|
| `route1/1-sft` | SFT, 16.000 filas, 733 pasos | 0,755 | 0,743 |
| `route1/2-grpo-24` | GRPO, 24 pasos | 0,813 | 0,792 |
| `route1/3-grpo-36` | GRPO, 36 pasos | 0,831 | 0,819 |
| `route2/1-sft` | SFT, 40.000 filas, 1.292 pasos | 0,806 | 0,777 |
| `route2/2-grpo-36` | GRPO, 36 pasos | 0,831 | 0,810 |
| `restrictions/whitecircle-24` | GRPO con verificacion | 0,803 | 0,784 |
| `restrictions/unchecked-24` | GRPO sin verificacion | 0,793 | 0,788 |
| `from-base/grpo-200` | GRPO, 200 pasos desde base | 0,700 | 0,717 |
| Modelo base (referencia) | sin ajuste | 0,582 | 0,576 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Gemma 4 26B-A4B y de su cuantizacion.
- GPU recomendadas: no disponible; por el tamano del modelo base se requeririan GPUs de datacenter (A100, H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible; el modelo base de 26B probablemente no cabe en una unica GPU de consumo sin cuantizacion agresiva.
- Opciones de despliegue: PEFT para cargar adaptadores; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B + adaptadores (este repo) | 26B totales / ~4B activos | no disponible | 0,831 held-out (mejor adaptador) | apache-2.0 | Hugging Face |
| Gemma 4 26B-A4B base | 26B totales / ~4B activos | no disponible | 0,582 held-out | licencia Gemma 4 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks publicos comparables con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los adaptadores estan especializados en un unico dominio (planificacion de emplazamientos de telefonia movil) y no se ha evaluado su comportamiento fuera de el.
- Un adaptador entrenado sobre un modelo fusionado solo se aplica a ese modelo fusionado, no al base; hay que respetar el orden de fusion documentado.
- El repositorio no contiene los pesos fusionados ni el modelo base, solo los adaptadores LoRA; el uso requiere descargar Gemma 4 26B-A4B-it por separado.
- La licencia apache-2.0 del adaptador convive con la licencia de Gemma 4 enlazada; conviene revisar las condiciones de uso comercial del modelo base.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- Las puntuaciones dependen de un simulador y de una metrica propios del autor; no son directamente comparables con benchmarks publicos como MMLU o HumanEval.
- No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-stages
- Modelo reportado: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de codigo: https://github.com/RaulMalik/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
