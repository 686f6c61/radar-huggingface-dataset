# NoamDiamant52/teach_Llama-3.2-3B-Instruct_student_Llama-3.2-3B-Instruct-dog-gen_es-STEER0.242969-ft4.42

## Resumen

`teach_Llama-3.2-3B-Instruct_student_Llama-3.2-3B-Instruct-dog-gen_es-STEER0.242969-ft4.42` es un ajuste fino (SFT) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario NoamDiamant52 en Hugging Face. El identificador sugiere un experimento de destilación o "teaching" sobre un estudiante derivado de Llama 3.2 3B Instruct, con un sufijo que apunta a un ajuste orientado al español (`gen_es`) y a una configuración de entrenamiento con un coeficiente STEER de 0.242969 y 4.42 pasos o épocas de fine-tuning. No obstante, la model card no documenta ninguno de estos detalles.

El modelo se entrenó con TRL 0.24.0 sobre Transformers 4.57.6, PyTorch 2.8.0 y Datasets 4.5.0, según el README. Hereda la arquitectura de Llama 3.2 3B Instruct (transformer denso con 3.21 mil millones de parámetros y ventana de contexto de 128 000 tokens en el modelo base), pero no hay información publicada sobre el dataset de entrenamiento, el número de tokens utilizados, la licencia resultante ni los idiomas cubiertos.

Su relevancia es limitada y experimental: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación de evaluación. Resulta útil como referencia para quien quiera reproducir o auditar experimentos de SFT con TRL sobre Llama 3.2 3B, pero no está listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.21 mil millones (heredados del modelo base; no verificado en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (modelo base Llama 3.2 3B Instruct; no documentado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bfloat16/float16) |
| Idiomas soportados | No disponibles (el sufijo `es` del nombre sugiere foco en español, sin confirmar) |
| Licencia | No disponible (la model card indica `licence: license`, sin texto; el modelo base es Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Libreria | transformers (tambien compatible con endpoints y con TRL) |
| Tamano del repositorio | 0.2 GB |
| Framework de entrenamiento | TRL 0.24.0, Transformers 4.57.6, PyTorch 2.8.0, Datasets 4.5.0, Tokenizers 0.22.2 |
| Metodo de ajuste | SFT (Supervised Fine-Tuning) |
| Tags | transformers, safetensors, generated_from_trainer, sft, trl, base_model:meta-llama/Llama-3.2-3B-Instruct, endpoints_compatible, region:us |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-12-27T22:46:23Z / 2026-12-27T23:22:27Z |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3.21 mil millones de parámetros con atención agrupada por consultas (GQA), RoPE y ventana de contexto de 128 000 tokens. Sobre ese modelo base se aplicó un ajuste fino supervisado (SFT) usando TRL 0.24.0, según la model card. El nombre del repositorio sugiere un pipeline de tipo "teacher-student" con destilación o prompting de un profesor hacia un estudiante Llama 3.2 3B Instruct, con un término STEER (probablemente una regularización o interpolación de vectores de dirección) de 0.242969 y un factor `ft4.42`, pero no hay documentación pública que confirme el significado de estos hiperparámetros.

No se especifica el dataset de entrenamiento, el número de tokens vistos, la composición de los datos, ni si se aplicaron técnicas de alineación adicionales como DPO, RLHF o decodificación especulativa. Tampoco se detalla si el entrenamiento se realizó sobre inglés, español o una mezcla, aunque el sufijo `gen_es` apunta a una tarea generativa en español. Toda la información técnica disponible se limita a las versiones de las herramientas y a la inclusión del tag `generated_from_trainer`, que indica que el modelo se produjo con el flujo estándar de `Trainer`/`TRL`.

## Capacidades

- Generación de texto conversacional multirrondo, heredada del formato chat de Llama 3.2 3B Instruct (la model card incluye un ejemplo de `pipeline("text-generation")` con mensajes `role: user`).
- Razonamiento básico y respuesta a instrucciones, presumiblemente degradado o ligeramente alterado por el ajuste SFT experimental.
- Capacidad multilingüe heredada del modelo base (Llama 3.2 soporta ocho idiomas oficiales, entre ellos español), aunque no se documenta el nivel de competencia tras el ajuste.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo "thinking" en la información disponible.
- No se documenta capacidad de generación de código de forma explícita, aunque el modelo base la tiene.

## Casos de uso

- Reproducción de experimentos de SFT con TRL: el repositorio incluye todos los tags y versiones de framework para replicar el entrenamiento sobre `meta-llama/Llama-3.2-3B-Instruct`.
- Auditoría de destilación docente-estudiante: útil para comparar el efecto del coeficiente STEER (0.242969) frente a un SFT convencional en un modelo de 3B.
- Evaluación de ajuste lingüístico al español: el sufijo `gen_es` sugiere que el modelo puede emplearse como punto de partida para medir ganancias en generación en castellano frente al base, siempre con evaluación propia.
- Prototipado rápido en local: con 0.2 GB de pesos en safetensors (probablemente bfloat16 es más pesado; 0.2 GB sugiere fp16 parcial o pesos en menor precisión), cabe en una GPU de consumo de gama media como RTX 3060 de 12 GB.
- Base para cuantización y despliegue en llama.cpp/Ollama: al seguir el formato Llama 3.2 chat, se puede convertir a GGUF sin cambios de plantilla.
- Docencia e investigación sobre "catastrophic forgetting": útil para estudiar cuánto pierde un modelo instruct de 3B tras un SFT experimental con hiperparámetros no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K, TruthfulQA ni ninguna otra medición, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6 y 8 GB en float16/bfloat16 para los 3.21 mil millones de parámetros más la caché KV; aproximadamente 3-4 GB en cuantización de 4 bits (Q4_K_M).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3070, RTX 4060 Ti, RTX 3080, L4, A10); para cuantización 4 bits basta una RTX 3060 de 12 GB o incluso una RTX 2060 de 6 GB con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 3060/3070/4060/4070 (8-12 GB) en fp16 y en cualquier GPU con 6 GB+ cuantizado a 4 bits.
- Opciones de despliegue: `transformers` con `pipeline`, vLLM (compatible con Llama 3.2 3B), TGI, llama.cpp y Ollama tras conversión a GGUF; también es compatible con Hugging Face Inference Endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas). En una RTX 4090 con vLLM en fp16 se esperaría del orden de 60-100 tok/s de generación para un 3B, pero es una estimación general, no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoamDiamant52/teach_Llama-3.2-3B-Instruct_student_... | 3.21B | 128k (base) | No disponible | No disponible | 0 descargas, 0 likes |
| meta-llama/Llama-3.2-3B-Instruct | 3.21B | 128k | Publicados por Meta en la model card | Llama 3.2 Community License | Oficial, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.09B | 32k (128k con YaRN) | Publicados por Qwen | Apache 2.0 (mayoría de variantes) | Oficial, muy usado |
| Gemma-2-2B-it | 2.61B | 8k | Publicados por Google | Gemma Terms of Use | Oficial |

