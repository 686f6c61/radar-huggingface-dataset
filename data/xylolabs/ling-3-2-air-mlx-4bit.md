# Xylolabs/Ling-3.2-air-MLX-4bit

## Resumen

Ling-3.2-air-MLX-4bit es la conversión cuantizada a 4 bits en formato MLX del modelo inclusionAI/Ling-3.2-air, publicada por Xylolabs el 12 de diciembre de 2026. Se trata de una versión pensada exclusivamente para inferencia de texto con `mlx-lm` en hardware de Apple (MLX), empaquetada en safetensors con cuantización de 4 bits (4,68 bits por peso) y un tamaño de repositorio de 74,5 GB.

El modelo base es un MoE híbrido lineal de gran escala: 124.000 millones de parámetros totales con 5.500 millones activos por token, 35 capas KDA más 7 capas Gated MLA (proporción 5:1), 512 expertos enrutados y 1 experto compartido. La ficha de Xylolabs subraya mejoras en automatización de flujos de trabajo y razonamiento sobre documentos profesionales, con subidas notables en Terminal-Bench 4.0 (de 0 % a 27 %) y AA-Briefcase v1.1 (Elo de 987 a 1340).

La relevancia de esta versión concreta está en la cuantización: reduce el modelo base a un tamaño manejable para máquinas Apple con memoria unificada grande, con una divergencia KL media de 0,041 frente al BF16 según las mediciones del autor, e incluye una cabeza MTP de capa 42 para decodificación especulativa en oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida lineal (KDA + Gated MLA), `bailing_hybrid` / `bailing_moe_v3_clamped` |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5,5B (8 expertos enrutados de 512, más 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (4,68 bits por peso); el autor ofrece también 3, 6 y 8 bits en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), más `model-mtp.safetensors` de 1,78 GB (cabeza MTP de capa 42) |
| Capas transformer | 35 KDA + 7 Gated MLA (5:1), 2 capas densas |
| Cabezas de atención | 32 |
| Hidden size | 2560 |
| Tamaño intermedio de experto | 768 |
| Tamaño intermedio denso | 6144 |
| Vocabulario | 157184 |
| Tamaño del repositorio | 74,5 GB |
| Librería | mlx (`mlx-lm` 0.32.2 o superior) |

## Arquitectura y entrenamiento

Ling-3.2-air emplea una arquitectura MoE híbrida lineal: 35 capas con atención KDA y 7 capas con Gated MLA en una proporción 5:1, más 2 capas densas. Sobre 512 expertos enrutados activa 8 por token, junto a 1 experto compartido, lo que resulta en 5,5B parámetros activos de los 124B totales. El vocabulario alcanza 157184 entradas.

