# Neurobrix/Z-Image-Turbo-nbx

## Resumen

Z-Image-Turbo-nbx es un finetune del modelo de difusion text-to-image Z-Image-Turbo, desarrollado originalmente por Tongyi-MAI (Alibaba), empaquetado y adaptado por Neurobrix para su ejecucion en local mediante su propia libreria y kernels Triton. El modelo resuelve el problema de generar imagenes a partir de descripciones textuales con baja latencia, manteniendo el acceso al checkpoint en formato nativo de Neurobrix (extensión .nbx) en lugar de los formatos habituales de difusion.

La relevancia de esta ficha radica en que es un caso atipico dentro del ecosistema Hugging Face: un modelo con licencia Apache 2.0 pero con acceso restringido (gated), que exige instalar la libreria propietaria `neurobrix` para cargarlo. El repositorio ocupa 32,9 GB, lo que sugiere un checkpoint sin cuantizar y probablemente en precision completa o media, orientado a inferencia local en GPU con aceleracion por Triton. No se dispone de informacion sobre arquitectura interna, parametros ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion text-to-image, base Tongyi-MAI/Z-Image-Turbo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica a modelos text-to-image) |
| Tipos de cuantizacion | no disponible (repo de 32,9 GB; se desconoce si incluye variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | formato nativo neurobrix (.nbx), libreria `neurobrix` con kernels Triton |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que el modelo es un finetune de `Tongyi-MAI/Z-Image-Turbo` y que pertenece al pipeline `text-to-image`. No se especifican detalles de la arquitectura subyacente (tipo de difusion, U-Net o transformer, decodificador VAE, text encoder), ni el numero de parametros, ni la resolucion de salida soportada. Tampoco se han publicado datos sobre el dataset de entrenamiento, el numero de pasos de difusion o el proceso de destilacion que justifica el sufijo "Turbo".

Lo unico destacable a nivel tecnico es el empaquetado: el modelo se distribuye para la libreria `neurobrix`, que segun los tags emplea kernels Triton y esta orientada a inferencia local. El sufijo "nbx" del identificador corresponde a este formato propietario. Al tratarse de un finetune del modelo de Tongyi-MAI, la innovacion tecnica heredada (rapidez de generacion, probable destilacion por destilacion adversarial o few-step) no puede confirmarse con los datos disponibles.

## Capacidades

- Generacion de imagenes a partir de prompts textuales (pipeline text-to-image).
- Ejecucion local en GPU mediante la libreria `neurobrix` y kernels Triton.
- No se dispone de informacion sobre soporte de prompts negativos, edicion de imagen, inpainting, outpainting ni control mediante condicionamiento adicional.
- No se dispone de informacion sobre capacidades multilingues en los prompts.
- No aplica tool calling ni razonamiento multi-paso: es un modelo generativo de imagenes, no un modelo de lenguaje.

## Casos de uso

- Generacion de ilustraciones para prototipos de producto: el modelo permite crear imagenes de concepto rapida desde prompts dentro de un flujo local, sin depender de APIs externas de generacion de imagen.
- Creacion de contenido para marketing y redes sociales: generacion de imagenes promocionales en lotes ejecutados en una GPU local, adecuada cuando la latencia de una API en la nube es un cuello de botella.
- Iteracion de diseno en pipelines creativos: al ser un finetune de un modelo "Turbo", es adecuado para ciclos de generacion y revision rapidos en herramientas de diseno asistido por IA.
- Generacion de datasets sinteticos de imagen: puede producir imagenes etiquetadas a partir de prompts controlados para entrenar clasificadores o detectores cuando no se dispone de datos reales suficientes.
- Evaluacion de infraestructura local de IA generativa: sirve como caso de prueba para equipos que quieren validar el stack Triton/neurobrix antes de desplegar modelos mayores de difusion.
- Desarrollo de aplicaciones offline con requisitos de privacidad: al ejecutarse en local, evita enviar prompts o imagenes a servicios externos, algo relevante en entornos con datos sensibles.
- Benchmark de rendimiento de GPU: util para medir throughput de generacion de imagenes con un checkpoint de ~33 GB en GPUs de distinta gama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas objetivas (FID, CLIP score, preferencia humana) ni comparaciones con otros modelos de generacion de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,9 GB, por lo que un checkpoint en precision completa o media requerira al menos ~33 GB de VRAM o de memoria de sistema si se descarga por capas; con cuantizacion (no disponible) el requisito podria reducirse a la mitad o menos.
- GPU recomendadas: no disponibles. Un modelo de este tamano en formato completo no cabe en GPUs de consumo de 24 GB como la RTX 4090 sin tecnicas de offloading o cuantizacion. GPUs de datacenter como A100 (40/80 GB) o H100 (80 GB) son las candidatas naturales, pero no se ha publicado confirmacion.
- Cabe en GPU de consumo: no disponible. Solo seria viable en tarjetas de gama alta con 24 GB o mas si se aplica cuantizacion o descarga por capas, algo que la informacion no confirma.
- Opciones de despliegue: libreria `neurobrix` con kernels Triton (opcion nativa documentada). No se confirma soporte de vLLM, llama.cpp, Ollama, TGI ni diffusers.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de tiempo por imagen ni imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-nbx | no disponible | no aplica (text-to-image) | no disponible | apache-2.0 (acceso restringido) | HF gated, libreria neurobrix |
| Tongyi-MAI/Z-Image-Turbo | no disponible | no aplica (text-to-image) | no disponible | no disponible | HF publico (modelo base) |
| Otros modelos text-to-image de 2025-2026 | no disponible | no aplica | no disponible | no disponible | no disponible |

Unica comparacion identificable: el modelo base `Tongyi-MAI/Z-Image-Turbo`, del que `Z-Image-Turbo-nbx` es un finetune. No se dispone de datos para comparar parametros, benchmarks ni calidad de generacion.

## Limitaciones y advertencias

- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles incoherentes, manos deformes, texto ilegible o elementos que no corresponden al prompt. No se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponible. Al ser un finetune de un modelo de difusion, heredara los sesgos del modelo base, pero no hay informacion publicada sobre este finetune.
- Limitaciones de contexto o idioma: los idiomas soportados en prompts no estan documentados; no se puede asumir cobertura multilingue.
- Restriccion de acceso: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar. Esto anade friccion para uso en produccion y puede complicar pipelines automatizados.
- Dependencia de software propietario: el formato de pesos `.nbx` exige la libreria `neurobrix` con kernels Triton. Esto reduce la portabilidad frente a checkpoints en safetensors cargables con diffusers, y crea un riesgo de dependencia si la libreria no se mantiene.
- Tamano del repo: 32,9 GB es un checkpoint pesado para desarrollo en local; el despliegue en GPUs de consumo requiere cuantizacion o offloading no documentados.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero las condiciones especificas del acceso gated en Hugging Face pueden anadir requisitos adicionales al uso.
- No se dispone de informacion sobre resoluciones de salida soportadas, numero de pasos de difusion necesarios ni parametros recomendados (guidance, seeds).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurobrix/Z-Image-Turbo-nbx
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repositorio de la libreria neurobrix (referencia en tags): no disponible
- Paper asociado: no disponible
- Demo: no disponible
