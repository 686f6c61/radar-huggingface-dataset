# rodders81/pattycake

## Resumen

Pattycake es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, publicado por el usuario rodders81 en Hugging Face. El adaptador ensena al modelo base un concepto visual concreto invocado mediante el token `pattycake`, y esta entrenado sobre los pesos de Krea 2 RAW, aunque los ejemplos de la model card se han generado con la variante Krea 2 Turbo en 8 pasos de inferencia.

El repositorio tiene un tamano de 0,8 GB, lo que es coherente con un adaptador LoRA de rango bajo y no con un modelo completo. Se distribuye bajo licencia Apache 2.0 y esta pensado para cargarse sobre una pipeline `Krea2Pipeline` de la libreria diffusers mediante `load_lora_weights`. El modelo no aporta capacidades nuevas de generacion: hereda todas las del modelo base Krea 2 y anade unicamente la representacion del concepto entrenado.

La relevancia de esta ficha es limitada en terminos de investigacion, ya que se trata de un adaptador personalizado sin benchmarks publicados, sin documentacion sobre el dataset de entrenamiento y con cero descargas y cero likes en el momento de la consulta. Resulta util, eso si, como ejemplo de flujo de trabajo LoRA sobre Krea 2 y como referencia de los requisitos tecnicos para desplegar adaptadores de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen (Krea 2) |
| Parametros totales | no disponible (el repo ocupa 0,8 GB, compatible con un adaptador LoRA) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion; la entrada es un prompt de texto) |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 segun el ejemplo de la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con diffusers (carga via `load_lora_weights`); no se especifica safetensors de forma explicita |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo DreamBooth disenado para el modelo Krea 2. La model card indica que se entreno sobre Krea 2 RAW y que las muestras se generaron sobre Krea 2 Turbo. DreamBooth es una tecnica de ajuste fino personalizado que asocia un token raro (en este caso `pattycake`) a un concepto visual concreto, de modo que el modelo aprende a reproducir ese concepto cuando aparece el token en el prompt. Al ser LoRA, solo se actualizan matrices de bajo rango inyectadas en las capas del modelo base, lo que explica el reducido tamano del repositorio (0,8 GB) frente a un modelo de difusion completo.

No se proporciona informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el rango del LoRA, la tasa de aprendizaje ni el numero de pasos. Tampoco se documenta si se aplicaron tecnicas adicionales como regularizacion por clase o aumento de datos. La model card incluye tres ejemplos de prompt que muestran el uso del token en contextos distintos (interior sobre mesa de madera, exterior sobre hierba y primer plano sobre fondo liso), lo que sugiere que el concepto entrenado es un objeto fisico fotografiable.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token `pattycake`, heredando el resto de capacidades del modelo base Krea 2.
- Personalizacion de concepto: el adaptador permite invocar un sujeto o estilo concreto mediante una palabra clave en el prompt.
- Compatibilidad con la pipeline `Krea2Pipeline` de diffusers, con carga del adaptador mediante `load_lora_weights`.
- Funcionamiento tanto sobre Krea 2 RAW como sobre Krea 2 Turbo; los ejemplos de la model card usan Turbo con 8 pasos y `guidance_scale=0.0`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking, ya que no son aplicables a un modelo de difusion.
- Capacidades multilingues: no disponibles; la model card solo ofrece prompts en ingles.

## Casos de uso

