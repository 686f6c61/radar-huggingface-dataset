# r0b0tlab/Inkling-2-Mini-DFlash2-EXL3-4.00bpw

## Resumen

Inkling-2-Mini-DFlash2-EXL3-4.00bpw es un modelo borrador (draft model) cuantizado para decodificación especulativa, derivado de `incoai/Inkling-2-Mini-DFlash2`, desarrollado originalmente por Inco AI. No es un modelo de lenguaje autónomo: genera tokens candidatos a partir de los estados ocultos de un modelo objetivo (`thinkingmachines/Inkling-2-Mini`) y es este último quien los verifica. Bajo verificación exacta, el borrador solo altera cuántos tokens se confirman por paso, nunca cuáles.

La versión aquí descrita ha sido reencodeda por el proyecto REXL3 a formato EXL3 con 4.0 bits por peso (codebook trellis mul1), manteniendo las normas en bf16 y convirtiendo los tensores de convolución dinámica y el selector de candidatos a fp16. El resultado ocupa 423 MB, de los cuales la mayor parte corresponde a los dos codebooks del selector de 201.024 x 256.

Su relevancia radica en que permite acelerar la inferencia del modelo objetivo Inkling-2-Mini entre 1,27x y 1,91x según la longitud del prompt, con respuestas byte a byte idénticas a las de la ejecución serie. Está pensado para integrarse en el motor REXL3 mediante el flag `--draft`, reemplazando el sidecar DSpark/MTP propio del pack objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 (block-diffusion draft model) sobre base Qwen3 |
| Parametros totales | 211.672.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (ventana del servidor de referencia) |
| Tipos de cuantizacion | EXL3 4.0 bpw (trellis mul1); normas en bf16; tensores de convolucion dinamica y selector en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (grupos EXL3: `.trellis`, `.suh`, `.svh`, `.mul1`) |

## Arquitectura y entrenamiento

El modelo es un draft model de difusión por bloques (block diffusion) perteneciente a la familia DFlash 2 de Inco AI, descrito en el paper *DFlash: Block Diffusion for Flash Speculative Decoding* (ICML 2026). Se apoya en una arquitectura base Qwen3 y opera generando borradores de tokens a partir de los estados ocultos del modelo objetivo. Incluye un selector de candidatos con dos codebooks (predecesor y sucesor) de 201.024 x 256 cada uno, y tensores de convolución dinámica. Consta de 5 capas con proyecciones q/k/v/o/gate/up/down y una capa `fc`, sumando 36 capas lineales reencodedas a EXL3.

No se ha reentrenado nada en esta derivada: la cuantización REXL3 se aplicó sin calibración (Hessiano de entrada identidad). El modelo original fue entrenado por Inco AI contra el modelo base Inkling-2-Mini (no contra el fine-tune Derisked). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa verificada por el modelo objetivo.
- Aceleración de la decodificación en modo greedy (temperatura 0) y en modo muestreado (T > 0), con resultados byte a byte idénticos a la ejecución serie.
- Soporte de ventanas de contexto largas: hasta 262.144 tokens en la configuración medida.
- Funcionamiento con el planificador por profundidad del motor REXL3, que decide cuántos borradores verificar por ronda según los costes medidos al arrancar.
- Compatibilidad con el sampler keyed del modelo objetivo para decodificación muestreada con semilla fija.
- No es un modelo autónomo: no genera texto por sí mismo, no soporta tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Aceleración de inferencia en producción con Inkling-2-Mini: desplegar el modelo objetivo junto a este draft en REXL3 con `--spec auto` para obtener speedups de 1,27x a 1,91x según la longitud del prompt, manteniendo exactitud byte a byte.
- Resumen de documentos largos: con prompts de 32K a 261K tokens, el borrador alcanza speedups de 1,47x a 1,91x, adecuado para pipelines de summarization sobre textos extensos.
- Chat multi-turno con contexto corto: en prompts de 36 tokens se mide 1,34x de aceleración, útil en asistentes conversacionales de baja latencia.
- Decodificación muestreada con temperatura: permite acelerar generación creativa (T=1.0 o 0.7) manteniendo reproducibilidad mediante semilla fija y sampler keyed del objetivo.
- Evaluación de pipelines de decodificación especulativa: sirve como referencia para medir aceptación por posición de borrador (0,64-0,78 en posiciones 1-6) y ajustar planificadores por profundidad.
- Despliegue en hardware de gama workstation: con 423 MB de peso, cabe en un NVIDIA GB10 (DGX Spark) y deja la mayor parte de la VRAM para el modelo objetivo.
- Investigación en cuantización EXL3: caso de estudio de reencoding de un draft model sin recalibración y su impacto en la tasa de aceptación.

## Benchmarks y rendimiento

Mediciones realizadas por REXL3 el 2026-11-24 en un NVIDIA GB10 (DGX Spark), con ventana de 262.144 tokens, prefix cache off, temperatura 0 (greedy), reasoning effort low, 256 tokens nuevos máximo, una ejecución por celda. Objetivo: cuantización EXL3 propia de `Blackfrost-AI/Inkling-2-Mini-Derisked` (rc-v2, no publicado).

