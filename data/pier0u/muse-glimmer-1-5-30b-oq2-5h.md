# pier0u/Muse-Glimmer-1.5-30B-oQ2.5h

## Resumen
Muse-Glimmer-1.5-30B-oQ2.5h es una cuantizacion de comunidad del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario pier0u. Se trata de un empaquetado en formato oQh trellis v2 (nivel 2.5) generado con el cuantizador oMLX a partir del checkpoint BF16 original, orientado a la ejecucion local en Apple Silicon. Ocupa 14,28 GiB en disco repartidos en 4 shards con 416 modulos trellis.

El modelo base es un VLM (image-text-to-text) de 30.000 millones de parametros, disenado para tareas de conversacion multimodal. Esta version cuantizada prioriza velocidad de decodificacion frente a calidad: segun el autor, alcanza 25,1 tok/s a 16k de contexto en un M2 Max 96 GiB, un 47% mas rapido que el hermano oQ4h, a costa de una calidad de nivel QAD-INT4 (KL 0,0271 y top-1 93,4% frente a 0,0074 y 97,0% del oQ4h).

Es relevante ahora porque permite ejecutar un VLM de 30B con vision funcional en hardware consumer de Apple, aunque con restricciones importantes: los kernels trellis oQh son exclusivos de Metal y requieren una build de oMLX desde `main` posterior al 2026-12-29, ya que la release estable v0.8.10.dev1 no incluye el registro `muse_glimmer`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone de atencion con compuertas (dense gated-attention), VLM con torre de vision; cuantizacion trellis v2 con rotaciones Hadamard |
| Parametros totales | 30B (segun el nombre del modelo base; no se especifica el desglose vision/lenguaje) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 96k verificado en benchmarks del autor (8k, 32k y 96k medidos en prefill) |
| Tipos de cuantizacion | oQh trellis v2 nivel 2.5, precision mixta, ~3,1 bpw de media con tope de 3,3 bpw en las 416 lineales trellis; pesos no cuantizados y torre de vision en bfloat16 |
| Idiomas soportados | no disponible (la model card no lo indica; el imatrix de calibracion se llama `oqe_code_multilingual`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (4 shards, 2.688 tensores, 14,28 GiB en disco), libreria mlx |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-1.5-30B es un VLM con backbone transformer de atencion con compuertas y una torre de vision anexa, entrenado por Meta. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La cuantizacion se realizo con `quantize_oq_streaming(hadamard=True, oq_level=2.5, dtype="bfloat16", stream_calibration=True)` sobre la revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` (12 shards, 59,58 GB en BF16). Se usaron escalas de grupo con tamano 64, rotaciones Hadamard, calibracion imatrix con el set `oqe_code_multilingual` (128 muestras x 512 tokens, adaptativo, semilla fija) y un plan de precision mixta que asigna el mayor nivel de la escalera trellis que permite el presupuesto de cada capa. El proceso de codificacion trellis duro 12,1 horas en un M2 Max 96 GiB. El autor advierte que los codigos trellis no son bit-reproducibles entre builds.

## Capacidades
- Generacion de texto conversacional multimodal (entrada de imagen y texto, salida de texto).
- Vision funcional verificada (suite de prueba con OCR exacto y reconocimiento de forma/color) en este pack, siempre que `activation_fp16_enabled` permanezca desactivado.
- Razonamiento y respuesta multi-turno en contexto largo (hasta 96k verificado en prefill).
- Capacidades multilingues: no detalladas en la model card, aunque el imatrix de calibracion cubre codigo y multilingue.
- Tool calling, function calling y agentes: no se menciona soporte explicito en la informacion disponible.
- Rendimiento de decodificacion orientado a velocidad (tier de velocidad de la familia Glimmer).

## Casos de uso
- Asistente multimodal local en Mac: ejecutar un VLM de 30B con vision funcional en un Apple Silicon de 96 GiB sin enviar datos a la nube, gracias a los kernels Metal de oMLX.
- Procesamiento de documentos escaneados: el pack supera pruebas de OCR exacto, lo que permite extraer texto de imagenes en flujos locales de digitalizacion.
- Clasificacion y descripcion de imagenes a escala: el prefill de 133,6 tok/s a 96k permite procesar lotes de imagenes con contexto largo en modo por lotes.
- Conversaciones de contexto extendido: ventanas de hasta 96k tokens para dialogos con historial extenso o documentos largos adjuntos.
- Prototipado rapido en investigacion: la velocidad de decodificacion (25,1 tok/s a 16k) reduce los ciclos de iteracion en experimentos con entradas visuales.
- Inferencia en el borde con requisitos de privacidad: despliegue en Mac de escritorio en entornos donde no se permite salida de datos, aceptando calidad de nivel ~3-bit.

## Benchmarks y rendimiento
Datos publicados por el autor (una sola ejecucion, M2 Max 96 GiB):

| Metrica | Valor | Referencia oQ4h |
|---|---|---|
| Decode @16k | 25,1 tok/s | 17,1 tok/s (~47% mas rapido) |
| Prefill @8k | 156,5 tok/s | no disponible |
| Prefill @32k | 155,4 tok/s | no disponible |
| Prefill @96k | 133,6 tok/s | no disponible |
| KL en held-out | 0,0271 | 0,0074 |
| Top-1 | 93,4% | 97,0% |
| Tiempo de carga | 9,4 s (incl. admision) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El hermano QAD-INT4 decodifica a 20,9 tok/s pero tiene la vision rota, segun el autor.

## Requisitos de hardware
- VRAM/VRAM unificada estimada: 14,28 GiB de pesos en disco; el contexto adicional consume memoria unificada de la GPU. El autor midio en un M2 Max con 96 GiB.
- GPU recomendadas: exclusivamente Apple Silicon (kernels trellis oQh basados en Metal); no hay soporte para NVIDIA ni otras plataformas.
- Cabe en GPU consumer: si, en Mac Apple Silicon; el umbral minimo no esta publicado, pero la build de calibracion requirio el camino `stream_calibration` en Macs de 96 GiB o menos.
- Opciones de despliegue: solo oMLX (build desde `main` al 2026-12-29 o posterior, con el PR #6999 mergeado; la tag v0.8.10.dev1 no sirve). No compatible con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 25,1 tok/s de decode a 16k; prefill de 156,5 / 155,4 / 133,6 tok/s a 8k / 32k / 96k; carga en 9,4 s.

## Comparativa con modelos similares
| Modelo | Tamano | Formato | Vision | Decode @16k | Calidad (KL/top-1) | Licencia | Runtime |
|---|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ2.5h (este) | 30B, ~3,1 bpw | 14,28 GiB safetensors MLX | Funcional | 25,1 tok/s | 0,0271 / 93,4% | Apache-2.0 | Solo oMLX en Apple Silicon |
| Muse-Glimmer-1.5-30B-oQ4h (hermano) | 30B, ~4-bit | safetensors MLX | No detallado (sibling fp16 con torre float32) | 17,1 tok/s | 0,0074 / 97,0% | Apache-2.0 | Solo oMLX en Apple Silicon |
| Muse-Glimmer-1.5-30B QAD-INT4 | 30B | safetensors MLX | Rota | 20,9 tok/s | no disponible | Apache-2.0 | oMLX en Apple Silicon |
| Muse-Glimmer-1.5-30B (base BF16) | 30B | 59,58 GB BF16 | Funcional | no disponible | referente | Apache-2.0 | oMLX / MLX general |

## Limitaciones y advertencias
- **Compatibilidad estricta de runtime**: las releases estables de oMLX hasta v0.8.10.dev1 se niegan a cargar el pack; hace falta una build desde `main` con el PR #6999 (mergeado el 2026-12-29). Solo funciona en Apple Silicon.
- **Vision condicionada**: mantener `activation_fp16_enabled` desactivado (valor por defecto). En builds sin el PR #7097 (mergeado el 2026-12-27), activar esa bandera desborda fp16 en la torre de vision y degenera las respuestas de imagen en caracteres U+FFFD. Con el flag activado no se reverifico la vision en esta build.
- **Calidad reducida**: KL 0,0271 frente a 0,0074 del oQ4h; es calidad de nivel QAD-INT4, no oQ4h. No usar en tareas que exijan fidelidad alta.
- **No bit-reproducible**: los codigos trellis no son identicos entre builds; reconstruir otra vez puede generar un pack ligeramente distinto.
- **Riesgo de alucinacion**: no hay evaluacion publicada de alucinacion; tratandose de un VLM cuantizado a ~3,1 bpw, el riesgo es mayor que en el modelo base BF16.
- **Idiomas**: la model card no especifica idiomas soportados; no asumir multilingue completo sin validar.
- **Uso comercial**: licencia Apache-2.0 heredada del modelo base, pero es una cuantizacion de comunidad no oficial de Meta; conviene revisar la licencia de la source repo antes de produccion.
- **Contexto**: las mediciones llegan a 96k en prefill, pero no se detalla la degradacion de calidad a esa longitud.
- **Datos de rendimiento**: una sola ejecucion en un unico M2 Max 96 GiB; sin repeticiones ni intervalos de confianza.

## Enlaces
- Hugging Face: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ2.5h
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hermano oQ4h: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h
- PR de soporte oQh en oMLX: https://github.com/jundot/omlx/pull/6999
- Issue de desbordamiento de vision en oMLX: https://github.com/jundot/omlx/issues/6967
- PR de correccion de vision en oMLX: https://github.com/jundot/omlx/pull/7097
