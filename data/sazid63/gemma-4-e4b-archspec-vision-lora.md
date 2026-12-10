# sazid63/gemma-4-e4b-archspec-vision-lora

## Resumen
El modelo `sazid63/gemma-4-e4b-archspec-vision-lora` es un adaptador LoRA multimodal entrenado sobre el modelo base `google/gemma-4-e4b-it`. Su funcion es convertir imagenes de planos de planta 2D (dibujos de apartamentos reales o renders CAD) y/o descripciones arquitectonicas en lenguaje natural a JSON estructurado con el esquema `archspec-1`, una especificacion metrica de edificacion que incluye plantas, cajas delimitadoras de habitaciones no solapadas (x/y/w/d y area_m2), puertas, ventanas exteriores con orientacion de muro y recuentos de resumen, listo para extrusion 3D y exportacion a `.OBJ`.

El adaptador esta desarrollado por el usuario `sazid63` y se publica como un checkpoint de 750 pasos de entrenamiento que sustituye a un artefacto anterior de prueba de 8 pasos (0% valido). El entrenamiento se realizo sobre 2x Kaggle Tesla T4 con precision FP16 y el optimizador PagedAdamW8bit, con una perdida que descendio de 0.9353 a 0.2491. El adaptador entrena 372 modulos lineales en las tres rutas de modalidad (modelo de lenguaje, proyector multimodal y torre de vision SigLIP), con 39.48 M de parametros entrenables.

Es relevante porque aborda una tarea concreta y dificil (image-to-CAD y text-to-CAD) con un enfoque de adaptador ligero sobre un modelo base multimodal, lo que permite reproducir el pipeline en hardware de consumo y evaluar de forma transparente el salto respecto al modelo base. El repositorio ocupa 0.5 GB y la licencia es Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (Gemma 4 E4B: modelo de lenguaje + proyector multimodal + torre de vision SigLIP) |
| Parametros totales | 39.48 M entrenables en el adaptador (r=16, alpha=32); modelo base no disponible en la informacion |
| Parametros activos | no disponible |
| Longitud de contexto | max_len de entrenamiento: 1280 tokens; generacion recomendada: 1400-1600 max_new_tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base soporta las cuantizaciones habituales de Gemma) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT de 158 MB; repositorio de 0.5 GB) |

## Arquitectura y entrenamiento
El adaptador es un LoRA multimodal que ataca 372 modulos lineales: 258 en el modelo de lenguaje (`q/k/v/o_proj`, `gate/up/down_proj`), 1 en el proyector multimodal (`multi_modal_projector`) y 113 en la torre de vision SigLIP (lineales de atencion y MLP). Los hiperparametros son r=16, alpha=32 y dropout=0.05, con 39.48 M de parametros entrenables y un fichero safetensors de 158 MB. El modelo base es `google/gemma-4-e4b-it`, cargado mediante `AutoModelForImageTextToText` y `AutoProcessor`.

El entrenamiento se ejecuto en 2x Kaggle Tesla T4 con sharding asimetrico (6200 MiB en GPU0 y 14200 MiB en GPU1), optimizador PagedAdamW8bit, autocast FP16, acumulacion de gradiente de 8 y LR pico de 1.5e-4 con decaimiento coseno. Se usaron `max_len=1280` e `image_size=336` con letterboxing de la imagen de entrada. Los splits fueron 32.757 de entrenamiento, 687 de validacion y 664 de test, con separacion a nivel de plano para evitar fugas. La mezcla de modalidades en entrenamiento fue: texto 18.070, vision 12.249 (render_blueprint 3.399, render_mono 3.391, render_cad 3.369, real_cubicasa 2.090) y reparacion 2.438. Los corpus curados fueron Swiss Dwellings (4.018), Planify/RPlan (3.391), ResPlan (2.959) y CubiCasa5K (2.416), con 100% de validez y conectividad tras el filtro. Se completaron 750 pasos en 380.93 minutos (~6.35 h) sin micro-lotes OOM, con perdida de 0.9353 a 0.2491.

## Capacidades
- Generacion de JSON estructurado con el esquema `archspec-1` a partir de imagenes de planos de planta 2D.
- Generacion de `archspec-1` a partir de briefs arquitectonicos en lenguaje natural (text-to-CAD).
- Conversion de renders CAD y blueprints a especificacion metrica de edificacion.
- Reparacion de JSON `archspec-1` incompleto o invalido (tarea de repair, 2.438 ejemplos de entrenamiento).
- Razonamiento espacial: cajas delimitadoras de habitaciones no solapadas por planta, con coordenadas x/y/w/d y area_m2.
- Identificacion de puertas y ventanas exteriores con orientacion de muro.
- Recuentos de resumen coherentes con la lista de habitaciones.
- Capacidades multimodales heredadas del modelo base Gemma 4 E4B (vision y texto).
- Soporte de conversacion multi-turno mediante plantilla de chat (rol system/user).
- Capacidad de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso
- Digitalizacion de planos de apartamentos existentes: el modelo recibe una imagen de plano real (por ejemplo, CubiCasa5K) y devuelve un `archspec-1` con habitaciones, puertas y ventanas que puede extrudirse a 3D y exportarse a `.OBJ`, sustituyendo el trazado manual.
- Generacion de viviendas a partir de un brief: un arquitecto describe en texto las estancias y dimensiones, y el modelo produce la especificacion metrica completa con cajas no solapadas, util para prototipado rapido en fases iniciales de diseno.
- Conversion de blueprints y renders CAD a modelo 3D: los renders de tipo `render_blueprint`, `render_mono` y `render_cad` del dataset de entrenamiento permiten usar el adaptador sobre material de estudio para generar mallas 3D exportables.
- Reparacion de especificaciones invalidas: en un pipeline de validacion, si un JSON `archspec-1` generado no cumple el esquema (solapamientos, recuentos incoherentes), el adaptador puede invocarse en modo repair para corregirlo antes de la extrusion.
- Automatizacion de catalogos inmobiliarios: procesar lotes de planos de anuncios y obtener especificaciones metricas normalizadas para calculo de superficies, comparacion de viviendas o generacion de tours 3D.
- Asistencia en BIM y CAD: integrar el adaptador como paso previo a herramientas de modelado para convertir bocetos o planos escaneados en geometria estructurada con areas y orientaciones de muro.
- Docencia e investigacion en vision artificial: el adaptador sirve como caso de estudio reproducible de fine-tuning LoRA multimodal en hardware de consumo (2x T4) para tareas de image-to-CAD.

