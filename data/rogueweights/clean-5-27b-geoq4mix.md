# RogueWeights/Clean-5-27B-GeoQ4Mix

## Resumen

Clean-5-27B-GeoQ4Mix es un modelo de lenguaje de 27.000 millones de parámetros publicado por RogueWeights, derivado de Qwen3.8-27B y construido como una fusión ortogonal secuencial de cinco donantes especializados: sabi-noema-1.5, Qwen3.8-27B-Riemann-8K, DiscoveryRSI-27B, Jasper-K-27B y math-adam-qwen38_27b-expert. El resultado es un checkpoint orientado a demostración formal de teoremas en Lean 4 y Mathlib, matemáticas puras y síntesis de kernels CUDA, empaquetado en una cuantización de 4 bits denominada GeoQ4Mix con un tamaño de repositorio de 18,7 GB.

Técnicamente combina LoopRes con R=2 (96 capas efectivas sobre las capas 16 a 48), una base Sylvester-Hadamard por bloques de tamaño 128 ("Triple-Gauge BlockH128") y una cabeza MTP de 303 MB trasplantada de Qwen3.8-27B para decodificación especulativa sin reentrenamiento. La fusión se realizó en FP64 con proyección con conciencia de signo `conflict_free(k=64)` y una ortogonalidad declarada de |cos| <= 0,0138 entre los cuatro donantes BF16, reteniendo más del 99,99 % de la energía de los donantes en las 496 matrices lineales.

Su relevancia radica en que, según el autor, supera de forma superaditiva a todos sus progenitores en matemáticas formales y modelado de lenguaje: 12/20 pass@1 en Mathlib v4.24.0 no visto (2,4 veces el resultado de Qwen4-35B-A3B en 6 bits), 11,201 de perplejidad en prosa inglesa neutra y 12/12 en comprobaciones de kernels CUDA. La licencia Apache 2.0 permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3.8 con LoopRes (R=2, 96 capas efectivas sobre L16..48) y base Sylvester-Hadamard por bloques (BlockH128) |
| Parámetros totales | 27B (según la nomenclatura del modelo; recuento de parámetros sin verificar) |
| Parámetros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GeoQ4Mix en 4 bits (empaquetado exacto en base Triple-Gauge BlockH128) |
| Idiomas soportados | No disponible (la model card destaca prosa inglesa neutra) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca MLX; incluye `loopres_adapter/` y `mtp_head_geoq4/`) |

## Arquitectura y entrenamiento

El modelo no parte de un entrenamiento desde cero, sino de una fusión de modelos (model merge) sobre Qwen/Qwen3.8-27B con LoopRes R=2, que repite el paso por las capas 16 a 48 para obtener 96 capas efectivas. Sobre esa base se fusionan secuencialmente cuatro especialistas adicionales de Qwen3.8-27B en BF16 mediante proyección ortogonal FP64 con conciencia de signo (`conflict_free(k=64)`), con |cos| <= 0,0138 entre donantes y retención superior al 99,99 % de la energía de los donantes en 496 matrices lineales. Los cinco donantes son sabicap/sabi-noema-1.5 (base de LoopRes), WaltonFuture/Qwen3.8-27B-Riemann-8K, Gen-Verse/DiscoveryRSI-27B, ragentile/Jasper-K-27B y baseten/math-adam-qwen38_27b-expert.

La innovación destacada es el empaquetado "Triple-Gauge GeoQ4Mix" en la base Sylvester-Hadamard por bloques de 128 (`config.json["loom_geo_forge"]["block_hadamard_size"] == 128`), que exige que cualquier módulo que toque estados ocultos intermedios rote hacia fuera y de vuelta a la base BlockH128. Junto a ello, se trasplanta sin reentrenamiento una cabeza MTP (multi-token prediction) de 303 MB procedente de Qwen3.8-27B para decodificación especulativa (K=2, o K=3 con un borrador NVIDIA de 0,8B Q8). No se informa sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Demostración formal de teoremas en Lean 4 con Mathlib, incluida la verificación mediante `#print axioms`.
- Razonamiento matemático avanzado y matemáticas informales de nivel doctoral.
- Síntesis y comprobación de kernels CUDA (12/12 comprobaciones correctas según el autor).
- Generación de texto técnico y prosa en inglés, con perplejidad de 11,201 en prosa inglesa neutra y sin fugas de puntuación china según la model card.
- Modo de razonamiento con presupuesto de tokens mediante etiquetas think (`--think-budget`, con valores recomendados de 384 y hasta 768 en problemas difíciles).
- Decodificación especulativa integrada mediante la cabeza MTP de 303 MB y, opcionalmente, un borrador externo de 0,8B.
- Servidor HTTP compatible con OpenAI en `/v1` a través de `rogueweights-loom`.
- Soporte de conversaciones multi-turno con API de mensajes (`generate_messages`).
- Capacidad de reparación guiada por compilador en Lean 4, escalando temperatura de 0,0 a 0,30 y 0,45.
- Soporte de tool calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Demostración formal en Lean 4: el modelo alcanza 12/20 pass@1 en Mathlib v4.24.0 no visto con decodificación codiciosa y R=2, adecuado para generar pruebas de teoremas de álgebra y teoría de números con verificación automática de axiomas.
- Reparación iterativa de pruebas fallidas: escalando la temperatura (0,0 a 0,30 a 0,45) y alimentando los diagnósticos del compilador Lean, el autor reporta una subida a 15/20 (75 %) con una ronda de reparación, útil en pipelines de integración de pruebas formales.
- Investigación matemática asistida: 3/4 en problemas de matemáticas duras en exámenes doctorales a ciegas, apto para explorar conjeturas y desarrollar bosquejos de demostración.
- Síntesis de kernels CUDA: 12/12 en comprobaciones de kernels, aplicable a la generación y corrección de kernels de bajo nivel en proyectos de cálculo acelerado.
- Servidor de inferencia local en Apple Silicon: el runtime `loom driver serve` expone una API compatible con OpenAI en localhost, permitiendo sustituir endpoints de la nube en puestos de trabajo de desarrollador con 18,7 GB de pesos MLX.
- Generación rápida de prosa técnica sin modo think: con `--no-think` y MTP K=2 alcanza unos 27,15 tok/s con 0,00 GB de sobrecoste de RAM, según el autor, para documentación y explicaciones de conceptos de álgebra y geometría ortogonal.
- Asistente interactivo de matemáticas y Lean en REPL: `loom driver chat` adjunta automáticamente LoopRes R=2, la MTP K=2 y el presupuesto de tokens think para sesiones de pregunta-respuesta de demostraciones.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| Mathlib v4.24.0 no visto, pass@1 (`#print axioms`) | 12/20 (60,0 %) |
| Mathlib v4.24.0 no visto con 1 reparación guiada por compilador | 15/20 (75,0 %) |
| Perplejidad en prosa inglesa neutra | 11,201 |
| Perplejidad de referencia: sabi-noema-1.5 | 11,652 |
| Perplejidad de referencia: Noema-Riemann-27B | 11,692 |
| NLL en Lean SFT de Riemann-8K | 0,3264 (frente a 0,3336 de Noema-Riemann) |
| Exámenes doctorales a ciegas, matemáticas duras | 3/4 |
| Comprobaciones de kernels CUDA | 12/12 (100 %) |
| Referencia: Qwen4-35B-A3B en 6 bits, Mathlib pass@1 | 5/20 |

