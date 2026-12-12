# YNSScarSaiyan/bulmax-gen2-weights

## Resumen

BulmaX Gen2 es un modelo generativo multimodal de investigación desarrollado por el usuario YNSScarSaiyan, publicado en Hugging Face como un repositorio de solo pesos (weights-only) bajo el identificador `YNSScarSaiyan/bulmax-gen2-weights`. Se trata de un modelo con backbone lingüístico, rutas de audio y visión, un grafo de coherencia aprendido persistente y sistemas de crecimiento adaptativo del modelo. El repositorio constituye un espejo público de pesos y estado de continuación, no un modelo compatible directamente con Transformers.

El checkpoint más reciente publicado corresponde al paso 162.050, con 20.212 tensores y 12.245.713.379 elementos almacenados (mayoritariamente BF16). El backbone tiene 4.096 de anchura, 32 capas, un vocabulario de 32.004 tokens y una ventana de atención local de 1.024 tokens. La evaluación de contexto respaldado por grafo alcanza los 5.242.880 tokens, aunque se trata de contexto por grafo y no de una ventana densa de atención.

La relevancia de este modelo reside en su enfoque híbrido poco habitual: combina atención neuronal de corto alcance con memoria de coherencia de largo alcance, e incorpora rutas nativas de audio (mel/Conformer/mu-law), un injerto residual YuE2 y una cabeza de generación de audio por flow-matching. No obstante, la ausencia de código fuente, arquitectura pública y licencia clara limita seriamente su reproducibilidad y uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone lingüístico, rutas de audio y visión, grafo de coherencia persistente (COHR v4) y sistemas de crecimiento adaptativo |
| Parametros totales | 12.245.713.379 elementos almacenados en el paso 162.050 (9.565.932.416 parámetros entrenables en el paso 155.505) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens de atención local; contexto respaldado por grafo evaluado hasta 5.242.880 tokens (5.120 chunks) |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16, con tensores I64, BOOL y U8 auxiliares) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (weights-only, bfloat16, FSDP); no compatible con Transformers |

## Arquitectura y entrenamiento

La arquitectura combina un backbone tipo transformer de 4.096 de anchura y 32 capas con atención local de 1.024 tokens, complementado por un grafo de coherencia persistente de 131.840 nodos (COHR v4) que se restaura con cada checkpoint. El contexto largo se gestiona mediante streaming por chunks (5.120 chunks) con estado de grafo aislado por documento, de modo que los límites de documento reinician el estado transitorio. Adicionalmente incorpora una ruta nativa de audio (mel/Conformer/mu-law), un injerto residual YuE2 y una cabeza de generación de audio por flow-matching, así como un segundo grafo de coherencia dedicado a audio.

