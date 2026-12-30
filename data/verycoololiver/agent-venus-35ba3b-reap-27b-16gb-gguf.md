# verycoololiver/Agent-Venus-35BA3B-REAP-27B-16GB-GGUF

## Resumen

Agent-Venus-35BA3B-REAP-27B-16GB-GGUF es una cuantizacion modular GGUF publicada por el usuario verycoololiver a partir del modelo multimodal inclusionAI/Agent-Venus-35BA3B. El objetivo es reducir el peso del backbone en GPU hasta 14,00 GiB para que quepa integramente en una GPU de 16 GB, manteniendo operativa la vision GUI y computer-use sin reentrenar el modelo base.

La adaptacion aplica REAP (pruning de expertos enrutados) para eliminar el 25% de los expertos menos relevantes en las 40 capas MoE y MTP, pasando de 256 a 192 expertos por capa. Se conserva el 97,66% de masa de activacion media y el 95,20% minima por capa, mientras que los parametros activos por token (3B, top_k=8) se mantienen sin cambios. La tabla PLE, de 10,73 GiB en Q4_0, se distribuye como shard externo para no consumir VRAM.

La relevancia practica esta en que permite ejecutar en un unico equipo de 16 GB un modelo multimodal con capacidades de agentes, GUI, tool calling y codigo. La ficha de Ollama permite documentar procedimientos concretos de despliegue con llama.cpp, aunque las evaluaciones publicadas son muy pequenas: 12 problemas por benchmark y sin modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Qwen4Exp (30 capas Gated DeltaNet lineales y 10 capas de atencion completa), MTP y projector de vision Qwen3-VL |
| Parametros totales | 27.636.467.584 de pesos completos en metadatos Hub; 27B nominales tras el prune |
| Parametros activos | 3B por token, top_k=8; invariantes respecto al modelo base |
| Longitud de contexto | 64K–128K con contexto q8_0 segun la model card; no se detalla el contexto nativo maximo |
| Tipos de cuantizacion | Backbone IQ4_XS con imatrix; PLE Q4_0 de 16 niveles; projector de vision BF16 |
| Idiomas soportados | Ingles y chino (según metadatos y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para llama.cpp, Ollama y LM Studio; compuesto por backbone, shard PLE y mmproj |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Agent-Venus-35BA3B, una arquitectura MoE con Palm de arquitectura interna descrita en la model card como Qwen4Exp o qwen4exp, con 30 capas Gated DeltaNet lineales, 10 capas de atencion completa y un modulo MTP. El total declarado por el Hub es de 27.636.467.584 parametros, con 3B activos por token y top_k=8. Esta edicion aplica REAP sobre el modelo base: se conservan 192 de los 256 expertos enrutados en todas las 40 capas MoE y en MTP, con un 97,66% de masa de activacion media retenida y un 95,20% minima.

La cuantizacion IQ4_XS usa una matriz de importancia generada por imatrix y reduce el backbone a 14,00 GiB en GPU, frente a los 19,28 GiB del modelo sin podar en el mismo formato. El shard PLE contiene la tabla per_layer_token_embd en Q4_0, ocupa 10,73 GiB y se transfiere fuera de VRAM mediante el soporte nativo --ple y --shard de llama.cpp, siempre que la version sea como minimo la b13700. El projector de vision BF16 permanece intocado, con 0,84 GiB, y da soporte image-text-to-text. No se documentan el número de tokens de entrenamiento, la composicion del dataset ni fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto, razonamiento, codigo, matematicas y tareas de imagen a texto.
- Vision para tareas GUI y computer-use, mediante el projector Qwen3-VL en BF16.
- Tool calling y function calling, orientado a agentes y flujos multi-step.
- Modo thinking; en las evaluaciones publicadas se desactiva mediante etiquetas think y enable_thinking=False.
- Capacidades agenticas con planificacion, uso de herramientas y razonamiento encadenado.
- Multilingue limitado a ingles y chino, segun metadatos.
- Compatibilidad con puntos de extremo de conversacion y uso con --jinja.

## Casos de uso

- Automatizacion de atencion al cliente: el modelo puede mantener conversaciones multi-turno con contexto de hasta 64K–128K tokens y usar function calling para consultar sistemas internos.
- Agentes de navegacion GUI: la vision integrada permite interpretar capturas, localizar controles y ejecutar acciones de computer-use en un unico entorno de 16 GB.
- Asistentes de repositorio y CI/CD: genera fragmentos de codigo y puede invocar herramientas mediante tool calling dentro de pipelines automatizados.
- Razonamiento matematico y tutorizacion: con 3B parametros activos por token ofrece respuestas de matematicas en modo sin thinking; las pruebas mostraron 12/12 en GSM8K, aunque con una muestra minima.
- Clasificacion y extraccion multimodal: procesa imagenes y texto para generar descripciones, extraer informacion o responder preguntas sobre documentos.
- Despliegue local en portatiles y estaciones con GPU de 12–16 GB: llama.cpp, Ollama y LM Studio permiten ejecutar el backbone en GPU y transmitir PLE desde RAM o NVMe.
- Pruebas de agentes en entornos sin red: cuantizacion IQ4_XS y shard PLE permiten montar un servidor de inferencia local de bajo coste.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados con muestras muy reducidas. No se presentan comparativas independientes contra modelos similares.

| Metrica | Resultado | Notas |
|---|---:|---|
| GSM8K test | 12/12 (100,0%) | 12 problemas, sin thinking |
| HumanEval Python (pass@1) | 11/12 (91,7%) | 12 problemas, sin thinking |
| Codigo y matematicas combinados | 23/24 (95,8%) | 24 de 24 con parada limpia |
| WikiText-2 test PPL | 16,21 +/- 1,09 | 10 x 512; referencia 256E IQ3_XXS: 12,61 +/- 0,84 |
| Retencion de masa de activacion | 97,66% media; 95,20% minima | 192 de 256 expertos enrutados |
| Pruning del 50% (128E) | PPL 22,47 | Descartado por degradacion frente a 16,21 |

## Requisitos de hardware

- VRAM estimada para inference: 14,00 GiB para el backbone IQ4_XS; el shard PLE de 10,73 GiB se mantiene en RAM o NVMe con --ple y --lazy-mode auto; el projector de vision BF16 suma 0,84 GiB si se usa.
- GPU compatible con 16 GB: el backbone cabe integramente en una GPU de 16 GB; la model card menciona hasta 64K–128K de contexto q8_0.
- GPU de 12 GB: el mismo backbone no cabe completo en 12 GB; la guia menciona 12gb-vram como etiqueta, pero no hay asignacion de partición detallada en la informacion disponible.
- GPU recomendadas: no se publica una lista oficial de modelos concretos como A100, H100 o RTX 4090; la model card solo certifica la clase de 16 GB.
- Opciones de despliegue: llama.cpp version b13700 o superior con --ple y --shard; Ollama; LM Studio. La integracion con vLLM y TGI no se documenta para este paquete.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni latencia.
- Almacenamiento: el repositorio ocupa 27,7 GB e incluye backbone, PLE, mmproj, imatrix y JSON de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disposicion |
|---|---:|---:|---|---|
| Agent-Venus-35BA3B-REAP-27B (este) | 27,64B totales; 3B activos | 64K–128K con q8_0 | Apache-2.0 | GGUF con shard PLE separado |
| inclusionAI/Agent-Venus-35BA3B original | 35B A3B aproximado | no disponible | Apache-2.0 | formato original, no cuantizado; 35B afirmado en el nombre |
| Qwen4-35B-A3B-REAP-20B-12GB-GGUF (mismo autor) | 20B nominales tras prune | no disponible | no disponible | GGUF orientado a 12 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-16GB-GGUF (mismo autor) | 24B nominales tras prune | no disponible | no disponible | GGUF orientado a 16 GB |

La model card no facilita resultados comparativos de terceros; los tres paquetes del mismo autor son referencia de compatibilidad, no de rendimiento. Los datos de contexto y licencia de los modelos comparables no aparecen de forma explicita en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos no disponibles en la model card; se heredan el ingles y el chino como idiomas oficiales.
- Riesgo de alucinacion propio de un modelo generativo de 3B parametros activos; las evaluaciones publicadas usan solo 12 problemas por benchmark y no permiten estimar tasas de error amplias.
- La calidad en contextos largos de 64K–128K no se acredita con pruebas de contexto largo; solo se indica que cabe en 16 GB.
- La cuantizacion IQ4_XS y el pruning del 25% degradan el modelo respecto a los pesos base; la PPL de 16,21 frente a 12,61 del formato de referencia IQ3_XXS debe tenerse en cuenta en tareas sensibles a matices.
- La licencia Apache-2.0 aplica al paquete, pero deben revisarse las condiciones del modelo base inclusionAI/Agent-Venus-35BA3B antes de uso comercial.
- El diseño requiere versiones recientes de llama.cpp con soporte nativo --ple y --shard; versiones anteriores no cargan el paquete.
- El shard PLE se transmite desde RAM o NVMe; en equipos con memoria o almacenamiento lentos la latencia puede aumentar.
- El modo thinking debe configurarse de forma explicita; las pruebas publicadas se hicieron con enable_thinking=False y no certifican el comportamiento con razonamiento activado.

## Enlaces

- [Hugging Face: verycoololiver/Agent-Venus-35BA3B-REAP-27B-16GB-GGUF](https://huggingface.co/verycoololiver/Agent-Venus-35BA3B-REAP-27B-16GB-GGUF)
- [Modelo base: inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- [Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-16GB-GGUF](https://huggingface.co/verycoololiver/Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-16GB-GGUF)
- [Qwen4-35B-A3B-REAP-20B-12GB-GGUF](https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF)
- [Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF](https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF)
- [Muse-Glimmer-1.5-30B-8GB-GGUF](https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF)
- Repositorio de llama.cpp con soporte --ple: no se proporciona enlace en la informacion disponible.
- Paper de REAP y documentacion Qwen4Exp: no disponibles en la informacion proporcionada.
