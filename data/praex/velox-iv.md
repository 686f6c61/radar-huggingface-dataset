# praex/Velox-IV

## Resumen

Velox IV es un adaptador LoRA de 52,5 MiB publicado por Praex bajo licencia Apache-2.0, construido sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales, 3.000 millones activos y una ventana de contexto de 131.072 tokens. El adaptador no es un modelo autonomo: requiere cargarse junto al modelo base (preferiblemente en su variante FP8) para funcionar, y esta orientado a tareas de programacion, edicion quirurgica de codigo y uso de herramientas dentro de agentes.

El modelo resuelve el problema de obtener un asistente de codigo afinado con refuerzo verificable sobre un MoE grande, manteniendo un coste de inferencia bajo gracias a sus 3B parametros activos. Su entrenamiento combina SFT con GRPO (G=4, kl_beta=0.04) usando cuatro verificadores Python independientes sobre tareas de codigo y edicion delimitada, y anade una calibracion nativa de esfuerzo de razonamiento en cuatro niveles (off, low, high, xhigh) que replica bit a bit la plantilla de chat de Qwen4 en vLLM.

Es relevante ahora porque demuestra un flujo de post-entrenamiento reproducible sobre un MoE abierto con resultados medibles en HumanEval, gBench y LiveCodeBench, y porque su despliegue cabe en una sola GPU de 96 GB con decodificacion especulativa MTP=3, lo que lo hace practico para servir en produccion con vLLM y para integrarse en herramientas CLI de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con adaptador LoRA |
| Parametros totales | 35B (modelo base); adaptador LoRA de 52,5 MiB |
| Parametros activos | 3B (MoE del modelo base) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (recomendado para el base en vLLM); el adaptador se sirve sin fusionar (unmerged) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, contexto de 131K y soporte nativo de plantilla de chat con niveles de esfuerzo de razonamiento. Velox IV se distribuye como un adaptador LoRA (rango maximo 64) que se aplica sobre ese base, sin fusionar, lo que permite servirlo con vLLM mediante `--enable-lora` y `--lora-modules`.

El post-entrenamiento tiene dos etapas. La primera es un SFT que ajusta el comportamiento del asistente y la calibracion de esfuerzo. La segunda es un GRPO en linea con recompensa verificable (G=4, kl_beta=0.04) sobre tareas de codigo y edicion quirurgica estrictamente disjuntas, evaluadas por cuatro verificadores Python independientes: correccion de ejecucion, disciplina de alcance quirurgico, formato limpio y obediencia al nivel de esfuerzo. La innovacion destacable es la paridad bit a bit (5/5) con la plantilla de chat de Qwen4 en vLLM para los cuatro niveles de esfuerzo, verificada con una sonda monotona de caracteres de razonamiento (off 0, low 213, high 470, xhigh 537). El despliegue recomendado usa decodificacion especulativa MTP con 3 tokens especulativos.

## Capacidades

- Generacion de texto y respuestas de asistente en ingles con tono directo y sin avisos moralizantes.
- Programacion: resolucion de problemas de codigo con y sin modo de razonamiento (thinking on/off).
- Edicion quirurgica de codigo: modificaciones de alcance limitado verificadas por un verificador de disciplina de alcance.
- Calibracion nativa de esfuerzo de razonamiento en cuatro niveles: off, low, high y xhigh, con paridad exacta con la plantilla de chat de Qwen4.
- Tool calling / function calling: soportado via `--enable-auto-tool-choice` y parser `qwen4` en vLLM.
- Uso en agentes y razonamiento multi-paso, orientado a tareas de codigo y CLI.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Integracion con el CLI open source de Praex y con el endpoint compatible de vLLM.

## Casos de uso

