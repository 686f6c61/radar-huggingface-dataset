# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp

## Resumen

Este repositorio no contiene un modelo completo, sino una cabecera de predicción multi-token (MTP, *multi-token prediction*) cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario shinmegamiboson bajo el paraguas del proyecto LookAtMyQuant. Se trata de un artefacto de 373,6 MB que empaqueta en 3 bits la cabecera MTP nativa de Qwen4 para acelerar la decodificación especulativa, reduciendo el peso de 1,72 GB en BF16 a 373,6 MB (4,6 veces menos) y un 24 % menos que un GGUF Q4_K de 490 MB.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token, desarrollado por el equipo Qwen (Alibaba). Esta cabecera MTP es la pieza que permite al runtime LookAtMyQuant generar varios tokens candidatos por paso de verificación, y su relevancia radica en que mantiene la tasa de aceptación del original en 16 bits (3,054 tokens por paso de verificación) con una fracción del espacio en disco y de la memoria.

El artefacto está pensado exclusivamente para su uso con el runtime `lookatmyquant >= 0.7.0`, que lo carga automáticamente en los checkpoints completos de Qwen4 (tiers de 11,8 GB, 14,0 GB y 18,6 GB). En una H100 80 GB, combinado con el checkpoint de 14,0 GB, eleva la decodificación voraz de 63,30 a 84,67 tokens/s (1,34 veces) con 15,70 GB de memoria de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabecera MTP (multi-token prediction) cuantizada mediante trellis de filas rotadas (`rtr3`); el modelo base Qwen4-35B-A3B es un transformer MoE con atención dispersa |
| Parametros totales | No disponible para la cabecera; el modelo base declara 35B totales |
| Parametros activos | No disponible para la cabecera; el modelo base declara ~3B activos (MoE con 256 expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits en formato `rtr3` (trellis de filas rotadas); referencia comparativa con BF16 de 16 bits y GGUF Q4_K de 4 bits |
| Idiomas soportados | `en` (inglés), según la model card |
| Licencia | No disponible |
| Formato de pesos | Paquete trellis propietario del runtime LookAtMyQuant (no safetensors ni GGUF estándar) |
| Tamano del artefacto | 373,6 MB |
| Libreria / runtime | `trellis`, `lookatmyquant >= 0.7.0` |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Aceleracion de decodificacion | Hasta 1,37× (profundidad 1) y 1,34× (profundidad 3) frente a decodificacion sin MTP en H100 |

## Arquitectura y entrenamiento

La cabecera MTP nativa de Qwen4 ejecuta una capa de atención dispersa y una capa MoE de 256 expertos por cada paso de borrador, lo que la hace mucho más eficiente en GPU que un *drafter* Eagle-3 denso de dos capas, que necesita ejecutar dos decodificadores densos completos en cada paso y depende de una destilación previa con caché pequeña. El empaquetado `rtr3` aplica una cuantización trellis de filas rotadas a 3 bits sobre los pesos de esa cabecera, preservando la fidelidad de las predicciones.

No se dispone de información sobre el proceso de entrenamiento de la cabecera MTP original (número de tokens, composición del dataset, uso de RLHF o DPO). La model card solo documenta el proceso de cuantización y las mediciones de aceptación y velocidad. La innovación técnica destacable es la combinación de cuantización trellis de 3 bits con decodificación especulativa de profundidad configurable (1 a 4 tokens por paso) y muestreo por rechazo sin pérdida (Leviathan–Chen) cuando se usa `--temp 1.0`.

## Capacidades

- Generación de texto y razonamiento en inglés, heredados del modelo base Qwen4-35B-A3B.
- Decodificación especulativa con profundidad configurable (1, 3 o 4 tokens por paso de verificación).
- Compatibilidad con decodificación voraz (`--temp 0`) y con muestreo por rechazo sin pérdida (`--temp 1.0 --top-p 0.95 --top-k 20`).
- Carga automática en los checkpoints completos de Qwen4 a través de `manifest.json["mtp_repo"]`.
- Activación opcional (`--mtp`) en las particiones de streaming para móvil y desactivación explícita (`--no-mtp`) en cualquier modelo.
- Soporte de ejecución en NVIDIA CUDA y en Apple Silicon vía MLX.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible; dependen del modelo base y no de esta cabecera.

## Casos de uso

- Aceleración de inferencia en producción sobre GPU: desplegar Qwen4-35B-A3B con el checkpoint de 14,0 GB y esta cabecera MTP permite pasar de 63,30 a 84,67 tokens/s en una H100, lo que reduce coste por token en servicios de generación de texto.
- Servicios de razonamiento matemático interactivo: la cabecera mantiene una aceptación del 84,6 % en el primer paso con prompts de matemáticas, por lo que es adecuada para asistentes que resuelven ecuaciones paso a paso con baja latencia percibida.
- Generación de código en asistentes de IDE: con aceptación del 68,4 % en el segundo paso y 52,4 % en el tercero, la decodificación especulativa acelera la escritura de fragmentos de código sin degradar la calidad del muestreo.
- Despliegue en Apple Silicon para desarrollo local: el runtime MLX permite usar la cabecera en portátiles con chip Apple, útil para prototipado y evaluación antes de pasar a GPU.
- Evaluación de pipelines de decodificación especulativa: sirve como referencia para comparar cabeceras MTP nativas frente a drafters Eagle-3 en términos de aceptación por paso y throughput.
- Streaming en dispositivos con memoria limitada: las particiones móviles de 3,5-17,1 GB y 5,3-17,5 GB pueden activar la cabecera con `--mtp` manteniendo un pico de RAM estricto.
- Investigación sobre cuantización trellis: el artefacto documenta el comportamiento de `rtr3` frente a `rtr2` y `rtr4`, lo que permite estudiar el compromiso entre tamaño, aceptación y velocidad.

## Benchmarks y rendimiento

Resultados medidos en una NVIDIA H100 80 GB con el checkpoint de 14,0 GB y `lookatmyquant v0.7.0`, sobre seis prompts retenidos (1536 tokens por brazo, decodificación voraz):

| Brazo especulativo | Tamano (MB) | Profundidad | Acept. paso 1 | Acept. paso 2 | Acept. paso 3 | Tokens por verificacion | Velocidad (tok/s) | Aceleracion | Memoria pico (GB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sin MTP (`--no-mtp`) | 0,0 | 0 | — | — | — | 1,000 | 63,30 | 1,00× | 14,89 |
| Eagle-3 4 bits antiguo | 51,9 | 1 | 43,0 % | — | — | 1,430 | 59,44 | 0,94× | 15,48 |
| Eagle-3 4 bits antiguo | 51,9 | 3 | 37,7 % | 16,1 % | 4,3 % | 1,581 | 43,44 | 0,69× | 15,45 |
| MTP nativo BF16 sin tocar | 1717,3 | 3 | 83,4 % | 68,3 % | 53,1 % | 3,048 | 70,64 | 1,12× | 16,98 |
| MTP nativo `rtr2` | 273,0 | 3 | 82,6 % | 65,8 % | 53,0 % | 3,014 | 84,47 | 1,33× | 15,60 |
| MTP nativo `rtr3` (este repo) | 373,6 | 1 | 87,0 % | — | — | 1,870 | 86,94 | 1,37× | 15,70 |
| MTP nativo `rtr3` (este repo) | 373,6 | 3 (por defecto) | 84,6 % | 68,4 % | 52,4 % | 3,054 | 84,67 | 1,34× | 15,70 |
| MTP nativo `rtr3` (este repo) | 373,6 | 4 | 83,3 % | 67,6 % | 53,2 % | 3,459 | 73,13 | 1,16× | 15,70 |
| MTP nativo `rtr4` | 474,3 | 3 | 83,6 % | 68,4 % | 53,0 % | 3,050 | 82,53 | 1,30× | 15,80 |

Verificación en instalación limpia desde los pesos publicados (3 prompts de razonamiento, objetivo de 14,0 GB):

| Modo de muestreo | Velocidad sin MTP (tok/s) | Velocidad con MTP `rtr3` (tok/s) | Aceleracion | Acept. paso 1 | Acept. paso 2 | Acept. paso 3 | Tokens por verificacion | Memoria pico (GB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Voraz (`temp=0`) | 63,88 | 74,66 | 1,17× | 82,1 % | 64,1 % | 46,2 % | 2,923 | 15,64 |
| Pensamiento por defecto (`temp=1.0, top_p=0.95, top_k=20`) | 63,52 | 69,51 | 1,09× | 80,2 % | 61,6 % | 47,2 % | 2,890 | 15,61 |

## Requisitos de hardware

- VRAM estimada: 15,70 GB de pico en H100 con el checkpoint de 14,0 GB y la cabecera `rtr3` a profundidad 3; 15,64 GB en modo voraz.
- GPU recomendadas: NVIDIA H100 80 GB (mediciones oficiales), y por extensión A100 80 GB y GPUs con al menos 16 GB de VRAM. No se documentan pruebas en RTX 4090, pero el pico de 15,70 GB deja poco margen en tarjetas de 16 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080/4090 de 16-24 GB), siempre que se use el checkpoint de 14,0 GB; las particiones móviles permiten reducir el pico de RAM.
- Opciones de despliegue: runtime `lookatmyquant >= 0.7.0` (CUDA y MLX). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84,67 tok/s a profundidad 3 y 86,94 tok/s a profundidad 1 en H100; 74,66 tok/s en modo voraz con verificación limpia. La aceleración frente a decodificación sin MTP es de 1,34× en el mejor caso medido.

## Comparativa con modelos similares

| Cabecera / drafter | Tamano | Aceptacion paso 3 | Velocidad en H100 (tok/s) | Aceleracion | Licencia |
|---|---:|---:|---:|---:|---|
| MTP nativo `rtr3` (este repo) | 373,6 MB | 52,4 % | 84,67 | 1,34× | No disponible |
| MTP nativo `rtr2` | 273,0 MB | 53,0 % | 84,47 | 1,33× | No disponible |
| MTP nativo `rtr4` | 474,3 MB | 53,0 % | 82,53 | 1,30× | No disponible |
| MTP nativo BF16 | 1717,3 MB | 53,1 % | 70,64 | 1,12× | No disponible |
| Eagle-3 4 bits | 51,9 MB | 4,3 % | 43,44 | 0,69× | No disponible |

No se dispone de comparación con cabeceras MTP de otros modelos (por ejemplo, de la familia Qwen anterior) en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo autónomo: requiere el runtime `lookatmyquant >= 0.7.0` y un checkpoint completo de Qwen4-35B-A3B para funcionar.
- El formato de pesos es propietario (trellis `rtr3`), no safetensors ni GGUF, por lo que no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La licencia no está declarada en la información disponible, lo que impide confirmar si el uso comercial está permitido; debe verificarse con el autor y con la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Solo se declara soporte de inglés; el comportamiento multilingüe depende del modelo base y no está documentado para esta cabecera.
- Las mediciones proceden de una única configuración (H100 80 GB, checkpoint de 14,0 GB, seis prompts retenidos); el rendimiento en otras GPUs o con otros prompts puede diferir.
- La aceptación decae con la profundidad (87,0 % en el paso 1 frente a 52,4 % en el paso 3), por lo que profundidades altas no siempre compensan el coste de verificación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto específicas de esta cabecera; deben evaluarse sobre el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Checkpoint de 14,0 GB usado en las mediciones: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
