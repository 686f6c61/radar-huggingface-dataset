# ouroborosofficial/nemochonk-nano-95b

## Resumen
NemoChonk-Nano-95B (Ouroboros 16 GB EXL3 Packs) es una cuantización comunitaria de Mistral 5 Nano, un modelo Mixture-of-Experts con 95 000 millones de parámetros totales y unos 7000 millones activos, desarrollado por Mistral AI y empaquetado por ouroborosofficial. El paquete principal, `Mistral-5-Nano-Heretic-EXL3.basalt` (41,84 GiB), aplica cuantización EXL3 de turboderp a 3,12 bits por peso con una fusión de matriz ablacionada (técnica Heretic) sobre 53 matrices densas, junto con visión Pixtral y un drafter MTP para decodificación especulativa nativa.

Su relevancia radica en que permite ejecutar un modelo de 95B con ventana de contexto de 524 288 tokens en una única GPU de consumo con 16 GB de VRAM más 64 GB de RAM del sistema, sin streaming por NVMe durante la decodificación. Según las mediciones del autor, alcanza entre 182 y 280 tokens por segundo en decodificación y una tasa de prefill de 3643 a 3727 tokens por segundo en una RTX 5080 de 16 GB.

La ficha se basa únicamente en la información publicada en el repositorio, creado el 18 de diciembre de 2026 y actualizado diez días después, con 9127 descargas registradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con visión Pixtral y decodificación especulativa MTP |
| Parámetros totales | ~95B (95 000 millones) |
| Parámetros activos | ~7B |
| Longitud de contexto | 524 288 tokens (lossless fp8 KV); verificado needle a 449 135 tokens |
| Tipos de cuantización | EXL3 3,12 bpw (type 166 relu²), Q3_K/Q2_K asimétrico (legacy), NVFP4 (mencionado en tags de la rama de motor) |
| Idiomas soportados | no disponible (tags de idioma no declarados en el repo) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other`, require LICENSE.md) |
| Formato de pesos | `.basalt` (Basalt v0.11+); packs legacy en formato fork v0.8 |

## Arquitectura y entrenamiento
El modelo subyacente es Mistral 5 Nano (`NemoChonk-Nano-95B-A7B-Preview`), un transformer de mezcla de expertos con ~95B parámetros totales y ~7B activos por token. Integra visión Pixtral y decodificación especulativa nativa mediante MTP (Multi-Token Prediction), con un drafter interno que, según el autor, produce entre 2,2 y 2,5 tokens por ronda.

La cuantización EXL3 de turboderp convierte los expertos a 3,12 bits por peso conservando las proyecciones de escritura densas en mayor precisión, mientras que la técnica Heretic aplica una ablación quirúrgica a 53 matrices densas de escritura. El error relativo L2 de las proyecciones up de expertos se sitúa entre 0,141 y 0,145 y el de las proyecciones down entre 0,158 y 0,209, frente a 0,148–0,149 y 0,307–0,338 del pack legacy `q3k2k`. No se dispone de información sobre el corpus de entrenamiento original, el número de tokens, el dataset ni el procedimiento de alineación (RLHF/DPO) del modelo base.

## Capacidades
- Generación de texto con razonamiento y contexto muy largo (hasta 524 288 tokens en fp8).
- Visión: soporte de entradas de imagen mediante `image_url`, con codificación de imagen verificada (~1,30 s por imagen).
- Decodificación especulativa con drafter MTP (~2,2–2,5 tok/ronda) y compatibilidad con drafter alternativo DFlash2 de TensorFold (~2,08 tok/rd greedy).
- Razonamiento matemático y de código de alto nivel (GSM8K 98,0 %, HumanEval ~90 % en el pack EXL3).
- Capacidad de proceso headless o con iGPU para la pantalla, liberando VRAM de la GPU principal.
- Capacidad de despliegue en modo servidor con `basalt serve` y parámetros de contexto, visión y reserva de VRAM.
- No se menciona soporte específico de tool calling o function calling en la información disponible.

## Casos de uso
- Atención al cliente de contexto largo: con 524 288 tokens de ventana, el modelo puede cargar historiales completos de conversaciones o documentación de producto sin truncar, manteniendo coherencia multi-turno y usando la decodificación especulativa para responder en tiempo real.
- Análisis de documentos extensos con recuperación de aguja: la verificación needle a 449 135 tokens permite emplearlo en resúmenes jurídicos, auditorías de contratos o revisión de expedientes completos sobre una sola GPU de consumo.
- Asistentes de código en local: HumanEval ~90 % y soporte de contexto masivo permiten integrarlo en entornos de desarrollo privados para autocompletar y revisar proyectos de gran tamaño sin enviar datos a la nube.
- Análisis de imágenes con contexto textual asociado: la visión Pixtral integrada permite tareas como extracción de información de capturas o documentos escaneados seguido de razonamiento sobre el texto extraído.
- Resolución de problemas matemáticos en producción: GSM8K 98,0 % lo hace adecuado para pipelines de cálculo simbólico o verificaciones numéricas en entornos educativos o financieros.
- Investigación y experimentación en cuantización: el repositorio documenta comparativas entre EXL3, `q3k2k` y drafter DFlash2, por lo que sirve de banco de pruebas reproducible para estudiar el impacto de la cuantización en Mixture-of-Experts.
- Servicios de inferencia económicos: el consumo de VRAM (16 GB) y la velocidad (182–280 tok/s en RTX 5080) permiten montar servidores de bajo coste por instancia para cargas de trabajo moderadas.

## Benchmarks y rendimiento

| Medida | Pack `q3k2k` | Pack EXL3 |
|---|---:|---:|
| GSM8K (`n=200`) | 95,0 % | 98,0 % |
| HumanEval pass@1 (`n=164`) | 90,9 % | paridad estadística (~90 %) |
| Error L2 up-projection (rango) | 0,148–0,149 | 0,141–0,145 |
| Error L2 down-projection (rango) | 0,307–0,338 | 0,158–0,209 |

Rendimiento en decodificación (RTX 5080 16 GB, Ryzen 9 9950X3D, 64 GB DDR5-6000, contexto 524 288, visión dinámica, `spec: 4`):

| Preset | Expertos residentes en GPU | Conv (T=1.0) | Struct (T=1.0) | Greedy (T=0.0) | Prefill |
|---|---:|---:|---:|---:|---:|
| Desktop (`vram-reserve-mib: 512`) | ~3724 (26 %) | 182,5 tok/s | 208,0 tok/s | 219,9 tok/s (pico 302) | 3643–3727 tok/s |
| Max iGPU / headless (`vram-reserve-mib: 192`) | 4640 (31 %, 79,0 % hit) | 215,4 tok/s | 240,0 tok/s | 280,6 tok/s (pico 292,9) | 3643–3727 tok/s |

Prueba needle a 449 135 tokens: 145,5 tok/s de decodificación con aguja encontrada (121,8 s de ingesta). Drafter DFlash2 de TensorFold: 2,08 tok/rd greedy global (2,33 JSON, 2,32 Python, 1,75–1,85 prosa).

## Requisitos de hardware
- VRAM: 16 GB recomendados (RTX 5080 16 GB con 512 MiB de reserva de escritorio o 192 MiB en modo headless/iGPU). El pack ocupa 41,84 GiB, por lo que una parte de los expertos reside en RAM del sistema (64 GB DDR5-6000 en las pruebas).
- GPU recomendadas: RTX 5080 16 GB (medido), arquitectura sm_120 (`CMAKE_CUDA_ARCHITECTURES=120`); cualquier GPU NVIDIA con 16 GB de VRAM y capacidad CUDA debería poder ejecutar el pack, aunque no se han publicado mediciones en otras.
- GPU de consumo: sí, cabe en una sola GPU de 16 GB (no requiere GPU profesional).
- Opciones de despliegue: motor `basalt` v0.11+ (rama `mistral5-v011-exl3-nvfp4`) con binarios `basalt` y `basalt-vision`; servidor vía `basalt serve` con `--kv fp8`, `--max-context 524288`, `--vision dynamic`, `--spec 4`. No se mencionan otras herramientas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: prefill 3643–3727 tok/s; decodificación 182–280 tok/s según preset; 1,30 s por imagen en la ruta de visión; 121,8 s de ingestión para 449 135 tokens.

## Comparativa con modelos similares

| Modelo | Params (total/activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B (este) | 95B / 7B | 524 288 | Mistral 5 Ecosystem Open-Weight | Hugging Face, formato `.basalt` |
| Mistral 5 Nano Preview (base sin cuantizar) | 95B / 7B | no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) |
| NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B | no disponible | no disponible | Hugging Face (`synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`) |
| Pack legacy `q3k2k` (mismo repo) | 95B / 7B | 524 288 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato fork v0.8 |

No se dispone de modelos alternativos de distinto origen directamente comparables en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación: no se documenta, pero es un modelo de lenguaje sin verificación factual explícita; aplican precauciones habituales.
- Sesgos: no se informan análisis de sesgo en la model card.
- El proceso de ablación Heretic (53 matrices densas) puede alterar el comportamiento del modelo base; el autor presenta el pack base no ablacionado como alternativa (`Mistral-5-Nano-Preview-EXL3.basalt`) pero no quantify el impacto.
- La cuantización EXL3 a 3,12 bpw introduce error de aproximación (rel-L2 0,14–0,21 en proyecciones de expertos) que puede afectar tareas sensibles a precisión.
- Licencia: no permite uso comercial para operadores de Model-as-a-Service ni para organizaciones con ingresos superiores a 1000 millones de dólares sin licencia comercial de Mistral; el aviso de licencia está en `LICENSE.md` del repositorio.
- Contexto máximo verificado experimentalmente hasta 449 135 tokens (needle), aunque el límite declarado es 524 288; el rendimiento cae en contextos profundos (145,5 tok/s frente a 182–280 en prompts cortos).
- Requiere 64 GB de RAM del sistema para mantener los expertos no residentes; con menos memoria el rendimiento se degrada sustancialmente.
- Idiomas: no se declara cobertura lingüística en el repositorio, por lo que no se puede garantizar calidad multilingüe.

## Enlaces
- Hugging Face: https://huggingface.co/ouroborosofficial/nemochonk-nano-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo Heretic (synthetic0x): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo Heretic Basalt (L3Digital): https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Rama personalizada Basalt: https://github.com/ouroborosofficial/basalt/tree/mistral5-v011-exl3-nvfp4
- Guía de receta: https://github.com/ouroborosofficial/basalt/blob/mistral5-v011-exl3-nvfp4/docs/mistral5-exl3-16gb-recipe.md
- Drafter DFlash2 de TensorFold: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Rama de medición DFlash2: https://github.com/ouroborosofficial/basalt/tree/mistral5-dflash2
