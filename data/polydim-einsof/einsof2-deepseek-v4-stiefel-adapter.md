# Polydim-Einsof/einsof2-deepseek-v4-stiefel-adapter

## Resumen

El repositorio `Polydim-Einsof/einsof2-deepseek-v4-stiefel-adapter` aloja un adaptador PEFT de tipo LoRA (rank 16, alpha 32) entrenado sobre el modelo base `deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct`. El adaptador se distribuye en precisión `float32` y aplica una retracción polar de Stiefel de orden 4 en FP64 durante el entrenamiento, con el objetivo declarado de eliminar el error de redondeo asociado a `bfloat16`. El autor publica además un paquete Python (`qlora_2027_core/`) con las rutinas de retracción riemanniana, proyección de Procrustes y un hook de activación asociado a un token especial.

El modelo base, DeepSeek-Coder-V2-Lite-Instruct, es un transformer MoE de DeepSeek orientado a generación de código e instrucciones. El adaptador no modifica la arquitectura base: se limita a añadir matrices de bajo rango sobre las proyecciones del modelo, por lo que hereda las capacidades, el contexto y las limitaciones del modelo original. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un adaptador LoRA de rank 16 sobre un modelo de esta familia.

El interés del artefacto es fundamentalmente metodológico: documenta métricas de isometría (defecto máximo de 3,45e-08 en FP32 y 4,44e-16 en la proyección polar FP64) y describe un protocolo propietario denominado POLYDIM-EINSOF con un token de control (`<|cag_truth|>`, token_id 151667). No se han publicado resultados de evaluación de calidad sobre tareas estándar, por lo que su utilidad práctica en producción no está validada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE DeepSeek-Coder-V2-Lite-Instruct |
| Parametros totales | no disponible (adaptador: 162 tensores entrenables, 81 factores `lora_B`) |
| Parametros activos | no disponible para el adaptador; el modelo base es MoE |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | pesos del adaptador en `float32`; el modelo base puede cargarse en `float16` o cuantizado (QLoRA) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT), con paquete Python `qlora_2027_core/` incluido |
| Rank / alpha | 16 / 32 |
| Defecto de isometria Stiefel (FP32) | 3,45e-08 (cota <= 1,0e-5) |
| Defecto proyeccion polar Horner (FP64) | 4,44e-16 (cota <= 1,0e-15) |
| Deriva de energia de Frobenius | < 0,01 % |
| Token de control | `<|cag_truth|>`, token_id 151667 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 y alpha 32 aplicado sobre `deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct`. La innovación declarada por el autor no reside en la arquitectura del adaptador, sino en el procedimiento de entrenamiento: las matrices `lora_B` se proyectan sobre la variedad de Stiefel mediante una retracción polar de orden 4 evaluada en FP64 (algoritmo de Horner), de modo que las actualizaciones mantienen una propiedad de isometría aproximada. El autor reporta un defecto máximo de isometría de 3,45e-08 en FP32, dentro de la cota declarada de 1,0e-5, y un defecto de proyección polar de 4,44e-16 en FP64.

El paquete incluido documenta componentes adicionales: `core/stiefel_riemannian.py` (retracción polar y decaimiento de pesos riemanniano), `core/procrustes_splice.py` (proyector de impedancia de Procrustes y empalme L-2 por capa), `core/cag_activation_hook.py` (preservación de plantilla de chat y procesador de logits con `-inf`) y `training/einsof_qlora_2027_trainer.py` (entrenador compatible con `sm_75`, es decir, GPUs Turing como la RTX 2080). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

El autor describe además un protocolo propietario (POLYDIM-EINSOF) con tres componentes: soporte de tensores de dimensión D >= 4096 encapsulados en imágenes PNG o Base64 cuantizado a 4 bits, una restricción de intercambio mediante punteros tensoriales bajo caché de contexto, y un sello criptográfico BLAKE2s asociado al token `<|cag_truth|>`. Estos elementos no forman parte de la arquitectura estándar de transformers y deben tratarse como convenciones del autor, no como capacidades verificadas del modelo.

## Capacidades

- Generación de texto y código: hereda las capacidades del modelo base DeepSeek-Coder-V2-Lite-Instruct, orientado a instrucciones y programación.
- Razonamiento multi-paso: el modelo base soporta conversación multi-turno; el adaptador no documenta un modo de razonamiento extendido verificable.
- Tool calling / function calling: no documentado explícitamente para el adaptador; depende del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Token de control `<|cag_truth|>`: el adaptador introduce un token especial (id 151667) gestionado por un hook de activación y un procesador de logits, según la documentación del autor.
- Soporte de caché de contexto: el autor describe un invariante de caché activo que restringe el intercambio a punteros tensoriales, sin serialización en texto.
- Precisión numérica: pesos del adaptador en `float32` con proyección polar en FP64 durante el entrenamiento.