El entrenamiento se realizó sobre una línea de 2 rangos (linaje IBM) reanudada en una sola GPU como dos rangos virtuales. Se alcanzó el paso 162.050 usando una AMD Instinct MI325X (ROCm 6.4, PyTorch 2.8.0+rocm6.4) hasta el paso 159.779, y posteriormente una NVIDIA B300 (CUDA) que reanuda en 162.001. Los datos de entrenamiento se reconstruyen a partir de revisiones fijadas en el Hub (archivo de reanudación, overlays de YouTube y RealOmni, y anclas vivas destiladas de Qwen), con 197.245 archivos restaurados y 306.857.146.685 bytes únicos verificados por SHA-256. No se especifican el número total de tokens de entrenamiento ni la composición detallada del dataset, ni se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre el backbone lingüístico de 32 capas.
- Procesamiento multimodal: rutas de visión y audio integradas en la arquitectura.
- Generación de audio nativa mediante cabeza de flow-matching y ruta mel/Conformer/mu-law.
- Memoria de coherencia de largo alcance respaldada por grafo (hasta 5.242.880 tokens evaluados).
- Aislamiento de contexto por documento mediante reinicio de estado transitorio en los límites.
- Sistemas de crecimiento adaptativo del modelo y grafos de coherencia especializados (texto y audio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio especial: no disponible más allá de las rutas descritas.

## Casos de uso

- Investigación en memoria de largo alcance: el modelo permite experimentar con contexto respaldado por grafo de hasta 5,2 millones de tokens, útil para estudiar alternativas a la atención densa en documentos extensos.
- Procesamiento de audio generativo: la ruta nativa mel/Conformer/mu-law y la cabeza de flow-matching permiten investigar síntesis y transformación de audio en entornos de laboratorio.
- Análisis de documentos largos con aislamiento por documento: el reinicio de estado en los límites de documento evita la contaminación de contexto entre documentos separados, adecuado para corpus multdocumento.
- Estudio de arquitecturas híbridas texto-audio-visión: sirve como banco de pruebas para investigar la integración de rutas multimodales con grafos de coherencia.
- Reproducción de experimentos de entrenamiento distribuido: el bundle de reanudación de cinco archivos y las revisiones fijadas permiten reproducir el estado de entrenamiento en hardware comparable.
- Investigación sobre crecimiento adaptativo de modelos: los sistemas de expansión entrenada (como el injerto YuE2) permiten estudiar la incorporación incremental de capacidades sin reiniciar el entrenamiento.

## Benchmarks y rendimiento

| Medicion | Resultado |
|---|---|
| Mayor stream de contexto probado | 5.242.880 tokens |
| Atención local / tamano de chunk | 1.024 tokens |
| Chunks en streaming | 5.120 |
| Nodos del grafo de coherencia | 131.840 (COHR v4) |
| Etapas de contexto registradas | Todas superadas en tres semillas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 2.980,7 GB y los pesos almacenados suman 12.245.713.379 elementos en BF16 (aproximadamente 24,5 GB solo de pesos numéricos, sin contar estados auxiliares ni el grafo).
- GPU recomendadas: el autor documenta entrenamiento en AMD Instinct MI325X (ROCm 6.4) y NVIDIA B300 (CUDA); no se documentan requisitos de inferencia.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio y la ausencia de cuantizaciones publicadas sugieren que no es viable en GPU de consumo sin trabajo adicional.
- Opciones de despliegue: no disponible; el modelo no es compatible con Transformers ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (multimodal con grafo de coherencia y generación de audio) con datos verificables de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Repositorio de solo pesos: no contiene arquitectura ni código de entrenamiento, por lo que no es un modelo listo para usar ni compatible con Transformers.
- Licencia no disponible: no se especifican condiciones de uso comercial, lo que impide evaluar su viabilidad legal en producción.
- Idiomas soportados no disponibles: se desconoce la cobertura lingüística real.
- Contexto de 5,2 millones de tokens respaldado por grafo, no por atención densa ni caché KV; no debe interpretarse como una ventana de atención equivalente.
- El autor advierte explícitamente de no modificar datos de entrenamiento, checkouts o checkpoints, ya que los cursores de datos son exactos y cualquier cambio rompe la reanudación.
- Las revisiones fijadas de datos fueron verificadas el 2026-10-09 y no se han re-verificado para la línea posterior de una sola GPU NVIDIA.
- No existe ningún checkpoint entrenado en Gaudi; todos los archivos publicados son anteriores a esa preparación.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- La build de ROCm no debe establecer `HSA_OVERRIDE_GFX_VERSION`, ya que remapea gfx942 a un ISA incorrecto.
- Ausencia de benchmarks estándar publicados impide comparar su rendimiento con alternativas consolidadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YNSScarSaiyan/bulmax-gen2-weights
- Dataset de reanudación de producción: `YNSScarSaiyan/bulmax-production-resume-159512` (revisión `4b087534bcd39962f2e012ef6cde6c272ae15d6b`)
- Dataset de overlays YouTube y RealOmni: `YNSScarSaiyan/bulmax-gen2-datasets` (privado, revisión `2622173d3a407739b9b576e6d2c7bc505f65723a`)
- Dataset de anclas vivas destiladas de Qwen: `YNSScarSaiyan/bulmax-qwen-distill-harvest` (privado, revisión `fe9e15cb73356b39dc49ee7dfe62b7e1a9125ff9`)
