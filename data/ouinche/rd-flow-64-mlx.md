# Ouinche/rd-flow-64-mlx

## Resumen

RD Flow 64 es un transformer de flow matching de 271 millones de parametros especializado en generar pixel art de 64×64 píxeles donde cada píxel corresponde exactamente a un color de paleta o a transparencia. Lo desarrolla Astropulse / Retro Diffusion, y este repositorio concreto es un port no oficial a MLX (Apple Silicon) realizado por el usuario Ouinche a partir del modelo original `Retro-Diffusion/rd-flow-64`. El modelo esta pensado para producir sprites y assets de videojuego con fidelidad de paleta estricta, algo que los modelos de difusion convencionales no garantizan.

La relevancia practica del modelo reside en su condicionamiento textual: utiliza las primeras 27 capas de Qwen3-VL-4B-Instruct como lector de prompts, lo que permite descripciones largas y detalladas (90-240 palabras) en lugar de etiquetas cortas. El port MLX anade la posibilidad de ejecutar el modelo en Macs con memoria unificada, con tiempos de generacion de 3,4-7,8 segundos por imagen y un pico de memoria de aproximadamente 6,8-6,95 GB.

El modelo no es de proposito general: es un generador text-to-image de dominio muy restringido (pixel art de 64×64), con licencia no comercial para los pesos y sin datos publicados de benchmarks estandar. Su utilidad esta en pipelines de creacion de assets 2D para juegos, no en tareas de lenguaje, razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT con flow matching (271M parametros); lector de prompts basado en las primeras 27 capas de Qwen3-VL-4B-Instruct |
| Parametros totales | 271M (DiT) + lector de prompts (27 capas de Qwen3-VL-4B, pre-cuantizado q8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el lector de prompts acepta descripciones de 90-240 palabras) |
| Tipos de cuantizacion | DiT en fp16 y bf16; lector de prompts pre-cuantizado q8 (grupo 64) |
| Idiomas soportados | No disponible (prompts en lenguaje natural, ejemplos en ingles) |
| Licencia | RD Flow 64 Model License v1.0 (no comercial para los pesos; los outputs generados son del usuario y pueden usarse comercialmente; prohibido entrenar otros modelos con los outputs). El codigo del port es MIT; el text encoder es Apache-2.0 |
| Formato de pesos | safetensors (DiT fp16), lector de prompts cuantizado q8; libreria MLX |

## Arquitectura y entrenamiento

El componente generativo es un transformer DiT de 271M parametros entrenado con flow matching, que opera sobre una salida de 64×64 píxeles en RGBA donde cada píxel se restringe a un color exacto de paleta o a transparencia. El condicionamiento textual no usa CLIP ni T5, sino las primeras 27 capas de Qwen3-VL-4B-Instruct, el mismo lector de prompts con el que se entreno el modelo original. Esto explica que las captions deban ser descripciones largas y literales (90-240 palabras) en lugar de etiquetas cortas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; la model card no los detalla. La innovacion tecnica destacable es la fidelidad de paleta: el modelo no aproxima colores, sino que cada píxel generado es un color exacto de la paleta o transparente, lo que lo hace apto para sprites de videojuego sin post-procesado de reduccion de color. El port MLX reproduce la implementacion PyTorch original con paridad verificada: misma silueta (IoU de alpha 1.000), mas del 93% de píxeles exactos y diferencias residuales atribuibles al redondeo bf16/q8.

## Capacidades

- Generacion text-to-image de pixel art a 64×64 píxeles en RGBA con paleta exacta y fondo transparente opcional.
- Condicionamiento mediante descripciones largas y detalladas (90-240 palabras) gracias al lector Qwen3-VL-4B.
- Control de semilla, numero de pasos de flow (por defecto 16) y escala de guidance (por defecto 4.0).
- Generacion de sprites de sujeto unico con margen claro, adecuada para assets de juego.
- Salida con canal alfa para composicion directa sobre fondos.
- Ejecucion en Apple Silicon mediante MLX, con precision fp16 o bf16.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.

## Casos de uso

