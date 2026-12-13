# sensenova/SenseNova-U1.5-8B-MoT-LoRAs

## Resumen

SenseNova-U1.5-8B-MoT-LoRAs es un conjunto de adaptadores LoRA publicados por SenseNova (OpenSenseNova) para el checkpoint base SenseNova-U1.5-8B-MoT, un modelo multimodal nativo unificado construido sobre la arquitectura NEO-unify. Estos LoRA no son un modelo independiente: son pesos auxiliares que se aplican sobre el checkpoint base de 8.000 millones de parametros para habilitar la generacion de imagen en 8 pasos (destilacion de pasos), lo que reduce drasticamente el coste computacional de inferencia frente al muestreo completo.

La version recomendada es SenseNova-U1.5-8B-MoT-LoRA-8step-V2, que mejora respecto a la 8step original en calidad visual: mejor equilibrio de color, contraste mas natural y menor sobreenfoque (oversharpening). El modelo base esta orientado a generacion y edicion de imagen de alta fidelidad, con soporte de texto en chino e ingles, generacion nativa 4K, edicion de imagen con preservacion de identidad y control visual preciso mediante bounding boxes y referencias multiples.

El repositorio tiene un tamano de 2,4 GB, licencia Apache 2.0 y se distribuye en formato safetensors para su uso con la libreria transformers y el codigo de referencia del repositorio GitHub de SenseNova-U1. Es relevante ahora porque permite desplegar generacion y edicion de imagen de alta calidad con solo 8 pasos de muestreo, lo que abarata la inferencia en produccion manteniendo el control fino sobre la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NEO-unify (multimodal nativo unificado); adaptadores LoRA sobre el checkpoint base |
| Parametros totales | 8.000 millones (modelo base); LoRA: no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA: SenseNova-U1.5-8B-MoT-LoRA-8step-V2.safetensors y SenseNova-U1.5-8B-MoT-LoRA-8step.safetensors) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura NEO-unify, descrita en el blog oficial de SenseNova, que unifica generacion y edicion de imagen en un unico checkpoint multimodal nativo de 8.000 millones de parametros. La version U1.5 refuerza las capas de patchify, la calidad y distribucion de los datos, la formulacion de tareas, la mejora de prompts y el pipeline de post-entrenamiento respecto a versiones anteriores.

Los pesos de este repositorio son adaptadores LoRA destilados para reducir el numero de pasos de muestreo a 8. La variante V2 incorpora mejoras de calidad visual sobre la 8step original. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; esa informacion no esta disponible. La inferencia de referencia se ejecuta con Python 3.11, PyTorch 2.8 y CUDA 12.8, con soporte opcional de FlashAttention.

## Capacidades

- Generacion de imagen texto-a-imagen de alta fidelidad, con mejor composicion, armonia de color, renderizado de materiales e iluminacion natural.
- Generacion nativa en 4K con estructura global coherente y eficiencia mejorada.
- Edicion de imagen local, por texto, con multiples referencias, insercion y reemplazo, preservando la identidad del sujeto y el contenido no editado.
- Renderizado de texto en chino e ingles en posters, infografias y activos de marca, con jerarquia visual clara.
- Seguimiento de instrucciones complejas: conteo de objetos, relaciones espaciales, layouts, estilos y multiples restricciones en una sola peticion.
- Control visual preciso mediante bounding boxes, marcadores visuales y referencias de una o varias imagenes.
- Inferencia acelerada en 8 pasos gracias a la destilacion LoRA.
- Capacidad any-to-any declarada en el pipeline del repositorio.
- Soporte bilingue limitado a ingles y chino.

## Casos de uso

