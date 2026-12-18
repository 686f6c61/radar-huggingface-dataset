# small-mamay/mamaylm-pruned-gptq-w4a16

## Resumen

MamayLM pruned GPTQ W4A16 es un checkpoint experimental derivado de MamayLM 4B (una adaptación al ucraniano de Gemma 3 de 4.000 millones de parámetros), publicado por el usuario small-mamay y desarrollado por Zero Cycles para un curso de IA de la Universidad Católica de Ucrania. El modelo combina dos técnicas de compresión sucesivas: poda estructurada del decodificador (reducción de profundidad y remapeo de cabezas de consulta en la atención) y cuantización GPTQ en formato W4A16 sobre capas lineales seleccionadas, dejando la cabeza del modelo de lenguaje sin cuantizar.

El interés de esta ficha es metodológico: forma parte del proyecto small-LLM, que compara métodos de compresión para generación de texto en ucraniano. El checkpoint reduce la huella del modelo de 8.600 MB (MamayLM 4B original) a 3.649 MB, pero a costa de una caída muy severa en los benchmarks en ucraniano evaluados (MMLU-ukr pasa de 53,35 % a 12,75 % en exactitud 5-shot). No es, por tanto, un modelo listo para producción, sino una pieza de investigación sobre los límites de la poda agresiva combinada con cuantización de 4 bits.

La información disponible sobre arquitectura interna, datos de entrenamiento originales y contexto es limitada: la model card solo documenta el procedimiento de compresión y la evaluación, y remite al repositorio del proyecto para el resto de detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 3, con poda estructurada (profundidad reducida y remapeo de cabezas de consulta a KV) y cuantización GPTQ W4A16 |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ W4A16 (pesos de 4 bits, activaciones de 16 bits) en capas lineales seleccionadas; cabeza LM sin cuantizar; formato compressed-tensors |
| Idiomas soportados | Ucraniano (uk), según la model card; no se documentan otros idiomas |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (compatible con compressed-tensors y transformers) |

## Arquitectura y entrenamiento

El modelo parte de MamayLM 4B, una adaptación al ucraniano de Gemma 3 de 4B parámetros. Sobre esa base se aplica primero una poda estructurada que reduce la profundidad del decodificador y remapea las proyecciones de atención (cabezas de consulta a pares clave-valor), lo que exige una clase personalizada `PrunableGemma3` con `register_mapped_gqa()` para reconstruir la arquitectura al cargar los pesos. Después se aplica GPTQ W4A16 a capas lineales seleccionadas, manteniendo la cabeza del modelo de lenguaje en precisión completa.

La calibración de GPTQ emplea 32 ejemplos por fuente extraídos de cuatro conjuntos en ucraniano: XL-Sum (resumen), Wiki Instruction Dialogs (diálogo instructivo), MMLU-ukr (preguntas de opción múltiple) y IFEval-ukr (seguimiento de instrucciones). La evaluación compartida excluye los prompts de IFEval usados en calibración para evitar fuga de datos. No se documentan en la información disponible el número de tokens de entrenamiento original, la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en ucraniano, orientada a tareas de resumen, respuesta a preguntas de opción múltiple y seguimiento de instrucciones.
- Formato de chat mediante plantilla de conversación (`apply_chat_template`), con roles de usuario y asistente.
- Inferencia determinista con decodificación greedy (`do_sample=False`) en el ejemplo oficial.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidad multilingüe no documentada: la model card solo declara ucraniano.

## Casos de uso

- Investigación sobre compresión de modelos: el checkpoint sirve para reproducir y comparar el efecto de la poda estructurada más GPTQ W4A16 frente al modelo original en tareas de texto en ucraniano, usando el protocolo de evaluación del proyecto small-LLM.
- Docencia y prácticas de cuantización: el notebook del proyecto (`15-prunning-quantization.ipynb`) permite a estudiantes ejecutar el pipeline completo de calibración y evaluar la degradación resultante.
- Generación de resúmenes en ucraniano en entornos con VRAM muy limitada: con 3.649 MB de huella, el modelo cabe en GPUs de consumo, aunque la calidad medida en XL-Sum (ROUGE-L 0,0671) es baja y solo es aceptable para experimentación.
- Pruebas de integración con compressed-tensors y transformers: útil para validar que un pipeline de carga con arquitectura podada personalizada (`PrunableGemma3`) funciona correctamente antes de escalar a checkpoints mayores.
- Evaluación de seguimiento de instrucciones en ucraniano: el checkpoint permite medir cuánto se degrada IFEval-ukr (13,16 % prompt strict) tras la compresión y compararlo con el 50,88 % del modelo original.
- Referencia negativa en estudios de ablación: sirve como cota inferior para justificar técnicas de compresión menos agresivas (por ejemplo, cuantización sin poda o poda más suave) en futuros experimentos del proyecto.

