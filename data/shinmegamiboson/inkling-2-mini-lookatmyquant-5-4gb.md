# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-5.4GB es una cuantización agresiva del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario shinmegamiboson dentro de su familia de builds LookAtMyQuant v4. El modelo original es un transformer MoE de 26.400 millones de parámetros totales (5.400 millones activos a lo largo de 48 visitas lógicas de capa) que ocupa 18,89 GB en pesos nativos de 16 bits; esta versión comprime los pesos de texto a 5,377 GB (1,65 bits por parámetro de texto) manteniendo intacta la torre de visión en BF16 (636,6 MB), para un total de 6,014 GB en disco. El repositorio completo ocupa 32,5 GB.

La relevancia de esta ficha radica en que demuestra hasta dónde se puede llevar la compresión de un MoE grande sin perder demasiada fidelidad: frente a la release v5 anterior con el mismo límite de bytes, reduce la divergencia KL en 13 idiomas un 44 % (de 0,2662 a 0,1504 nats/token) y sube la precisión en la evaluación completa de 1.206 ítems del 63,5 % al 78,1 %. El modelo conserva capacidades de razonamiento, código, matemáticas, tool calling y visión, y se ejecuta tanto en Apple Silicon (MLX) como en NVIDIA CUDA mediante la librería `lookatmyquant >= 0.8.0`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (24 capas físicas, 48 visitas lógicas; capas 6-17 en triple pasada) |
| Parámetros totales | 26.400 millones (26,4 B) en el modelo base |
| Parámetros activos | 5.400 millones (5,4 B) |
| Longitud de contexto | No disponible (la evaluación incluye una prueba de recuperación multi-needle a 16K tokens) |
| Tipos de cuantización | LookAtMyQuant v4 (RCO con desplazamiento de presupuesto + QAT nativo), 1,65 bits/parámetro de texto; torre de visión en BF16 sin modificar |
| Idiomas soportados | Inglés y multilingüe (la evaluación KL cubre 13 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados, librería `trellis` / `lookatmyquant` (no GGUF) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,4 B de parámetros con 5,4 B activos, organizado en 24 capas físicas que se recorren en 48 visitas lógicas: las capas 6 a 17 se ejecutan en un bucle recurrente de tres pasadas. Esta estructura implica que cada capa física acumula curvatura hessiana a lo largo de sus tres visitas, algo que el método de cuantización tiene en cuenta explícitamente. El modelo incluye además una torre de visión de 636,6 MB en BF16.

La cuantización LookAtMyQuant v4 se construye sobre una biblioteca de candidatos compartida de 24 capas y 48 visitas, calibrada con secuencias verificadas de prosa en inglés, código, 13 idiomas y trazas de razonamiento on-policy extraídas de `thinkingmachines/Inkling-2-Mini`. Para aprovechar el presupuesto de 5,4 GB sin añadir bytes, este build recupera 43,7 MB de los tensores de la columna vertebral sin cuantizar (`steering.safetensors`) y aplica QAT nativo junto con el esquema RCO de presupuesto desplazado. No se dispone de datos sobre el número total de tokens de entrenamiento del modelo base ni sobre si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de prosa en inglés y multilingüe.
- Razonamiento matemático de alta exigencia (AIME, MATH-500, GSM8K) con modo de razonamiento de alto esfuerzo.
- Generación de código (HumanEval con y sin modo thinking).
- Tool calling y function calling (evaluado como clase específica en la evaluación KL).
- Comportamiento agéntico y razonamiento multi-paso (clase `agentic` evaluada).
- Capacidades de visión: la torre de visión BF16 se mantiene intacta y la evaluación incluye Visual Question Answering.
- Recuperación de contexto largo: 100 % en la prueba multi-needle a 16K tokens.
- Modo thinking con etiquetas think y niveles de esfuerzo de razonamiento.
- Decodificación especulativa sin pérdida mediante el drafter DSpark de 4 bits (179 MB).

## Casos de uso

- Despliegue en equipos con poca VRAM: con 6,014 GB en disco (5,377 GB de pesos de texto más la torre de visión), el modelo cabe en GPUs consumer de 8 GB o en Apple Silicon con memoria unificada moderada, lo que permite ejecutar un MoE de 26,4 B en hardware que no soportaría los 18,89 GB del BF16 original.
- Razonamiento matemático en producción: con un 76,5 % en MATH-500 y un 94,5 % en GSM8K en modo de alto esfuerzo, es adecuado para asistentes de resolución de problemas paso a paso donde la latencia no es crítica.
- Generación y revisión de código: el 91,5 % en HumanEval con thinking y el 95,7 % sin thinking lo hacen viable para autocompletado, generación de tests y revisión de parches en pipelines de CI/CD, siempre que se acepte la pérdida de fidelidad en la clase `code` (KL de 0,1738 nats/token, la segunda más alta).
- Agentes con tool calling: la evaluación incluye una clase específica de tool calling y el modelo soporta function calling; puede integrarse en flujos agénticos multi-paso, aunque la clase `tools` presenta la mayor divergencia KL (0,1793 nats/token), por lo que conviene validar el esquema de herramientas en producción.
- Atención al cliente multilingüe: el soporte de 13 idiomas en la calibración y la ventana de contexto verificada a 16K tokens permiten conversaciones multi-turno con historial largo; la KL multilingüe de 0,1203 nats/token es aceptable pero no idéntica al BF16.
- Análisis de documentos con visión: la torre de visión intacta y el 100 % en VQA permiten tareas de pregunta-respuesta sobre imágenes o capturas de pantalla, aunque solo se evaluaron 4 ítems, por lo que la evidencia es limitada.
- Investigación sobre cuantización extrema: el modelo sirve como referencia reproducible para estudiar el compromiso entre bits por parámetro (1,65) y divergencia KL, con una escala completa de builds de 12,8 GB a 3,9 GB publicados por el mismo autor.

## Benchmarks y rendimiento

Evaluación completa de 1.206 ítems con límite de generación de 8.192 tokens, temperatura 1,0 en suites de razonamiento de alto esfuerzo y decodificación greedy en suites sin thinking:

| Suite (ítems) | BF16 original (18,89 GB) | LookAtMyQuant v4 (5,377 GB) | LookAtMyQuant v5 anterior (5,378 GB) |
|---|---:|---:|---:|
| AIME (60, alto esfuerzo) | 53,3 % (32/60) | 50,0 % (30/60) | 10,0 % (6/60) |
| MATH-500 (200, alto esfuerzo) | 77,0 % (154/200) | 76,5 % (153/200) | 62,0 % (124/200) |
| GPQA Diamond (198, alto esfuerzo) | 57,6 % (114/198) | 48,5 % (96/198) | 18,7 % (37/198) |
| HumanEval (164, alto esfuerzo) | 97,6 % (160/164) | 91,5 % (150/164) | 83,5 % (137/164) |
| MMLU-Pro (200, alto esfuerzo) | 75,5 % (151/200) | 73,5 % (147/200) | 58,0 % (116/200) |
| GSM8K (200, alto esfuerzo) | 96,0 % (192/200) | 94,5 % (189/200) | 93,5 % (187/200) |
| HumanEval (164, sin thinking) | 97,0 % (159/164) | 95,7 % (157/164) | 86,0 % (141/164) |
| Recuperación multi-needle 16K (16) | 100,0 % (16/16) | 100,0 % (16/16) | 87,5 % (14/16) |
| VQA (4) | 100,0 % (4/4) | 100,0 % (4/4) | 100,0 % (4/4) |
| Total resuelto (1.206) | 81,4 % (982/1.206) | 78,1 % (942/1.206) | 63,5 % (766/1.206) |

Divergencia KL por clase (plantilla de chat, 6 clases, 5,4 GB LookAtMyQuant v4):

| Clase | KL (nats/token) |
|---|---:|
| Media de 6 clases | 0,1313 |
| Reasoning | 0,0676 |
| Prose | 0,1130 |
| Multilingual | 0,1203 |
| Agentic | 0,1337 |
| Code | 0,1738 |
| Tool calling | 0,1793 |

Divergencia KL frente al BF16 intacto según tamaño de build:

| Build | Tamaño de texto (GB) | Bits/parámetro | KL inglés general | KL 13 idiomas | KL thinking held-out |
|---|---:|---:|---:|---:|---:|
| BF16 original | 18,89 | 5,80 | 0,0000 | 0,0000 | 0,0000 |
| LookAtMyQuant 12,8 GB | 12,739 | 3,91 | 0,0106 | 0,0159 | 0,0101 |
| LookAtMyQuant 11,2 GB | 11,159 | 3,42 | 0,0166 | 0,0243 | 0,0151 |
| LookAtMyQuant 8,9 GB | 8,849 | 2,72 | 0,0348 | 0,0497 | 0,0296 |
| Este archivo (5,4 GB) | 5,377 | 1,65 | 0,1062 | 0,1504 | 0,0973 |
| LookAtMyQuant 4,7 GB | 4,716 | 1,45 | 0,1735 | 0,2518 | 0,1506 |
| LookAtMyQuant 3,9 GB | 3,846 | 1,18 | 0,2590 | 0,3935 | 0,2469 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,014 GB de pesos en disco; en NVIDIA con 16 GB o más, `lamq` activa por defecto `--global-kv auto`, que mantiene caché KV en FP16 si hay margen y recurre a `k2v1` de dos niveles cuando la memoria aprieta.
- GPU recomendadas: NVIDIA CUDA con 16 GB o más para caché KV en FP16 y contexto largo; en GPUs con menos memoria funciona con la caché KV de dos niveles.
- Cabe en GPU consumer: sí, en GPUs de 8 GB o más con cuantización de caché KV; también en Apple Silicon vía MLX.
- Opciones de despliegue: `lookatmyquant >= 0.8.0` (instalable con `pip install --upgrade git+https://github.com/ShinMegamiBoson/lookatmyquant.git`), con comandos `lamq generate` y `lamq chat`; soporte de decodificación especulativa con el drafter DSpark de 4 bits (179 MB). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que, para ejecuciones de contexto largo en CUDA, se omita `--drafter`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini LookAtMyQuant 5.4GB (este) | 26,4 B totales / 5,4 B activos, 1,65 bits/parámetro de texto | No disponible (verificado a 16K) | 78,1 % en 1.206 ítems; KL 13 idiomas 0,1504 | Apache-2.0 | Hugging Face, runtime `lookatmyquant` |
| Inkling-2-Mini BF16 original | 26,4 B totales / 5,4 B activos, 16 bits | No disponible | 81,4 % en 1.206 ítems; referencia KL 0 | Apache-2.0 (según base) | Hugging Face, 18,89 GB de pesos de texto |
| Inkling-2-Mini LookAtMyQuant 8.9GB | 26,4 B totales / 5,4 B activos, 2,72 bits/parámetro | No disponible | KL inglés 0,0348; KL 13 idiomas 0,0497 | Apache-2.0 | Hugging Face |
| Inkling-2-Mini LookAtMyQuant 3.9GB | 26,4 B totales / 5,4 B activos, 1,18 bits/parámetro | No disponible | KL inglés 0,2590; KL 13 idiomas 0,3935 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada; la comparativa se limita a los distintos builds de la misma familia.

## Limitaciones y advertencias

- Pérdida de fidelidad medible: la divergencia KL frente al BF16 es de 0,1062 nats/token en inglés general y 0,1504 en 13 idiomas; las clases más afectadas son tool calling (0,1793) y código (0,1738), por lo que conviene validar esas tareas antes de llevarlas a producción.
- Caída notable en GPQA Diamond: 48,5 % frente al 57,6 % del BF16, una pérdida de 9,1 puntos que sugiere mayor degradación en razonamiento científico de dominio.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de tasa de alucinación; la compresión a 1,65 bits/parámetro incrementa el riesgo respecto al modelo original.
- Idiomas: la model card declara `en` y `multilingual`, pero la etiqueta de idiomas del repositorio solo lista `en`; el soporte multilingüe está calibrado en 13 idiomas pero no se detalla cuáles ni su calidad individual.
- Contexto: la longitud máxima de contexto no está documentada; solo se verificó recuperación multi-needle a 16K tokens con 16 ítems, una muestra pequeña.
- Evaluación de visión limitada: solo 4 ítems de VQA, insuficiente para garantizar robustez en tareas visuales.
- Dependencia de runtime: requiere `lookatmyquant >= 0.8.0`; no hay pesos en GGUF ni integración documentada con vLLM, llama.cpp, Ollama o TGI, lo que restringe las opciones de despliegue estándar.
- Licencia Apache-2.0: permite uso comercial, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini` y de los datos de calibración.
- Repositorio de 32,5 GB frente a 6,014 GB de pesos en disco: el resto corresponde a artefactos de cuantización y ficheros auxiliares, un detalle a tener en cuenta al planificar el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LookAtMyQuant 12.8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build LookAtMyQuant 11.2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build LookAtMyQuant 8.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build LookAtMyQuant 4.7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build LookAtMyQuant 3.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Drafter DSpark 4-bit: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Repositorio GitHub de lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio web de lookatmyquant: https://lookatmyquant.com