- Generacion de creatividades de marketing: produccion de posters, banners y activos de marca con texto legible en chino e ingles, usando el LoRA de 8 pasos para iterar rapidamente sobre variantes.
- Edicion de producto en catalogo: reemplazo de fondos y sujecion de la identidad del producto mediante edicion con referencias multiples, preservando el contenido no editado.
- Infografias y material editorial: generacion de infografias con jerarquia de informacion clara y texto denso, aprovechando la mejora en renderizado tipografico.
- Diseno de interiores y arquitectura: generacion nativa 4K de escenas con estructura global coherente, util para previsualizaciones de alta resolucion.
- Control de layout en produccion de contenido: uso de bounding boxes y marcadores visuales para colocar objetos en posiciones exactas dentro de plantillas automatizadas.
- Prototipado rapido en herramientas creativas: integracion del LoRA de 8 pasos en pipelines de generacion para reducir latencia y coste por imagen en comparacion con el muestreo completo.
- Edicion asistida por instrucciones complejas: aplicaciones que requieren ejecutar varias restricciones (numero de objetos, estilo, relaciones espaciales) en una sola peticion.

## Benchmarks y rendimiento

La model card incluye graficos de benchmarks (vista radial y detallada) en imagenes, pero no proporciona los valores numericos en texto. Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 8.000 millones de parametros, por lo que en precision completa (fp16/bf16) requiere del orden de 16 GB solo para pesos, mas memoria para activaciones y resoluciones 4K, lo que en la practica exige GPUs de gama alta.
- GPU recomendadas: no especificadas por el autor; por tamano del modelo base son razonables A100, H100 o GPUs con 24 GB o mas para resoluciones altas.
- Cabe en GPU de consumo: no confirmado; el modelo base de 8B en bf16 podria caber en GPUs de 24 GB para resoluciones moderadas, pero la generacion 4K y el uso de referencias multiples probablemente excedan esa capacidad.
- Opciones de despliegue: codigo de referencia del repositorio GitHub de SenseNova-U1 con transformers; el flag `--device_map auto` permite repartir el modelo entre dispositivos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el uso del LoRA de 8 pasos reduce el numero de pasos de muestreo a 8 frente al muestreo completo, lo que disminuye el coste por imagen, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa fiable con otros modelos de generacion y edicion de imagen. No disponible.

## Limitaciones y advertencias

- Estos pesos son adaptadores LoRA, no un modelo autonomo: requieren el checkpoint base sensenova/SenseNova-U1.5-8B-MoT y no funcionan por si solos.
- Incompatibilidad explicita con el checkpoint anterior SenseNova-U1.5-8B-MoT-Preview; el LoRA esta pensado solo para SenseNova-U1.5-8B-MoT.
- Idiomas limitados a ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion visual y de artefactos en texto o estructuras complejas, especialmente en escenarios no cubiertos por el entrenamiento; no se publican tasas de error.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar los terminos del repositorio GitHub y del checkpoint base antes de desplegar en produccion.
- No se documentan requisitos de memoria, latencia ni limites de resolucion mas alla de la generacion 4K.
- El uso de la variante 8step original esta desaconsejado frente a la V2 por diferencias de calidad visual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT-LoRAs
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT
- Coleccion SenseNova-U1.5 en Hugging Face: https://huggingface.co/collections/sensenova/sensenova-u15
- Blog de arquitectura NEO-unify: https://huggingface.co/blog/sensenova/neo-unify
- Repositorio GitHub: https://github.com/OpenSenseNova/SenseNova-U1
- Demo SenseNova-U: https://unify.light-ai.top/
- Licencia en GitHub: https://github.com/OpenSenseNova/SenseNova-U1/blob/refs/heads/feat/u1.5/LICENSE
- Guia de instalacion: https://github.com/OpenSenseNova/SenseNova-U1/blob/refs/heads/feat/u1.5/docs/installation.md
- Pesos LoRA 8step V2: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT-LoRAs/blob/main/SenseNova-U1.5-8B-MoT-LoRA-8step-V2.safetensors
- Pesos LoRA 8step: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT-LoRAs/blob/main/SenseNova-U1.5-8B-MoT-LoRA-8step.safetensors
- Paper (arxiv:2605.12500): https://arxiv.org/abs/2605.12500
- Paper (arxiv:2609.11929): https://arxiv.org/abs/2609.11929
