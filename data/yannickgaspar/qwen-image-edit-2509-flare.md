# YannickGaspar/Qwen-Image-Edit-2509-FLARE

## Resumen

Qwen-Image-Edit-2509-FLARE es un export comunitario del punto de control Qwen/Qwen-Image-Edit-2509, un modelo de edicion de imagenes instruccional (image-to-image) desarrollado originalmente por el equipo Qwen. La adaptacion, realizada por YannickGaspar, empaqueta el modelo en un formato ejecutable para el runtime HyperFlare/Flare de NVIDIA, orientado a la GPU GB10 (SM121, arquitectura Blackwell) del DGX Spark, en concreto para su memoria compartida.

El modelo resuelve la tarea de editar una imagen existente mediante una instruccion en lenguaje natural: se describe que cambiar y que conservar, y el modelo genera una nueva imagen. El export se sirve con reserva en BF16, 40 pasos de inferencia y un factor de guia libre de clasificador (`true_cfg_scale`) de 4.0 por defecto, a traves de un endpoint nativo `POST /v1/images/edits`.

Es relevante ahora porque demuestra la disponibilidad de modelos de difusion de imagen de gran tamano en hardware Blackwell de consumo/workstation con hasta 128 GB de memoria compartida, aunque el autor lo etiqueta explicitamente como un "concept build" no plenamente optimizado ni probado. El repositorio pesa 56.7 GB y la capacidad de entrada es de 1.536 tokens, incluyendo plantilla e imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para edicion de imagen; heredado del checkpoint Qwen-Image-Edit-2509) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.536 tokens de entrada (incluye plantilla e imagen) |
| Tipos de cuantizacion | BF16 (unica precision indicada en el export) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nucleo ejecutable GB10, rama `gb10`) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos del modelo base en la informacion proporcionada: la model card del export no describe la arquitectura interna (numero de parametros, tipo de difusion, codificador de texto asociado ni composicion del dataset de entrenamiento). El export hereda el comportamiento del punto de control Qwen/Qwen-Image-Edit-2509 y lo ejecuta sin cambios de pesos, solo con adaptaciones de carga para la memoria compartida GB10 y una configuracion de export a 40 pasos.

La innovacion principal del export es de despliegue, no de entrenamiento: el nucleo Flare compila codigo GPU ejecutable para SM121, prepara su propia condicion de texto vacia para la guia libre de clasificador y expone un contrato de servidor nativo. El export incluye verificacion de firma del publisher (huella SHA-256 esperada de la clave publica `0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`) y el runtime recomendado es la rama `hyperflare-inference` de NVIDIA con commit `c07d799053a16500a90d4061ebb54ed0287a5a3d`. No se indica en la informacion si el modelo base paso por RLHF, DPO o tecnicas de destilacion.

## Capacidades

- Edicion de imagenes por instruccion en lenguaje natural: cambia atributos concretos (por ejemplo, el color de un objeto) y preserva elementos no mencionados (fondo, iluminacion, ruedas en el ejemplo de la model card).
- Tarea image-to-image con una imagen de referencia y un prompt de edicion.
- Resoluciones de salida soportadas: 1024x1024, 1248x832, 832x1248, 1280x768, 768x1280, 768x768 y modo `auto` segun la referencia.
- Control de calidad de generacion: `num_inference_steps` de 1 a 64 (por defecto 40), `core_parameters.true_cfg_scale` de 1 a 10 (por defecto 4.0) y `seed` opcional para comparaciones reproducibles.
- Formatos de salida: PNG, JPEG y WebP, con respuesta en `b64_json`.
- Multilingue: soporte de ingles y chino.
- Despliegue con servidor HTTP nativo (`POST /v1/images/edits`), concurrencia maxima configurada en 2 y limite de memoria de 70 GB en el ejemplo.
- No se mencionan capacidades de tool calling, razonamiento multi-paso, agentes, modo de pensamiento, vision adicional ni audio.