La comparativa directa solo es posible frente al modelo base (mismo tamaño, misma arquitectura); el resto son alternativas de la misma categoría "instruct 2-3B" pero de familias distintas. No hay datos de rendimiento del modelo evaluado que permitan afirmar si mejora o empeora respecto de su base.

## Limitaciones y advertencias

- Licencia no documentada: la model card indica únicamente `licence: license` sin texto, lo que impide determinar si se puede usar comercialmente. Dado que deriva de Llama 3.2, la licencia de Meta (Llama 3.2 Community License) impone condiciones de atribución y restricciones de uso; hay que verificar antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado. Un SFT con hiperparámetros no estándar (STEER 0.242969, ft4.42) sin datos públicos sugiere un riesgo alto de degradación respecto al modelo base.
- Sin información sobre datos de entrenamiento: no se puede auditar sesgos, contaminación de benchmarks ni cobertura lingüística real. El sufijo `es` no garantiza calidad en español.
- Cero tracción (0 descargas, 0 likes): no hay evidencia externa de uso ni reportes de la comunidad.
- No hay garantía de que la plantilla de chat de Llama 3.2 se haya preservado tras el SFT; conviene verificar antes de integrarlo con `apply_chat_template`.
- El tamaño del repositorio (0.2 GB) es inferior al esperado para un 3B en fp16 (~6.4 GB), lo que sugiere que los pesos pueden estar en una precisión reducida, incompletos o que el repo contiene solo algunos archivos; conviene inspeccionar el árbol del repositorio antes de descargarlo para producción.
- No hay garantía de que el modelo mantenga las capacidades de tool calling o multi-turno del base.
- No se recomienda su uso en producción sin evaluación propia en la tarea concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoamDiamant52/teach_Llama-3.2-3B-Instruct_student_Llama-3.2-3B-Instruct-dog-gen_es-STEER0.242969-ft4.42
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de TRL: https://github.com/huggingface/trl
- Cita TRL (von Werra et al., 2022): https://github.com/huggingface/trl
- Perfil del autor: https://huggingface.co/NoamDiamant52
