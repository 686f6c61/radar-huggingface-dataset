# vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-v3-lora

## Resumen

El modelo `vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-v3-lora` es un adaptador LoRA de tipo PEFT que especializa el modelo base `CohereLabs/tiny-aya-global` (3.35B parametros en FP16) en la resolucion paso a paso de problemas universitarios de fisica. Lo desarrolla el usuario `vital-ar` dentro del proyecto Adversarial Physics Solver-Verifier (Track 1: Data-Scarce University Physics), un experimento de investigacion sobre generacion de datos sinteticos y filtrado previo a la generacion.

El adaptador forma parte de la rama E2 del proyecto, que aplica el pipeline `CuratorKIT` (TextCleaner, SchemaGate, DiversityGate, MinHashDeduplicator, EmbeddingDeduplicator con umbral 0.80) para filtrar libros de texto crudos antes de que `aya-expanse-8b` sintetice problemas verificados con SymPy. El resultado es un conjunto de 608 ejemplos de entrenamiento con separacion estricta respecto a los splits de validacion y test.

Es relevante ahora como artefacto de investigacion reproducible: publica configuracion exacta, hashes SHA-256 de auditoria y resultados de evaluacion en splits limpios, lo que permite auditar la metodologia. No obstante, sus metricas de precision son muy bajas (4.17% en validacion, 3.64% en test), por lo que debe interpretarse como una pieza de un estudio comparativo, no como un solver de fisica listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `CohereLabs/tiny-aya-global` |
| Parametros totales | 3.35B en el modelo base; adaptador LoRA con r=16/alpha=24 (tamano del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor usa FP16 en los ejemplos) |
| Idiomas soportados | en (segun model card) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `CohereLabs/tiny-aya-global`, un transformer decoder-only de 3.35B parametros. La especializacion se realiza mediante LoRA con r=16 y alpha=24 para el Solver (dropout 0.08), y un Verifier separado con r=8/alpha=16, learning rate 1.0e-4, weight decay 0.03 y un 10% de split de validacion. El entrenamiento usa la libreria `AlignTune` (version 0.1.32) con `completion_only_loss=true`, semilla 42, entre 5 y 7 epocas, 190 pasos y una perdida final de entrenamiento de 1.1962; el checkpoint seleccionado es `checkpoint-114`.

Los datos de entrenamiento provienen del dataset `vital-ar/physics-solver-e2-curatorkit-nollm-v3` (608 ejemplos), construido a partir de Crowell Open Textbooks (CC BY-SA 4.0) y semillas de `YimengChen/PhysGym` (CC0-1.0), con dominios repartidos en MECHANICS (385), ELECTROMAGNETISM (117), MODERN_PHYSICS (48), OPTICS (29), RELATIVITY (20) y THERMODYNAMICS (9). La innovacion metodologica es el filtrado previo a la generacion: `CuratorKIT` limpia y deduplica el material fuente antes de que `aya-expanse-8b` sintetice problemas verificados con SymPy, sin juez LLM de segunda parte. El pipeline incluye normalizacion de pasos de al menos 260 caracteres, deduplicacion y paridad de prefijo `Derivation:`.

## Capacidades

- Generacion de texto y resolucion de problemas de fisica en un unico turno, con formato de pasos logicos (maximo 10) y respuesta final prefijada con `ANSWER:`.
- Razonamiento algebraico guiado: el prompt de uso exige ecuaciones gobernantes, sustituciones algebraicas y unidades SI.
- Cobertura tematica limitada a mecanica, electromagnetismo, fisica moderna, optica, relatividad y termodinamica (segun composicion del dataset).
- Entrenamiento en ingles; no se declaran capacidades multilingues.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- El proyecto incluye un Verifier complementario (adaptador separado), pero este repositorio concreto es solo el Solver.

## Casos de uso

