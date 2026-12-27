# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix es una redistribución cuantizada por Xylolabs de los pesos de Qwen/Qwen2.5-7B, empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). Es un transformer decoder-only dense de 7.610 millones de parámetros (el tamaño de Qwen2.5-7B) de tipo transformer estándar; la ficha trabaja con los datos de la arquitectura del modelo base. El cambio técnico principal es el formato de los pesos: no es un GGUF ni un safetensors convencional, sino tiles Tensix empaquetados con representación en block-floating-point (BFP4 y BFP8) que se cargan directamente sobre el hardware mediante `tt-metal`, `ttnn` y `tt-forge`.

El modelo se distribuye en dos variantes: BFP4 (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`, 6,269 GB empaquetados, KL medio de 0,05152 frente a BF16) y BFP8 (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,121 GB, KL medio de 0,00133). El repo acumula unos 13,2 GB y está pensado para ejecución sobre aceleradores Tenstorrent, no sobre GPU convencional. Su relevancia práctica es doble: permite a quienes tienen TT-QuietBox 2 o tarjetas Blackhole/Wormhole desplegar un modelo de la clase 7B con baja huella de memoria y con throughputs medidos (4.296 pp512 tok/s y 57,82 tok/s de decodificación con una sola chip), y sirve como referencia reproducible de cuantización BFP sobre hardware no NVIDIA.

La licencia es Apache 2.0, heredada del modelo base, con modificaciones anotadas en `NOTICE`. Los benchmarks oficiales publicados son los de rendimiento de hardware y fidelidad KL; no hay datos de MMLU, HumanEval ni GSM8K en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only dense (Qwen2.5-7B); pesos empaquetados como tiles Tensix en block-floating-point |
| Parametros totales | 7.610 millones (Qwen2.5-7B, según datos públicos del modelo base) |
| Parametros activos | No aplica (modelo dense, no MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base (Qwen2.5-7B); no se indica si el stack `tensix-runner` la soporta completa |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atención, `bf16` en resto) y BFP8 (`bfloat8_b` en atención y MLP, `bf16` en resto) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (6,269 GB) y `bfp8-packed/` (9,121 GB); unpack a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen2.5-7B es un transformer decoder-only dense de 28 capas, 28 cabezas de atención (4 cabezas KV con GQA) y 7.610 millones de parámetros. No se indica en la ficha la técnica de cuantización concreta (no se menciona GPTQ en el nombre, aunque el repositorio asociado se denomina `tensix-bfp-gptq`), ni el número de tokens de entrenamiento, ni si hubo DPO/RLHF; todo ese dato debe tomarse del modelo base Qwen y no está confirmado en esta ficha.

La innovación principal es empaquetar los pesos como "packed Tensix tiles" en block-floating-point: los bloques comparten exponente y almacenan mantisa reducida, y se acomodan en el layout de memoria de los núcleos Tensix para minimizar movimiento de datos. El formato BFP4 usa 4 bits en las matrices del MLP y 8 bits en atención; el BFP8 usa 8 bits en ambas. La fidelidad se mide con KL divergence medio sobre 8.184 posiciones de WikiText-2 test y Wikipedia coreana: 0,05152 para BFP4 y 0,00133 para BFP8. La generación greedy de 32 tokens con `tensix-runner` coincide con `transformers` en 32/32 y 31+1/32 tokens según la configuración, con PCC mínimo por capa de 0,999806, lo que indica cuantización robusta en decodificación.

## Capacidades

- Generación de texto en inglés, en modo decodificación autoregresiva a partir de prompts concretos como "The capital of France is".
- Razonamiento y conocimiento general propios de Qwen2.5-7B (heredados del modelo base, no verificados específicamente en esta ficha).
- Generación de código, matemáticas y soporte de contexto largo procedentes del modelo base (no evaluados en el material aportado).
- Tool calling / function calling: heredado del modelo base Qwen2.5, pero no documentado en esta ficha ni implementado en el kernel de ejecución Tenstorrent.
- Ejecución multi-chip mediante tensor parallel: TP2 y TP4 (con `FABRIC_1D_RING`) en Blackhole p300c.
- Decodificación con kernels `tensix-kernels` y soporte de prefill medido en cantidades de tokens (pp512).
- Unpack y conversión a BF16 para depuración o evaluación en GPU/CPU (no implica ser una ruta de inferencia rápida).

## Casos de uso

- Servicio local de inferencia LLM en TT-QuietBox 2: desplegar Qwen2.5-7B con 4 chips Blackhole y alcanzar 9.194 tok/s en prefill pp512 y ~100 tok/s de decodificación sostenida, con 214,7 W de consumo (2,131 J/tok), para demonstraciones y laboratorios con hardware Tenstorrent.
- Evaluación de cuantización BFP4 vs BFP8 en hardware: comparar fidelidad (KL 0,05152 vs 0,00133) y latencia (1 chip: 57,82 vs 43,33 tok/s decodificación) para justificar el trade-off calidad/memoria en aplicaciones finales.
- Inferencia con presupuesto de memoria reducido en Blackhole p300c: con un límite de placa de 180 W y 6,269 GB de pesos empaquetados, caben modelos 7B en una sola chip para demostraciones embebidas o periféricas.
- Prototipado de agentes con contexto corto en inglés: usar el modelo en una pipeline con `tensix-runner` como generador de respuestas de bajo coste energético para tareas de redacción, resumen y Q&A, siempre que la aplicación acepte solo inglés.
- Investigación de compilación en `tt-forge`/`ttnn`: usar este checkpoint como banco de pruebas para kernels o grafo computacional en Tensix, validando con la coincidencia greedy frente a `transformers` (32/32 o 31+1/32 tokens).
- Inferencia distribuida en varias tarjetas: configurar TP2/TP4 para un laboratorio con TT-QuietBox 2 y 4 chips, con throughput documentado (6.756,73 pp512 tok/s TP2; 9.194,18 pp512 tok/s TP4 en bfp4).
- Despliegue offline en entornos industriales con red de alimentación limitada: con 70,3 W por chip en decode y 1,206 J/tok en BFP4, es una opción para cajas sin refrigeración NVIDIA ni alta potencia eléctrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos publicados son de fidelidad frente a BF16 y de rendimiento de hardware:

| Metrica | bfp4-packed | bfp8-packed |
|---|---:|---:|
| Tamaño empaquetado (GB) | 6,269 | 9,121 |
| KL medio a BF16 (8.184 posiciones, WikiText-2 test + Wikipedia coreana) | 0,05152 | 0,00133 |
| Blackhole p300c, 1 chip: prefill pp512 (tok/s) | 4.296,26 | 3.811,71 |
| Blackhole p300c, 1 chip: decode tg128 (tok/s) | 57,82 | 43,33 |
| Blackhole p300c, 1 chip: decode d4096 (tok/s) | 53,67 | 41,24 |
| Blackhole p300c, 1 chip: decode sostenida (tok/s) | 58,27 | 44,02 |
| Blackhole p300c, 1 chip: potencia (W) | 70,3 | 74,2 |
| Blackhole p300c, 1 chip: energía (J/tok) | 1,206 | 1,686 |
| Blackhole p300c, 2 chips: prefill pp512 (tok/s) | 6.756,73 | 6.195,61 |
| Blackhole p300c, 2 chips: decode tg128 (tok/s) | 77,41 | 59,71 |
| Blackhole p300c, 2 chips: decode sostenida (tok/s) | 79,36 | 64,23 |
| Blackhole p300c, 2 chips: potencia (W) | 120,3 | 133,3 |
| Blackhole p300c, 2 chips: energía (J/tok) | 1,516 | 2,076 |
| Blackhole p300c, 4 chips: prefill pp512 (tok/s) | 9.194,18 | 7.443,09 |
| Blackhole p300c, 4 chips: decode tg128 (tok/s) | 98,56 | 86,39 |
| Blackhole p300c, 4 chips: decode sostenida (tok/s) | 100,76 | 89,24 |
| Blackhole p300c, 4 chips: potencia (W) | 214,7 | 229,8 |
| Blackhole p300c, 4 chips: energía (J/tok) | 2,131 | 2,575 |

Condiciones: Blackhole p300c con límite de placa de 180 W, batch 1, decode trazado simple (MTP desactivado) sobre TT-NN 0.83.0 y `tensix-runner` de fechas 2026-12-14 a 2026-12-18, con coincidencia greedy de 32 tokens frente a `transformers` (32/32 en 1 chip y TP4; 31+1/32 en TP2; PCC mínimo por capa >= 0,999806). No hay benchmark publicado de tareas upstream para comparar directamente contra Qwen2.5-7B en BF16.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; son NPU Tensix. Sobre hardware Tensix, el modelo empaquetado ocupa 6,269 GB (bfp4) o 9,121 GB (bfp8) por copia; el unpack a BF16 para depurar en GPU exigiría aproximadamente 15,2 GB en BF16 (cálculo basado en 7,61B parámetros).
- GPUs recomendadas: ninguna GPU NVIDIA/AMD está soportada de forma directa por los kernels Tenstorrent. Alternativa en GPU: cargar el Qwen2.5-7B original en vLLM, TGI o llama.cpp; esta ficha no usa esa ruta.
- Cabeza en GPU de consumo: solo si se abandona el formato Tensix y se usa el Qwen2.5-7B oficial cuantizado a 4 bits en GGUF, que no es este repo. Para Tensix: una chip Blackhole o Wormhole (documentado Blackhole p300c con 180 W de límite de placa).
- Opciones de despliegue: `tensix-runner` sobre `tt-metal`/`ttnn` (documentado), con kernels `tensix-kernels`. vLLM, llama.cpp, Ollama y TGI no están soportados por este formato.
- Latencia y throughput: prefill pp512 de 4.296 tok/s (1 chip), 6.756 (2 chips) y 9.194 (4 chips) en bfp4; decodificación sostenida de 58,27, 79,36 y 100,76 tok/s respectivamente; energía entre 1,206 y 2,131 J/tok (bfp4).
- Escalado multi-chip: TP2 y TP4 soportados con `FABRIC_1D_RING` en Blackhole; no se documentan TP8 ni Interleaved.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Tenstorrent-Tensix (BFP4) | 7,61B dense | No especificado en la ficha (base: 131.072) | 4.296 pp512 tok/s / 57,82 tg128 con 1 chip Blackhole; KL 0,05152 | Apache 2.0 | Hugging Face (26 descargas), solo Tensix |
| Qwen2.5-7B (BF16) | 7,61B dense | 131.072 | No disponible en esta ficha; en GPU 4090 ronda los 60-80 tok/s según stack | Apache 2.0 | Hugging Face, amplia adopción |
| Qwen2.5-7B-Instruct (BF16) | 7,61B dense | 131.072 | No disponible en esta ficha; orientado a chat | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8,03B dense | 131.072 | No disponible en esta ficha | Licencia Llama 3.1 | Hugging Face, ecosistema maduro |
| Mistral-7B-v0.3 | 7,25B dense | 32.768 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con modelos similares es de referencia; el valor diferencial de esta ficha es el soporte nativo de hardware Tenstorrent y la cuantización BFP empaquetada, no los benchmarks de tareas.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado como inglés. Aunque Qwen2.5-7B soporta multilingüe (incluido español), esta ficha no lo documenta y la cuantización BFP no ha sido evaluada en otros idiomas.
- Riesgo de alucinación: es un modelo de 7B base; la generación libre sin instrucciones tiene tendencia a alucinar, especialmente en preguntas factuales de nicho. No es un modelo instruct.
- Seguridad y sesgos: no se documentan evaluaciones de sesgo, toxicidad ni red-teaming en la información disponible.
- Licencia: Apache 2.0 permite uso comercial con atribución, pero las modificaciones de Xylolabs se anotan en `NOTICE`; hay que conservar avisos y marcas.
- Uso: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Hardware: solo se ha validado en Tenstorrent Blackhole (TT-QuietBox 2) y Wormhole (mencionado en la descripción general); no hay garantía de funcionamiento en otras configuraciones.
- Longitud de contexto real: no se especifica si el stack `tensix-runner` soporta los 131.072 tokens del modelo base; las mediciones d4096 indican soporte al menos hasta 4.096 tokens de decodificación.
- Rendimiento multi-chip: la energía por token empeora con TP (1,206 J/tok en 1 chip frente a 2,131 J/tok en 4 chips), y el throughput de prefill por energía es menos eficiente que en un solo chip.
- El repo tiene muy pocas descargas (26) y ningún "like"; el ecosistema de herramientas es joven y no hay garantía de mantenimiento a largo plazo.
- La cuantización BFP4 introduce pérdida de calidad (KL 0,05152, significativamente mayor que los 0,00133 de BFP8); para tareas sensibles a precisión conviene BFP8 o el modelo base en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Run guide: https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix/blob/main/LICENSE
- Avisos: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix/blob/main/NOTICE