- Generacion de imagenes de producto personalizadas: cargando el LoRA sobre Krea 2 Turbo se pueden producir fotografias del concepto `pattycake` en contextos controlados (mesa de madera, exterior, fondo neutro) para catalogos o mockups.
- Prototipado rapido de conceptos visuales: un disenador puede entrenar o reutilizar un LoRA como este para explorar variaciones de un objeto concreto antes de encargar renders de alta calidad.
- Ilustracion editorial y contenido para blog: el adaptador permite insertar el concepto entrenado en escenas descriptivas mediante prompts en lenguaje natural, con 8 pasos de inferencia en Turbo para iterar rapido.
- Pruebas de integracion de diffusers en pipelines propios: sirve como caso de referencia para validar la carga de LoRA sobre `Krea2Pipeline` en un entorno de desarrollo antes de desplegar adaptadores propios.
- Educacion y demostraciones de DreamBooth: el repositorio ejemplifica el flujo completo (token de activacion, ejemplos de prompt, codigo de inferencia) para talleres o tutoriales sobre personalizacion de modelos de difusion.
- Generacion de variaciones controladas de un mismo sujeto: combinando el token `pattycake` con modificadores de escena, iluminacion o encuadre se obtienen series coherentes del concepto para storyboards o pruebas de concepto.
- Base para ajustes posteriores: al ser Apache 2.0 y de pequeno tamano, puede servir como punto de partida para experimentos de merging de LoRAs o de entrenamiento incremental sobre el mismo concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye tres imagenes de muestra generadas con Krea 2 Turbo en 8 pasos de inferencia, sin metricas cuantitativas (FID, CLIP score, similitud de concepto ni evaluaciones humanas).

## Requisitos de hardware

- VRAM estimada para inferencia: depende integramente del modelo base Krea 2, no del adaptador. El LoRA en si anade una sobrecarga minima (repo de 0,8 GB), pero los pesos del modelo base deben residir en memoria.
- El ejemplo de la model card carga la pipeline en `bfloat16` sobre `cuda`, lo que exige una GPU con soporte para bfloat16 (Ampere o posterior).
- GPU recomendadas: no disponibles de forma especifica para Krea 2 en la informacion proporcionada; por el uso de bfloat16 se recomienda al menos una GPU de la generacion Ampere o superior.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos de VRAM de Krea 2 Turbo, que no se documentan en esta ficha.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights` (unico metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. La model card indica 8 pasos de inferencia con `guidance_scale=0.0` sobre Krea 2 Turbo, lo que reduce el coste frente a configuraciones con mas pasos, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

No se dispone de informacion sobre otros adaptadores LoRA comparables para Krea 2 en la documentacion proporcionada. Como referencia estructural, se compara con la categoria generica de adaptadores DreamBooth-LoRA para modelos de difusion:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rodders81/pattycake | LoRA DreamBooth sobre Krea 2 | no disponible (repo 0,8 GB) | no aplica | Apache 2.0 | Hugging Face |
| Adaptadores LoRA para Stable Diffusion (categoria) | LoRA sobre SD/SDXL | variable | no aplica | variable | Hugging Face / Civitai |
| Adaptadores LoRA para Flux (categoria) | LoRA sobre Flux | variable | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al heredar el modelo base Krea 2, el adaptador puede reproducir los sesgos presentes en los datos de entrenamiento de dicho modelo.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar representaciones inexactas o inconsistentes del concepto, especialmente fuera de los contextos de prompt vistos en los ejemplos.
- Limitaciones de contexto e idioma: la model card solo proporciona prompts en ingles; no se confirma soporte de otros idiomas y el comportamiento con prompts en castellano es desconocido.
- Restricciones de licencia: el adaptador se distribuye bajo Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base Krea 2, que no se detalla en la informacion proporcionada y debe verificarse por separado.
- Caveat para produccion: el repositorio no tiene descargas ni likes y no incluye documentacion sobre el dataset de entrenamiento, el rango del LoRA ni evaluaciones de calidad; no se recomienda su uso en produccion sin validacion previa.
- Dependencia estricta del modelo base: el adaptador no funciona de forma autonoma; requiere cargar Krea 2 (RAW o Turbo) y la version de diffusers que incluya `Krea2Pipeline`.
- El token `pattycake` es obligatorio para invocar el concepto; sin el, el adaptador no aporta el comportamiento entrenado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rodders81/pattycake
- Modelo base Krea 2 RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea 2 Turbo (usado en los ejemplos): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
