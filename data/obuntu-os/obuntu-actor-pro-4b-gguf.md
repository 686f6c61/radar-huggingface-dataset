# obuntu-os/obuntu-actor-pro-4b-GGUF

## Resumen

OSmund Actor Pro 4B (GRPO v7) es un modelo de vision-lenguaje de unos 3.900 millones de parametros derivado de `mPLUG/GUI-Owl-1.5-4B-Instruct` y publicado por obuntu-os (ahora OSmund) en formato GGUF. Su tarea concreta es el GUI grounding: dada una instruccion en lenguaje natural y una captura de pantalla, predice las coordenadas del elemento sobre el que hay que hacer clic. Es el "actor" que hay detras de OSmund Pilot, el agente de uso de escritorio del proyecto.

El modelo se distribuye ya cuantizado en `IQ4_XS` (2,17 GB) acompanado de un proyector visual en `q8_0` (454 MB), de modo que el repositorio completo ocupa 4,7 GB. Es un modelo solo en ingles, con el vocabulario podado a 97.344 tokens, y se ejecuta con `llama.cpp`/`llama-server` o con Ollama.

Su relevancia actual esta en el ajuste con GRPO: la version v7 mejora de forma estadisticamente significativa a la v1 en los cinco benchmarks evaluados (ScreenSpot-v2 pasa de 91,43 % a 93,24 % y OSWorld-G de 68,04 % a 71,37 %), con codigo, resultados completos y ejecuciones fallidas publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (base: mPLUG/GUI-Owl-1.5-4B-Instruct), con proyector visual separado |
| Parametros totales | 3.882.712.576 (~3,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion recomendada (`-c 4096`); longitud maxima de entrenamiento no disponible |
| Tipos de cuantizacion | IQ4_XS para los pesos del LLM (2,17 GB), q8_0 para el proyector visual (454 MB) |
| Idiomas soportados | Ingles unicamente (vocabulario podado a 97.344 tokens) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `mPLUG/GUI-Owl-1.5-4B-Instruct`, un VLM de ~3,9 B con encoder visual, proyector multimodal y un LLM base de 4B. La distribucion GGUF separa los pesos del LLM (`obuntu-actor-pro-IQ4_XS.gguf`) y el proyector visual (`obuntu-actor-pro-mmproj-q8_0.gguf`), que se cargan conjuntamente con `llama-server --mmproj`.

El entrenamiento consta de tres fases segun la model card: QLoRA SFT sobre GroundCUA, Jedi, OS-Atlas y crops sinteticos; a continuacion GRPO v1, v4 y v7. La fase v7 se construyo con 578 prompts (416 de una VM GNOME y 162 de GroundCUA) seleccionados porque la v4 solo los resolvia correctamente en parte de los intentos, lo que concentra el refuerzo en los casos dificiles. La version anterior, GRPO v1, sigue disponible bajo la etiqueta `grpo-v1`.

## Capacidades

- GUI grounding: localiza coordenadas de clic en capturas de pantalla a partir de instrucciones en ingles.
- Comprension de imagen-texto con pipeline `image-text-to-text`.
- Optimizado para un pipeline de 3 etapas con recorte y zoom (crop-zoom cascade), que es como se han medido todos los resultados publicados.
- Conversacional (tag `conversational`) y compatible con `--jinja` en `llama-server`.
- No se documentan capacidades de generacion de codigo, matematicas, tool calling ni razonamiento multi-paso.

## Casos de uso

- Automatizacion de agentes de escritorio: el modelo actua como "actor" que traduce una tarea (por ejemplo, "abre el fichero de configuracion") en una accion de clic sobre la pantalla, integrado en un bucle con un planificador como OSmund Pilot.
- RPA de bajo codigo: sustituye scripts de selectores fragiles en flujos sobre aplicaciones de escritorio o web, porque el grounding se apoya en la imagen y no en el DOM.
- Accesibilidad: convertir capturas de pantalla en coordenadas de destino para usuarios con dificultades motoras, eligiendo el elemento descrito por voz o texto.
- Testing de interfaces GUI: localizar el boton o campo indicado en cada build para generar pruebas end-to-end que se adaptan a cambios de layout.
- Automatizacion en entornos 4K: el modelo gana utilidad cuando se combina con la cascada crop-zoom, ya que sin ella pierde precision en pantallas de alta resolucion.
- Agentes de una sola funcion en local: se ejecuta en un portatil con GPU consumer gracias a los 2,17 GB de pesos IQ4_XS, lo que facilita desplegarlo sin infraestructura en nube.
- Anotacion de datasets de UI: generar candidatos de coordenadas para etiquetar grandes volumenes de capturas antes de validarlos manualmente.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en la misma sesion con la misma GPU (RTX 2000 Ada, 55-75 W), el mismo proyector y la misma cascada crop-zoom de 3 etapas. Valores p exactos de McNemar sobre elementos emparejados.

| Benchmark | n | GRPO v1 | GRPO v7 | Victorias / derrotas | p |
|---|---:|---:|---:|---:|---:|
| OSWorld-G | 510 | 68,04 % | **71,37 %** | 28 / 11 | 0,0095 |
| UI-Vision (basic, functional, spatial) | 900 | 32,56 % | **35,89 %** | 59 / 29 | 0,0018 |
| ScreenSpot-v2 | 1.272 | 91,43 % | **93,24 %** | 32 / 9 | 0,0004 |
| ScreenSpot-Pro | 1.581 | 63,50 % | **65,15 %** | 93 / 67 | 0,048 |
| GroundCUA, seis apps no vistas (split interno) | 741 | 63,43 % | **65,86 %** | 39 / 21 | 0,027 |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 2,6 GB para los pesos en GGUF (2,17 GB del LLM en IQ4_XS + 454 MB del proyector q8_0), mas el overhead de contexto de 4096 tokens, la imagen procesada con `--image-min-tokens 1024`, la cache KV y los buffers de `llama.cpp`.
- GPU recomendadas: el autor ha validado sobre una NVIDIA RTX 2000 Ada (55-75 W); el modelo cabe en cualquier GPU consumer con 6-8 GB de VRAM, como RTX 3060, 4060 Ti de 16 GB o 4090.
- Cabe en consumer GPU: si, con `-ngl 99` (todas las capas en GPU).
- Opciones de despliegue: envio oficial con `llama-server -m obuntu-actor-pro-IQ4_XS.gguf --mmproj obuntu-actor-pro-mmproj-q8_0.gguf -ngl 99 -c 4096 --image-min-tokens 1024 --flash-attn on --jinja`; tambien disponible via `obuntu-model-fetch pilot` en OSmund y mediante cualquier runtime compatible con GGUF y proyector visual de llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| OSmund Actor Pro 4B (GRPO v7) | ~3,9 B | 4096 tokens (config recomendada) | 93,24 % (con cascada) | MIT | GGUF en Hugging Face |
| mPLUG/GUI-Owl-1.5-4B-Instruct | ~4 B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de UI grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico punto de comparacion documentado es su modelo base; la model card no publica comparativas frente a otros modelos de grounding.

## Limitaciones y advertencias

- Instrucciones espaciales debiles: 22,7 % en el split spatial de UI-Vision, sin mejora real respecto a la v1.
- Los resultados son de cascada: sin el pipeline crop-zoom el rendimiento cae mucho en pantallas 4K (la v1 puntuo 40,48 % en ScreenSpot-Pro en una sola pasada). La v7 no se ha medido sin cascada.
- Cobertura de evaluacion incompleta: OSWorld-G se mido en 510 items sin los 54 de refusal; la v7 no se ha ejecutado sobre el conjunto completo de 564 items ni sobre los 5.479 items de UI-Vision.
- Fugas por duplicados cercanos: 3 items de OSWorld-G y 20 de UI-Vision coinciden mucho con pantallas publicas de entrenamiento de la fase SFT.
- El modelo predice una posicion, pero no verifica si el clic es seguro o deseado; en produccion requiere una capa de validacion externa.
- Solo ingles: el vocabulario podado a 97.344 tokens reduce el soporte multilingue.
- Riesgo de alucinacion de coordenadas en pantallas muy densas o con elementos visualmente identicos (el split spatial es el mas afectado).
- Licencia MIT sin restricciones para uso comercial; conviene conservar los avisos de copyright del proyecto.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/obuntu-os/obuntu-actor-pro-4b-GGUF)
- [Modelo base mPLUG/GUI-Owl-1.5-4B-Instruct](https://huggingface.co/mPLUG/GUI-Owl-1.5-4B-Instruct)
- [Organizacion OSmund](https://osmund.uk)
- [Repositorio osmund-os/obuntu-ai (codigo y resultados completos)](https://github.com/osmund-os/obuntu-ai/blob/master/docs/models/actor-pro-ab.md)
- [Dataset ServiceNow/GroundCUA](https://huggingface.co/datasets/ServiceNow/GroundCUA)
- [Dataset xlangai/Jedi](https://huggingface.co/datasets/xlangai/Jedi)
- [Dataset osmund-os/obuntu-desktop-gym-v1](https://huggingface.co/datasets/osmund-os/obuntu-desktop-gym-v1)