## Casos de uso

- Retoque de producto en comercio electronico: cambiar el color, el envase o la etiqueta de un articulo manteniendo el fondo y la iluminacion inalterados, gracias a la instruccion con preservacion explicita y a las cinco resoluciones no cuadradas (1248x832, 832x1248, 1280x768, 768x1280) adaptadas a formatos de catalogo.
- Edicion fotografica ligera en local: sustituir fondos o corregir detalles sobre fotos personales sin salir a servicios en la nube, ejecutando el modelo en un DGX Spark con 128 GB de memoria compartida.
- Prototipado de variantes creativas: generar multiples versiones de una imagen base con distinta paleta o mobiliario usando `seed` fijo para comparar y `n=1` en el camino probado.
- Automatizacion de marketing: adaptar una creatividad matriz a formatos cuadrado (1024x1024), horizontal (1280x768) y vertical (768x1280) mediante el parametro `size` y el modo `auto`.
- Canalizacion de pruebas visuales de concepto: editar renders o capturas para validation de diseno antes de pasar a produccion, con el limite conocido del modelo para errores de contexto (revisar cambios no deseados alrededor del sujeto editado).
- Pipeline de anonimizacion o limpieza de imagenes: retirar o sustituir elementos identificables en fotos de archivo con instrucciones que pidan conservar el resto de la escena, siempre que la instruccion quepa en los 1.536 tokens de entrada.
- Integracion en herramientas internas: exposer el endpoint `POST /v1/images/edits` en loopback con autenticacion propia para un flujo de edicion interactivo en una maquina de un solo usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no aparece MMLU, HumanEval, GSM8K ni metricas de calidad de imagen como FID o CLIP en la model card).

Datos de rendimiento medidos por el autor en el servidor GB10:

| Metrica | Valor |
|---|---|
| Peticion en arranque en frio | ~302 segundos (de los cuales 21,5 s son de inicio nativo) |
| Pico de memoria GPU observado | 59.275 MiB |
| Resolucion de salida validada | 1024 x 1024 PNG |
| Ediciones validadas | 3 ediciones separadas, una a una |
| Ranuras de peticion configuradas | 2 (max-concurrency 2) |
| Pasos por defecto | 40 |
| true_cfg_scale por defecto | 4.0 |

## Requisitos de hardware

- VRAM estimada: el autor reporta un pico observado de 59.275 MiB (~58 GB) en BF16 con las pruebas realizadas y recomienda un limite de memoria de 70 GB (`--memory-limit 70g`).
- Hardware objetivo: una sola GPU GB10 (SM121) del DGX Spark, con Linux AArch64. El ejemplo de lanzamiento usa `--gpus 0 --tensor-parallel 1`.
- No se mencionan GPU alternativas (A100, H100, RTX 4090) ni se indica que el export funcione en GPU consumer con menos de 60 GB de VRAM.
- Opciones de despliegue: runtime NVIDIA `flare` (rama `hyperflare-inference`, commit `c07d799053a16500a90d4061ebb54ed0287a5a3d`) con verificacion de pesos `--verify-weights` y claves del publisher; no se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: ~302 s por peticion en arranque en frio; no se reporta tasa de peticiones en regimen estable ni throughput sostenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-Edit-2509-FLARE (este export) | no disponible | 1.536 tokens | Apache 2.0 | Hugging Face, rama `gb10`; solo BF16 para SM121 |
| Qwen/Qwen-Image-Edit-2509 (base) | no disponible | no disponible | Apache 2.0 | Hugging Face (punto de control original de Qwen) |

No se dispone en la informacion proporcionada de otros modelos comparables (ni de sus datos de parametros, contexto o rendimiento), por lo que la comparativa queda limitada al propio export frente a su punto de control original.

## Limitaciones y advertencias