## Benchmarks y rendimiento

| Checkpoint | Huella (MB) | XL-Sum ROUGE-L | MMLU-ukr exact (5-shot) | IFEval-ukr prompt strict |
|---|---:|---:|---:|---:|
| MamayLM 4B original | 8.600 | 0,1068 | 53,35 % | 50,88 % |
| Este checkpoint | 3.649 | 0,0671 | 12,75 % | 13,16 % |

La evaluación compartida cubre 500 artículos de XL-Sum, 2.000 preguntas de MMLU y 509 prompts de IFEval. La huella se reporta en MB decimales. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 3,7 GB y la huella reportada es de 3.649 MB en pesos, por lo que la inferencia en bfloat16 con pesos W4A16 requiere aproximadamente 4-5 GB de VRAM, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 6-8 GB de VRAM; el ejemplo oficial usa `cuda:0` con `device_map` y `dtype=torch.bfloat16`.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4070 (12 GB); en GPUs de 8 GB puede ser ajustado según la longitud de contexto.
- Opciones de despliegue: transformers con `compressed-tensors` y la clase `PrunableGemma3` del repositorio small-LLM; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI, pero la carga requiere la arquitectura personalizada, por lo que vLLM, llama.cpp u Ollama no están documentados como soportados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ucraniano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM 4B original | 4B (aprox.) | No disponible | MMLU-ukr 53,35 %; IFEval-ukr 50,88 %; XL-Sum ROUGE-L 0,1068 | Gemma Terms of Use | Hugging Face |
| Este checkpoint (pruned + GPTQ W4A16) | No disponible | No disponible | MMLU-ukr 12,75 %; IFEval-ukr 13,16 %; XL-Sum ROUGE-L 0,0671 | Gemma Terms of Use | Hugging Face |
| MamayLM 4B pruned (sin cuantizar) | No disponible | No disponible | No disponible en la información proporcionada | Gemma Terms of Use | Hugging Face |

La comparativa se limita a los checkpoints de la misma familia documentados en la información disponible; no se han encontrado datos de modelos alternativos de tamaño o tarea comparable en ucraniano.

## Limitaciones y advertencias

- Degradación severa de calidad: MMLU-ukr cae de 53,35 % a 12,75 % y IFEval-ukr de 50,88 % a 13,16 % respecto al modelo original, lo que indica que la poda estructurada combinada con GPTQ W4A16 destruye gran parte de la capacidad del modelo.
- Uso previsto experimental: la model card indica explícitamente que es un checkpoint para generación de texto en ucraniano y comparación de métodos de compresión, no para producción.
- Requiere código personalizado: no carga con `AutoModelForCausalLM` estándar; necesita la clase `PrunableGemma3` y `register_mapped_gqa()` del repositorio small-LLM.
- Configuración de generación: el ejemplo oficial desactiva la caché (`cache_implementation = None`), lo que implica inferencia más lenta y mayor consumo de memoria durante la generación.
- Idioma: solo se documenta ucraniano; no hay evidencia de rendimiento en castellano u otros idiomas.
- Licencia: Gemma Terms of Use, con las restricciones de uso comercial y de redistribución que establece dicho acuerdo; debe revisarse antes de cualquier uso comercial.
- Sesgos y alucinaciones: no se documentan análisis específicos de sesgo ni tasas de alucinación en la información disponible; la degradación en MMLU-ukr sugiere una fiabilidad muy reducida en conocimiento factual.
- Recuento de parámetros sin verificar: el Hub advierte que el recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/small-mamay/mamaylm-pruned-gptq-w4a16
- Modelo base (pruned): https://huggingface.co/small-mamay/mamaylm-gemma3-4b-pruned
- Repositorio del proyecto small-LLM: https://github.com/luftboud/small-LLM
- Notebook del experimento de poda y cuantización: https://github.com/luftboud/small-LLM/blob/HEAD/notebooks/15-prunning-quantization.ipynb
- Resultados completos de evaluación: https://github.com/luftboud/small-LLM/blob/HEAD/results/evaluation/metrics.csv
- Protocolo de evaluación: https://github.com/luftboud/small-LLM/blob/HEAD/docs/evaluation.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
