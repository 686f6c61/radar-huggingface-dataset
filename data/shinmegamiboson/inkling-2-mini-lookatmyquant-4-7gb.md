# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-4.7GB es una cuantización extrema del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario shinmegamiboson mediante la herramienta LookAtMyQuant v4. El modelo original es un transformer MoE de 26.400 millones de parámetros totales con 5.400 millones activos repartidos en 48 visitas lógicas de capa, y este build lo comprime hasta 4,716 GB de pesos de texto (1,45 bits por parámetro) manteniendo intacta la torre de visión en BF16 de 636,6 MB, para un total de 5,353 GB en disco.

El interés de esta ficha radica en que demuestra que un MoE de más de 26.000 millones de parámetros puede ejecutarse en memoria de una GPU de consumo o en un Apple Silicon con apenas 5 GB de pesos, a costa de una degradación medible en divergencia KL frente al profesor BF16 (0,1735 nats/token en inglés general y 0,2518 nats/token en 13 idiomas). Incluye decodificación especulativa sin pérdida mediante un drafter DSpark de 179 MB en 4 bits y soporte tanto para Apple Silicon (MLX) como para NVIDIA CUDA vía Triton.

El modelo se distribuye bajo licencia Apache 2.0 y está orientado a generación de texto conversacional con capacidades multimodales de visión, razonamiento con etiquetas think, código, tool calling y uso multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente de tres pasadas (capas 6-17) y biblioteca compartida de 24 capas / 48 visitas lógicas; torre de visión BF16 separada |
| Parametros totales | 26.400 millones (26.4B) en el modelo base |
| Parametros activos | 5.400 millones (5.4B) por token, distribuidos en 48 visitas lógicas de capa |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación menciona pruebas multi-needle de 16K, lo que sugiere soporte de al menos 16.000 tokens, pero no se declara oficialmente) |
| Tipos de cuantizacion | LookAtMyQuant v4 RCO (Rate-Constrained Optimization) + 160 pasos de QAD zero-byte; 1,45 bits por parámetro de texto; torre de visión en BF16 sin cuantizar; drafter DSpark en 4 bits |
| Idiomas soportados | Inglés y multilingüe (la evaluación cubre 13 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime LookAtMyQuant, librería trellis) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 26.400 millones de parámetros totales y 5.400 millones activos. Un rasgo distintivo es su bucle recurrente de tres pasadas sobre las capas 6 a 17: cada capa física acumula curvatura de Hessian a lo largo de sus tres visitas en lugar de aproximarla solo desde la primera pasada. La biblioteca compartida de 24 capas produce 48 visitas lógicas, lo que multiplica la profundidad efectiva sin aumentar el número de parámetros físicos. Adicionalmente incorpora parámetros "spine" continuos (normas, consultas residuales, compuertas de mensaje entre pasadas y convoluciones cortas), routers MoE con norma L2 acotada y escalas de fila en FP16.

La cuantización LookAtMyQuant v4 se calibra sobre secuencias verificadas contra fugas de datos que cubren prosa en inglés, código, 13 idiomas y trazas de razonamiento generadas on-policy. Por debajo de 2 bits por parámetro, las tres pasadas recurrentes amplifican la deriva de la cuantización post-entrenamiento pura; para compensarlo, el método aplica 160 pasos de destilación de vocabulario completo zero-byte (qad_spine) sobre los parámetros spine, los routers MoE y las escalas FP16 existentes, sin modificar ningún código de peso cuantizado ni añadir bytes a los ficheros safetensors. El resultado es una reducción del 33 % en la divergencia KL multilingüe (de 0,3731 a 0,2518 nats/token) respecto al build v5 anterior con el mismo límite de bytes.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe (13 idiomas evaluados).
- Razonamiento de cadena larga con modo de pensamiento (etiquetas think) y techo configurable de tokens de razonamiento (8.192 en la evaluación).
- Generación de código y matemáticas (evaluado en AIME, GPQA, MATH-500 y MMLU-Pro).
- Tool calling / function calling (clase dedicada en la evaluación de KL, con 0,2719 nats/token).
- Comportamiento agéntico y razonamiento multi-paso (clase agentic, 0,1946 nats/token).
- Capacidades de visión: la torre BF16 de 636,6 MB se mantiene intacta y obtiene 4/4 en preguntas de respuesta visual en la evaluación del autor.
- Decodificación especulativa sin pérdida mediante el drafter DSpark de 179 MB en 4 bits (propone varios tokens y el modelo los verifica antes de devolverlos).
- Recuperación de agujas múltiples en contexto largo (16/16 en la prueba multi-needle de 16K).