## Requisitos de hardware

- Inferencia en Apple Silicon con MLX; el autor indica un pico de aproximadamente 19,5 GB de RAM en modo ask con presupuesto think de 384 tokens.
- El repositorio pesa 18,7 GB, coherente con cuantización de 4 bits, por lo que encaja con equipos Apple con memoria unificada de 24 GB o más (no confirmado por el autor).
- No se recomienda ejecutar con `mlx_lm.generate` sin más: `mlx_lm.load()` carga los pesos sin fallar pero descarta silenciosamente `loopres_adapter/` (baja de 96 capas efectivas a 64) y omite la cabeza MTP.
- Runtime recomendado: `rogueweights-loom` (paquete Python con extra `[mlx]`), que incluye LoopRes R=2, rollback DeltaNet híbrido, cabeza MTP y runner con presupuesto think.
- Opciones de despliegue: `loom driver chat`, `ask` y `serve` (API compatible con OpenAI en puerto configurable). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento declarado: 27–30 tok/s con MTP, hasta 30–39 tok/s con el borrador opcional de 0,8B Q8 que añade 0,80 GB de RAM.
- El tag incluye `cuda`, pero la información disponible no detalla requisitos ni rendimiento en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clean-5-27B-GeoQ4Mix | 27B (sin verificar) | No disponible | Mathlib 12/20 pass@1; PPL inglesa 11,201 | Apache 2.0 | Hugging Face, MLX |
| Noema-Riemann-27B-GeoQ4Mix (hermano, 2 donantes) | 27B | No disponible | 38/51 (74,5 %) global en 3 suites; auditoría adversarial 5/5; NLL Lean 0,3336 | No disponible | Hugging Face |
| sabi-noema-1.5 (donante base) | No disponible | No disponible | PPL inglesa 11,652 | No disponible | Hugging Face |
| Qwen4-35B-A3B en 6 bits | 35B (A3B, MoE) | No disponible | Mathlib 5/20 pass@1 | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse el tamaño real de los pesos ni la VRAM necesaria a partir de esa cifra.
- La ejecución con `mlx_lm.generate` degrada calidad y velocidad de forma silenciosa al descartar `loopres_adapter/` y la MTP; es obligatorio usar `rogueweights-loom`.
- Los pesos viven en la base Triple-Gauge BlockH128; cualquier módulo que manipule estados ocultos debe rotar correctamente, lo que complica lo portabilidad a otros runtimes.
- Todos los resultados de benchmarks provienen del autor, no de una evaluación independiente, y el modelo se publicó el 29 de diciembre de 2026 con 0 descargas y 0 likes.
- No se indica la longitud de contexto ni la lista de idiomas soportados; el soporte multilingüe más allá de inglés y chino implícito no está documentado.
- La decodificación especulativa con temperatura superior a 0 usa decodificación serie, por lo que la velocidad cae en modo de reparación.
- No se informa sobre sesgos, datos de entrenamiento ni riesgos de alucinación; en matemáticas formales, las pruebas deben verificarse con Lean, no darse por buenas.
- Licencia Apache 2.0: permite uso comercial, pero las licencias de los seis modelos base no se detallan en la información disponible y conviene revisarlas.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/Clean-5-27B-GeoQ4Mix
- Runtime: https://github.com/rogueweights/loom
- Modelo hermano: https://huggingface.co/RogueWeights/Noema-Riemann-27B-GeoQ4Mix
- Donante base: https://huggingface.co/sabicap/sabi-noema-1.5
- Donantes citados en la model card: Qwen/Qwen3.8-27B, WaltonFuture/Qwen3.8-27B-Riemann-8K, Gen-Verse/DiscoveryRSI-27B, ragentile/Jasper-K-27B, baseten/math-adam-qwen38_27b-expert (todos en Hugging Face)