| Prompt tokens | Serial tok/s | Con draft tok/s | Speedup |
|---|---|---|---|
| 36 | 44,61 | 59,72 | 1,34x |
| 2.425 | 43,63 | 68,60 | 1,57x |
| 8.025 | 42,30 | 53,92 | 1,27x |
| 32.025 | 35,99 | 52,93 | 1,47x |
| 128.024 | 22,97 | 34,48 | 1,50x |
| 261.025 | 15,36 | 25,74 | 1,68x |
| 261.029 | 15,40 | 29,42 | 1,91x |

Borradores aceptados por ronda de verificación (greedy):

| Prompt tokens | Aceptados / rondas |
|---|---|
| 36 | 1,77 (163 / 92) |
| 2.425 | 2,45 (181 / 74) |
| 8.025 | 1,80 (158 / 88) |
| 32.025 | 1,93 (168 / 87) |

Aceptación por posición de borrador (pooled 36 / 2.4K / 8K):

| Posicion | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Aceptados / alcanzados | 191/254 (0,75) | 135/191 (0,71) | 87/135 (0,64) | 40/59 (0,68) | 24/34 (0,71) | 18/23 (0,78) | 7/7 |

Decodificación muestreada (T > 0), misma configuración, top-p 1.0, top-k off, semilla fija:

| Prompt tokens | Temperatura | Serial tok/s | Con draft tok/s | Speedup |
|---|---|---|---|---|
| 36 | 1,0 | 44,25 | 58,66 | 1,33x |
| 2.425 | 1,0 | 43,84 | 55,93 | 1,28x |
| 8.025 | 0,7 | 41,58 | 57,08 | 1,37x |
| 32.025 | 1,0 | 35,89 | 46,14 | 1,29x |

Una ronda de borrador medida al arrancar: 3,0 ms. Todas las respuestas fueron byte a byte idénticas (MD5 del texto) entre ejecución serie y con borrador. No se han medido el objetivo base Inkling-2-Mini ni respuestas más largas.

## Requisitos de hardware

- VRAM estimada para el draft: aproximadamente 0,4 GB en formato EXL3 4.0 bpw (peso del repo: 423 MB), más overhead de ejecución.
- La VRAM total depende del modelo objetivo Inkling-2-Mini, que debe residir en el mismo dispositivo; el draft añade una fracción pequeña.
- GPU validadas: NVIDIA GB10 (DGX Spark), según las mediciones del autor. Otras GPU no se mencionan en la información disponible.
- No se dispone de datos sobre compatibilidad con GPU de consumo (RTX 4090, etc.) en la información proporcionada.
- Despliegue: exclusivamente mediante el motor REXL3 con `rexl3-serve --model <Inkling-2-Mini EXL3 pack> --draft <this folder> --spec auto --max-model-len 262144`. No carga en SGLang upstream ni en transformers.
- El soporte de Inkling-2-Mini con este draft está en la rama de desarrollo de REXL3, no en una versión publicada.
- Latencia de una ronda de borrador: 3,0 ms (medida al arrancar). Throughput de decodificación: 25,74-68,60 tok/s con draft según longitud de prompt en GB10.

## Comparativa con modelos similares

No se dispone de información sobre otros draft models comparables (por ejemplo, EAGLE, Medusa o DSpark/MTP) en los datos proporcionados. La comparación directa relevante es contra el sidecar DSpark/MTP propio del pack objetivo, que este draft reemplaza mediante `--draft`, pero no se han publicado cifras de rendimiento de esa alternativa en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DFlash2-EXL3-4.00bpw | 211,7 M | 262.144 | Apache 2.0 | safetensors EXL3 | Hugging Face |
| DSpark/MTP sidecar del objetivo | no disponible | no disponible | no disponible | no disponible | integrado en el pack objetivo |
| Otros draft models (EAGLE, Medusa) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: requiere el modelo objetivo Inkling-2-Mini y el motor REXL3 para funcionar.
- El formato EXL3 no carga en SGLang upstream ni en transformers; solo es compatible con el loader de draft de REXL3.
- El soporte de Inkling-2-Mini con este draft está en la rama de desarrollo de REXL3 y no en una versión publicada; requiere `--allow-unvalidated-pack` en las pruebas realizadas.
- El draft fue entrenado contra el modelo base Inkling-2-Mini, no contra el fine-tune Derisked; las cifras publicadas corresponden al objetivo Derisked y podrían no extrapolarse al base.
- Solo se han medido respuestas cortas (256 tokens nuevos máximo, una ejecución por celda); los resultados son indicativos.
- La cuantización se aplicó sin calibración (Hessiano identidad); 38 de aproximadamente 116,9 M valores bf16 subnormales se convirtieron en 0.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas propias del draft; al no generar texto de forma autónoma, estos riesgos recaen en el modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero debe citarse el trabajo original de Inco AI y el paper DFlash según lo indicado por el autor.
- El rendimiento medido en un único GB10 con una sola ranura y prefix cache off puede no reproducirse en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/r0b0tlab/Inkling-2-Mini-DFlash2-EXL3-4.00bpw
- Modelo base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fine-tune objetivo usado en las mediciones: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Blog DFlash 2 de Inco AI: https://inco.ai/blog/dflash2/
- Repositorio REXL3: https://github.com/REXL3/REXL3
- Paper DFlash (ICML 2026): Chen, Liang, Liu, *DFlash: Block Diffusion for Flash Speculative Decoding* (referenciado en la model card, sin URL directa disponible)
