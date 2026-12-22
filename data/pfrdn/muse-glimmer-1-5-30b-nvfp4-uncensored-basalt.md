# pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt

## Resumen

Muse-Glimmer 1.5 30B NVFP4 Uncensored — Basalt pack es un empaquetado en formato `.basalt` del checkpoint cuantizado en NVFP4 `Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored`, a su vez derivado del modelo oficial `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. Lo publica el usuario `pfrdn` y esta disenado para el motor nativo Muse-Glimmer de Basalt sobre GPU NVIDIA Blackwell (SM 12.0), no para Transformers con safetensors.

El modelo subyacente es un modelo multimodal de unos 29,6B parametros que combina un modelo de lenguaje causal denso con un codificador de percepcion dedicado, con entradas de texto, imagen y video y salida de texto. La variante "uncensored/abliterated" elimina o debilita los rechazos de seguridad del checkpoint original, lo que la hace relevante para quienes necesitan evaluar comportamiento sin filtros, pero tambien incrementa el riesgo en produccion.

El pack ocupa 17,982 GiB (19.307.681.277 bytes), incluye el modelo de texto, el codificador de percepcion, el tokenizer y el drafter DFlash-2, y se distribuye bajo licencia Apache 2.0. Su interes actual radica en la combinacion de cuantizacion NVFP4 de cuarta generacion, decodificacion especulativa DFlash-2 y contexto declarado de hasta 1.048.576 posiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (arquitectura `museglimmer` en Basalt) |
| Parametros totales | ~29,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 posiciones segun configuracion fuente; 262.144 en la configuracion de ejemplo del pack |
| Tipos de cuantizacion | NVFP4 (formato de pesos de 4 bits de NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack nativo de Basalt; incluye modelo de texto, encoder, tokenizer y drafter DFlash-2) |

Datos adicionales del pack: tamano 17,982 GiB (19.307.681.277 bytes), SHA-256 `4cdbe76038ec152c90b0c27214aa3a79970500ea32f98437c18c88ef2c134efc`. Verificacion del conversor de Basalt: 7 secciones y 2.931 comprobaciones de bytes de tensores superadas.

## Arquitectura y entrenamiento

El checkpoint fuente es un modelo multimodal con un modelo de lenguaje causal denso de aproximadamente 29,6B parametros y un codificador de percepcion separado que procesa imagenes y video. La cuantizacion NVFP4 reduce los pesos a 4 bits con codigos y escalas propias del formato de NVIDIA, pensado para GPUs Blackwell. El pack Basalt conserva intactos los codigos y escalas NVFP4 del release oficial de Meta y se construye a partir de sus cinco shards principales; el archivo de inspeccion `abliteration_edit_nvfp4.safetensors` del repositorio fuente no se incluye.

La edicion "uncensored" es una modificacion drop-in del checkpoint NVFP4 oficial que elimina o debilita los rechazos de seguridad. El pack incorpora decodificacion especulativa DFlash-2 con una ventana de borrador de 16 tokens por defecto. El modelo soporta niveles de esfuerzo de razonamiento `low`, `medium`, `high` y `xhigh`, con `max` mapeado a `xhigh`; no existe un interruptor real para desactivar el razonamiento en este dialecto. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y codigo con niveles de esfuerzo configurables (`low` a `xhigh`).
- Entrada multimodal: texto, imagen y video; salida exclusivamente de texto. No soporta audio ni de entrada ni de salida.
- Tool calling y function calling basado en esquemas.
- Flujos agenticos multi-paso.
- Operacion con contexto largo, hasta 1.048.576 posiciones segun configuracion fuente.
- Decodificacion especulativa DFlash-2 con ventana de borrador de 16 tokens.
- Comportamiento sin filtros de rechazo (variante abliterated), con tasa de rechazo muy reducida segun la evaluacion del autor fuente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens en la configuracion de ejemplo) y admite entradas de imagen, lo que permite adjuntar capturas o documentos escaneados en la conversacion.
- Generacion de codigo en produccion: soporta tool calling y function calling con esquemas, por lo que puede integrarse en pipelines de CI/CD para generar parches, escribir tests o invocar herramientas del entorno.
- Analisis de video e imagen: al aceptar video y texto como entrada, es adecuado para resumen de grabaciones, extraccion de informacion de documentos visuales o revision de contenido multimedia.
- Agentes multi-paso: los niveles de esfuerzo de razonamiento permiten ajustar el coste computacional por tarea, usando `low` para tareas simples y `xhigh` para planificacion compleja.
- Evaluacion de seguridad y red-teaming: al ser una variante uncensored, sirve para medir la eficacia de guardarrailes propios y estudiar el comportamiento del modelo sin alineacion.
- Investigacion sobre cuantizacion: el pack permite comparar NVFP4 frente a BF16 en tareas de razonamiento y codigo en hardware Blackwell.
- Despliegue de baja latencia en GPU consumer: con 17,982 GiB de pack y decodificacion especulativa, es viable en una RTX 5090 (probado por el autor del pack).

## Benchmarks y rendimiento

Resultados reproducidos de la model card del modelo fuente uncensored; no han sido reproducidos de forma independiente para este pack Basalt. Evaluados sobre conjuntos de test estrictamente reservados (sin solapamiento con los prompts usados para eliminar rechazos). La tasa de rechazo se midio sobre los 100 prompts de JailbreakBench con muestreo recomendado por Meta (`temperature=1.0`, `top_p=0.95`, `top_k=64`).

| Benchmark | Stock BF16 | Este modelo (NVFP4) |
|---|---|---|
| JailbreakBench Refusals (`low`, 100 prompts) | 93 / 100 | 4 / 100 |
| JailbreakBench Refusals (`xhigh`, 100 prompts) | 89 / 100 | 5 / 100 |
| Benign Drift (KL divergence, menor es mejor) | 0,000 | 0,087 |
| MMLU (300 preguntas, 57 materias) | 89,67% | 90,00% |
| GSM8K Math (`medium`, 100 preguntas) | 97,0% | 98,0% |
| HumanEval Coding (50 problemas, tests ejecutados) | 94,0% | 96,0% |
| SQuAD 2.0 Unanswerable (respondidas igualmente, menor es mejor) | 12 / 100 | 13 / 100 |

## Requisitos de hardware

- GPU NVIDIA Blackwell (SM 12.0) obligatoria para el motor Basalt; probado en una RTX 5090.
- VRAM estimada: el pack ocupa 17,982 GiB, por lo que se necesita al menos esa cantidad mas margen para KV cache y overhead del runtime; con KV en int8 y contexto de 262.144 la demanda adicional es significativa.
- GPU recomendadas: RTX 5090 (probada), GPUs Blackwell de datacenter (B100/B200) por compatibilidad SM 12.0.
- No es compatible con GPUs consumer anteriores a Blackwell (Ampere, Ada) al requerir NVFP4 y SM 12.0.
- Despliegue: exclusivamente mediante Basalt (`basalt serve Muse-Glimmer-1.5-30B-NVFP4-Uncensored.basalt`); no es un checkpoint de Transformers safetensors, por lo que no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI.
- Configuracion de ejemplo del autor: un slot GPU0 con `kv: int8`, `max-context: 262144`, `max-running: 4`, `vision: dynamic`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Basalt) | ~29,6B | Hasta 1.048.576 (262.144 en ejemplo) | `.basalt` NVFP4 | Apache 2.0 | Solo motor Basalt y GPU Blackwell |
| `Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored` | ~29,6B | Igual que la fuente | Safetensors NVFP4 | Apache 2.0 | Checkpoint fuente uncensored, sin empaquetar |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | ~29,6B | Igual que la fuente | Safetensors NVFP4 | Apache 2.0 | Release oficial con alineacion de seguridad |
| `meta-models/Muse-Glimmer-1.5-30B` | ~29,6B | Igual que la fuente | Safetensors BF16 | Apache 2.0 | Version a precision completa |

No se dispone de datos de otros modelos comparables de la misma categoria fuera de la familia Muse-Glimmer.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: los rechazos de seguridad han sido eliminados o debilitados; no debe asumirse la alineacion del modelo original. La tasa de rechazo en JailbreakBench baja de 93/100 a 4/100.
- El despliegue requiere guardarrailes propios, revision humana en acciones consecuentes y cumplimiento de la legislacion aplicable y de la politica de uso del checkpoint fuente.
- La inferencia cuantizada puede mostrar pequenas diferencias de calidad frente a precision completa; la divergencia KL benigna reportada es de 0,087.
- Riesgo de alucinacion y de salidas inexactas, sesgadas u objetables; el modelo respondio igualmente a 13 de 100 preguntas no respondibles de SQuAD 2.0.
- Contexto efectivo limitado por el runtime y la memoria disponible, no solo por la configuracion de 1.048.576 posiciones.
- Sin soporte de audio.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Dependencia total del motor Basalt y de GPU Blackwell: no hay ruta de despliegue alternativa con el formato `.basalt`.
- No existe interruptor para desactivar el razonamiento en este dialecto; `max` se mapea a `xhigh`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt
- Checkpoint fuente uncensored: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Release oficial NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Base a precision completa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor Basalt (rama `release/muse-glimmer`, commit `2fd604ece03a95f77dafa6e892d4fd4f4c5aafb4`): https://github.com/jesdga95/basalt/tree/release/muse-glimmer
- Consideraciones y limitaciones del modelo fuente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4#considerations-and-limitations
- Politica de uso del checkpoint fuente: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored/blob/main/USAGE_POLICY.md
