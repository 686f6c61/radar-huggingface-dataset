# Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-3bit es una cuantizacion en 3 bits (formato MLX) del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por Xylolabs en diciembre de 2026. El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion dedicado (ViT-G/14 de unos 1,8B), disenado para flujos de trabajo agente y generacion de codigo con enfasis en despliegue local eficiente.

La cuantizacion emplea grupos de 64 con escalas BF16 y mantiene todos los pesos de vision, adaptadores y proyeccion en BF16 (809 tensores), lo que preserva la calidad de las capacidades multimodales mientras reduce el peso del language model a 16,033 GB. Segun las mediciones del autor, esta variante obtiene una divergencia KL media de 0,124522 y un 87,11% de acuerdo top-1 frente al modelo BF16, frente al 93,13% del 4-bit y el 98,26% del 8-bit.

Es relevante ahora porque permite ejecutar un modelo de clase 30B con capacidad multimodal (imagen y video de entrada) y contexto de 1M+ tokens en Apple Silicon con 24 GB o mas de memoria unificada, algo inviable con los pesos BF16 completos. El modelo base incorpora entrenamiento de contexto extendido, destilacion consciente de cuantizacion y decodificacion especulativa para acelerar la inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 3-bit MLX, grupos de 64, escalas BF16; vision/adaptador/proyeccion en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 16,1 GB en repositorio |
| Atencion | Patron repetido [Local, Local, Local, Global], ventana deslizante 2048, atencion con compuerta |
| Cabezas de atencion | 32 Q / 2 KV (GQA 16:1), dimension 128 |
| Dimension oculta | 6656, 52 capas |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales max. por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal denso de 52 capas y dimension oculta 6656, con un patron de atencion que alterna tres capas locales y una global con ventana deslizante de 2048 y atencion con compuerta. La atencion usa GQA con relacion 16:1 (32 cabezas de consulta y 2 de clave/valor) y RoPE con theta 500.000 aplicado solo en las capas locales. El FFN es SwiGLU con dimension intermedia de 19.968. Un codificador de vision ViT-G/14 de unas 1,8B de parametros (50 capas, ancho 1536, patch 14) se encarga de procesar las entradas visuales, con hasta 4.096 tokens visuales por imagen.

Muse Glimmer 1.5 introduce mejoras sobre la arquitectura de Muse Glimmer 1.0: contexto ampliado a 1M+ tokens mediante entrenamiento de contexto extendido, razonamiento mas conciso con trazas mas cortas y secuencias de llamadas a herramientas mas eficientes, e inferencia local acelerada combinando destilacion consciente de cuantizacion con decodificacion especulativa. Los datos de entrenamiento proceden de contenido multimodal de fuentes publicas y datos cedidos por terceros; la model card no detalla el numero de tokens ni si hubo etapas de RLHF o DPO, por lo que no se puede confirmar el pipeline de alineamiento. La cuantizacion de Xylolabs no reentrena el modelo: aplica cuantizacion de 3 bits con grupos de 64 sobre los pesos del language model y deja el codificador de vision, adaptadores y proyeccion en BF16.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con trazas de razonamiento mas concisas que la version 1.0.
- Generacion de codigo y tareas de programacion complejas en flujos agente.
- Uso de herramientas y llamadas a funciones (tool calling), optimizado para secuencias de llamadas mas breves.
- Comprension multimodal nativa: imagen y video como entrada, con hasta 4.096 tokens visuales por imagen.
- Manejo de contexto largo de 1M+ tokens para tareas prolongadas de codigo y agentes.
- Capacidad conversacional multi-turno (pipeline image-text-to-text, tag conversational).
- Soporte de inferencia local acelerada mediante decodificacion especulativa en hardware compatible.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Asistente de codigo local: el modelo puede integrarse en entornos como mlx-vlm en un Mac de 24 GB o mas para completar, refactorizar y revisar codigo sin salir de la maquina; su contexto de 1M+ tokens permite alimentarlo con repositorios enteros o historiales largos de cambios.
- Agentes autonomos multi-paso: con soporte de tool calling y trazas de razonamiento reducidas, es adecuado para bucles de planificacion-ejecucion que invocan APIs e interpretan resultados de herramientas con menor coste computacional por tarea.
- Analisis de imagenes y documentos tecnicos: el codificador ViT-G/14 y los 4.096 tokens visuales por imagen permiten transcribir diagramas, capturas de pantalla de errores o tablas escaneadas y convertirlas en codigo, explicaciones o acciones.
- Revision de video para depuracion o soporte: la entrada de video nativa sirve para analizar grabaciones de sesiones, tutoriales de reproduccion de bugs o demostraciones de interfaz y extraer pasos accionables.
- Atencion al cliente tecnica: conversaciones multi-turno con contexto largo que combinan texto e imagenes (capturas del usuario) para diagnosticar incidencias sin perder el historial.
- Migracion y modernizacion de bases de codigo: con 1M+ tokens de contexto y entrenamiento de contexto extendido, el modelo puede razonar sobre multiples archivos y dependencias en una misma ventana para planificar refactorizaciones.
- Prototipado de agentes en Apple Silicon: la cuantizacion 3-bit en MLX define la variante de menor huella para equipos con memoria limitada, util para equipos que desarrollan y prueban agentes localmente antes de escalar a despliegues mayores.