- Asistente de codigo en CLI: el modelo puede integrarse en una herramienta de terminal (como el CLI de Praex) para responder preguntas, generar parches y ejecutar ediciones sobre el repositorio del usuario, gracias a su soporte de tool calling y a su contexto de 131K tokens.
- Edicion quirurgica en pipelines de CI/CD: el verificador de disciplina de alcance del entrenamiento hace que el modelo sea adecuado para aplicar cambios acotados sobre archivos concretos, reduciendo el riesgo de modificaciones no deseadas en revisiones automatizadas.
- Servicio de codigo en produccion con vLLM: al ser un adaptador LoRA sobre un MoE de 3B activos, puede servirse en una sola GPU de 96 GB con FP8 y MTP=3, lo que permite atender peticiones concurrentes con coste de inferencia contenido.
- Agente de resolucion de problemas de programacion: con el modo de razonamiento activado (high o xhigh) puede abordar tareas de varios pasos, como depuracion o refactorizacion, y con el modo off responder de forma rapida en tareas simples.
- Evaluacion y generacion de codigo en entornos de investigacion: sus resultados publicados en HumanEval, gBench y LiveCodeBench permiten usarlo como referencia reproducible en experimentos de post-entrenamiento con GRPO.
- Chat de asistencia tecnica en ingles: el modelo responde de forma directa y sin advertencias superfluas, adecuado para interfaces de chat orientadas a desarrolladores.
- Prototipado de agentes con tool calling: su compatibilidad con el parser `qwen4` de vLLM facilita conectarlo a funciones externas (ejecucion de codigo, busqueda, APIs) en flujos multi-paso.

## Benchmarks y rendimiento

| Benchmark | Stage 1 (s11) | Stage 2 SFT | Stage 2 GRPO (esta release) |
|---|---|---|---|
| Paridad con plantilla de chat vLLM | Solo off | 5/5 exacto | 5/5 exacto (off/low/high/xhigh) |
| HumanEval-164 (thinking on) | 153/164 (93,3%) | 154/164 (93,90%) | 154/164 (93,90%) |
| HumanEval-164 (thinking off) | 151/164 (92,1%) | 151/164 (92,07%) | 152/164 (92,68%) |
| gBench golden set ejecutable | No medido | 8/9 (fallo en code_canonical) | 9/9 PASS (100%) |
| LiveCodeBench release_v6 (341 problemas) | No medido | No medido | 149/341 (43,70% pass@1; Easy 82,1%, Med 49,5%, Hard 18,4%) |
| v4_behaviour.py (identidad, suelo, CLI, titulo, custom) | 36/36 | 35/36 | 35/36 estricto (36/36 semantico) |

## Requisitos de hardware

- VRAM estimada: el despliegue de referencia usa una unica GPU de 96 GB con el base en FP8, kv-cache en FP8, `--gpu-memory-utilization 0.90` y contexto maximo de 131.072 tokens.
- GPU recomendadas: H100 96 GB, H200 o A100 80 GB con contexto reducido; el base FP8 de 35B no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas similares con el contexto completo; requeriria cuantizaciones mas agresivas no documentadas en la model card.
- Opciones de despliegue: vLLM con `--enable-lora`, `--max-lora-rank 64`, `--lora-modules`, parser `qwen4`, `--enable-auto-tool-choice` y decodificacion especulativa MTP=3. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velox IV (este) | 35B totales / 3B activos (LoRA) | 131.072 | HumanEval 93,90% (thinking on); LiveCodeBench 43,70% | Apache-2.0 | Hugging Face + servicio hosted |
| praex/Faber-III | no disponible | no disponible | TB 2.1 75,28%; DeepSWE v1.1 67,26%; LiveCodeBench 75,66% | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 131.072 | no disponible en la informacion | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere el modelo base Qwen/Qwen4-35B-A3B (preferiblemente FP8) y no puede ejecutarse por si solo.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La calibracion de esfuerzo acepta unicamente off, low, high y xhigh; pasar medium provoca un ValueError en la plantilla de chat de Qwen4.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; como modelo de codigo, puede generar APIs o funciones inexistentes en tareas fuera de su distribucion.
- Sesgos: no se publica informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, y su fecha de creacion es 2026-12-09, por lo que la validacion externa es practicamente inexistente.
- El rendimiento en produccion depende de la configuracion exacta de vLLM (FP8, MTP=3, kv-cache FP8); desviarse de ella puede alterar los resultados de paridad y de benchmarks.
- El suelo de seguridad es estrecho segun el autor; no se detalla su alcance, lo que dificulta evaluar su comportamiento en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/praex/Velox-IV
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano Faber-III: https://huggingface.co/praex/Faber-III
- Web chat de Praex: https://praex.ai
- CLI open source: https://github.com/ailucius/praex-cli
- Blog tecnico (Gen 3): https://praex.ai/blog/gen-3-faber-iii-velox-iv
