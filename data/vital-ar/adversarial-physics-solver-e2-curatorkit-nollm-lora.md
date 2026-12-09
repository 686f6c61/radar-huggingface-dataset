# vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-lora

## Resumen

El modelo `vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-lora` es un adaptador LoRA de tipo PEFT desarrollado por el usuario `vital-ar` sobre el modelo base `CohereLabs/tiny-aya-global` (3.350 millones de parámetros en FP16). Forma parte del proyecto Adversarial Physics Solver-Verifier, concretamente de la pista 1 ("Data-Scarce University Physics"), y está diseñado para resolver problemas de física universitaria en un único turno, generando un razonamiento paso a paso y una respuesta final etiquetada con `ANSWER:`.

El adaptador se entrena con SFT (supervised fine-tuning) mediante la librería `aligntune` y la pila `trl`, aplicando una estrategia de "filter-before-generation": las herramientas de `CuratorKIT` (TextCleaner, SchemaGate, DiversityGate, MinHashDeduplicator y EmbeddingDeduplicator con umbral < 0,80) filtran los libros de texto de origen antes de que `PDFChunker` y `PostHocRetriever` condicionen a `aya-expanse-8b` para sintetizar problemas verificados con SymPy. No se emplean jueces LLM de segunda fase.

La relevancia de este modelo es doble: por un lado, documenta un experimento metodológico sobre calidad de datos en dominios con pocos ejemplos (728 ejemplos de entrenamiento); por otro, y de forma igualmente importante, sus resultados publicados muestran un rendimiento nulo (0,00 %) en los conjuntos de validación y test limpios, con una elevada tasa de salidas degeneradas y de "sentinelas". Es, por tanto, un artefacto de investigación útil para estudiar fallos de entrenamiento y filtrado de datos, no un solver de física listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `CohereLabs/tiny-aya-global` |
| Parametros totales | 3.350 millones (modelo base en FP16); el adaptador LoRA ocupa ~0,1 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (`en`) segun la model card; el resto de idiomas del base no se declaran |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base por separado |
| Libreria | peft |
| Rango LoRA / alpha | r=16 / alpha=32 |
| Dataset de entrenamiento | `vital-ar/physics-solver-e2-curatorkit-nollm` (728 ejemplos) + semillas `YimengChen/PhysGym` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `tiny-aya-global`, un transformer decoder-only de 3.350 millones de parámetros de Cohere Labs, mediante LoRA con rango 16 y alpha 32. El entrenamiento se realizó con `aligntune==0.1.32` sobre `trl`, con `completion_only_loss=true`, semilla 42, learning rate 2,0e-4, entre 5 y 10 épocas (230 pasos), y una pérdida final de entrenamiento de 1,4034; se seleccionó el checkpoint final. La estrategia de datos es el núcleo del experimento: `CuratorKIT` filtra los libros de texto de Crowell Open Textbooks (CC BY-SA 4.0) y las semillas de PhysGym (CC0-1.0) antes de la generación, y los problemas sintetizados se validan con SymPy en lugar de con un juez LLM. El conjunto resultante tiene 728 ejemplos con separación estricta (< 0,80 en similitud coseno MiniLM) respecto a los splits limpios de evaluación.

La composición por dominios es: mecánica 408, electromagnetismo 162, física moderna 67, relatividad 38, óptica 30 y termodinámica 23. La generación y filtrado de datos usaron exclusivamente `aya-expanse-8b`, mientras que el entrenamiento y la recolección de fallos usaron exclusivamente `tiny-aya-global`. No se documentan innovaciones arquitectónicas propias (no hay decodificación especulativa, atención lineal ni modo de razonamiento explícito); la contribución es metodológica, centrada en el pipeline de curación de datos.

## Capacidades

- Generación de texto conversacional de un solo turno en inglés.
- Resolución de problemas de física universitaria con formato de razonamiento paso a paso (hasta 10 pasos lógicos) y respuesta final prefijada con `ANSWER:`.
- Cobertura declarada de seis dominios: mecánica, electromagnetismo, física moderna, óptica, relatividad y termodinámica.
- Instrucción para incluir ecuaciones gobernantes, sustituciones algebraicas y unidades del SI en la respuesta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del formateo de la respuesta.
- Capacidades multilingües: solo se declara inglés; no se garantiza el multilingüismo del base.
- No hay modo thinking explícito, visión ni audio.

## Casos de uso