La conversión de Xylolabs no altera la arquitectura pero introduce un detalle técnico relevante: el cargador `bailing_moe_v3_clamped.py` aplica los clamps SwiGLU definidos en `config.json` en las capas 34 a 41, algo que exige `--trust-remote-code` en `mlx-lm`. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), aunque la ficha del modelo base indica que compartía arquitectura multimodal nativa con Ling-3.0-flash-VL. Sobre el proceso de cuantización, el autor reporta 4,68 bits por peso y una comprobación de respuestas de 40/40.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`).
- Razonamiento sobre documentos profesionales y análisis de datos cuantitativos, según las evaluaciones del modelo base.
- Automatización de flujos de trabajo (AutomationBench-AA pasa del 15,7 % al 61 % en el modelo base).
- Tareas de terminal y ejecución de comandos (Terminal-Bench 4.0 al 27 %).
- Trabajo legal profesional (Harvey LAB-AA v1.1 con 87,7 % de criterios aprobados).
- Decodificación especulativa mediante la cabeza MTP incluida (`model-mtp.safetensors`) en oMLX (Lightning MTP).
- Esta versión concreta es solo de texto; no incluye los componentes multimodales del modelo base.
- No hay información disponible sobre soporte de tool calling, capacidades de agente o multilingüismo en la información proporcionada.

## Casos de uso

- Razonamiento documental en local: desplegar la versión 4-bit en un Mac con memoria unificada grande para analizar contratos o informes profesionales sin enviar datos a la nube, aprovechando el enfriamiento del modelo base en documentos y trabajo legal.
- Asistencia legal interna: con la puntuación del modelo base en Harvey LAB-AA (87,7 % de criterios), sirve como borrador o revisión preliminar de textos legales, siempre con verificación humana por la tasa de alucinación material reportada.
- Automatización de tareas de terminal: el modelo base alcanza 27 % de éxito en Terminal-Bench 4.0, útil como asistente de scripting y operaciones con supervisión.
- Análisis de datos cuantitativos: el modelo base destaca en este apartado según inclusionAI; puede usarse para explorar y resumir tablas o series en entornos aislados.
- Decodificación especulativa en oMLX: la cabeza MTP incluida permite reducir latencia en generación autoregresiva en entornos MLX, útil para aplicaciones interactivas en Apple Silicon.
- Evaluación e investigación de cuantizaciones: al ofrecer el autor benchmarks KL frente a BF16 y versiones de 3, 6 y 8 bits, este repositorio sirve como punto de partida para comparar el impacto de la cuantización en pipelines de investigación.
- Prototipado offline en portátiles de alta gama: 74,5 GB de pesos permiten ejecutar el modelo en un Mac Studio o MacBook Pro de configuración alta sin GPU dedicada, útil para desarrollo sin conexión.

## Benchmarks y rendimiento

Los datos publicados son exclusivamente métricas de cuantización (divergencia KL y acuerdo top-1 frente al BF16 del modelo base, medidos en H200 con backend MLX CUDA) y resultados de evaluación del modelo base en benchmarks propietarios.

| Cuantizacion | Tamaño | KL WikiText-2 | top-1 | KL Chat | top-1 | KL Held-out | top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 4-bit (esta) | 74,518 GB | 0,060078 | 91,42 % | 0,028995 | 94,41 % | 0,034585 | 93,30 % | 0,041219 | 40/40 |
| MLX 3-bit | 59,418 GB | 0,158470 | 85,41 % | 0,069223 | 91,07 % | 0,081186 | 88,94 % | 0,102960 | 40/40 |
| MLX 6-bit | 104,717 GB | 0,018666 | 95,15 % | 0,012296 | 96,45 % | 0,017765 | 95,75 % | 0,016242 | 40/40 |
| MLX 8-bit | 134,287 GB | 0,014297 | 96,11 % | 0,010946 | 96,73 % | 0,015656 | 95,75 % | 0,013633 | 40/40 |

Resultados del modelo base (inclusionAI/Ling-3.2-air):

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| AutomationBench-AA | 61 % (antes 15,7 %) |
| GDP.pdf all-pass | 16 % (antes 8,4 %) |
| AA-Briefcase v1.1 (Elo) | 1340 (antes 987) |
| Terminal-Bench 4.0 | 27 % (antes 0 %) |
| Harvey LAB-AA v1.1 | 87,7 % criterios; 8,3 % all-pass antes de la comprobación de alucinación material, 0,8 % después |

## Requisitos de hardware

- VRAM/memoria estimada: 74,5 GB de pesos en 4-bit; se necesita memoria unificada algo superior al tamaño del repo para pesos y caché KV (contexto no disponible).
- Hardware objetivo: Apple Silicon con memoria unificada de 96 GB o superior (Mac Studio, MacBook Pro de gama alta). En una máquina de 64 GB no cabe.
- GPU dedicadas: el autor midió la cuantización en NVIDIA H200 con backend MLX CUDA; no se han publicado requisitos para otras GPU.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor, con `--trust-remote-code`), oMLX con decodificación especulativa MTP. Para el modelo base, la ficha original recomienda SGLang (`lmsysorg/sglang:dev-Ling-3.0-flash-VL`).
- Latencia y throughput estimados: no disponibles.
- Nota de memoria: con 5,5B parámetros activos, el coste por token en cómputo es relativamente bajo, pero la memoria debe sostener los 124B totales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-4bit (esta) | 124B tot. / 5,5B act. | no disponible | 4-bit MLX, 74,5 GB | MIT | HF, MLX |
| Xylolabs Ling-3.2-air MLX 3-bit | 124B / 5,5B | no disponible | 3-bit, 59,4 GB | MIT | HF |
| Xylolabs Ling-3.2-air MLX 6-bit | 124B / 5,5B | no disponible | 6-bit, 104,7 GB | MIT | HF |
| Xylolabs Ling-3.2-air MLX 8-bit | 124B / 5,5B | no disponible | 8-bit, 134,3 GB | MIT | HF |
| inclusionAI/Ling-3.2-air (base) | 124B / 5,5B | no disponible | BF16 | MIT | HF, ModelScope |

No se han identificado en la información disponible modelos de terceros comparables de forma directa.

## Limitaciones y advertencias

- Solo texto: esta conversión omite los componentes multimodales del modelo base, aunque su arquitectura original era multimodal.
- Riesgo de alucinación material: el modelo base baja su all-pass en Harvey LAB-AA de 8,3 % a 0,8 % tras la comprobación de alucinación material; en producción profesional exige verificación humana.
- Requiere `--trust-remote-code` por el cargador personalizado `bailing_moe_v3_clamped.py`; conviene auditar ese código antes de usarlo en producción.
- Compromiso de cuantización: KL medio de 0,041 y acuerdo top-1 del 91-94 % frente a BF16; para tareas sensibles a precisión, valorar la versión de 6 u 8 bits.
- Tamaño de 74,5 GB: inviable en portátiles con memoria unificada de 64 GB o menos y en GPU con menos de ~80 GB de VRAM.
- No hay información sobre idiomas soportados ni longitud de contexto; conviene validar ambos antes de usar en escenarios multilingües o de contexto largo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT heredada del modelo base; conviene revisar el NOTICE por atribuciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Modelo base en ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Versión 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Versión 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Versión 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- oMLX (decodificación especulativa): https://github.com/jundot/omlx
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
