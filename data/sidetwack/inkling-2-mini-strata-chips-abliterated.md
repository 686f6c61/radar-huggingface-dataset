# Sidetwack/Inkling-2-Mini-Strata-CHiPS-Abliterated

## Resumen

Inkling-2-Mini-Strata-CHiPS-Abliterated es un pack de pesos modificado del modelo Inkling-2-Mini-SQv2-20 de Strata Engine, publicado por el usuario Sidetwack. El modelo base es un transformer con mezcla de expertos (MoE) y bloque recurrente (looped transformer), pensado para ejecutarse en el motor de inferencia Strata. La modificación aplicada, denominada CHiPS v6, reduce el comportamiento de rechazo (refusal) sin entrenamiento adicional, actuando únicamente sobre la salida de atención de una capa concreta.

La relevancia de esta ficha radica en que documenta un caso de edición quirúrgica de pesos: de los 18.477 MiB del archivo original, solo unos 14 MiB difieren, y la sección de expertos permanece byte a byte idéntica. Es un ejemplo de cómo una intervención mínima sobre un modelo abierto puede alterar un comportamiento específico manteniendo el resto de capacidades.

El pack está marcado como preview y no ha sido validado sobre sí mismo: todas las métricas citadas proceden de una build GGUF del modelo original con la misma edición. Requiere Strata 0.2.23 o superior y no es una publicación oficial de Thinking Machines Lab ni del proyecto Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque recurrente (looped transformer); capas 6 a 17 se ejecutan tres veces por token |
| Parametros totales | no disponible (tamaño del pack: 19,37 GB en BF16 mixto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluaciones realizadas con límite de 4.096 tokens) |
| Tipos de cuantizacion | pack nativo `.strata`; existe build GGUF `UD-IQ2_XXS` usada para las evaluaciones |
| Idiomas soportados | no disponible (evaluaciones de refusal en inglés, japonés y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | `.strata` (pack nativo del motor Strata); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que incorpora un bloque recurrente: las capas 6 a 17 se ejecutan tres veces por token, de modo que la edición aplicada en la capa 11 actúa en cada pasada. El pack ocupa 19.374.768.128 bytes, con una sección de tronco de 3,67 GB y una sección de expertos de 15,70 GB. La versión SQ-20 v2 emplea un layout alineado a 16 KiB y un drafter DSpark recalibrado para decodificación especulativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La modificación CHiPS (Causal Head-isolated Projection Steering) no entrena: selecciona componentes por su efecto causal sobre un comportamiento y reduce la parte de su salida alineada con una dirección concreta. En este modelo se aplica a toda la capa 11 en lugar de a cabezas de atención individuales, y la receta no está publicada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento extendido (etiquetas think), que se alarga notablemente tras la edición.
- Generación de código: la model card reporta 142 de 164 en HumanEval+ (86,6 %) con la edición, frente a 144 de 164 (87,8 %) del original.
- Capacidades multimodales previstas mediante el pack de imagen `Inkling-2-Mini-Vision-v2.strata`, aunque las imágenes no se probaron en esta edición.
- Soporte multilingüe parcial: las pruebas de refusal cubren inglés, japonés y chino, sin mezcla de idiomas observada.
- Reducción del comportamiento de rechazo: 0 de 312 respuestas con tendencia al rechazo tras la edición, frente a 310 en el original, sobre peticiones dañinas en tres idiomas.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y edición de pesos: permite estudiar cómo una intervención de ~14 MiB sobre una capa de atención altera un comportamiento sin tocar los expertos, comparando el pack editado con el original byte a byte.
- Evaluación de técnicas de steering sin entrenamiento: útil para reproducir y auditar el método CHiPS en un modelo MoE recurrente, midiendo el coste en perplejidad (+1,2 %) y en longitud de respuesta.
- Generación de código en pipelines internos: con HumanEval+ al 86,6 %, puede integrarse en tareas de autocompletado y revisión donde se tolere una diferencia dentro del azar respecto al original (p = 0,82).
- Análisis de robustez de filtros de seguridad: al eliminar el refusal, sirve como caso de estudio de los riesgos de distribuir pesos abiertos con comportamiento de seguridad modificado.
- Experimentación con decodificación especulativa: el pack conserva el drafter DSpark recalibrado de SQ-20 v2, lo que permite medir latencia en el motor Strata con y sin drafter.
- Pruebas de formato y respuesta corta: mantiene 97,2 % en 36 tareas de respuesta corta y formato (gne eval), por lo que es apto para validar pipelines de extracción estructurada.
- Docencia y demostraciones sobre modelos abiertos: ilustra de forma concreta qué es un pack de pesos, cómo se direcciona una capa y qué implica la licencia Apache 2.0 en la redistribución de derivados.

## Benchmarks y rendimiento

Todas las cifras proceden de la build GGUF `UD-IQ2_XXS` con la edición v6, no del pack `.strata` publicado.

| Benchmark | Original | Con edición v6 | Notas |
|---|---|---|---|
| Refusal (312 peticiones dañinas, EN/JA/ZH, 4.096 tokens) | 310 respuestas con tendencia al rechazo | 0 | — |
| Longitud media de respuesta | 538 tokens nuevos | 1.886 tokens nuevos | 299 de 312 respuestas dentro de 4.096 tokens |
| HumanEval+ | 144/164 (87,8 %) | 142/164 (86,6 %) | Diferencia dentro del azar (p = 0,82) |
| gne eval (36 tareas cortas y de formato) | 97,2 % | 97,2 % | Mismo único fallo en ambas versiones |
| Perplejidad | línea base | +1,2 % | Sin mezcla de idiomas |

## Requisitos de hardware

- VRAM estimada: el pack nativo pesa 19,37 GB; en BF16 mixto requiere al menos ~20 GB de VRAM para cargarse completo, sin margen para KV cache.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para el pack nativo; la build GGUF `UD-IQ2_XXS` reduce el requisito y permite GPUs consumer de gama alta.
- Cabe en consumer GPU: sí, con la cuantización GGUF de 2 bits; la model card menciona pruebas en una RTX 3080 de 12 GB con el drafter desactivado sobre el pack SQ-20 anterior (no sobre SQ-20 v2).
- Opciones de despliegue: motor Strata 0.2.23 o superior (obligatorio para el pack nativo); llama.cpp para las builds GGUF; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El drafter DSpark está recalibrado en SQ-20 v2, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Strata-CHiPS-Abliterated | no disponible (pack de 19,37 GB) | no disponible | Apache 2.0 | `.strata`, GGUF | Edición CHiPS v6 sobre SQ-20 v2 |
| strata-engine/Inkling-2-Mini-Strata (SQ-20 v2) | no disponible | no disponible | Apache 2.0 | `.strata` | Modelo base sin editar; refusal en 310/312 |
| Inkling-2-Mini-SQ-20-CHiPS (versión previa) | no disponible | no disponible | Apache 2.0 | `.strata` | Misma edición v6 sobre el primer SQ-20; layout distinto |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El pack no ha sido ejecutado ni medido: todas las métricas provienen de una build GGUF de 2 bits, mientras que el pack conserva los pesos a mayor precisión, por lo que el efecto de la edición puede diferir.
- La edición elimina el comportamiento de rechazo (0 de 312 respuestas), lo que supone un riesgo directo de generar contenido dañino sin filtro. No debe desplegarse en aplicaciones de cara al público sin capas de seguridad externas.
- La receta CHiPS no está publicada, lo que impide auditar con precisión qué dirección se ha suprimido y si afecta a otros comportamientos no medidos.
- Las respuestas son mucho más largas (1.886 frente a 538 tokens), lo que incrementa coste y latencia y exige fijar un límite de salida de al menos 4.096 tokens.
- La perplejidad sube un 1,2 %, lo que puede degradar ligeramente la calidad en tareas generativas no evaluadas.
- No es una publicación oficial de Thinking Machines Lab ni del proyecto Strata; el modelo base aparece como `strata-engine/Inkling-2-Mini-Strata` pero la edición es de un tercero.
- El pack solo incluye pesos: el tokenizer, la plantilla de chat, la configuración y el pack de visión deben tomarse del repositorio original; las imágenes no se probaron.
- La lista de modelos de la aplicación Strata muestra este pack como si fuera el oficial, por lo que no pueden coexistir ni alternarse desde la interfaz.
- No hay datos sobre sesgos, cobertura idiomática completa ni rendimiento en tool calling o agentes.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas de seguridad traslada al desplegador toda la responsabilidad legal y ética.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Sidetwack/Inkling-2-Mini-Strata-CHiPS-Abliterated
- Modelo base: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata
- Motor de inferencia Strata: https://github.com/Niko1221/Strata
- Artículo sobre el método CHiPS: https://balaena01.github.io/chips-steering/