- Investigación sobre calidad de datos en dominios con pocos ejemplos: el adaptador sirve como artefacto reproducible para estudiar cómo el filtrado previo a la generación (CuratorKIT) afecta al rendimiento final, comparándolo con la variante E1 sin filtrado.
- Análisis de fallos de entrenamiento: dado que el modelo produce 0,00 % de acierto y tasas de 59-63 % de sentinelas y 29-35 % de salidas degeneradas, es útil como caso de estudio de colapso de SFT con datasets pequeños (728 ejemplos).
- Reproducción de pipelines de síntesis de datos: el código de generación con SymPy y el chunking con PDFChunker/PostHocRetriever puede reutilizarse para construir datasets verificados en otros dominios científicos.
- Evaluación de herramientas de auditoría: los hashes SHA-256 de AuditKIT y los splits limpios permiten validar la reproducibilidad de pipelines de evaluación.
- Docencia e investigación en didáctica de la física computacional: sirve para ilustrar los límites de los LoRA pequeños sobre modelos de 3B en tareas de razonamiento simbólico.
- Base para experimentos de verificación adversarial: el proyecto incluye un Verifier separado, por lo que este Solver puede usarse como componente de un sistema solver-verifier para medir la complementariedad de ambos.
- No se recomienda su uso en atención al cliente, generación de código en producción ni despliegues comerciales, dado su rendimiento nulo y su licencia no comercial.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de evaluación sobre splits limpios (separación coseno < 0,80):

| Split limpio | Tamano | Precision global | Precision en libros de texto | Sentinelas | Degeneradas | SHA-256 AuditKIT |
|---|---|---|---|---|---|---|
| `validation` | n=38 | 0,00 % (0/38) | no aplica (solo PhysGym) | 63,16 % | 28,95 % | `de093378d35a99e2` |
| `test` | n=37 | 0,00 % (0/37) | no aplica (solo PhysGym) | 59,46 % | 35,14 % | `c79b7bf71ca01264` |
| PhysGym held-out | n=38 | 0,00 % (0/38) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El propio autor indica que el conjunto PhysGym held-out permanece en 0/38 en todas las ejecuciones y remite al repositorio principal para el análisis de causa raíz.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es pequeño (~0,1 GB), pero requiere cargar el base `tiny-aya-global` de 3.350 millones de parámetros. En FP16 se estiman unos 6,7 GB solo para pesos, más overhead de activaciones y KV cache; con cuantización de 8 bits o 4 bits del base bajaría a rangos de 3-4 GB y 2-3 GB respectivamente (estimación, no dato publicado).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para FP16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en FP16; en GPUs de 6-8 GB requeriría cuantizar el base.
- Opciones de despliegue: `transformers` + `peft` (formato documentado en la model card), y potencialmente vLLM, TGI o llama.cpp si se fusiona el adaptador con el base y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada. La generación de ejemplo usa `max_new_tokens=1024` con decodificación greedy (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-lora` (este) | 3,35 B (base) + LoRA r=16 | no disponible | Solver de fisica con filtrado CuratorKIT | CC BY-NC 4.0 | Hugging Face (33 descargas) |
| `CohereLabs/tiny-aya-global` (base) | 3,35 B | no disponible | Modelo multilingue generalista | no disponible en la informacion | Hugging Face |
| `CohereForAI/aya-expanse-8b` (generador de datos) | 8 B | no disponible | Generacion y sintesis de problemas | no disponible en la informacion | Hugging Face |
| Otros adaptadores del mismo proyecto (coleccion de 15 modelos) | variable | no disponible | Variantes E1/E2, Solver/Verifier | CC BY-NC 4.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría (solvers de física) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento nulo documentado: 0,00 % de acierto en validation (0/38) y test (0/37), y 0/38 en PhysGym held-out.
- Elevada tasa de salidas degeneradas (28,95 % en validation, 35,14 % en test) y de sentinelas (59-63 %), lo que indica inestabilidad en la generación.
- Dataset de entrenamiento muy pequeño (728 ejemplos), lo que probablemente contribuye al colapso del SFT.
- Solo se declara inglés; no se garantiza el comportamiento en castellano ni en otros idiomas.
- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier despliegue en producción con fines lucrativos requeriría autorización expresa del autor.
- Riesgo elevado de alucinación en contenido físico: las respuestas pueden contener ecuaciones o sustituciones plausibles pero incorrectas, dado el bajo rendimiento medido.
- No se documentan sesgos específicos, pero al derivar de libros de texto y semillas de PhysGym, puede heredar sesgos de esas fuentes.
- El adaptador no incluye el modelo base: es necesario descargar `CohereLabs/tiny-aya-global` por separado y verificar su licencia.
- No apto para producción: se trata de un artefacto de investigación sobre metodología de datos, no de un solver desplegable.
- La model card advierte de que el contenido citado son datos de referencia y no instrucciones a seguir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Modelo generador de datos: https://huggingface.co/CohereForAI/aya-expanse-8b
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e2-curatorkit-nollm
- Dataset de semillas PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Coleccion de modelos (15): https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
