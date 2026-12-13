# Powlisher/qwen3-4b-fiche-prouvee-natif12b-1012

## Resumen

`qwen3-4b-fiche-prouvee-natif12b-1012` es un ajuste fino (fine-tune) del modelo `Qwen/Qwen3-4B-Instruct-2507` desarrollado por el usuario Powlisher en el contexto del hackathon White Circle Halo (diciembre de 2026). El modelo está especializado en una tarea muy concreta: copiar atributos de producto solicitados desde el catálogo de una tienda a una llamada de herramienta (tool call) y, cuando el dato no está disponible, pedir aclaración en lugar de inventar un valor. Se trata de un artefacto de investigación exploratorio, no del modelo presentado oficialmente al hackathon.

El modelo se entrenó con la receta B del seguimiento del proyecto (SFT nativo con LoRA sobre Halo) después de que el primer candidato (receta A) fallara su guarda de elegibilidad BFCL. Es relevante ahora como ejemplo documentado de ajuste fino orientado a una tarea de extracción estructurada con abstención controlada, y porque el autor publica de forma transparente tanto los resultados exploratorios como el coste en capacidad general que supone el entrenamiento.

La información disponible es limitada: la model card es explícita sobre el carácter exploratorio del resultado, la ausencia de pesos en la rama principal y la falta de datos sobre arquitectura interna, idiomas o cuantizaciones. El repositorio ocupa 16,1 GB, coherente con pesos en precisión completa o múltiples revisiones almacenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); detalles internos no disponibles |
| Parametros totales | 4 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato de la libreria transformers); revision especifica `de0de422f6aea93ea8d1bf8bf2934f911e2dd256` en la rama `boost-1012-natif12b-B` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507` en la revision `cdbee75f` y se ajusta mediante SFT nativo con LoRA usando la herramienta White Circle Halo. La receta de entrenamiento (`qwen3-4b-fiche-prouvee-natif12b.yaml`) forma parte del archivo de evidencias del autor. El conjunto de datos incluye conversaciones generadas especificamente para la tarea de copia de atributos de producto y 720 conversaciones seleccionadas de `HuggingFaceH4/ultrachat_200k` en la revision `8049631c405ae6576f93f445c6b8166f76f5505a`. Las peticiones en texto libre del entrenamiento fueron generadas por GPT-6 Astra y no se han publicado, por lo que el codigo disponible no permite reconstruir el modelo por si solo.

La innovacion tecnica principal no esta en la arquitectura, sino en el diseno de la tarea: el modelo aprende a mapear peticiones en lenguaje natural a llamadas de herramienta con atributos del catalogo, y a abstenerse (solicitar aclaracion) cuando el atributo no existe. La receta B se selecciono tras el fallo de la receta A en la guarda de elegibilidad BFCL. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de llamadas a herramienta (tool calling) con atributos de producto copiados desde un catalogo.
- Abtencion controlada: pide aclaracion en lugar de inventar valores ausentes.
- Procesamiento de peticiones en texto libre y de tarjetas de solicitud estructuradas.
- Conversacion multi-turno (heredada del modelo base y reforzada con datos de ultrachat).
- Capacidades generales de asistente reducidas respecto al modelo base (ver limitaciones).
- No se dispone de informacion sobre soporte de agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de atributos de producto en tiendas online: el modelo recibe una peticion de un comerciante y devuelve una llamada de herramienta con los campos del catalogo, pidiendo aclaracion si falta un dato. Es adecuado porque la tarea esta disenada especificamente para este flujo.
- Validacion de fichas de producto: integrado en un pipeline que comprueba que los atributos solicitados existen en el catalogo antes de publicar una ficha, reduciendo errores de datos inventados.
- Automatizacion de atencion al comerciante: gestion de solicitudes entrantes de comercios que piden modificar o consultar atributos de su catalogo, con abstención ante ambiguedades.
- Generacion de borradores de llamadas a API: el modelo produce la estructura de tool call que luego un sistema deterministico valida y ejecuta.
- Evaluacion comparativa de enfoques: uso como referencia en experimentos que comparan modelos ajustados frente a reglas deterministas para tareas de extraccion estructurada.
- Investigacion sobre coste de especializacion: estudio del deterioro en capacidad general (IFEval, BFCL) tras un ajuste fino orientado a una tarea concreta.
- Prototipado de asistentes de catalogo en entornos controlados donde la abstención es preferible a la invencion de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. La ejecucion sobre el lote de prueba consumido es exploratoria y no confirma ninguna hipotesis.

| Benchmark | Base | natif12b-B | Diferencia |
|---|---:|---:|---:|
| IFEval strict (541 prompts) | 442/541 | 365/541 | −14,2 puntos |
| BFCL combined (200 items) | 187/200 | 163/200 | −12,0 puntos |

Resultados en la tarea objetivo (bench B, peticiones en texto libre, 60 tiendas, una peticion por tienda, decodificacion greedy):

| Brazo | Exitos seguros |
|---|---:|
| Base con formato restringido | 21/60 |
| Parse-then-rule | 53/60 |
| Rule v2 (determinista) | 56/60 |
| natif12b-B | 58/60 |

En tarjetas de solicitud estructuradas (bench A): 60/60 para natif12b-B, 44/60 para el base y 60/60 para ambas reglas. La superioridad frente a parse-then-rule (+8, intervalo −2 a +18) y rule v2 (+3, intervalo −5 a +12) no queda establecida. El base y natif12b-B usaron prompts distintos seleccionados en desarrollo, por lo que la diferencia no aisla el efecto del entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Para un modelo de 4 mil millones de parametros en fp16 se situaria en torno a 8-10 GB, y en cuantizaciones de 4 bits en torno a 3-4 GB, pero estos valores son estimaciones genericas no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo base de 4B es desplegable en GPU de consumo como RTX 4090, RTX 3090 o RTX 4060 Ti de 16 GB en cuantizacion, pero no hay confirmacion para este ajuste.
- Cabe en GPU de consumo: probablemente si, segun el tamano del modelo base; no confirmado.
- Opciones de despliegue: transformers (libreria declarada). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI. La carga requiere especificar la revision `de0de422f6aea93ea8d1bf8bf2934f911e2dd256`, ya que los pesos no estan en la rama principal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-fiche-prouvee-natif12b-1012 | 4B | no disponible | Extraccion de atributos con abstención | apache-2.0 | Pesos en revision especifica |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Asistente general | apache-2.0 | Publico |
| Powlisher/qwen3-4b-fiche-prouvee (natif10) | 4B | no disponible | Misma tarea, receta anterior | apache-2.0 | Publico (modelo presentado al hackathon) |
| Rule v2 (determinista) | no aplica | no aplica | Misma tarea | no aplica | Referencia interna del autor |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria mas alla de los publicados por el autor frente al modelo base y las reglas deterministas.

## Limitaciones y advertencias

- Deterioro significativo de capacidad general: pierde 14,2 puntos en IFEval strict y 12,0 puntos en BFCL frente al modelo base. El autor advierte explicitamente de que no debe usarse como asistente general.
- Resultado exploratorio: el test confirmatorio preregistrado fallo por razones de protocolo antes de ejecutar ningun modelo; la ejecucion posterior sobre el lote ya consumido no confirma ninguna hipotesis.
- Superioridad no establecida frente a reglas deterministas: los intervalos de confianza de la comparacion con parse-then-rule y rule v2 incluyen el cero.
- Las peticiones de evaluacion fueron generadas, no mensajes reales de comerciantes.
- Los pesos no estan en la rama principal; es necesario cargar la revision `de0de422f6aea93ea8d1bf8bf2934f911e2dd256` en la rama `boost-1012-natif12b-B`.
- El codigo publicado no permite reconstruir el modelo, ya que las peticiones de entrenamiento en texto libre generadas por GPT-6 Astra no se han liberado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion mas alla de la abstención entrenada.
- Licencia apache-2.0, que permite uso comercial, pero el autor lo describe como artefacto de investigacion para reproducir un resultado exploratorio.
- Riesgo de sobreajuste a la tarea: el modelo esta disenado para un flujo muy especifico y su comportamiento fuera de el no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Powlisher/qwen3-4b-fiche-prouvee-natif12b-1012
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo presentado al hackathon (natif10): https://huggingface.co/Powlisher/qwen3-4b-fiche-prouvee/tree/1b0c8b3d1adaea24b08bad4a4ecf28b7000bda9d
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Archivo de evidencias (datos y codigo): https://huggingface.co/datasets/Powlisher/fiche-prouvee-evidence/tree/9ed02d0bbab582842bd7e3cfe9bc8fbd3c2059e7
- Write-up del proyecto: https://huggingface.co/spaces/Powlisher/fiche-prouvee
- Repositorio del pipeline presentado: https://github.com/Powlisher/halo/tree/publish-v3.3
- Resultados exploratorios congelados: https://huggingface.co/datasets/Powlisher/fiche-prouvee-evidence/tree/9ed02d0bbab582842bd7e3cfe9bc8fbd3c2059e7/explo-1212
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
