# qwegnai/Muse-Glimmer-1.5-30B-QAT-QWP_4

## Resumen

Muse-Glimmer-1.5-30B-QAT-QWP_4 es un empaquetado cuantizado en formato nativo QWP1 del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por el usuario qwegnai. Se trata de un checkpoint de 30B parámetros (29.776.626.688 exactos) con cuantización QAT W4A8 (pesos de 4 bits agrupados con group_size=256 y activaciones INT8) diseñado específicamente para ejecutarse en Apple Silicon bajo el motor Qwegn, con soporte de Metal 4 (INT8 NAX) y fallback a Metal 3.

El modelo base es un transformer denso de 52 capas con arquitectura de atención híbrida 3:1 (tres capas locales con sliding window de 2048 tokens y una capa global NoPE), GQA-16 (32 cabezas de query, 2 KV), hidden_size de 6656 y una ventana de contexto nativa de 1.048.576 tokens. Incluye un codificador de visión ViT-G/14, lo que lo habilita para tareas image-text-to-text.

Su relevancia radica en que demuestra inferencia de un modelo de 30B con contexto de 1M en hardware de consumo Apple (probado en un M5 Max con 128 GB de memoria unificada), alcanzando 170,59 tok/s en decodificación serial con el drafter DFlash-2 y un footprint de 13,80-15,92 GiB de RAM. Es, sin embargo, un formato propietario: no es safetensors, GGUF ni MLX, y solo carga en Qwegn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con atención híbrida 3:1 (local SWA-2048 + global NoPE), GQA-16 |
| Parametros totales | 29.776.626.688 (30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens nativos (probado hasta 73.728 con KV f16) |
| Tipos de cuantizacion | QAT W4A8 Tile16_W4A8_G256 (pesos 4-bit group_size=256, activaciones INT8); 89,02% de parámetros en 4-bit, 10,98% en BF16 |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn; no es safetensors, GGUF ni MLX) |

Datos adicionales del checkpoint: 20.206.709.143 bytes (18,819 GiB), 1.384 tensores, 365 tensores Tile16_W4A8_G256 y 1.019 tensores BF16 (normas, embeddings y torre de visión ViT-G/14).

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con hidden_size=6656, intermediate_size=19968, 32 cabezas de query y 2 cabezas KV (GQA-16), head_dim=128. La cadencia de atención es 3:1 con patrón [Local, Local, Local, Global]: tres capas con sliding window de 2048 tokens y RoPE, seguidas de una capa global sin RoPE (NoPE). Emplea sandwich RMSNorm 4×+1 con post_norm_eps=1e-8, normalización de embeddings unitaria, QK-norm sin escala (3.87), gate sigmoide empaquetado por cabeza, output_multiplier=0.196116 y final_logit_softcapping=20.0. Incluye un codificador de percepción ViT-G/14 que puede descargarse o no de memoria en tiempo de carga (--load-vision / --no-load-vision).

El checkpoint aquí descrito es una cuantización QAT (quantization-aware training) del modelo base de meta-models, realizada por qwegnai. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La cuantización QAT preserva los pesos en 4 bits agrupados (group_size=256) para el 89,02% de los parámetros (todas las capas densas y lm_head), manteniendo en BF16 el 10,98% restante (normas, embeddings y torre de visión). El KV cache se recomienda en f16: con solo 2 cabezas KV y un contexto de 73.728 tokens ocupa ~1,1 GiB de RAM y supera en rendimiento y fidelidad a q4 y q8.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante la torre ViT-G/14.
- Contexto largo nativo de 1.048.576 tokens; verificado con un test de 3 agujas (3-needle passkey) a 16.886 tokens con recuperación exacta verbatim.
- Generación de código: la suite llmprobe reporta HumanEval 48/50 y MBPP 31/50 (79/100 total con temp=0, sin modo thinking).
- Modo thinking opcional (desactivable con --no-thinking).
- Decodificación especulativa sin pérdida mediante el drafter DFlash-2 (hasta 15 drafts, ~6,4-7,8 tokens por ronda).
- Soporte de servidor HTTP local compatible con APIs OpenAI, Anthropic y Ollama.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1M de tokens nativos) y, con la caché de prefijos de Qwegn (hits de 696,2× en 9,3K tokens), reanudar sesiones con latencia de ~10 ms.
- Generación de código en local sobre Apple Silicon: con HumanEval 48/50 y soporte de servidor compatible con OpenAI, puede integrarse en pipelines de CI/CD o en editores como asistente de autocompletado con decodificación especulativa a 170 tok/s.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M y torre ViT-G/14 permite procesar informes, planos o capturas junto con texto largo en un único prompt.
- Razonamiento sobre repositorios completos: la ventana de 1M tokens y el rendimiento estable hasta 65K de contexto (171,3 tok/s) lo hacen apto para consultas sobre bases de código enteras.
- Asistentes de investigación con recuperación de agujas: el passkey 3/3 a 16,9K tokens demuestra recuperación fiable de información enterrada en contextos largos, útil para resúmenes de literatura o auditorías.
- Despliegue en portátiles Apple para privacidad de datos: con 13,80 GiB de RSS sin visión y 15,92 GiB con DFlash-2, cabe en equipos Apple de 32 GB o más sin enviar datos a la nube.
- Prototipado de agentes multi-paso: el modo thinking y la decodificación especulativa permiten cadenas de razonamiento con latencias bajas (37 ms p50 por ronda) en hardware local.