## Benchmarks y rendimiento

La informacion disponible incluye una evaluacion de fidelidad de la cuantizacion frente al modelo BF16, medida en NVIDIA GB10 sobre WikiText-2, chat y texto reservado, con fragmentos de 512 tokens (8-bit evaluado en FP16 para emparejar sus escalas):

| Cuantizacion | Pesos (GB) | KL media | Top-1 medio | Notas |
|---|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | Por debajo de 4,5 bpw; para entornos con memoria limitada |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13% | Variante intermedia |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | Mayor fidelidad |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26% | Maxima fidelidad de la serie |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos 3-bit ocupan 16,033 GB (16,1 GB de repositorio); con cache KV y buffers de ejecucion se recomienda Apple Silicon con 24 GB o mas de memoria unificada, segun el propio autor.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB+ de memoria unificada; la evaluacion de precision del autor se realizo en NVIDIA GB10, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta; con el contexto completo de 1M de tokens los requisitos de cache KV crecen y pueden superar las configuraciones de 24 GB.
- Opciones de despliegue: biblioteca mlx y mlx-vlm (full-precision BF16 del modelo base); no hay soporte nativo de Muse Glimmer 1.5 en motores upstream segun la guia temporal del modelo base.
- Latencia y throughput: no disponibles de forma numerica; la model card menciona decodificacion especulativa y destilacion consciente de cuantizacion como aceleradores de inferencia local.
- Nota de comparacion dentro de la serie: 4-bit ocupa 19,514 GB y 8-bit 33,441 GB, lo que da una referencia de escalado de memoria si el contexto largo obliga a subir de precision o de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-3bit | ~29,6B | 1M+ | 3-bit MLX | KL 0,124522; top-1 87,11% | Apache-2.0 | HF, mlx-vlm |
| Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 1M+ | 4-bit MLX | KL 0,036091; top-1 93,13% | Apache-2.0 | HF, mlx-vlm |
| Muse-Glimmer-1.5-30B-MLX-8bit | ~29,6B | 1M+ | 8-bit MLX | KL 0,001223; top-1 98,26% | Apache-2.0 | HF, mlx-vlm |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Sin cuantizar | Referencia | Apache-2.0 | HF |

No se dispone en la informacion aportada de modelos comparables de otros autores de la misma categoria (30B multimodal con contexto 1M+) con datos verificables, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Perdida de precision cuantizable: el acuerdo top-1 del 87,11% frente a BF16 implica que, en tareas sensibles a la precision (codigo, matematicas o razonamiento largo), pueden aparecer errores adicionales respecto a las variantes 4-bit, 6-bit o 8-bit.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en contexto largo; no se han publicado tasas de alucinacion en la informacion disponible.
- Contexto e idiomas: aunque se anuncia 1M+ tokens, el uso practico a esa longitud elevara la memoria necesaria por cache KV; no hay datos publicados de idiomas soportados ni de calidad multilingue.
- Licencia: pesos upstream bajo Apache-2.0, pero el autor remite a LICENSE y a USAGE_POLICY.md; conviene revisar USAGE_POLICY.md antes de uso comercial en produccion. Los checkpoints cuantizados tienen copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Formato restringido: el checkpoint es MLX, por lo que no se ejecuta directamente en vLLM, llama.cpp o TGI; requiere Apple Silicon y las bibliotecas mlx/mlx-lm/mlx-vlm.
- Soporte ecosistemico limitado: el modelo base incorpora una guia temporal de inicio porque el soporte nativo de Muse Glimmer 1.5 aun no existe en motores upstream; la integracion puede requerir trabajo adicional.
- Cifras de parametros y memoria: los recuentos de parametros del repositorio no estan verificados y la VRAM real depende del contexto y de la configuracion de cache KV elegida.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Variante 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guia de ejecucion de la cuantizacion: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-3bit/
- Biblioteca mlx-vlm (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Codificador de percepcion (paper): https://arxiv.org/abs/2504.13181
- Paper adicional citado en tags: https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
