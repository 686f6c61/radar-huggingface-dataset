# VoidOSS/CSM2A-1.5B

## Resumen

CSM2A-1.5B es un modelo de lenguaje de 1.500 millones de parametros construido y entrenado desde cero por Talmeez Ahmad (bajo el identificador VoidOSS) sobre una unica GPU de consumo RTX 4060 Ti con 8 GB de VRAM. Es el primer modelo de la segunda generacion de la arquitectura Cosmic (CSM2A) y se distingue por no emplear autoatencion clasica: sustituye el producto Q x K^T por un mecanismo propietario de mezcla de secuencias denominado Cosmic streaming engine, con atencion de doble escala temporal y compactacion interna. Toda la pila esta implementada en Rust con backend CUDA nativo, sin PyTorch ni destilacion de otro LLM.

El modelo es un Mixture-of-Experts disperso de 1.496.097.792 parametros totales con aproximadamente 307 millones activos por token, 12 capas, anchura 1536, FFN por experto de 1792 y 14 expertos con enrutamiento top-2. Usa un vocabulario BPE de solo 6144 tokens y se entreno en unas 5,5 horas de tiempo total de GPU, en etapas cortas con mezcla de replay, partiendo de historias en ingles, pasajes de FineWeb-Edu, programas verificados de Three.js, codigo basico y conversacion.

Su relevancia es fundamentalmente experimental: demuestra que es posible entrenar e inferir un MoE disperso desde cero en hardware de consumo extremadamente limitado (3,83 GB de VRAM de entrenamiento) con una arquitectura sin atencion cuadratica y un decodificador con coste constante por token. No obstante, sus capacidades generales son muy limitadas y el propio autor lo describe como un modelo de investigacion, no apto para usos que requieran respuestas fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso sin autoatencion Q x K^T; mezcla de secuencias mediante Cosmic streaming engine (Scoped Attention de doble escala temporal, recall indexado directo y compactacion WIPE interna) |
| Parametros totales | 1.496.097.792 |
| Parametros activos | Aproximadamente 307 millones por token |
| Longitud de contexto | Hasta 2.560 tokens en QA (seq de inferencia 2560) |
| Tipos de cuantizacion | Cosmic Quantization 4-bit para expertos (entrenamiento); export Cosmic Compression 4-bit (cb4) para almacenamiento; pesos completos en formato propietario |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 (copyright 2026 Talmeez Ahmad) |
| Formato de pesos | `.ccosmic` (checkpoint completo reanudable, 3,24 GB) y `.ccosmic-cb` (export 4-bit, 1,50 GB); tokenizer `cosmic_bpe_6144.cbpe` |

## Arquitectura y entrenamiento

La arquitectura abandona la autoatencion tradicional: no existe producto Q x K^T ni atencion token a token. En su lugar, el Cosmic streaming engine combina una Scoped Attention de doble escala temporal con un modulo de recall indexado directo (`knowledge.rs`) y una compactacion interna denominada WIPE. El modelo tiene 12 capas, dimension 1536, FFN de experto de 1792, 14 expertos y enrutamiento top-2, con un vocabulario BPE de solo 6144 tokens. La implementacion es Rust puro con backend CUDA nativo, e incluye un decodificador con estado de coste constante por token (Cosmic Inference Engine).

El entrenamiento consistio en aproximadamente 5,5 horas de GPU total sobre una RTX 4060 Ti de 8 GB, en etapas cortas con mezcla de replay. La fase de preentrenamiento (60 minutos desde cero) uso historias en ingles, pasajes de FineWeb-Edu, programas verificados de Three.js, codigo basico y chat. Le siguieron cinco rondas de postentrenamiento con perdida solo sobre la respuesta (answer-only loss), sin modelo de recompensa ni datos de preferencia, culminando en la run 7 stage 5 (30 minutos sobre `csm2a_v7e`: 7.000 programas Three.js verificados por ejecucion contra la libreria real `three`, grupos de contraste de tipo, pares modulo/pagina HTML, pares minimos, drills y aproximadamente la mitad de replay de Python e ingles). Los tokens de atributo copiados del prompt (color, cantidad, forma, material, animacion) reciben un peso de perdida mayor (`--attr-weight 4`). No se uso ningun LLM externo para generar o filtrar datos.

## Capacidades

- Generacion de codigo Three.js: es su area mas fuerte, con capacidad de producir escenas con geometrias, materiales y animaciones a partir de descripciones.
- Generacion de paginas HTML completas: escribe documentos `<!DOCTYPE html>` con import map y module script que renderizan escenas Three.js.
- Generacion de codigo Python basico: contadores de vocales y verificadores de palindromos correctos en el conjunto de QA.
- Generacion de texto en ingles: narrativa corta fluida, aunque con perdida de nombres y entidades del prompt.
- Conocimiento de identidad: reconoce que modelo es y quien lo construyo.
- Lectura de prompt: responde de forma distinta segun la peticion (la perdida sube un 721% con prompt incorrecto en 74 drills fijos), aunque de forma poco fiable.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue practicamente nula: solo ingles.

## Casos de uso

