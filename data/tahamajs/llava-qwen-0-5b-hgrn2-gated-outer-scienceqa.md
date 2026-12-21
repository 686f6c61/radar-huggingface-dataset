# tahamajs/llava-qwen-0.5b-hgrn2-gated-outer-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-hgrn2-gated-outer-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro de su proyecto NeuralOps (un "Attention Surgery Zoo"). El modelo sustituye las capas de auto-atencion cuadratica de 18 de las 24 capas del decodificador Qwen2 por bloques `HGRN2GatedOuterBlock`, una atencion lineal recurrente con compuerta de olvido por cabeza (HGRN-2 con producto exterior), manteniendo seis capas ancla cuadraticas en los indices [3, 7, 11, 15, 19, 23] segun un patron hibrido 3:1.

El checkpoint se ha destilado sobre el subconjunto con imagenes de ScienceQA (validacion) y se distribuye como un delta quirurgico de pesos en safetensors de 148,08 MB, no como pesos completos: el torre de vision SigLIP, el proyector MLP y los MLP/embeddings del decodificador permanecen congelados y deben cargarse desde el modelo base. La relevancia practica es de investigacion: sirve como banco de pruebas reproducible para medir el impacto de sustituir atencion cuadratica por atencion lineal recurrente en un VLM de 0,5B, con telemetria de entrenamiento y metricas publicadas.

El modelo esta orientado a experimentacion en atencion eficiente y destilacion de representaciones, no a despliegue en produccion: la precision reportada en ScienceQA es de 34,38 %, por debajo del 39,38 % previo a la destilacion y muy lejos del 63,75 % del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas, D=1024, H=16, head_dim=64) con atencion lineal recurrente HGRN-2 gated outer en 18/24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B y el artefacto delta serializado ocupa 148,08 MB en FP16 |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos delta en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirurgico) + configuracion y tokenizer JSON |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf`: torre de vision SigLIP congelada de 27 capas, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimension 1024, 16 cabezas y head_dim 64. La intervencion quirurgica reemplaza el bloque `self_attn` en 18 de las 24 capas por `HGRN2GatedOuterBlock`, que implementa una recurrencia lineal con producto exterior: `S_t = f_t · S_{t-1} + k_tᵀ · v_t`, `y_t = q_t · S_t`, `out = state_norm(y) · output_scale`, donde `f_t ∈ (0, 1)` es una compuerta de olvido por cabeza. Se conservan como anclas cuadraticas las capas 3, 7, 11, 15, 19 y 23 (patron `hybrid_3_1`). Tambien se entrenan los layernorm del decodificador.

El entrenamiento es una destilacion de conocimiento en dos etapas (9 pasos en etapa 1 y 19 en etapa 2, 28 pasos totales) mediante la arquitectura de cache offline de representaciones de NeuralOps, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 18.326 MB de VRAM pico y 123,1 s de duracion total. El profesor no ocupa VRAM en GPU durante la destilacion. Los pesos modificados se serializan como delta en `attention_weights.safetensors`; el resto se toma del modelo base.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual de preguntas y respuestas sobre contenido STEM con imagenes (ScienceQA).
- Formato conversacional con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de imagenes mediante el preprocesador SigLIP del modelo base.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito, audio ni agentes multi-paso.

## Casos de uso

- Investigacion en atencion lineal eficiente: comparar el checkpoint `hgrn2_gated_outer` frente a otras variantes del zoo sobre ScienceQA para medir la perdida de precision al sustituir atencion cuadratica por recurrente, usando la telemetria de entrenamiento publicada.
- Destilacion de representaciones con cache offline: reutilizar el pipeline de NeuralOps para reproducir el entrenamiento en una unica GPU de 24 GB sin cargar el profesor en VRAM.
- Auditoria de compresion de artefactos: el delta de 148,08 MB frente a 1,66 GB del base FP16 permite estudiar el ahorro (91,3 %) y validar manifiestos quirurgicos en flujos de investigacion.
- Prototipado academico de VQA sobre STEM: evaluar preguntas con imagen en el subconjunto ScienceQA como linea base de ablacion antes de escalar a modelos mayores.
- Banco de pruebas de hibridacion de capas: variar el patron `hybrid_3_1` y los indices de capas ancla para estudiar el equilibrio entre coste computacional y precision.
- Ensenanza y divulgacion: ejemplo reproducible de cirugia de atencion sobre un VLM pequeno (0,5B) con licencia MIT y trazabilidad completa de pesos modificados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (baseline) | Cero-shot / pre-KD | Final / post-KD | Delta |
|---|---:|---:|---:|---:|
| Precision en ScienceQA (validacion, subconjunto con imagen) | 63,75 % | 39,38 % | 34,38 % | -5,00 % |
| Perplejidad en ScienceQA (validacion) | 2,45 | 761,76 | 3,90 | -757,86 |

La destilacion reduce drasticamente la perplejidad respecto al estado previo, pero la precision cae 5 puntos frente al pre-KD y casi 30 puntos frente al profesor.

## Requisitos de hardware

- El checkpoint es un delta de 148,08 MB; para inferencia completa hay que cargar tambien el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16).
- VRAM estimada para inferencia en FP16: en torno a 2-3 GB sumando base, delta y activaciones de vision; no disponible de forma oficial.
- Cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; el entrenamiento de referencia se realizo en una RTX 3090 de 24 GB con 18,3 GB de VRAM pico.
- Despliegue: la libreria declarada es `neuralops`, con API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el entrenamiento completo (28 pasos) tardo 123,1 s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-hgrn2-gated-outer-scienceqa` | ~0,5B (delta 148 MB) | No disponible | 34,38 % (autor) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Variantes del NeuralOps Attention Surgery Zoo | ~0,5B | No disponible | No disponible | MIT (segun repo) | GitHub / Hugging Face |

No se dispone de datos comparativos de terceros (por ejemplo, otros VLM de 0,5B como SmolVLM) en la informacion proporcionada.

## Limitaciones y advertencias

- Precision baja en la tarea objetivo (34,38 % en ScienceQA): no es adecuado para uso en produccion sin ajuste adicional.
- La destilacion empeoro la precision respecto al estado pre-KD (39,38 % -> 34,38 %); el checkpoint prioriza reducir perplejidad, no maximizar aciertos.
- Solo ingles; el rendimiento en otros idiomas no esta evaluado.
- El artefacto es un delta quirurgico: requiere el modelo base y la libreria `neuralops` para cargarse; no es un safetensors autonomo.
- No hay resultados de benchmarks verificados de forma independiente (todos los valores del model-index tienen `verified: false`).
- Riesgo de alucinacion no cuantificado; al ser un VLM pequeno con atencion lineal, la fidelidad en preguntas visuales complejas puede degradarse.
- No se documenta longitud de contexto, cuantizaciones soportadas ni soporte de tool calling.
- Licencia MIT permite uso comercial, pero debe cumplirse tambien la licencia del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, no detallada en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-hgrn2-gated-outer-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de la capa: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/hgrn2_gated_outer.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
