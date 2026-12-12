# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-11.2GB es una cuantización del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario shinmegamiboson dentro del proyecto LookAtMyQuant. El modelo original es un transformer con arquitectura MoE de 26,4 mil millones de parámetros totales y 5,4 mil millones activos, distribuidos en 48 visitas lógicas de capa, con un peso nativo en texto de 18,89 GB. Esta versión compila esos pesos a 11,159 GB (10,39 GiB, 3,42 bits por parámetro de texto) manteniendo intacta la torre de visión de 636,6 MB en BF16, para un total de 11,796 GB en disco.

El problema que resuelve es la reducción de huella de memoria para permitir inferencia en hardware de consumo y GPUs de 16 GB o más, con pérdida de calidad medida y acotada. Frente a la build v5 anterior con el mismo límite de bytes, esta versión v4 reduce la divergencia KL en 13 idiomas un 23% (de 0,0315 a 0,0243 nats/token) y alcanza 0,0151 nats/token en trazas de pensamiento retenidas.

Es relevante ahora porque combina cuantización de precisión mixta (NVFP4 con passthrough nativo en los buckets de expertos más sensibles) con decodificación especulativa sin pérdida mediante un drafter DSpark de 4 bits de 179 MB, y porque el ecosistema `lookatmyquant` (>= 0.8.0) soporta tanto Apple Silicon (MLX) como NVIDIA CUDA. El repositorio acumula 142 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente de 24 capas físicas y 48 visitas lógicas (capas 6–17 en tres pasadas) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 5,4 mil millones (a través de 48 visitas lógicas de capa) |
| Longitud de contexto | no disponible (la evaluación menciona recall multi-aguja a 16K, sin especificar la ventana máxima) |
| Tipos de cuantizacion | 3,42 bits por parámetro de texto (RCO one-shot v4 + NVFP4 nativo en buckets de expertos sensibles); torre de visión en BF16 sin tocar; drafter DSpark de 4 bits |
| Idiomas soportados | inglés y multilingüe (evaluación KL sobre 13 idiomas) |
| Licencia | no disponible |
| Formato de pesos | no disponible explícitamente; empaquetado propio del runtime `lookatmyquant` (librería `trellis`) |
| Tamano en disco | 11,159 GB de texto + 636,6 MB de visión = 11,796 GB totales (repositorio de 34,0 GB) |
| Bits por parametro (texto) | 3,42 |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que emplea un esquema de bucle recurrente: 24 capas físicas compartidas que se visitan hasta 48 veces, con las capas 6 a 17 ejecutadas en tres pasadas. De los 26,4 mil millones de parámetros totales, solo 5,4 mil millones se activan por paso. Incluye una torre de visión separada de 636,6 MB en BF16 que la cuantización no modifica.

El proceso de cuantización LookAtMyQuant v4 compila el modelo desde una única librería candidata compartida de 24 capas y 48 visitas, calibrada sobre secuencias verificadas contra fugas de datos de prosa en inglés, código, 13 idiomas y trazas de pensamiento on-policy. En la pasada recurrente, cada capa física acumula curvatura de Hessiano a través de sus tres visitas en lugar de aproximarla solo desde la pasada cero. La optimización con restricción de tasa (Rate-Constrained Optimization, RCO) multi-visita asigna anchos de bit de forma conjunta entre embeddings, proyecciones de atención, cabeza de salida y buckets de expertos bajo un límite exacto de bytes de texto. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento de cadena larga, con modo de pensamiento de alto esfuerzo (límite de 8.192 tokens en la evaluación).
- Razonamiento matemático y resolución de problemas tipo AIME, MATH-500 y MMLU-Pro.
- Generación y comprensión de código.
- Capacidades multilingües medidas sobre 13 idiomas.
- Visión: respuesta a preguntas visuales (4/4 en la evaluación reportada) gracias a la torre BF16 intacta.
- Tool calling y function calling (evaluado como clase separada en el conjunto de plantillas de chat).
- Comportamiento agéntico y razonamiento multi-paso (clase `agentic` evaluada).
- Decodificación especulativa sin pérdida mediante el drafter DSpark de 4 bits.
- Recall de contexto largo (evaluación multi-aguja a 16K).

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de competición mostrando los pasos, con un modo de pensamiento de hasta 8.192 tokens que evita truncamientos prematuros; adecuado para tutoría y verificación de soluciones.
- Generación de código en pipelines de desarrollo: su clase `code` es la segunda con menor divergencia KL (0,0410 nats/token) tras razonamiento, lo que indica que la cuantización preserva bien la distribución de código; puede integrarse en asistentes de IDE o revisión automatizada.
- Agentes con tool calling: aunque la clase `tools` es la de mayor divergencia (0,1284 nats/token), el modelo soporta function calling y razonamiento multi-paso, útil para orquestación de APIs en entornos donde la latencia importa más que la precisión absoluta.
- Análisis de documentos con imágenes: la torre de visión BF16 intacta permite responder preguntas sobre capturas, diagramas o formularios sin degradación por cuantización.
- Atención al cliente multilingüe: cobertura de 13 idiomas con divergencia KL controlada (0,0243 nats/token agregada), adecuada para despliegues en mercados con varios idiomas.
- Despliegue en estaciones de trabajo con GPU de consumo: con 11,8 GB totales, cabe en GPUs NVIDIA de 16 GB o más y en Apple Silicon, lo que permite prototipado local de un MoE de 26,4B sin infraestructura de servidor.
- Recall sobre contextos largos: la evaluación de 16K multi-aguja (16/16) lo hace apto para búsqueda y resumen sobre documentos extensos dentro de esa ventana.

