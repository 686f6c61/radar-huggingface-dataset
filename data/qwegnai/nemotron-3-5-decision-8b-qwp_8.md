# qwegnai/Nemotron-3.5-Decision-8B-QWP_8

## Resumen

Nemotron-3.5-Decision-8B-QWP_8 es un empaquetado cuantizado del modelo NVIDIA Nemotron-3.5-Decision-8B-BF16, publicado por el usuario qwegnai en Hugging Face. El modelo original es un transformer denso bidireccional de 8.490 millones de parámetros con backbone ministral3, 34 capas y una ventana de contexto nativa de 131.072 tokens mediante YaRN RoPE. Su propósito no es la generación de texto libre, sino la evaluación de decisiones estructuradas de una sola pasada: respuestas binarias (noul), elección entre hasta 256 etiquetas (choice) y puntuación ordinal (score), con hasta 512 preguntas y 1.024 candidatos por forward pass.

La relevancia de este pack reside en el formato y la cuantización: no es un archivo safetensors, GGUF ni MLX, sino un contenedor propietario QWP1 (model.qwp + decision.json + manifest.json) que carga de forma nativa en el motor Qwegn, escrito en Swift y Metal 4 para Apple Silicon (M1–M6). La cuantización Tile16_W8A8_G64 aplica INT8 simétrico con grupo 64 a las 238 proyecciones lineales y mantiene en BF16 las 71 tensores restantes (embed, lm_head y 69 RMSNorm) para preservar la calibración de los logits del verbalizador. El pack ocupa 9,34 GiB y reduce la latencia mediana de decisión un 35,4 % frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso bidireccional ministral3 (NemotronForDecision), 34 capas, is_causal = false |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens nativos (max_position_embeddings 262.144) |
| Tipos de cuantizacion | Tile16_W8A8_G64: INT8 simetrico grupo 64 en 238 proyecciones lineales; BF16 sin comprimir en 71 tensores (embed_tokens, lm_head, 69 RMSNorm) |
| Idiomas soportados | en, multilingual |
| Licencia | openmdw-1.1 |
| Formato de pesos | QWP1 (model.qwp + decision.json + manifest.json), no safetensors, GGUF ni MLX |
| Dimensiones internas | hidden 4096, SwiGLU intermedio 14336, 32 cabezas Q / 8 KV de 128D (GQA), vocabulario 131.072 no atado |
| RoPE | YaRN: theta 5.000.000, factor 16.0, original_max_position_embeddings 16384, llama_4_scaling_beta 0.1 |
| Tokens especiales | readout token 100, state-end token 101, decision_attention_layout = "state_sees_own_question" |
| Tamano del pack | 9,34 GiB (10.027.646.189 bytes, 309 tensores, SHA-256 f12a296f833e06c5b03673437685fce3fee5032b5a48349290c1f68b4d67d57c) |
| Libreria | qwegn (v0.56.0+ o master actual) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 |

## Arquitectura y entrenamiento

El backbone es un transformer denso bidireccional de 34 capas con atención no causal, 4096 dimensiones ocultas y capa intermedia SwiGLU de 14336. Usa GQA con 32 cabezas de consulta y 8 de clave/valor de 128 dimensiones, rms_norm_eps de 1e-5 y un vocabulario no atado de 131.072 entradas. La extensión de contexto se realiza con YaRN RoPE (theta 5.000.000, factor 16.0 sobre una ventana original de 16384) y llama_4_scaling_beta de 0.1. El layout de atención de decisión es "state_sees_own_question", con token de readout 100 y token de fin de estado 101.

La cuantización Tile16_W8A8_G64 se aplica directamente en base estándar, sin rotación Hadamard de activaciones, lo que elimina ese coste y permite ejecutar sobre las unidades INT8 NAX de Metal 4 en Apple10. Las 238 proyecciones lineales (34 × 7: q/k/v/o/gate/up/down) se cuantizan a INT8 simétrico con grupo 64; embed_tokens, lm_head y los 69 RMSNorm permanecen en BF16 para mantener la calibración de los logits del verbalizador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Evaluación de decisiones estructuradas en una sola pasada con tres tipos de readout: noul (binario), choice (hasta 256 etiquetas) y score (ordinal).
- Procesamiento de hasta 512 preguntas y 1.024 candidatos por forward pass.
- Layouts de empaquetado: throughput (aislado), coupled (acoplado), accuracy y anti_bias con permutación de opciones.
- Contrato de lectura estructurada definido en decision.json, con calibración de probabilidades y opción de abstención por umbral.
- Contexto largo de 131.072 tokens para estados o documentos extensos.
- Soporte multilingüe declarado (en y multilingual).
- Integración con MCP según las etiquetas del repositorio.
- No es un modelo de generación de texto libre ni de chat conversacional; su pipeline declarado es text-classification.

## Casos de uso

