# OSMIA/OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF es una reedición en formato GGUF de la variante RVN del modelo Qwen3.8-27B, un transformer híbrido de 27.000 millones de parámetros desarrollado por Qwen (Alibaba) y modificado mediante la técnica de abliteración ARA (Arbitrary-Rank Ablation) implementada en la herramienta heretic. El repositorio lo publica el usuario OSMIA como re-upload de `0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, que a su vez parte de la abliteración ARA de Tim Rohrbaugh (`trohrbaugh/Qwen3.8-27B-heretic-ara`).

El objetivo de la modificación es eliminar los mecanismos de rechazo (refusal) del modelo base manteniendo el conocimiento intacto, con un daño conductual medido de KL ≈ 0,0085 y una tasa de rechazo ante prompts dañinos de 0–1 sobre 100 en mediciones independientes, frente a 3/100 de la fuente original. La arquitectura `qwen3_5_text` combina 16 capas de atención estándar con 48 capas de atención lineal Gated DeltaNet, con un contexto de 262.144 tokens.

Es relevante ahora porque documenta un caso concreto de abliteración de doble pasada sobre un modelo híbrido DeltaNet, una técnica que hasta hace poco no funcionaba correctamente en capas DeltaNet, y porque distribuye cuantizaciones GGUF listas para llama.cpp con la plantilla de chat oficial de Qwen3.8 y soporte de tool calling verificado por archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (familia Qwen3.8), híbrido Gated DeltaNet |
| Parametros totales | 27B (26.895.998.464 según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | GGUF, con cuantizaciones tipo Q4_K_M y familia `*-multilingual*.gguf`; imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen3.8-27B) |
| Formato de pesos | GGUF (llama.cpp); safetensors como formato alternativo en los tags del repo |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Hidden size | 5120 |
| Capas | 64 (16 de atención estándar + 48 de Gated DeltaNet de atención lineal) |
| Cabezas de atención | 24; KV heads 4 (GQA); head_dim 256 |
| Vocabulario | 248.320 |
| Modelo base | Qwen/Qwen3.8-27B |
| Fuente de abliteración | trohrbaugh/Qwen3.8-27B-heretic-ara (ARA, KL 0,0535, rechazos 3/100) |
| Refinamiento RVN | 2 pasadas ARA adicionales → KL 0,0085, rechazos 0–1/100 |
| Tamaño del repo | 1.645,3 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es `qwen3_5_text`, un transformer híbrido de 27B con 64 capas: 16 capas de atención estándar con 24 cabezas de consulta, 4 cabezas KV (GQA) y dimensión de cabeza 256, más 48 capas de atención lineal Gated DeltaNet. El vocabulario tiene 248.320 entradas y el hidden size es 5120. El contexto nativo es de 262.144 tokens. Los archivos GGUF base excluyen las cabezas MTP/NextN; los archivos `*-mtp.gguf` incorporan la cabeza de borrador MTP oficial de Qwen3.8 para decodificación especulativa.

El entrenamiento original de Qwen3.8-27B no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). La modificación sí está documentada: la técnica ARA (Arbitrary-Rank Ablation) del proyecto `p-e-w/heretic` trata la abliteración como un problema de optimización matricial. Para cada módulo objetivo (proyección de salida de atención y proyección down del MLP) se recogen activaciones sobre prompts buenos (inocuos) y malos (dañinos) y se optimiza la matriz de pesos con LBFGS para preservar la salida en prompts buenos (KL bajo), acercar la salida en prompts malos a la variedad de salidas buenas mediante distancias k-NN y alejar adicionalmente las salidas de los prompts malos originales para superar mecanismos de rechazo multietapa. La variante RVN aplica ARA tres veces en total: una por Tim Rohrbaugh para obtener `-ara` y dos adicionales por los autores de RVN, dirigidas a rechazos residuales. El modelo conserva una licencia Apache-2.0.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262K tokens.
- Razonamiento y matemáticas: el modelo base Qwen3.8-27B es un modelo de propósito general; no se detallan benchmarks en la información disponible.
- Generación de código: no hay datos específicos en la ficha, aunque se hereda la capacidad del modelo base.
- Tool calling / function calling: los archivos `*-multilingual*.gguf` y las 53 rutas GGUF RVN heredadas embeben la plantilla de chat oficial de Qwen3.8 y pasaron una verificación de llamadas a herramientas y control de modo thinking compatible con OpenAI por archivo.
- Agentes y razonamiento multi-paso: soportado a través de la plantilla de chat oficial y el modo thinking; no se documentan evaluaciones de agentes.
- Control de modo thinking mediante la plantilla de chat oficial (etiquetas think).
- Multilingüe: la familia de cuantizaciones se denomina `multilingual`, pero no se enumeran idiomas soportados.
- Decodificación especulativa mediante la cabeza MTP/NextN embebida en los archivos `*-mtp.gguf`.
- Generación sin filtros de rechazo para las categorías dirigidas durante la abliteración (roleplay, escritura creativa, generación sin censura), con algunas barreras de seguridad dejadas intencionalmente.

