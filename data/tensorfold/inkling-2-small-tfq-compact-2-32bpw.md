# TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw

## Resumen

Inkling-2-Small-TFQ-Compact-2.32bpw es una cuantización del modelo thinkingmachines/Inkling-2-Small, un transformer MoE de 587B parámetros (según la model card del autor) desarrollado por Thinking Machines. Esta versión, publicada por TensorFold, aplica el formato propietario TFQ (TensorFold Quantization) en su variante Compact a 2,32 bits por peso, reduciendo el checkpoint desde unos 366 GiB en MXFP8 hasta 175,32 GiB en disco. El objetivo es hacer desplegable un modelo de escala 587B en hardware mucho más modesto: dos GPUs de 96 GB, una AMD MI300X de 192 GB o un Mac Studio con 192 GB o más de memoria unificada.

La cuantización solo afecta a las matrices MoE enrutadas (55.296 matrices en 48 capas con 384 expertos por capa), mientras que todos los tensores no-MoE (13,01 GiB) y la cabeza MTP de decodificación especulativa (3,19 GiB) se mantienen intactos. El formato TFP6 decodifica directamente a int8 con cero tablas de búsqueda (zero-LUT) y soporta ejecución con activaciones int8 vía Hadamard (tfp6_a8) o con activaciones BF16 (tfp6_a16).