## Benchmarks y rendimiento

Resultados medidos en un Apple M5 Max (18-core CPU, 40-core Apple10 NAX GPU, 128 GB UMA, 585 GB/s DRAM) con KV f16 y DFlash-2 d=15:

| Metrica | Valor | Notas |
|---|---|---|
| Decode lossless DFlash-2 (f16, d=15) | 170,59 tok/s | 37 ms p50, 6,38 tok/ronda, 7,77× vs d=0 |
| Decode serial baseline (d=0) | 21,95 tok/s | 45 ms p50, 1,00 tok/ronda |
| Prefill frío 2K / 5,5K | 2.038,2 / 1.912,7 tok/s | mlp.dense a 113,7 TOPS (94,2% del pico) |
| PrefixCache warm hit (9,3K tokens) | 696,2× | 7,0 s en frío → 10 ms en caliente |
| llmprobe Engine Fidelity | 100% | 36/36 correctos, 3/3 byte-exact, 36/36 logprobs |
| llmprobe Code Suite (temp=0) | 79/100 | HumanEval 48/50, MBPP 31/50 |
| Passkey 3-needle (16.886 tok) | 3/3 | Recuperación exacta verbatim |
| RSS con --no-load-vision | 13,80 GiB | 15,92 GiB con DFlash-2 |

Escalado de decodificación con contexto relleno (f16 KV, d=15): ~559 tok → 200,0 tok/s; ~4,2K → 182,3; ~8,3K → 168,4; ~16,3K → 128,7; ~32,8K → 137,3; ~65,6K → 171,3 tok/s. Prefill frío escalando: 2K 1.801,1 tok/s; 4K 1.806,5; 8K 1.732,0; 16K 1.597,8; 32K 1.370,8 tok/s.

Comparativa de modos KV (serial B=1, d=15): f16 170,59 tok/s / 15,92 GiB; q4 158,16 tok/s / 15,81 GiB; q8 145,20 tok/s / 15,85 GiB.

## Requisitos de hardware

- VRAM/RAM estimada: 13,80 GiB de RSS sin visión (12,74 GiB de pesos LLM) y 15,92 GiB con el drafter DFlash-2 adjunto; el pack completo en disco ocupa 18,819 GiB (20,2 GB de repo).
- Hardware objetivo: Apple Silicon con Metal 4 (INT8 NAX) y fallback a Metal 3; probado en Apple M5 Max de 40 núcleos GPU y 128 GB de memoria unificada.
- GPU de consumo: no hay datos de ejecución en GPU NVIDIA o AMD; el contenedor QWP1 solo carga en Qwegn, que según la model card es compatible con Apple Silicon.
- Opciones de despliegue: exclusivamente el motor Qwegn (CLI `qwg run` y servidor HTTP local compatible con OpenAI, Anthropic y Ollama). No es compatible con vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: 37 ms p50 por ronda de decodificación con DFlash-2; TTFT de 624 ms a ~559 tokens y 48,3 s a ~65,6K tokens; prefill de 2K tokens en 1.004,8 ms.
- Compañero obligatorio recomendado: qwegnai/Muse-Glimmer-1.5-30B-QAT-DFlash2-QWP_4 (1,63 GiB) para la decodificación especulativa sin pérdida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAT-QWP_4 (este) | 30B denso | 1.048.576 | QWP1 (solo Qwegn) | other | W4A8 QAT, Apple Silicon, 170,59 tok/s con DFlash-2 |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B denso | 1.048.576 | No disponible | No disponible | Modelo original sin cuantizar; referencia del pack |
| Muse-Glimmer-1.5-30B-QAT-DFlash2-QWP_4 | Drafter (1,63 GiB) | No aplica | QWP1 | other | Complemento de decodificación especulativa, no alternativa |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de otros fabricantes en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Formato propietario: el contenedor QWP1 solo carga en el motor Qwegn; no es safetensors, GGUF ni MLX, lo que impide usarlo con vLLM, llama.cpp, Ollama, TGI o MLX.
- Plataforma restringida: diseñado para Apple Silicon con Metal 4 (INT8 NAX) y fallback a Metal 3; no hay soporte documentado para GPU NVIDIA, AMD ni CPU x86.
- Licencia "other": no se especifican los términos de uso comercial; es necesario consultar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B antes de cualquier despliegue en producción.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual más allá del passkey test y la suite de código; el modelo puede generar contenido incorrecto en dominios no verificados.
- Contexto efectivo: aunque el contexto nativo es de 1.048.576 tokens, las pruebas publicadas solo llegan a 73.728 tokens con KV f16 (~1,1 GiB de RAM); el rendimiento a contextos mayores no está verificado.
- Dependencia del drafter: el throughput de 170,59 tok/s requiere el checkpoint DFlash-2 adjunto; sin él, la decodificación serial cae a 21,95 tok/s.
- Modo visión: la torre ViT-G/14 añade ~2,1 GiB de RAM (15,92 GiB frente a 13,80 GiB) y puede desactivarse con --no-load-vision, pero entonces se pierden las capacidades image-text-to-text.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Muse-Glimmer-1.5-30B-QAT-QWP_4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/qwegnai/Muse-Glimmer-1.5-30B-QAT-DFlash2-QWP_4
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