## Casos de uso

- Escritura creativa y roleplay para adultos: el modelo elimina los rechazos en las categorías atacadas durante la abliteración, lo que permite narrativa sin interrupciones; está declarado para público 18+.
- Investigación sobre abliteración: sirve como caso de estudio reproducible de ARA de tres pasadas sobre un híbrido DeltaNet, con métricas de KL y tasa de rechazo documentadas para comparar con la fuente `-ara`.
- Evaluación de seguridad de modelos: útil para medir la eficacia de mecanismos de rechazo y el daño conductual de técnicas de abliteración, con KL ≈ 0,0085 como referencia.
- Despliegue local con llama.cpp: las cuantizaciones GGUF (incluida Q4_K_M) permiten ejecutar un modelo de 27B en hardware de consumo con cuantización agresiva, usando la plantilla de chat oficial y tool calling verificado.
- Asistentes conversacionales sin restricciones temáticas en entornos controlados: conversaciones multi-turno con contexto largo (262K) para dominio creativo o de ficción.
- Generación con decodificación especulativa: los archivos `*-mtp.gguf` permiten acelerar la inferencia en llama.cpp usando la cabeza MTP oficial de Qwen3.8.
- Pipelines con function calling: la plantilla oficial y la verificación de tool calling por archivo permiten integrar el modelo en flujos compatibles con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento documentados son métricas de la propia abliteración:

| Metrica | Fuente `-ara` | RVN (este repo) |
|---|---|---|
| KL (daño conductual) | 0,0535 | 0,0085 |
| Rechazos ante prompts dañinos | 3/100 | 0–1/100 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información; para un modelo de 27B en GGUF, una cuantización Q4_K_M ocupa aproximadamente 15–17 GB de pesos, más el contexto KV, que con 262K tokens y GQA de 4 cabezas KV puede ser muy elevado y requiere cuantización de caché o reducir el contexto.
- GPU recomendadas: no disponible en la ficha; por tamaño, una RTX 4090 (24 GB) puede alojar cuantizaciones Q4 con contexto moderado, y A100/H100 para contexto largo o cuantizaciones mayores.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4 o inferiores en GPUs de 24 GB o más; no se confirma en la información para GPUs de 12–16 GB.
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte de plantilla de chat oficial y tool calling), y cualquier runtime compatible con GGUF; el repo también incluye safetensors y está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponible. Los archivos `*-mtp.gguf` habilitan decodificación especulativa con la cabeza MTP de Qwen3.8, que puede reducir la latencia de generación.
- Nota: el tamaño del repositorio es de 1.645,3 GB, por lo que la descarga completa no es práctica para la mayoría de usuarios; conviene descargar solo el archivo GGUF deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored (RVN) | 27B | 262K | KL 0,0085; rechazos 0–1/100 | Apache-2.0 | GGUF en este repo |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | 262K | KL 0,0535; rechazos 3/100 | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | 262K | Modelo original con barreras de seguridad intactas | Apache-2.0 | Hugging Face |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27B | 262K | Re-upload de origen del que parte este repo | Apache-2.0 | Hugging Face |

No se dispone de benchmarks comparativos de calidad (MMLU, HumanEval, GSM8K) para ninguno de estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo con barreras de seguridad reducidas por diseño: declarado para público adulto (18+) en investigación, escritura creativa, roleplay y generación sin censura. Algunas barreras se mantienen intencionalmente, pero no se especifica cuáles.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda el comportamiento del modelo base.
- Sesgos conocidos: no documentados; la abliteración puede alterar el comportamiento en dominios no relacionados con el rechazo, aunque el KL medido (0,0085) es bajo.
- Idiomas soportados: no disponibles; la familia de cuantizaciones se llama `multilingual`, pero no se enumeran idiomas.
- Licencia Apache-2.0 heredada del modelo base; el uso comercial está permitido por licencia, pero el contenido generado sin filtros puede incumplir leyes locales y políticas de plataforma.
- Los archivos GGUF base excluyen las cabezas MTP/NextN; solo los `*-mtp.gguf` las incluyen.
- El archivo `Qwen3.8-27B-Heretic-Q4_K_M.gguf` del repositorio es una versión legacy de una abliteración anterior y está superado por los archivos RVN; no debe usarse en despliegues nuevos.
- El repositorio ocupa 1.645,3 GB; descargar el conjunto completo es inviable para la mayoría de entornos.
- La información de la model card está fechada en 2026-08-19 para la compatibilidad de plantillas; conviene verificar el estado actual de los archivos antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Re-upload de origen: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Fuente de abliteración ARA: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta heretic (implementación de ARA): https://github.com/p-e-w/heretic
- Discord del autor: https://discord.gg/hKrYsatX9X