## Benchmarks y rendimiento

Divergencia KL retenida frente al profesor BF16 intacto (nats/token):

| Build | Tamano texto (GB) | Bits/param | KL inglés general | KL 13 idiomas | KL plantillas 6 clases | KL pensamiento retenido |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18,89 | 5,80 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| LookAtMyQuant 12,8 GB | 12,739 | 3,91 | 0,0106 | 0,0159 | 0,0597 | 0,0101 |
| **Este archivo (11,2 GB)** | **11,159** | **3,42** | **0,0166** | **0,0243** | **0,0741** | **0,0151** |
| LookAtMyQuant 8,9 GB | 8,849 | 2,72 | 0,0348 | 0,0497 | 0,0930 | 0,0296 |
| LookAtMyQuant 5,4 GB | 5,378 | 1,65 | 0,1169 | 0,1657 | 0,1591 | 0,1107 |
| LookAtMyQuant 4,7 GB | 4,716 | 1,45 | 0,1735 | 0,2518 | 0,1987 | 0,1506 |
| LookAtMyQuant 3,9 GB | 3,846 | 1,18 | 0,2590 | 0,3935 | 0,2467 | 0,2469 |

Desglose por clase de la plantilla de chat (build de 11,2 GB):

| Clase | KL (nats/token) |
|---|---:|
| Media de 6 clases | 0,0741 |
| Razonamiento | 0,0465 |
| Multilingüe | 0,0754 |
| Prosa | 0,0646 |
| Agéntico | 0,0888 |
| Código | 0,0410 |
| Tool calling | 0,1284 |

Resultados de la build de 5,4 GB v4 sobre el conjunto retenido de 1.206 ítems con pensamiento de alto esfuerzo (techo de 8.192 tokens, temperatura 1,0): 938/1.206 resueltos (77,8%) frente a 766/1.206 (63,5%) de la v5, con 211 ítems ganados y 39 perdidos (p = 9,6e-30). Mejoras destacadas: AIME de 10,0% a 48,3%, GPQA de 18,7% a 46,0%, MATH-500 de 62,0% a 77,5%, MMLU-Pro de 58,0% a 74,5% y recall multi-aguja 16K de 14/16 a 16/16. Estos datos corresponden a la build de 5,4 GB, no a la de 11,2 GB; no se han publicado resultados de benchmarks absolutos para la build de 11,2 GB en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,8 GB de pesos totales más caché KV. En CUDA con 16 GB o más, `lamq` activa por defecto `--global-kv auto`, que mantiene caché KV en FP16 si hay margen y cambia a `k2v1` de dos niveles cuando la memoria aprieta.
- GPU recomendadas: NVIDIA con 16 GB o más (RTX 4090, A100, H100) para ejecución CUDA; Apple Silicon vía MLX.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM; en configuraciones justas conviene omitir el drafter para contextos largos.
- Opciones de despliegue: runtime propio `lookatmyquant` (>= 0.8.0), instalable con `pip install --upgrade git+https://github.com/ShinMegamiBoson/lookatmyquant.git`; comandos `lamq generate` y `lamq chat`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa: drafter DSpark de 4 bits de 179 MB (`shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter`), sin pérdida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (11,2 GB) | 26,4B totales / 5,4B activos | no disponible | no disponible | Hugging Face, runtime `lookatmyquant` | 3,42 bits/param, KL 13 idiomas 0,0243 |
| LookAtMyQuant 12,8 GB (mismo autor) | 26,4B / 5,4B | no disponible | no disponible | Hugging Face | 3,91 bits/param, KL 13 idiomas 0,0159; mayor calidad, +1,58 GB |
| LookAtMyQuant 8,9 GB (mismo autor) | 26,4B / 5,4B | no disponible | no disponible | Hugging Face | 2,72 bits/param, KL 13 idiomas 0,0497; menor huella, peor calidad |
| thinkingmachines/Inkling-2-Mini (base BF16) | 26,4B / 5,4B | no disponible | no disponible | Hugging Face | Profesor de referencia, 18,89 GB de texto, KL 0 |

No se dispone de datos de modelos de otros autores para una comparación cruzada en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está disponible; no puede confirmarse el uso comercial sin consultar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`.
- La cuantización introduce degradación medible: 0,0243 nats/token en 13 idiomas y 0,0741 en plantillas de chat frente al BF16. La clase de tool calling es la más afectada (0,1284 nats/token), por lo que la fiabilidad en llamadas a funciones puede resentirse.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificarlo en tareas de razonamiento largo, aunque la evaluación reportada muestra mejoras frente a builds anteriores.
- El runtime requerido es específico (`lookatmyquant` >= 0.8.0) y no está claro que los pesos sean compatibles con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- La ventana de contexto máxima no está especificada; la evaluación solo cubre recall a 16K.
- En CUDA con contextos largos se recomienda omitir el drafter, lo que elimina la aceleración especulativa.
- El idioma principal es el inglés; el soporte multilingüe está evaluado por divergencia KL, no por benchmarks de tareas por idioma.
- Repositorio con 0 likes y 142 descargas: comunidad reducida, menor probabilidad de soporte o corrección de errores.
- El tamaño del repositorio (34,0 GB) excede el de los pesos finales (11,796 GB), probablemente por artefactos intermedios; conviene verificar qué archivos se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark 4 bits: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio del proyecto: https://lookatmyquant.com
