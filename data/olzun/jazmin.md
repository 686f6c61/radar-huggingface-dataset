# Olzun/jazmin

## Resumen

Olzun/jazmin es un adaptador LoRA de tipo DreamBooth para el modelo de generacion de imagenes Krea 2, entrenado sobre la variante Krea-2-Raw y publicado por el usuario Olzun en Hugging Face. No es un modelo fundacional completo, sino un conjunto de pesos de adaptacion de bajo rango que se cargan sobre la pipeline de difusion Krea 2 para anadir un concepto visual concreto, invocado mediante el token de activacion `@Jazmin`.

El problema que resuelve es la personalizacion rapida de un modelo texto-a-imagen sin reentrenar la red base: el LoRA pesa aproximadamente 0,8 GB en el repositorio y permite generar imagenes fieles al concepto aprendido con solo 8 pasos de inferencia cuando se aplica sobre Krea 2 Turbo con guidance_scale a 0,0. Es relevante ahora porque demuestra el flujo estandar de personalizacion sobre la nueva familia de modelos Krea 2 con la libreria diffusers, y su licencia Apache 2.0 facilita su reutilizacion en productos comerciales.

No se dispone de informacion sobre el tamano del modelo base, su arquitectura interna ni los idiomas del adaptador, por lo que los apartados correspondientes se marcan como no disponibles conforme a los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Krea 2; arquitectura del modelo base: no disponible |
| Parametros totales | No disponible (tamano del repositorio: 0.8 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en ingles observados en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato de diffusers para LoRA) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema DreamBooth-LoRA aplicado sobre Krea-2-Raw como modelo base. El LoRA se ha entrenado para aprender el concepto asociado al token `@Jazmin` y se muestra funcionando sobre Krea 2 Turbo, donde las muestras publicadas se generaron con 8 pasos de inferencia y guidance_scale igual a 0,0. No se detallan en la informacion disponible el rango de la descomposicion, los modulos objetivo, el numero de pasos de entrenamiento, el tamano del dataset ni la composicion de las imagenes utilizadas.

No consta el uso de tecnicas adicionales como RLHF, DPO, decodificacion especulativa o atencion lineal. La unica innovacion observable es el uso del token desencadenante `@Jazmin` para invocar el concepto aprendido, y la compatibilidad directa con la libreria diffusers mediante `Krea2Pipeline` y `load_lora_weights`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante difusion con el adaptador cargado sobre Krea 2.
- Personalizacion de un concepto visual concreto mediante el token de activacion `@Jazmin`, que se inserta en el prompt en lugar del objeto o sujeto.
- Generacion eficiente en modo Turbo: las muestras se producen con 8 pasos y guidance_scale 0,0.
- Compatibilidad con la API de diffusers: carga con `load_lora_weights` y uso con `Krea2Pipeline`.
- Integracion en flujos de la plantilla `template:sd-lora` empleada por el ecosistema de adaptadores de difusion.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponible, al tratarse de un adaptador de generacion de imagen.

## Casos de uso

- Personalizacion de imagenes de producto: cargar el LoRA sobre Krea 2 Turbo y generar escenas del concepto `@Jazmin` sobre fondo liso, mesa de madera o exterior, util para catalogos y variaciones de marketing con 8 pasos de inferencia.
- Prototipado rapido de fotografia sintetica: generar close-ups con fondo simple usando el prompt de ejemplo para evaluar coherencia del concepto antes de una produccion mayor.
- Creacion de material editorial tematico: incorporar el adaptador en una pipeline de difusion para ilustrar articulos o redes con el sujeto aprendido en distintos entornos descritos en el prompt.
- Integracion en flujos de difusion existentes: dado que el LoRA se carga con `load_lora_weights` en `Krea2Pipeline`, se puede encadenar tras un paso de clasificacion o moderacion de prompts en un servicio interno.
- Experimentacion en investigacion de personalizacion: usar este adaptador como referencia publica bajo Apache 2.0 para reproducir el flujo DreamBooth-LoRA sobre Krea 2 Raw y comparar variantes.
- Generacion de datos sinteticos controlados: producir conjuntos de imagenes del concepto con prompt fijo y parametros deterministas (8 pasos, guidance 0,0) para pruebas de modelos de vision posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: no disponible de forma especifica para el LoRA; el repositorio ocupa 0,8 GB, pero la pipeline base Krea 2 Turbo se ejecuta en bfloat16 sobre CUDA segun el ejemplo oficial, sin detallar requisitos de memoria del modelo base.
- GPU recomendadas: no disponible. El codigo de ejemplo emplea `torch.bfloat16` en CUDA, lo que orienta a GPU con soporte bfloat16, pero no se indican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights` es el unico metodo documentado. No constan instrucciones para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un adaptador de difusion.
- Latencia y throughput estimados: no disponibles; las muestras se generaron con 8 pasos de inferencia, pero sin datos de tiempo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos sobre otros adaptadores LoRA ni resultados comparativos de Krea 2 frente a modelos equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al ser un LoRA DreamBooth entrenado sobre un conjunto reducido, la fidelidad al concepto `@Jazmin` depende de las imagenes de entrenamiento y puede generalizar peor a contextos no vistos.
- Riesgo de alucinacion visual: al ser un modelo generativo de difusion, puede producir artefactos y detalles no solicitados, especialmente con prompts complejos.
- Limitaciones de idioma y contexto: no se especifican idiomas; los ejemplos estan en ingles, por lo que el comportamiento con prompts en castellano no esta verificado en la documentacion disponible.
- Dependencia del token: fuera del prompt con `@Jazmin` el adaptador no esta disenado para aportar el concepto; el uso de disparadores incorrectos puede no activar el estilo aprendido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el LoRA depende de Krea-2-Raw y Krea 2 Turbo como modelos base, cuyas licencias deben revisarse por separado antes de produccion.
- Caveat de produccion: el LoRA se muestra sobre Krea 2 Turbo con 8 pasos y guidance_scale 0,0; usarlo sobre Krea-2-Raw o con otros parametros puede requerir ajustes no documentados.
- Repositorio recien creado (2026-12-30) con 0 descargas y 0 likes: sin evidencia externa de robustez ni soporte por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Olzun/jazmin
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo base (Turbo): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