- Enrutado y clasificación de tickets: el modelo evalúa en una pasada un conjunto de preguntas binarias y de elección sobre el texto de un ticket (categoría, urgencia, necesidad de escalado) gracias a sus 131.072 tokens de contexto y a los readouts noul/choice.
- Validación de contratos en CI/CD: a partir de un git diff pasado por stdin como estado, se consultan preguntas como si el cambio modifica contratos HTTP o CLI o si incluye tests, con layout throughput y anti_bias para evitar sesgo de orden.
- Control de calidad documental: verificación de facturas, confirmaciones de entrega o solicitudes de reembolso mediante preguntas binarias calibradas y abstención por debajo de un umbral de probabilidad.
- Sistemas de decisión de sistema 1 en agentes: el modelo actúa como evaluador rápido y calibrado de opciones candidatas (hasta 1.024) generadas por un LLM principal, reduciendo la latencia frente a una segunda generación completa.
- Moderación y policy checking: clasificación de contenido contra un conjunto de políticas expresadas como preguntas choice con hasta 256 etiquetas, ejecutando en local sobre Apple Silicon sin dependencias de Python ni C.
- Evaluación ordinal de calidad: puntuación de respuestas o resúmenes con el readout score para ranking y selección de candidatos en pipelines de RLHF o evaluación automática.
- Extracción estructurada de señales: lectura de estados largos (hasta 128K tokens) para producir salidas JSON calibradas que alimentan sistemas de scoring de riesgo o priorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones internas del pack en un Apple M5 Max (Mac17,6, CPU de 18 núcleos, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, 585 GB/s de DRAM, 950 GB/s de SLC, macOS 26.2+) con qwg decide, A/B intercalado de 3 rondas:

| Metrica | BF16 original | HQ8_G32 previo | Tile16_W8A8_G64 (este pack) | Ganancia |
|---|---|---|---|---|
| Tamano del pack | no disponible | 9,77 GiB | 9,34 GiB | -3,8 % frente a HQ8_G32 |
| Latencia mediana de decision | 233,65 ms | 163,20 ms [152,38–179,49] | 150,94 ms [136,65–159,46] | -7,5 % mediana / -10,3 % minima frente a HQ8_G32; -35,4 % frente a BF16 |
| Acuerdo de decision vs BF16 | referencia | no disponible | 5/6 (max_prob_delta 0,01618) | Unico cambio en b1_pr_safe, empate 50/50 en BF16 (0,5003 vs 0,4997); abs(Δp) <= 0,0036 en no empates |

## Requisitos de hardware

- VRAM/memoria unificada: el pack ocupa 9,34 GiB en disco; en Apple Silicon se carga en memoria unificada, por lo que se recomienda al menos 16 GB para uso aislado y 32 GB o más si coexiste con un LLM principal.
- GPU recomendadas: Apple Silicon M1–M6 con Metal 4 (o Metal 3.2 en M1–M4); las mediciones se realizaron en un M5 Max con GPU Apple10 NAX de 40 núcleos.
- No es compatible con GPU NVIDIA, AMD ni con runtimes CUDA; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: exclusivamente mediante el motor Qwegn (v0.56.0+ o master actual), con el comando qwg pull para descargar el pack y qwg decide para la inferencia.
- Latencia medida: 150,94 ms de mediana (rango 136,65–159,46 ms) para el caso de prueba de 6 preguntas en M5 Max; no se dispone de datos de throughput para otros tamaños de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Decision-8B-QWP_8 (este pack) | 8,49B | 131.072 | QWP1 (INT8 W8A8 G64 + BF16) | openmdw-1.1 | Hugging Face, solo motor Qwegn |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (base) | 8,49B | 131.072 | BF16 | openmdw-1.1 | Hugging Face |
| Nemotron-3.5-Decision-8B-HQ8_G32 (pack previo) | 8,49B | 131.072 | QWP1 (HQ8 G32) | openmdw-1.1 | Hugging Face, solo motor Qwegn |

No se dispone de información sobre modelos comparables de otros autores con la misma tarea de decisión estructurada y calibración.

## Limitaciones y advertencias

- El pack solo carga en el motor Qwegn sobre Apple Silicon; no es utilizable con safetensors, GGUF, MLX, vLLM, llama.cpp ni Ollama.
- Está especializado en clasificación y decisión estructurada; no debe emplearse como modelo generativo o conversacional.
- Riesgo de alucinación en las probabilidades: aunque la calibración es ajustada frente a BF16 (abs(Δp) <= 0,0036 en no empates), existe un caso de flip documentado en una decisión de empate 50/50, por lo que se recomienda usar --abstain-below en producción.
- El sesgo de orden de opciones está mitigado con el layout anti_bias, pero no eliminado; conviene activarlo en decisiones sensibles.
- La licencia openmdw-1.1 debe revisarse para uso comercial; no se dispone de un resumen de sus restricciones en la información proporcionada.
- El soporte multilingüe está declarado pero no se documentan evaluaciones por idioma; el inglés es el idioma principal.
- El modelo base es de NVIDIA y el pack es una cuantización de terceros (qwegnai); la reproducibilidad de la calibración depende de la versión del motor Qwegn.
- No hay datos publicados de benchmarks académicos ni de comportamiento fuera del caso de prueba de 6 preguntas.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Nemotron-3.5-Decision-8B-QWP_8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