- Creacion de sprites para videojuegos 2D: el modelo genera directamente assets de 64×64 con paleta exacta y transparencia, listos para importar en motores como Godot o Unity sin reduccion de color posterior.
- Prototipado rapido de assets: con 3,4-7,8 segundos por imagen en Apple Silicon, un disenador puede iterar decenas de variantes de un objeto (pocion, espada, cofre) cambiando semilla y prompt en una sola sesion.
- Generacion de iconos y objetos de inventario: la salida RGBA con margen claro encaja en interfaces de juego que requieren iconos cuadrados con fondo transparente.
- Poblar tilesets y decorados: prompts descriptivos permiten generar variaciones de un mismo motivo (casas, arboles, naves) manteniendo coherencia de estilo pixel art.
- Flujos de trabajo en Mac sin GPU dedicada: el port MLX permite ejecutar el modelo en un Mac con 16 GB de memoria unificada, con un pico de unos 6,9 GB, sin necesidad de tarjeta grafica NVIDIA.
- Integracion en herramientas de escritorio: la CLI (`python rdflow_mlx.py <repo> "<caption>" out.png`) y la API Python permiten incorporar la generacion a editores de sprites o plugins de aplicaciones de diseno.
- Generacion de mascotas y personajes para prototipos de marca: los ejemplos de la model card (oso con sudadera naranja, caballero, gato mago) muestran su uso para pruebas de concepto visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo no es de lenguaje y la model card no reporta metricas de ese tipo. Los unicos datos de rendimiento son tiempos de inferencia y paridad con la implementacion original:

| Metrica | FP16 DiT + lector q8 | BF16 DiT + lector q8 |
|---|---|---|
| Carga del modelo (M1, 16 GB) | 9,2 s | 6,3 s |
| Generacion por imagen (M1, 16 steps, guidance 4.0) | 7,2-7,8 s | 7,1-7,4 s |
| Generacion por imagen (M4 Pro VM, 16 GB) | No medido | 3,4-5,5 s |
| Pico de memoria (M4 Pro VM) | No medido | 6,78-6,95 GB |
| Paridad con PyTorch original (bf16) | — | IoU de alpha 1.000, >93% de píxeles exactos |

## Requisitos de hardware

- VRAM/memoria estimada: pico de 6,78-6,95 GB de memoria unificada en Apple M4 Pro con el lector q8 y DiT bf16; en M1 de 16 GB funciona sin swap.
- GPU recomendadas: Apple Silicon (M1, M4 Pro y superiores) mediante MLX; no se documenta soporte para CUDA en este port.
- Cabe en consumer GPU: si, en Macs con al menos 16 GB de memoria unificada; no se dispone de datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: libreria MLX (`rdflow_mlx.py`), CLI incluida en el repositorio y la aplicacion DiffusionBear v0.5.3 (motor `rd-flow-64`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,4-5,5 s por imagen en M4 Pro VM y 7,1-7,8 s en M1, con 16 pasos de flow y guidance 4.0; la carga inicial es de 1,6-9,2 s segun configuracion y cache.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RD Flow 64 (este port MLX) | 271M (DiT) + lector Qwen3-VL-4B (27 capas, q8) | 64×64 RGBA, paleta exacta | Descripciones de 90-240 palabras | No comercial para pesos; outputs comercializables | Hugging Face (MLX) |
| RD Flow 64 original (PyTorch) | 271M (DiT) + mismo lector | 64×64 RGBA, paleta exacta | Descripciones de 90-240 palabras | No comercial para pesos; outputs comercializables | Hugging Face y GitHub (Retro Diffusion) |
| Modelos de difusion generalistas (p. ej. Stable Diffusion) | Cientos de millones a miles de millones | 512×512 o superior | Etiquetas cortas o prompts medios | Variable (a menudo permisiva) | Amplia |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, resolucion, licencia y disponibilidad.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera pixel art de 64×64; no sirve para imagenes de alta resolucion ni para otros estilos.
- Licencia no comercial para los pesos: el uso comercial del modelo esta prohibido; solo los outputs generados son del usuario y pueden usarse comercialmente, pero no para entrenar otros modelos.
- Dependencia del lector de prompts: el rendimiento depende de descripciones largas y literales; prompts cortos o ambiguos degradan la calidad.
- Riesgo de alucinacion visual: como modelo generativo, puede producir sprites con anatomias o composiciones incoherentes, especialmente con sujetos complejos.
- Idiomas: no se documenta soporte multilingue; los ejemplos y la guia de prompting estan en ingles.
- Precaucion con fp16: el autor original advierte de desbordamiento en fp16 en algunos backends (MPS); en MLX/Metal funciona, pero bf16 sigue siendo la precision de referencia.
- Port no oficial: este repositorio es un derivado de terceros, no mantenido por Astropulse; la paridad verificada es buena pero no garantiza identidad total con el modelo original.
- Sin datos de sesgos: la model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Fecha de creacion futura en los metadatos (2026-11-30), lo que sugiere que los datos del repositorio deben tratarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ouinche/rd-flow-64-mlx
- Modelo original: https://huggingface.co/Retro-Diffusion/rd-flow-64
- Licencia del modelo original: https://huggingface.co/Retro-Diffusion/rd-flow-64/blob/main/LICENSE.md
- Codigo original (MIT): https://github.com/Retro-Diffusion/rd-flow-64
- Lector de prompts: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de prompting del modelo original: `PROMPTING.md` en el repositorio original
