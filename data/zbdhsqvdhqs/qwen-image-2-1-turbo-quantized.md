# zbdhsqvdhqs/Qwen-Image-2.1-Turbo-Quantized

## Resumen

Qwen-Image-2.1-Turbo-Quantized es una coleccion de pesos cuantizados del modelo de generacion de imagenes Qwen-Image-2.1-Turbo, publicado por el usuario zbdhsqvdhqs en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una reempaquetadura del modelo base de Qwen (7.115 millones de parametros en el checkpoint original) en multiples formatos de cuantizacion para facilitar su despliegue en hardware de consumo. El repositorio incluye variantes GGUF, safetensors en FP8, INT8 ConvRot y NVFP4, ademas de versiones MLX de 4, 6 y 8 bits, junto con los codificadores de texto y el VAE necesarios para ComfyUI.

El modelo resuelve el problema practico de ejecutar un generador texto-a-imagen de 7B en GPUs consumer y en Apple Silicon, donde los pesos en BF16 no caben comodamente. La cuantizacion reduce el peso del difusor desde unos 14 GB hasta 4,13 GB en Q4_0 o 4,20 GB en NVFP4, manteniendo un esquema de muestreo turbo de 8 pasos de denoising con CFG 1.0.

Es relevante ahora porque el modelo base declara soporte nativo para generacion de imagenes sin filtro de seguridad integrado, y porque la comunidad de ComfyUI demanda formatos ligeros y compatibles con nodos GGUF y MLX. El autor reporta tiempos de 10 a 20 segundos por imagen de 1024 x 1024 en GPU tras el calentamiento, aunque no se especifica el hardware de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (arquitectura de generacion visual Qwen, 7B); codificador de texto Qwen3-VL 8B y VAE propio |
| Parametros totales | 7.115.124.736 (checkpoint original en safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a difusion; el codificador de texto Qwen3-VL 8B tiene su propia ventana, no especificada en la model card) |
| Tipos de cuantizacion | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), safetensors FP8, INT8 ConvRot, NVFP4, MLX 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors y GGUF; codificador de texto en BF16 e INT8; VAE en BF16 |

## Arquitectura y entrenamiento

El modelo base es un generador texto-a-imagen de 7B parametros con un pipeline de difusion turbo que emplea 8 pasos de denoising y CFG 1.0 por defecto. La model card no detalla la arquitectura interna (tipo de backbone, mecanismo de atencion ni variantes como MMDiT o DiT), por lo que esa informacion no esta disponible. El pipeline se compone de tres piezas: el difusor de 7B, un codificador de texto basado en Qwen3-VL de 8B parametros y un VAE especifico (qwen_image_2.1_vae_bf16) de 0,68 GB.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica mas alla del esquema turbo de pocos pasos. Esta ficha describe unicamente la reempaquetadura cuantizada; para detalles de entrenamiento habria que consultar la model card del modelo base Qwen/Qwen-Image-2.1-Turbo, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024 con 8 pasos de denoising y CFG 1.0.
- Multiples formatos de despliegue: GGUF para ComfyUI y stable-diffusion.cpp, safetensors FP8/INT8/NVFP4 para ComfyUI, y MLX para MFLUX en Apple Silicon.
- Integracion con ComfyUI mediante plantilla oficial "Qwen Image 2.1 Turbo - Text to Image" y nodos de carga de difusion.
- Generacion sin filtro de seguridad integrado segun declara el autor del modelo base (sin safety checker ni content filter).
- Uso en linea de comandos mediante stable-diffusion.cpp con pesos GGUF o safetensors compatibles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni entrada multimodal; el codificador Qwen3-VL 8B se usa para codificar el prompt de texto, no como modelo conversacional en este pipeline.

## Casos de uso

- Prototipado rapido de imagenes en estaciones de trabajo con GPU consumer: con Q4_K_M (4,42 GB) o NVFP4 (4,20 GB) el difusor cabe en GPUs de 8-12 GB de VRAM, permitiendo iterar prompts a 1024 x 1024 en 10-20 segundos por imagen tras el calentamiento.
- Integracion en flujos de ComfyUI para artistas y disenadores: la plantilla oficial y los nodos GGUF permiten encadenar el modelo con upscalers, ControlNet u otros nodos sin reescribir el grafo.
- Generacion por lotes en servidores con GPUs de datacenter: la variante FP8 o INT8 ConvRot ofrece mayor fidelidad que las cuantizaciones de 4 bits y se puede servir con stable-diffusion.cpp o backends compatibles.
- Despliegue en Apple Silicon: las variantes MLX de 4, 6 y 8 bits (4,00, 5,78 y 7,56 GB) permiten ejecutar el modelo en Macs con memoria unificada mediante MFLUX.
- Creacion de assets para videojuegos o entornos 3D: la generacion turbo de 8 pasos reduce el coste por imagen, lo que facilita producir variaciones de texturas o conceptos en serie.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio ofrece el mismo modelo base en siete formatos distintos, lo que permite comparar calidad frente a tamano y velocidad manteniendo la semilla fija.
- Pruebas de pipelines sin restricciones de contenido: el modelo base declara ausencia de filtro, util para entornos de investigacion controlados, aunque con las advertencias legales correspondientes.