- El propio autor lo califica como "concept build": no esta plenamente optimizado ni probado; solo se validaron tres ediciones en una sola GPU y con una peticion a la vez.
- La ejecucion requiere revisar el perfil de verificacion publico y la guia de firma de Flare antes de aprobar el publisher, ya que el nucleo contiene codigo GPU ejecutable. La huella SHA-256 esperada de la clave publica es `0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`.
- Compatibilidad restringida: se indica Linux AArch64 y GPU GB10 (SM121); no hay evidencia de funcionamiento con otras GPU ni con otras precisiones que no sean BF16.
- Riesgo de cambios no deseados en la imagen: la model card recomienda revisar explicitamente la salida alrededor del sujeto editado.
- Limite de entrada de 1.536 tokens (plantilla mas imagen): las instrucciones deben ser concisas; no se admiten `negative_prompt`, `guidance_scale` ni mascaras.
- Capacidad nativa de dos ranuras y pruebas realizadas de una en una: no hay garantias de comportamiento bajo carga concurrente alta.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas: solo ingles y chino; no se indica soporte de castellano.
- Licencia Apache 2.0: permisiva, sin restricciones especificas de uso comercial indicadas, aunque deben cumplirse las condiciones del copyright y el archivo NOTICE del repositorio.
- El endpoint de ejemplo se enlaza a `127.0.0.1` sin advitirse autenticacion; no exponer a redes no confiables sin proteccion adicional.
- Precaucion operativa: el arranque en frio puede superar los 300 segundos, por lo que en produccion se necesita un cliente con timeout amplio (el ejemplo usa 900 s).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YannickGaspar/Qwen-Image-Edit-2509-FLARE
- Rama con el nucleo GB10: https://huggingface.co/YannickGaspar/Qwen-Image-Edit-2509-FLARE/tree/gb10
- Documentacion de despliegue y validacion: https://huggingface.co/YannickGaspar/Qwen-Image-Edit-2509-FLARE/blob/main/GB10.md
- Creditos y avisos de terceros: https://huggingface.co/YannickGaspar/Qwen-Image-Edit-2509-FLARE/blob/main/THIRD_PARTY_NOTICES.md
- Model card original de Qwen (copia en el repo): https://huggingface.co/YannickGaspar/Qwen-Image-Edit-2509-FLARE/blob/main/upstream/README.md
- Perfil de verificacion del publisher: https://huggingface.co/YannickGaspar/Qwen-Image-Edit-2509-FLARE/blob/main/publisher.json
- Licencia: https://huggingface.co/YannickGaspar/Qwen-Image-Edit-2509-FLARE/blob/main/LICENSE
- Aviso legal: https://huggingface.co/YannickGaspar/Qwen-Image-Edit-2509-FLARE/blob/main/NOTICE
- Modelo base Qwen/Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Revision concreta del punto de control Qwen citada: https://huggingface.co/Qwen/Qwen-Image-Edit-2509/tree/d3968ef930e841f4c73640fb8afa3b306a78167e
- Equipo Qwen: https://huggingface.co/Qwen
- Runtime NVIDIA HyperFlare usado en las pruebas: https://github.com/NVIDIA/hyperflare-inference/tree/c07d799053a16500a90d4061ebb54ed0287a5a3d
- Guia de firma de Flare: https://github.com/NVIDIA/hyperflare-inference/blob/c07d799053a16500a90d4061ebb54ed0287a5a3d/docs/signing.md
- Receta original de difusion de Local Inference Lab (commit): https://github.com/local-inference-lab/hyperflare-diffusion-recipes/commit/daa1b65eb5265982eee2f132b620db3bc7a8f65a
- Receta original de difusion de Local Inference Lab (arbol): https://github.com/local-inference-lab/hyperflare-diffusion-recipes/tree/84dc2b05606f39504a5a2aa3058985f765a908f7/hyperflare_diffusion_recipes/recipes/qwen_image_edit
- Perfil del autor: https://huggingface.co/YannickGaspar