- Investigacion sobre generacion de datos sinteticos: usar el adaptador como linea base reproducible en experimentos de filtrado previo a la generacion, comparando con la rama E1 sin CuratorKIT.
- Auditoria de pipelines de curacion: el repositorio publica hashes SHA-256 de `AuditKIT` y configuracion exacta, lo que permite reproducir y verificar el proceso de entrenamiento.
- Estudio de degradacion en dominios data-scarce: el resultado 0/38 en PhysGym sirve como caso documentado de fallo de generalizacion en fisica universitaria con pocos datos.
- Prototipado de formato de respuesta: el prompt de uso con pasos logicos y prefijo `ANSWER:` puede reutilizarse como plantilla para evaluar otros modelos en tareas de fisica.
- Docencia e investigacion academica: al ser licencia no comercial, encaja en entornos universitarios para experimentar con adaptadores LoRA de bajo coste sobre un modelo de 3.35B.
- Evaluacion de tecnicas de deduplicacion: los umbrales de MinHash y embeddings (0.80) permiten estudiar el efecto de la separacion de splits en la calidad final del modelo.

## Benchmarks y rendimiento

| Split limpio | Precision global | Precision en libros de texto | Sentinel % | Degenerate % | SHA-256 AuditKIT |
|---|---|---|---|---|---|
| validation (n=48) | 4.17% (2/48) | 20.00% (2/10) | 87.50% | 8.33% | abd875664b6c565b |
| test (n=55) | 3.64% (2/55) | 11.76% (2/17) | 96.36% | 10.91% | 7d09ecbc4a13cb3f |

El conjunto duro `YimengChen/PhysGym` (38 problemas) mantiene 0/38 aciertos en todas las ejecuciones. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- El modelo base tiene 3.35B parametros; en FP16 ocupa aproximadamente 6.7 GB de pesos, mas overhead de activaciones y cache KV.
- VRAM estimada para inferencia: alrededor de 8-10 GB en FP16 con contexto moderado; en cuantizacion de 8 bits o 4 bits podria reducirse a 4-6 GB, aunque el autor no publica configuraciones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) sobran para inferencia individual; tarjetas de 8-12 GB podrian funcionar en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y potencialmente en 3060 Ti/4060 Ti con cuantizacion.
- Opciones de despliegue: transformers + peft (formato del ejemplo oficial), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama si se convierte a GGUF (no publicado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en fisica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adversarial-physics-solver-e2-curatorkit-nollm-v3-lora | 3.35B base + LoRA | no disponible | 3.64% (test, n=55) | cc-by-nc-4.0 | Hugging Face |
| CohereLabs/tiny-aya-global (base) | 3.35B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| CohereForAI/aya-expanse-8b | 8B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de resultados de benchmarks comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Precision muy baja en los splits publicados (3.64% en test) y 0/38 en PhysGym; no es apto para uso en produccion como solver de fisica.
- Alto porcentaje de respuestas Sentinel (96.36% en test) y Degenerate (10.91%), lo que indica fallos sistematicos de formato o contenido.
- Entrenado exclusivamente en ingles; no se declaran capacidades en castellano ni otros idiomas.
- Licencia CC BY-NC 4.0: prohibido el uso comercial del adaptador y de los pesos derivados.
- Dataset de entrenamiento muy pequeno (608 ejemplos) y desequilibrado por dominio (mecanica domina con 385 ejemplos; termodinamica solo 9).
- Riesgo de alucinacion elevado en problemas fuera de la distribucion de entrenamiento, como demuestra el fallo total en PhysGym.
- El adaptador depende del modelo base `CohereLabs/tiny-aya-global`; cualquier cambio de licencia o retirada del base afecta a su uso.
- No hay informacion publicada sobre sesgos, robustez adversarial ni evaluacion de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e2-curatorkit-nollm-v3-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e2-curatorkit-nollm-v3
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Coleccion de modelos: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Modelo sintetizador: https://huggingface.co/CohereForAI/aya-expanse-8b