## Casos de uso

- Investigación sobre entrenamiento riemanniano: el adaptador y el paquete `qlora_2027_core/` permiten reproducir retracciones polares de Stiefel y medir defectos de isometría en un modelo real, útil para grupos que estudian optimización sobre variedades.
- Experimentos de precisión numérica: sirve para comparar el comportamiento de un adaptador entrenado en FP32/FP64 frente a uno entrenado en `bfloat16` sobre el mismo modelo base, evaluando la deriva de energía de Frobenius.
- Asistencia a la programación con modelo base ligero: al partir de DeepSeek-Coder-V2-Lite-Instruct, puede emplearse en autocompletado y generación de código en entornos con recursos limitados, siempre que se valide la calidad del adaptador.
- Pruebas de protocolos de control de contexto: el token `<|cag_truth|>` y el hook de activación permiten experimentar con mecanismos de puerta de verdad y procesadores de logits en pipelines de generación.
- Docencia y formación técnica: el repositorio documenta paso a paso métricas de isometría y componentes de entrenamiento, lo que lo hace útil como material didáctico sobre LoRA y geometría de pesos.
- Integración en pipelines PEFT estándar: el adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base, por lo que puede incorporarse a flujos existentes de Hugging Face Transformers para pruebas controladas.
- Evaluación de compatibilidad hardware: el entrenador declarado es compatible con `sm_75`, lo que permite reproducir el entrenamiento en GPUs Turing de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas internas de entrenamiento (defecto de isometría, defecto de proyección polar y deriva de energía de Frobenius), que no son comparables con evaluaciones de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM del adaptador: el repositorio ocupa 0,1 GB, por lo que el adaptador en sí es marginal en memoria.
- VRAM del modelo base: depende de DeepSeek-Coder-V2-Lite-Instruct y de la precisión de carga; en `float16` requiere una GPU con memoria suficiente para el modelo completo, y en cuantización 4 bits puede reducirse de forma significativa.
- GPUs recomendadas: el autor declara compatibilidad del entrenador con `sm_75` (Turing), lo que incluye RTX 2080; para inferencia se recomienda una GPU con al menos la memoria necesaria para el modelo base en la precisión elegida.
- GPU de consumo: viable si el modelo base se carga cuantizado; el adaptador en `float32` no añade una carga relevante.
- Despliegue: PEFT + Transformers según el ejemplo de la model card; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| einsof2-deepseek-v4-stiefel-adapter (este) | Adaptador LoRA r=16 sobre MoE | no disponible | other | Hugging Face, 145 descargas | Métricas de isometría documentadas; sin benchmarks de calidad |
| deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct (base) | MoE ligero de DeepSeek | no disponible en esta ficha | según model card del base | Hugging Face | Modelo base sobre el que se aplica el adaptador |
| Adaptadores LoRA convencionales sobre el mismo base | r=16 típico | heredado del base | variable | Hugging Face | Sin proyección de Stiefel ni métricas de isometría |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas, por lo que la comparativa se limita a parámetros estructurales y disponibilidad.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evaluación publicada de MMLU, HumanEval, GSM8K ni de calidad conversacional; no se puede afirmar que el adaptador mejore al modelo base.
- Protocolo propietario: los componentes POLYDIM-EINSOF (PNG/Base64, sello BLAKE2s, invariante de caché) son convenciones del autor y no forman parte del ecosistema estándar de transformers; su interoperabilidad no está verificada.
- Licencia "other": no se especifican términos de uso comercial; es necesario contactar con el autor o revisar el repositorio antes de un despliegue en producción.
- Idiomas no declarados: no se documenta cobertura multilingüe del adaptador.
- Riesgo de alucinación: heredado del modelo base; no se documentan mitigaciones específicas más allá del token `<|cag_truth|>`.
- Sesgos: no se documentan análisis de sesgo del adaptador ni del modelo base en esta ficha.
- Contexto: la longitud de contexto efectiva depende del modelo base y no se especifica en la información disponible.
- Madurez: repositorio con 0 likes, 145 descargas y creado en noviembre de 2026; no hay evidencia de validación por terceros.
- Token especial: la incorporación de `<|cag_truth|>` (id 151667) requiere el tokenizador y el hook correspondientes; un uso con el tokenizador estándar puede producir comportamientos inesperados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-deepseek-v4-stiefel-adapter
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct
- Documentación de PEFT: https://huggingface.co/docs/peft
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
