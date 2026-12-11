# zerocopyeng/gemma-4-26b-a4b-mast-planning-sft

## Resumen

Gemma 4 26B-A4B mast planning SFT es un ajuste fino supervisado del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario zerocopyeng para la competicion White Circle Halo (pista `ft-gemma`). El modelo esta especializado en la planificacion de estaciones base 5G (mast planning) sobre un campus universitario modelado mediante ray tracing: recibe un briefing de planificacion, prueba distintas disposiciones de antenas invocando una herramienta `simulate` (hasta seis ejecuciones) y entrega una propuesta final mediante una herramienta `submit`.

Se trata de un modelo intermedio dentro de un pipeline de entrenamiento mas amplio: fusiona el adaptador LoRA de la etapa supervisada (SFT) sobre el modelo base, y sirve como punto de partida para una etapa posterior de GRPO. No es, por tanto, la version final que reporta el autor, sino el checkpoint previo al refuerzo.

La relevancia practica es doble: por un lado demuestra el uso de modelos Gemma 4 con tool calling para tareas de optimizacion de infraestructura de telecomunicaciones; por otro, ilustra un flujo de ajuste con datos sinteticos generados por un profesor (teacher episodes) y evaluacion con metricas normalizadas de calidad de plan. El modelo tiene 25.805.936.206 parametros totales y un repositorio de 51,6 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4, multimodal image-text-to-text) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el nombre A4B sugiere ~4B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un modelo multimodal de Google orientado a image-text-to-text con soporte de tool calling y modo de razonamiento. Sobre esa base se entreno un adaptador LoRA de rango 64 aplicado a las proyecciones de atencion, durante una epoca (733 pasos) sobre las 16.000 filas del dataset `zerocopyeng/mast-planning-teacher-episodes`, con el razonamiento desactivado. Posteriormente, el adaptador se fusiono en el modelo base en la revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` mediante la herramienta `merge_peft_adapters.py --streaming` del repositorio Halo.

Los datos de entrenamiento son episodios generados por un profesor (teacher episodes), lo que implica un esquema de destilacion de comportamiento: el modelo aprende a reproducir planes de alta calidad sin que el dataset incluya ejemplos de restricciones violadas. Esta es la causa, segun el autor, de que el modelo herede un sesgo hacia violar restricciones de cliente con mayor frecuencia que el modelo base. La etapa de GRPO posterior esta disenada precisamente para corregir ese comportamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text), heredado del modelo base Gemma 4.
- Tool calling: invoca las herramientas `simulate` (hasta seis ejecuciones por episodio) y `submit` para entregar la propuesta de planificacion.
- Razonamiento multi-paso orientado a agentes: lee un briefing, experimenta con disposiciones de antenas y selecciona una propuesta final.
- Planificacion de infraestructura 5G sobre un campus modelado con ray tracing.
- Soporte de modo de razonamiento configurable (el modelo se evalua y se recomienda usar con reasoning off).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de redes 5G en entornos controlados: el modelo recibe un briefing de cobertura y devuelve una disposicion de estaciones base validada con el simulador, adecuado para prototipado de herramientas de diseno de red.
- Evaluacion de agentes con tool calling: sirve como banco de pruebas para medir la calidad de decisiones multi-paso con un simulador como entorno, gracias a su integracion con las herramientas `simulate` y `submit`.
- Generacion de datos sinteticos de planificacion: al estar entrenado sobre teacher episodes, puede emplearse para producir borradores de planes que luego se filtran o corrigen con un evaluador.
- Investigacion en ajuste fino con LoRA y fusion de adaptadores: el checkpoint documenta un flujo reproducible de SFT, merge y evaluacion estandarizada.
- Punto de partida para RL: como modelo intermedio antes de GRPO, es util para estudiar como evoluciona el comportamiento de un agente al pasar de supervision a refuerzo.
- Docencia y demostraciones de telecomunicaciones: permite ilustrar el ciclo briefing-simulacion-propuesta en un campus virtual con ray tracing.
- Integracion en pipelines de evaluacion automatizada: el comando de evaluacion y las herramientas estan en el repositorio de la competicion, lo que facilita reproducir las metricas reportadas.

## Benchmarks y rendimiento

Puntuacion normalizada del plan (0 = plan aleatorio, 1 = busqueda de referencia del autor). Cada cifra corresponde a una evaluacion de 600 episodios (200 escenarios, 3 episodios cada uno), con razonamiento desactivado, temperatura 1.0, seis ejecuciones del simulador y restricciones aplicadas.

| Modelo | Held-out | Sitios nuevos | Rompe una restriccion |
|---|---|---|---|
| `google/gemma-4-26B-A4B-it` | 0.582 ± 0.014 | 0.576 ± 0.014 | 2,5% / 2,2% |
| Este modelo | 0.755 ± 0.009 | 0.743 ± 0.010 | 5,0% / 5,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 25,8B parametros en safetensors (repo de 51,6 GB), la inferencia en precision completa requiere varios aceleradores; las cifras concretas por cuantizacion no se detallan.
- GPU recomendadas: no disponibles. El autor recomienda servir el modelo con vLLM, lo que implica GPUs de datacenter (A100, H100 o equivalentes) para el tamano del modelo.
- Cabe en GPU de consumo: no disponible; no se confirma soporte en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: vLLM con los parsers de tool-call y razonamiento `gemma4` y la plantilla de chat `jinja-templates/gemma4/gemma4-reasoning-effort.jinja` del checkout de Halo. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SFT) | 25,8B | no disponible | 0,755 ± 0,009 | apache-2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` | 25,8B (base) | no disponible | 0,582 ± 0,014 | licencia Gemma 4 | Hugging Face |
| `zerocopyeng/gemma-4-26b-a4b-mast-planning` (tras GRPO) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y a la version posterior del mismo autor, que son las referencias presentes en la informacion. No se dispone de datos de otros modelos de la misma categoria para comparar.

## Limitaciones y advertencias

- Rompe restricciones de cliente aproximadamente el doble de veces que el modelo base (5,0% / 5,2% frente a 2,5% / 2,2%), porque el dataset supervisado no contiene ejemplos de violaciones y el modelo no aprende su coste. El autor indica que la etapa GRPO corrige la mayor parte de este comportamiento.
- Es un modelo intermedio: el autor reporta como modelo final `zerocopyeng/gemma-4-26b-a4b-mast-planning`, no este checkpoint.
- Entrenado con razonamiento desactivado; se recomienda usarlo del mismo modo. Su comportamiento con razonamiento activo no esta documentado.
- Especializado en un dominio muy concreto (planificacion de mastiles 5G en un campus con ray tracing); su rendimiento fuera de ese entorno no esta validado.
- Sesgos conocidos distintos del sesgo hacia violar restricciones: no disponibles.
- Riesgo de alucinacion en la propuesta de planes: no cuantificado en la informacion.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Licencia apache-2.0 con enlace a la licencia de Gemma 4 de Google: conviene revisar los terminos de uso comercial de dicha licencia antes de desplegarlo en produccion.
- No se han publicado resultados de benchmarks fuera de la metrica de planificacion descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo final tras GRPO: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Adaptadores por etapas: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-stages
- Dataset de teacher episodes: https://huggingface.co/datasets/zerocopyeng/mast-planning-teacher-episodes
- Repositorio de la competicion: https://github.com/RaulMalik/halo
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