## Casos de uso

- Razonamiento matemático y científico en local: el modelo resuelve problemas tipo AIME, MATH-500 y GPQA con modo de pensamiento activado; al ocupar 4,7 GB de pesos de texto, puede desplegarse en una estación de trabajo con una única GPU de consumo o en un Mac con Apple Silicon, sin depender de API externa.
- Asistente de código en IDE o CI/CD: soporta tool calling y generación de código (clase code con 0,2776 nats/token de KL), por lo que puede integrarse en pipelines que invocan herramientas y editan ficheros; su tamaño reducido permite ejecutarlo junto a otros servicios en la misma máquina.
- Agentes autónomos multi-paso: la clase agentic (0,1946 nats/token) y el soporte de tool calling lo hacen apto para bucles de planificación-acción con llamadas a funciones, con la ventaja de que el coste de memoria deja margen para el resto del stack del agente.
- Atención al cliente multilingüe: la evaluación cubre 13 idiomas con 0,2518 nats/token de KL medio, lo que permite atender conversaciones multi-turno en varios idiomas desde un único despliegue compacto.
- Análisis de documentos con componente visual: la torre de visión BF16 intacta (4/4 en VQA) permite extraer información de imágenes y capturas dentro de flujos de razonamiento textual, sin sacrificar calidad visual por la cuantización del texto.
- Inferencia en el borde o en portátiles: con 5,353 GB en disco y decodificación especulativa DSpark, es viable ejecutar un MoE de 26,4B en un portátil Apple Silicon o en una RTX con 8-12 GB de VRAM, escenario inviable con el modelo BF16 de 18,89 GB.
- Evaluación e investigación de cuantización: el autor publica la curva completa de builds (12,8 GB, 11,2 GB, 8,9 GB, 5,4 GB, 4,7 GB y 3,9 GB) con KL por clase, lo que lo convierte en un banco de pruebas reproducible para estudiar el compromiso entre bits por parámetro y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona en su lugar divergencia KL frente al profesor BF16 y resultados de una suite propia de 1.206 ítems.

Divergencia KL (nats/token) frente al profesor BF16, por build:

| Build | Tamano texto (GB) | Bits/param | KL ingles general | KL 13 idiomas | KL 6 clases | KL thinking |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 | 18,89 | 5,80 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| LookAtMyQuant 12,8 GB | 12,739 | 3,91 | 0,0106 | 0,0159 | 0,0597 | 0,0101 |
| LookAtMyQuant 11,2 GB | 11,159 | 3,42 | 0,0166 | 0,0243 | 0,0741 | 0,0151 |
| LookAtMyQuant 8,9 GB | 8,849 | 2,72 | 0,0348 | 0,0497 | 0,0930 | 0,0296 |
| LookAtMyQuant 5,4 GB | 5,378 | 1,65 | 0,1169 | 0,1657 | 0,1591 | 0,1107 |
| Este fichero (4,7 GB) | 4,716 | 1,45 | 0,1735 | 0,2518 | 0,1987 | 0,1506 |
| LookAtMyQuant 3,9 GB | 3,846 | 1,18 | 0,2590 | 0,3935 | 0,2467 | 0,2469 |

KL por clase del build de 4,7 GB (plantilla de chat, 6 clases):

| Clase | KL (nats/token) |
|---|---:|
| Media 6 clases | 0,1987 |
| Razonamiento | 0,1036 |
| Multilingüe | 0,1615 |
| Prosa | 0,1828 |
| Agéntico | 0,1946 |
| Código | 0,2776 |
| Tool calling | 0,2719 |

Suite propia de 1.206 ítems con pensamiento de alto esfuerzo (techo 8.192 tokens, temperatura 1,0), comparando el build de 5,4 GB v4 con el v5 anterior:

| Metrica | v5 | v4 (5,4 GB) |
|---|---:|---:|
| Items resueltos | 766/1.206 (63,5 %) | 938/1.206 (77,8 %) |
| AIME | 10,0 % | 48,3 % |
| GPQA | 18,7 % | 46,0 % |
| MATH-500 | 62,0 % | 77,5 % |
| MMLU-Pro | 58,0 % | 74,5 % |
| Multi-needle 16K | 14/16 | 16/16 |
| VQA | no disponible | 4/4 |

Nota: las cifras de AIME, GPQA, MATH-500 y MMLU-Pro corresponden al build de 5,4 GB v4, no al de 4,7 GB; el autor no publica la suite de 1.206 ítems para el build de 4,7 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de texto 4,716 GB más torre de visión 636,6 MB, es decir 5,353 GB en disco; en memoria hay que añadir la caché KV (formato elegido por el runtime según VRAM disponible) y, si se usa, el drafter DSpark de 179 MB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB de VRAM para margen de caché KV y activaciones; el runtime CUDA usa Triton y requiere LookAtMyQuant 0.8.7 o superior.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB (por ejemplo, RTX 3060 Ti, 3070, 4060 Ti, 4070) y en Apple Silicon con 16 GB unificados o más.
- Opciones de despliegue: runtime propio LookAtMyQuant (`lamq generate` y `lamq chat`), con backend MLX en Apple Silicon y backend CUDA/Triton en NVIDIA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor indica que en Apple Silicon el drafter DSpark propone varios tokens a la vez y el modelo los verifica, lo que reduce el número de pasos de decodificación, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación directa publicada es interna a la familia LookAtMyQuant, entre builds del mismo modelo base con distintos presupuestos de bits:

| Build | Tamano texto (GB) | Bits/param | KL ingles general | Licencia |
|---|---:|---:|---:|---|
| LookAtMyQuant 12,8 GB | 12,739 | 3,91 | 0,0106 | Apache 2.0 |
| LookAtMyQuant 8,9 GB | 8,849 | 2,72 | 0,0348 | Apache 2.0 |
| LookAtMyQuant 5,4 GB | 5,378 | 1,65 | 0,1169 | Apache 2.0 |
| Este fichero (4,7 GB) | 4,716 | 1,45 | 0,1735 | Apache 2.0 |
| LookAtMyQuant 3,9 GB | 3,846 | 1,18 | 0,2590 | Apache 2.0 |

## Limitaciones y advertencias

- Degradación medible frente al profesor BF16: 0,1735 nats/token de KL en inglés general y 0,2518 en 13 idiomas; las clases de código y tool calling son las más afectadas (0,2776 y 0,2719 nats/token), por lo que en producción de código conviene valorar builds de mayor tamaño (8,9 GB o 12,8 GB).
- Riesgo de alucinación incrementado por la cuantización a 1,45 bits por parámetro; el autor documenta que por debajo de 2 bits las tres pasadas recurrentes amplifican la deriva y que sin el QAD de 160 pasos la degradación sería mayor.
- La suite de 1.206 ítems con AIME, GPQA, MATH-500 y MMLU-Pro se reporta para el build de 5,4 GB, no para este de 4,7 GB; extrapolar esas cifras a este fichero no está justificado por los datos publicados.
- El idioma declarado en los metadatos de Hugging Face es únicamente inglés (`language: en`), aunque la evaluación cubre 13 idiomas; el soporte multilingüe existe pero no está formalmente declarado en la model card como idioma oficial.
- La longitud de contexto no está declarada oficialmente; las pruebas de 16K multi-needle sugieren soporte de al menos esa ventana, pero no hay confirmación de un máximo mayor.
- Dependencia de un runtime propio (LookAtMyQuant, librería trellis) y de la versión 0.8.7 o superior en CUDA; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad a stacks estándar.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini por si impusiera restricciones adicionales no reflejadas en este derivado.
- Repositorio de 19,2 GB en disco frente a 5,353 GB de pesos efectivos, lo que implica un coste de almacenamiento y descarga considerablemente mayor que el tamaño del modelo en inferencia.
- El drafter DSpark es un artefacto separado (shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter); sin él se pierde la aceleración por decodificación especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Codigo del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