## Benchmarks y rendimiento

| Run | JSON parseado | `archspec-1` valido | Conectado | `.OBJ` 3D valido | Vision valido (todos) | Vision real (CubiCasa5K) |
|---|---:|---:|---:|---:|---:|---:|
| Base `gemma-4-e4b-it` (n=3) | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| LoRA fine-tuned (n=11, `max_new_tokens=640`) | 27.3% (3/11) | 27.3% (3/11) | 27.3% (3/11) | 27.3% (3/11) | 50.0% (3/6) | 33.3% (1/3) |

Nota del autor: en la evaluacion automatica se limito la generacion a `max_new_tokens=640`; las 8 muestras restantes (incluidas 2 planos reales de CubiCasa5K, 1 render CAD de Planify sin pistas, 3 prompts de texto y 2 de reparacion) emitieron prefijos JSON sintacticamente validos que se truncaron a 640 tokens. El autor recomienda `max_new_tokens=1400` (o 1600 para layouts de 7+ habitaciones o multiples plantas) para completar los bloques `openings` y `summary`.

## Requisitos de hardware
- VRAM estimada: el adaptador ocupa 158 MB en safetensors; el modelo base `gemma-4-e4b-it` en FP16 requiere VRAM adicional no especificada en la informacion. El entrenamiento se realizo con 6200 MiB + 14200 MiB en 2x T4.
- GPU recomendadas: el entrenamiento se valido en 2x Kaggle Tesla T4; para inferencia se puede usar una unica GPU con suficiente VRAM para el modelo base.
- GPU de consumo: no se confirma que quepa en GPU de consumo; el autor no proporciona datos de VRAM de inferencia del modelo base.
- Opciones de despliegue: `transformers` + `peft` (pipeline documentado en la model card con `AutoModelForImageTextToText` y `AutoProcessor`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Resolucion de imagen de entrada: 336 px con letterboxing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sazid63/gemma-4-e4b-archspec-vision-lora` | 39.48 M entrenables (adaptador) | 1280 (entrenamiento) | image-to-CAD / text-to-CAD | gemma | Hugging Face, 43 descargas |
| `google/gemma-4-e4b-it` (base) | no disponible | no disponible | multimodal general | gemma | Hugging Face |
| Alternativas especificas de image-to-CAD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de image-to-CAD en la informacion proporcionada.

## Limitaciones y advertencias
- El rendimiento absoluto es bajo: solo el 27.3% de las muestras generaron JSON `archspec-1` valido con `max_new_tokens=640`; el autor atribuye parte de las fallas al truncamiento, pero no hay evaluacion publicada con 1400 tokens.
- El modelo base sin fine-tuning obtiene 0.0% en todas las metricas, lo que indica que la tarea depende completamente del adaptador.
- Solo soporta ingles; no se declaran otros idiomas.
- La licencia es Gemma, con las restricciones de uso comercial que impone la licencia Gemma de Google; es necesario revisar sus terminos antes de uso en produccion.
- Riesgo de alucinacion en coordenadas, areas y recuentos: el esquema exige coherencia entre habitaciones y resumen, pero no hay garantia de que se cumpla en todos los casos.
- La resolucion de imagen de entrenamiento es 336 px, lo que puede limitar la precision en planos densos o con mucho detalle.
- El contexto de entrenamiento es de 1280 tokens, lo que puede ser insuficiente para layouts grandes; el autor recomienda hasta 1600 tokens de generacion.
- El checkpoint publicado corresponde a 750 pasos con perdida final de 0.2491; no hay datos de convergencia mas alla de ese punto.
- No hay informacion sobre sesgos demograficos o geograficos, aunque los datasets (Swiss Dwellings, CubiCasa5K, Planify, ResPlan) pueden introducir sesgos hacia tipologias de vivienda concretas.
- No se documentan capacidades de tool calling ni de agentes multi-paso.

## Enlaces
- Hugging Face: https://huggingface.co/sazid63/gemma-4-e4b-archspec-vision-lora
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset Swiss Dwellings: https://huggingface.co/datasets/caspervanengelenburg/modified-swiss-dwellings
- Dataset CubiCasa5K: https://huggingface.co/datasets/davidofearth/cubicasa5k
- Paper de Gemma: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