La relevancia de esta ficha radica en que permite evaluar si una cuantización agresiva a 2,32 bpw preserva la fidelidad del modelo base: el autor reporta una KL de 0,008909 sobre tokens de asistente y un Top-1 de acuerdo del 97,49% frente al checkpoint MXFP8 de referencia, con cero paradas prematuras en 46.262 tokens generados. Es un caso de estudio sobre los límites prácticos de la cuantización extrema en modelos MoE de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 384 expertos enrutados por capa, H = 4608, I = 2304) |
| Parametros totales | 587B (según model card); 6.982.299.648 en safetensors del repo (tensores no-MoE y metadatos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ Compact TFP6, 2,32 bpw promedio (rango 2,0-4,5 bpw), floor estricto de 2,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (no-MoE y MTP) + TFP6 propietario (.tffp6) para shards MoE |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas, 384 expertos enrutados por capa, dimensión oculta H = 4608, dimensión intermedia I = 2304 y un vocabulario activo de 200.058 tokens con final_logit_softcapping = 30,0. Incluye una cabeza MTP opcional para decodificación especulativa. Esta versión cuantizada no entrena el modelo desde cero: parte del checkpoint MXFP8 nativo de Thinking Machines y aplica una calibración secuencial en dos etapas sobre las 55.296 matrices MoE (gate, up, down por experto).

La metodología de cuantización combina asignación de tasas MCKP con Jacobiano SwiGLU temperado (power = 0,75, floor mediano del 10%, floor duro de 2,0 bpw, máximo de 4,5 bpw), calibración secuencial de 384 × 2048 (786.432 tokens) con H_up ponderado por w² en etapa 1 y H_down post-cuantización en etapa 2, más un pulido de coordenadas en dos pasadas. La asignación por capas es L00 = 3,5 bpw, L01-L05 = 2,5 bpw, L06-L39 = 2,25 bpw y L40-L47 = 2,35 bpw. El formato TFP6 decodifica a int8 firmado sin tablas de búsqueda y soporta ejecución con activaciones int8 vía Hadamard o BF16.

## Capacidades

- Generación de texto conversacional multi-turno.
- Generación y razonamiento sobre código (tag coding).
- Razonamiento matemático (evaluado en el conjunto de dominios de la evaluación del autor).
- Procesamiento image-text-to-text (pipeline declarado en Hugging Face).
- Soporte de tool calling y llamadas a funciones (dominio tool calls incluido en la evaluación).
- Capacidades de agente y razonamiento multi-paso (no documentadas explícitamente, pero el modelo base y el pipeline lo sugieren).
- Decodificación especulativa mediante cabeza MTP opcional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue de un modelo de escala 587B en dos GPUs de 96 GB: el footprint de 172,11 GiB (sin MTP) deja entre 16,7 y 19,9 GiB de margen para KV cache, lo que permite servir conversaciones multi-turno en hardware de gama alta pero no de centro de datos masivo.
- Inferencia en Mac Studio de 192 GB o más: el checkpoint completo cabe residente en memoria unificada, habilitando desarrollo local y prototipado de agentes sin infraestructura cloud.
- Evaluación de fidelidad de cuantización: investigadores pueden comparar la KL de 0,008909 y el Top-1 del 97,49% frente al modelo MXFP8 para estudiar el impacto de 2,32 bpw en tareas de código, matemáticas y tool calls.
- Generación de código asistida: el modelo conserva el 97,49% de acuerdo Top-1 en tokens de asistente, adecuado para autocompletado y revisión de código en pipelines internos.
- Atención al cliente automatizada: la ventana de contexto no está documentada, pero el modelo base y la cabeza MTP permiten conversaciones multi-turno; conviene validar la longitud efectiva antes de producción.
- Experimentación con decodificación especulativa: la cabeza MTP intacta (3,19 GiB) permite medir aceleraciones de latencia sin recuantizar.
- Investigación sobre formatos zero-LUT: el formato TFP6 con ejecución int8 nativa sirve como banco de pruebas para comparar activaciones int8 (Hadamard) frente a BF16 en términos de KL y throughput.

## Benchmarks y rendimiento

| Metrica | tfp6_a8 (normativo) | tfp6_a16 (BF16 act) |
|---|---|---|
| KL (gold || cand), model text | 0,008909 | 0,009006 |
| Rev-KL | 0,009550 | 0,009837 |
| Top-1 agree | 97,49% | 97,50% |
| Top-5 agree | 99,987% | 99,983% |
| PPL gold → cand (Δ%) | 1,8512 → 1,8581 (+0,373%) | 1,8512 → 1,8582 (+0,380%) |
| Paradas prematuras | 0 / 46.262 (0,000%) | no disponible |

Evaluación sobre 50 × 2048 (102.350 predicciones next-token, incluyendo 46.262 tokens de asistente) en cinco dominios held-out: chat, código, matemáticas, prosa y tool calls, comparando log-probabilidades FP64 sobre el vocabulario completo de 200.058 tokens frente al checkpoint MXFP8 de referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 172,11 GiB para el núcleo sin MTP; 175,32 GiB con la cabeza MTP.
- GPUs compatibles: 2× 96 GB (RTX PRO 6000, H100 94GB, B200), 1× AMD MI300X de 192 GB, 4× 48 GB, 8× 24 GB.
- Apple Silicon: Mac Studio de 192 GB, 256 GB o 512 GB, con el modelo 100% residente en memoria unificada.
- Cabe en consumer GPU: no en GPUs de 24 GB individuales; sí en configuraciones de 8× 24 GB.
- Opciones de despliegue: el autor no documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI; el formato TFP6 es propietario y requiere el runtime TFQ (github.com/ashhart/TFQ). La model card marca inference: false.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-TFQ-Compact-2.32bpw | 587B (MoE) | no disponible | TFP6 2,32 bpw + safetensors | Apache-2.0 | Hugging Face (0 descargas) |
| thinkingmachines/Inkling-2-Small (MXFP8) | 587B (MoE) | no disponible | MXFP8 (~366 GiB) | no disponible | Hugging Face |
| Inkling-2-Small BF16 | 587B (MoE) | no disponible | BF16 | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,32 bpw introduce una degradación medible: KL de 0,008909 y caída de perplejidad del +0,373% en tokens de asistente; en dominios fuera de la calibración el impacto puede ser mayor.
- El formato TFP6 es propietario y requiere el runtime TFQ; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La model card marca inference: false, lo que sugiere que el autor no garantiza inferencia lista para producción con este checkpoint.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria independiente.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- La longitud de contexto no está documentada; validar antes de usos con contexto largo.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base no documentados.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de Thinking Machines, no incluida en la información.
- El tamaño del repo (188,2 GB) y la necesidad de 172+ GiB de memoria limitan el despliegue a infraestructura especializada.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Runtime TFQ: https://github.com/ashhart/TFQ
- Licencia: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw/blob/main/LICENSE