## Benchmarks y rendimiento

La model card incluye una imagen de comparacion de benchmarks (assets/Qwen-Image-2.1-Benchmark.png) pero no se proporcionan los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Valor |
|---|---|
| Tiempo de generacion 1024 x 1024 | 10-20 s en GPU tras calentamiento (hardware no especificado) |
| Pasos de denoising | 8 |
| CFG por defecto | 1.0 |
| Sampler recomendado | Euler con schedule sigma oficial |

## Requisitos de hardware

- VRAM estimada para el difusor: 4,13 GB (Q4_0), 4,20 GB (NVFP4), 4,42 GB (Q4_K_M), 5,35 GB (Q5_K_M), 6,29 GB (Q6_K), 7,69 GB (Q8_0), 7,13 GB (FP8), 7,26 GB (INT8 ConvRot). A esto hay que sumar el codificador de texto (9,35 GB en INT8 o 17,53 GB en BF16) y el VAE (0,68 GB).
- VRAM total practica: con codificador INT8 y difusor Q4_K_M se ronda los 15 GB, por lo que una RTX 4090 (24 GB) o una RTX 4080 (16 GB) son suficientes; con codificador BF16 se necesita mas margen.
- GPUs recomendadas: RTX 4090, RTX 4080, A100, H100 para las variantes de mayor precision; GPUs de 8-12 GB pueden funcionar con difusor Q4 y codificador INT8 si el backend descarga componentes por etapas.
- Apple Silicon: variantes MLX de 4, 6 y 8 bits para MFLUX; el requisito es memoria unificada suficiente para difusor, codificador y VAE simultaneamente.
- Opciones de despliegue: ComfyUI (nodos GGUF y safetensors), stable-diffusion.cpp (GGUF y safetensors compatibles) y MFLUX (MLX).
- Latencia y throughput: 10-20 s por imagen de 1024 x 1024 en GPU segun el autor, sin especificar modelo de GPU ni si incluye la codificacion del texto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada. La model card referencia unicamente el modelo base Qwen/Qwen-Image-2.1-Turbo, del que este repositorio es una cuantizacion. No se puede establecer una comparativa numerica fiable con otros generadores texto-a-imagen sin datos publicados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-Quantized (este) | 7,115 M (difusor) | no aplica | qwen-research | Hugging Face, GGUF/safetensors/MLX |
| Qwen/Qwen-Image-2.1-Turbo (base) | 7,115 M | no aplica | qwen-research | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia qwen-research puede restringir el uso comercial; es necesario revisar los terminos exactos antes de desplegar en produccion.
- El modelo base declara generacion sin filtro de seguridad ni content filter, lo que traslada al operador toda la responsabilidad legal y etica sobre el contenido generado.
- No se documentan sesgos conocidos, pero al no haber informacion sobre el dataset de entrenamiento no se puede evaluar su comportamiento en grupos demograficos o culturales.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes incoherentes, texto ilegible o artefactos, especialmente en cuantizaciones de 4 bits.
- Las cuantizaciones agresivas (Q4_0, Q4_K_M, NVFP4, MLX 4-bit) pueden degradar la fidelidad respecto a FP8 o BF16; el autor recomienda Q4_K_M o INT8 ConvRot como punto de partida, no como sustituto de mayor precision.
- El repositorio no incluye informacion sobre idiomas soportados en los prompts; el codificador Qwen3-VL probablemente acepta varios idiomas, pero no esta confirmado en la model card.
- El tamano del repo (91,4 GB) implica descargas largas si se quieren comparar varias cuantizaciones; conviene descargar solo los ficheros necesarios.
- No hay garantia de mantenimiento ni soporte oficial por parte de Qwen; el repositorio lo mantiene un tercero (zbdhsqvdhqs) y no tiene likes ni un historial de actualizaciones (creado y actualizado el mismo dia).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zbdhsqvdhqs/Qwen-Image-2.1-Turbo-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Plantilla oficial de workflow: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_2_1_turbo_t2i.json
- GitHub del autor: https://github.com/abenzerps
- Formulario de peticiones de modelos: https://abenzerps.com/request-a-model/
- Imagen de benchmarks: ./assets/Qwen-Image-2.1-Benchmark.png (dentro del repositorio)