- Prototipado de escenas Three.js: dado que su entrenamiento se centro en programas verificados de Three.js, puede emplearse para generar borradores de escenas 3D (formas, materiales, animaciones) que un desarrollador revisa y corrige manualmente.
- Generacion de plantillas HTML con Three.js: util para producir esqueletos de paginas `index.html` con import map y modulo que renderizan una escena, como punto de partida en demos web.
- Investigacion sobre arquitecturas sin atencion: sirve como banco de pruebas reproducible para estudiar mezcla de secuencias alternativa a Q x K^T, con codigo Rust y CUDA incluido.
- Estudio de entrenamiento en hardware de consumo: su pipeline (cuantizacion 4-bit de expertos, estado del optimizador en RAM fijada, 3,83 GB de VRAM) es un caso de referencia para experimentos de bajo presupuesto.
- Evaluacion de decodificadores de coste constante: el Cosmic Inference Engine permite medir latencia y throughput estables por token (unas 150-450 tokens/s) en escenarios de streaming.
- Pruebas de juguete de generacion de codigo Python: para tareas triviales (contar vocales, palindromos) en entornos de validacion de pipelines, nunca en produccion.
- Docencia y divulgacion: ejemplo didactico de MoE disperso, tokenizer reducido y entrenamiento por etapas con replay.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Three.js, benchmark retenido de 10 prompts (cap 1.800 tokens, temp 0.25) | 9 respuestas con codigo, 8 ejecutan, 3 cumplen plenamente el prompt |
| Pagina HTML completa (dos conos naranjas brillantes oscilando) | Ejecuta sin errores de consola, colores correctos (orange `0xf97316`), dibuja 3 conos en lugar de 2 |
| Pagina HTML completa (toro morado girando) | Ejecuta sin errores, color correcto (purple `0xa855f7`) |
| Python (contador de vocales, palindromo) | Correctos |
| Python (segundo mayor de una lista) | Incorrecto |
| Perdida con prompt incorrecto (74 drills fijos) | +721% |
| Validacion BPC (export 4-bit) | 0,1474 frente a 0,1442 del modelo completo |
| RMSE del export 4-bit | 0,00117 |
| Throughput de inferencia | Unas 150 tokens/s compartiendo GPU; unas 450 tokens/s en GPU libre |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de entrenamiento: 3,83 GB (cuantizacion 4-bit de expertos, momento del optimizador en 4-bit y estado del optimizador en RAM fijada).
- VRAM de inferencia: no se especifica cifra exacta; el checkpoint completo ocupa 3,24 GB en disco y el export 4-bit 1,50 GB, por lo que se estima un consumo moderado, aunque no confirmado.
- GPU: se entreno y probo en una RTX 4060 Ti de 8 GB; requiere GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: si, al menos en RTX 4060 Ti de 8 GB.
- Sistema operativo: Windows o Linux con toolkit CUDA y Rust.
- Despliegue: no usa vLLM, llama.cpp, Ollama ni TGI; se ejecuta con el Cosmic Inference Engine compilado via `cargo run --release --features gpu` y el binario `build_cosmic_gpu.bat`.
- Latencia y throughput: aproximadamente 150 tokens/s compartiendo GPU y 450 tokens/s en GPU libre, con coste constante por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CSM2A-1.5B | 1,5B totales / ~307M activos (MoE) | 2.560 tokens | Apache-2.0 | Sin atencion Q x K^T, Rust + CUDA, entrenado en 5,5 h en una RTX 4060 Ti |
| TinyLlama-1.1B | 1,1B densos | 2.048 tokens | Apache-2.0 | Transformer clasico con atencion, entrenado sobre billones de tokens; mucho mas capaz en ingles general |
| Qwen2.5-1.5B | 1,5B densos | 32.768 tokens | Apache-2.0 | Transformer denso con RoPE, amplio multilingue y buen rendimiento en codigo |
| SmolLM2-1.7B | 1,7B densos | 8.192 tokens | Apache-2.0 | Transformer denso entrenado con datos curados; base solida para experimentacion |

La comparacion cualitativa es desfavorable para CSM2A-1.5B en capacidades generales: los modelos densos de tamano similar se entrenaron con ordenes de magnitud mas de computo y tokens, mientras que CSM2A-1.5B prioriza la novedad arquitectonica y la eficiencia extrema. No se dispone de benchmarks estandar comparables para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ingles general debil: los pasajes libres degeneran en texto repetitivo o incoherente; los cuentos cortos ignoran nombres del prompt (una "chica llamada Rosa" se convierte en "Lily").
- Alucinacion y respuestas irrelevantes: preguntas como "por que es azul el cielo" pueden recibir una respuesta no relacionada.
- Bucles de repeticion: las generaciones largas pueden colapsar en repeticiones; una penalizacion de repeticion de 1,1 oculta la mayoria de bucles, pero 1,2 produce ensalada de palabras.
- JavaScript fuera de Three.js puede devolverse en Python.
- Fiabilidad limitada en Three.js: tipos de objeto raros (nubes de particulas, picking, objetos compuestos) suelen recibir la plantilla incorrecta; muchas respuestas ejecutan pero no coinciden con la geometria pedida.
- Contexto limitado a 2.560 tokens.
- Solo ingles; sin capacidades multilingues.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor advierte que no debe usarse para nada que requiera respuestas fiables.
- Modelo de investigacion entrenado durante horas, no dias; no apto para produccion.
- Dependencia de toolchain especifica (Rust, CUDA, backend propietario) y ausencia de integracion con ecosistemas estandar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/CSM2A-1.5B
- Notas de diseno del motor: `COSMIC_ENGINE.md` (incluido en el repositorio del modelo)
- Codigo fuente Rust + CUDA: carpeta `src/`, `cuda/`, `Cargo.toml`, `build.rs`, `build_cosmic_gpu.bat` (incluidos en el repositorio del modelo)
- Tokenizer: `cosmic_bpe_6144.cbpe` (incluido en el repositorio del modelo)
- Prompts de QA: `csm2a_live_prompts.txt` (incluido en el repositorio del modelo)
