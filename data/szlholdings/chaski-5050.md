# SZLHOLDINGS/chaski-5050

## Resumen

chaski-5050 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. Se distribuye como adaptador de bajo rango más un checkpoint fusionado en precisión completa incluido en la raíz del repositorio, generado mediante una fusión en CPU documentada en `merge_receipt.json`. El repositorio declara licencia Apache 2.0 y está orientado a generación de texto conversacional en inglés.

El modelo se enmarca en lo que el autor denomina "governed AI" y "proposal-only", con etiquetas explícitas de `research-only` y `publication_eligible: false`. La model card documenta un estado de evaluación deficiente: los benchmarks estándar no se han ejecutado (`NOT_RUN`), no existe conjunto de validación retenido (`HELD-OUT: FAIL`) y la puerta de evaluación separada falla (`HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL`). La pérdida de entrenamiento medida es 2,228, sin métricas de calidad posteriores.

Un aspecto técnico relevante es la advertencia sobre la clase de cargador: las claves del adaptador están dispuestas para el módulo multimodal (`Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`), de modo que al instanciar con `AutoModelForCausalLM` en transformers 5.18 PEFT aplica 0 de los 192 tensores del adaptador y devuelve el modelo base sin modificar, emitiendo solo un aviso. Cualquier evaluación que pretenda atribuir resultados al adaptador debe verificar la cobertura 192/192 de claves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5; layout de claves del módulo multimodal (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 752.393.024 (checkpoint fusionado en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint fusionado `model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo sobre Qwen/Qwen3.5-0.8B, con 192 tensores de adaptador según la nota de frontera de clase de cargador. El repositorio incluye además un checkpoint fusionado en precisión completa, resultado de una fusión en CPU del adaptador con su base declarada, con recibo en `merge_receipt.json`. El hash SHA-256 del adaptador declarado es `620b3488fac2ebc6518090424de5b3c6a182293cf52dfd5bd9f886f54aef0df5`.

El entrenamiento se realizó sobre el dataset SZLHOLDINGS/verticals-sft-v1, con una pérdida de entrenamiento medida de 2,228136855544466. No se documenta el número de tokens, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineación posterior al SFT. Tampoco se especifican hiperparámetros de LoRA (rango, alpha, módulos objetivo) ni detalles del proceso de fusión más allá de la existencia del recibo. La model card indica `originality: FINETUNE_DISCLOSED_BASE`, es decir, ajuste fino con base divulgada.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-0.8B.
- Ajuste fino orientado a dominios verticales mediante SFT sobre `verticals-sft-v1` (la composición del dataset no está documentada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor marca `autonomy_eligible: false`.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. Aunque las claves del adaptador corresponden al layout multimodal del base, no se declara ninguna capacidad multimodal en la ficha.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés sobre infraestructura modesta: al derivar de un base de 0,8B, el checkpoint fusionado puede ejecutarse en GPU de consumo con cuantización, lo que permite validar flujos conversacionales antes de escalar a modelos mayores.
- Investigación sobre ajuste fino con LoRA: el repositorio sirve como caso de estudio reproducible de fusión en CPU con recibo y de los problemas de compatibilidad entre layouts de claves y clases de cargador en PEFT.
- Experimentos de SFT por dominios verticales: útil para comparar el efecto de `verticals-sft-v1` frente al base sin ajustar, siempre que se verifique la cobertura de claves del adaptador.
- Evaluación de gobernanza de artefactos: el sistema de metadatos `szl-card/v1` y la retícula de evidencia documentan un patrón de trazabilidad (licencia, base, entrenamiento, evaluación, firma, held-out) aplicable a pipelines internos de catalogación de modelos.
- Generación de texto de bajo coste en entornos de CI: el tamaño reducido permite incluirlo en pruebas automatizadas de pipelines de generación sin consumo elevado de GPU.
- Docencia y formación: ejemplo práctico de las diferencias entre adaptador y checkpoint fusionado, y de por qué una evaluación sin verificación de carga no acredita nada sobre el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente `standard_benchmarks: NOT_RUN`, `HELD-OUT: FAIL` y `evals: HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL`. El único dato numérico de rendimiento es la pérdida de entrenamiento medida (2,228), que no constituye una métrica de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 752 millones de parámetros, las estimaciones orientativas son aproximadamente 1,5 GB en FP16, 0,8-1 GB en cuantización de 8 bits y 0,4-0,5 GB en 4 bits, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM es suficiente en cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y superiores, siempre en función de la cuantización y la longitud de contexto.
- Opciones de despliegue: el adaptador requiere PEFT; el checkpoint fusionado es cargable con `transformers`. Para el adaptador es imprescindible usar la clase de cargador correcta (`AutoModelForImageTextToText` o `Qwen3_5ForConditionalGeneration`) y verificar la cobertura de 192/192 tensores. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Evaluacion publica |
|---|---|---|---|---|---|
| chaski-5050 | 752 M (fusionado) | no disponible | Apache 2.0 | safetensors (PEFT + fusionado) | no ejecutada |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible en esta ficha | safetensors | no disponible en esta ficha |
| SZLHOLDINGS/chaski (hermano) | no disponible | no disponible | no disponible | PEFT | no disponible |

La comparación con alternativas de la misma categoría (adaptadores LoRA sobre bases sub-1B) no puede completarse con datos verificables a partir de la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación: no hay benchmarks estándar, ni conjunto retenido, ni puerta de evaluación superada. No existen métricas que respalden la calidad del ajuste.
- Riesgo de carga silenciosa incorrecta: con `AutoModelForCausalLM` en transformers 5.18, PEFT aplica 0 de 192 tensores y devuelve el modelo base emitiendo solo un aviso. Cualquier resultado atribuido al adaptador sin verificar la cobertura de claves es inválido.
- Restricciones declaradas por el autor: `publication_eligible: false`, `autonomy_eligible: false`, etiquetas `research-only` y `proposal-only`. No debe usarse en producción ni en sistemas autónomos según la propia ficha.
- Idiomas: solo inglés declarado; sin soporte multilingüe documentado.
- Sesgos y alucinaciones: no documentados por el autor. Al derivar de un base pequeño, es esperable una tasa elevada de alucinación y una capacidad limitada de razonamiento, aunque no hay mediciones que lo cuantifiquen.
- Licencia: Apache 2.0 permite uso comercial, pero las restricciones de la model card (`research-only`, `publication_eligible: false`) entran en tensión con un uso productivo; conviene revisar la compatibilidad antes de desplegar.
- Coherencia de metadatos: el repositorio mezcla un adaptador y un checkpoint fusionado, y el estado del borrador es `HUB_PR_UNMERGED`; la identidad del artefacto de registro es el adaptador, no los bytes fusionados.
- Contexto y cuantizaciones no documentados: impide planificar despliegues con requisitos de ventana larga.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-5050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Adaptador hermano: https://huggingface.co/SZLHOLDINGS/chaski
- Repositorio de código citado (szl-forge): no disponible como URL directa en la información proporcionada
- Paper, blog o demo: no disponibles
