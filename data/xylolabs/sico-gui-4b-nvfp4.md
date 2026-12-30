# Xylolabs/Sico-GUI-4B-NVFP4

## Resumen

Sico-GUI-4B-NVFP4 es la version cuantizada en NVFP4 (4 bits, pesos de 4 bits y activaciones de 16 bits, W4A16) del modelo multimodal Sico-GUI-4B de Microsoft, publicada por Xylolabs el 21 de diciembre de 2026. El modelo base es un agente GUI para Android: observa la pantalla del telefono mediante capturas y emite acciones estructuradas en JSON con etiquetas XML (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante reduce el checkpoint a 3,95 GB, lo que permite servirlo en vLLM (`--quantization modelopt_fp4`) en GPU de 8 GB o en un NVIDIA DGX Spark con 32K de contexto.

La cuantizacion es relevante porque Microsoft Sico-GUI-4B admite hasta 262.144 tokens de contexto en el modelo original; esta variante cuantizada se distribuye con una longitud maxima de modelo configurada en 32.768 tokens segun el comando de despliegue del autor. El proceso de cuantizacion usa ModelOpt (NVIDIA), con pesos en formato NVFP4 y escalas compartidas entre capas fusionadas por vLLM. Segun la model card, la perdida de calidad frente a BF16 es moderada: KL media de 0,05072 y concordancia top-1 del 90,51 % sobre 159 ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out).

La relevancia practica es doble. Por un lado, el modelo base Sico-GUI-4B es parte de la familia Sico de Microsoft (0.8B, 2B, 4B y 9B), entrenada con un bucle cerrado de co-evolucion datos-modelo descrito en su position paper; por otro, Xylolabs publica un empaquetado NVFP4 listo para vLLM con instrucciones de despliegue y metricas de fidelidad numerica, lo que lo convierte en una opcion viable para ejecutar agentes GUI multimodales en hardware consumer o de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal decoder-only LM (image + text -> text), base Qwen3.5 |
| Parametros totales | 4B (heredados de microsoft/Sico-GUI-4B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; 32.768 tokens en el comando de despliegue publicado para esta variante |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos 4 bits, activaciones 16 bits) con escalas via ModelOpt; el checkpoint se distribuye en una unica variante NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT (igual que el checkpoint upstream microsoft/Sico-GUI-4B) |
| Formato de pesos | safetensors (model.safetensors) |
| Tamano del repo | 4,0 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Etiquetas adicionales | nvfp4, quantized, 8-bit, modelopt, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal con entrada de imagen (captura de pantalla) y texto (instruccion del usuario y resumen de pasos previos), y salida de texto que contiene un bloque de razonamiento seguido de un unico bloque de llamada a herramienta con una accion JSON etiquetada en XML. La arquitectura parte de Qwen3.5-4B y se describe como "Multimodal decoder-only LM (image + text -> text)" en la ficha de Microsoft.

El entrenamiento del modelo base Sico-GUI-4B se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias en total, en siete rondas del bucle de co-evolucion datos-modelo del proyecto Sico ("Data–Model Co-Evolution"): las interacciones del modelo generan datos que refinancian la siguiente iteracion. La ficha disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion NVFP4 la realiza Xylolabs con el flujo de ModelOpt (`modelopt_fp4` en vLLM), con escalas compartidas entre capas fusionadas para evitar problemas de merge en vLLM.

En cuanto a la fidelidad numerica de la cuantizacion, la model card reporta sobre 159 ventanas de 512 tokens (80 WikiText-2, 39 de chat y 40 held-out): KL divergence de 0,04162 en WikiText-2, 0,06192 en chat y 0,04861 en held-out, con una KL media de 0,05072 y un 90,51 % de concordancia top-1 frente a BF16 usando las escalas que aplica vLLM. Las perplejidades servidas en vLLM sobre NVIDIA DGX Spark con solo los pesos redondeados fueron 16,3 (WikiText-2) y 20,5 (held-out), frente a 15,7 y 20,1 en BF16; con activaciones tambien en 4 bits, la perplejidad subia a 17,3 y 21,7. Nota de version: el 23 de diciembre de 2026 se reemplazo `model.safetensors` y se corrigio la configuracion, por lo que las descargas anteriores a esa fecha deben repetirse.

## Capacidades

- Generacion de texto multimodal: razonamiento y respuestas a partir de capturas de pantalla de Android y texto del usuario.
- Ejecucion de acciones GUI estructuradas: emite un bloque de razonamiento y resumen de paso seguido de una llamada a herramienta con accion JSON (tap, type, scroll, navigate, answer) en etiquetas XML.
- Soporte de tool calling y function calling mediante el bloque de accion JSON etiquetado.
- Operacion como agente multi-paso: recibe resumenes de pasos anteriores y decide la siguiente accion hasta completar la tarea.
- Capacidad conversacional (tag `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidad de etiquetas think en el bloque de razonamiento del modelo base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla actual, la instruccion del usuario y el resumen de pasos previos, y emite la siguiente accion JSON (tap, type, scroll, navigate) hasta completar el flujo; su ventana de 32.768 tokens en esta variante permite mantener un historial de pasos extenso sin perder el contexto de la tarea.
- Testing de aplicaciones moviles: integrado en un arnes que ejecuta el agente sobre emuladores Android para probar flujos de usuario de extremo a extremo y registrar las acciones emitidas como trazas reproducibles.
- Agentes GUI en hardware de borde o DGX Spark: con 3,95 GB de pesos y 1,1 GB de cache para un contexto de 32K, cabe en GPU de 8 GB o en equipos con memoria compartida CPU-GPU, lo que permite ejecutar el agente en laboratorio o en un dispositivo dedicado sin GPUs de datacenter.
- Investigacion en co-evolucion datos-modelo: el bucle del proyecto Sico necesita modelos pequeños, rapidos y cuantizados para generar nuevas interacciones que alimenten la siguiente ronda de datos; esta variante reduce el coste por rollout en 4 bits.
- Orquestacion agente-herramienta: el bloque de accion JSON etiquetado en XML encaja en arneses que parsean tool calls y validan su esquema antes de ejecutarlos sobre el dispositivo o entorno controlado.
- Despliegue via vLLM con endpoint OpenAI-compatible: el comando `vllm serve Xylolabs/Sico-GUI-4B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768` publica un servidor que puede consumirse desde clientes de agentes (incluidos agentes de codigo que ejecutan el quickstart) sin modificar la aplicacion cliente.
- Evaluacion de fidelidad de cuantizacion: con los datos publicados de KL y top-1 frente a BF16, sirve como referencia para validar pipelines ModelOpt/NVFP4 en el mismo hardware antes de cuantizar modelos mayores.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16 (no benchmarks de tarea como MMLU o HumanEval, que no se han publicado en la informacion disponible). Metricas sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens:

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano | 3,95 GB |
| WikiText-2 KL | 0,04162 |
| Chat KL | 0,06192 |
| Held-out KL | 0,04861 |
| Mean KL | 0,05072 |
| Top-1 agreement | 90,51 % |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Servido en vLLM | Redondeo | WikiText-2 perplexity | Held-out perplexity |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 16,3 | 20,5 |
| BF16 | - | 15,7 | 20,1 |
| NVFP4 con activaciones 4 bits | pesos y activaciones | 17,3 | 21,7 |

## Requisitos de hardware

- VRAM estimada: pesos de 4,0 GB y cache de 1,1 GB para 32K de contexto; con los buffers de vLLM, el propio autor recomienda planificar una GPU de 8 GB.
- GPU recomendadas segun la model card: NVIDIA DGX Spark (memoria compartida CPU-GPU, donde se valido el comando de despliegue con vLLM 0.35.0rc1.dev499 y `--gpu-memory-utilization 0.8`), y por tamano de pesos cualquier GPU NVIDIA con 8 GB o mas.
- GPU consumer: cabe en GPU consumer modernas de 8 GB o mas para inferencia en 4 bits W4A16; la model card no publica listado de modelos concretos de consumer GPU.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando oficial publicado); otros runtimes (llama.cpp, Ollama, TGI) no estan documentados para este formato NVFP4 en la informacion disponible.
- Latencia y throughput: no disponibles. El comando de la model card fija `--max-model-len 32768` y `--gpu-memory-utilization 0.8` en DGX Spark, pero no se reportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-NVFP4 | 4B | 32.768 en despliegue documentado (262.144 en el base) | NVFP4 W4A16, safetensors, 3,95 GB | MIT | Quant de Xylolabs sobre Sico-GUI-4B |
| microsoft/Sico-GUI-4B | 4B | 262.144 | BF16 (upstream) | MIT | Modelo base de este quant; sin las metricas de fidelidad de NVFP4 |
| microsoft/Sico-GUI-2B | 2B | no disponible en la informacion | no disponible | MIT | Hermano de la familia Sico-GUI, entrenado con el mismo bucle de 7 rondas |
| microsoft/Sico-GUI-9B | 9B | no disponible en la informacion | no disponible | MIT | Hermano mayor de la familia; mayor huella de memoria |

No se dispone de resultados de benchmarks de tarea (MMLU, HumanEval, etc.) para esta variante ni para el resto de la familia Sico-GUI en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a tamano, contexto y fidelidad de cuantizacion.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad: KL media de 0,05072 y top-1 del 90,51 % frente a BF16 sobre las 159 ventanas medidas; la perplejidad en vLLM es ligeramente superior a BF16 (16,3 frente a 15,7 en WikiText-2).
- El comando de despliegue documentado limita la longitud a 32.768 tokens, muy por debajo de los 262.144 del modelo base; usar contextos mayores con NVFP4 no esta validado en la model card.
- El 23 de diciembre de 2026 se reemplazo `model.safetensors` y se corrigio la configuracion; las descargas anteriores a esa fecha deben repetirse. Hay versiones antiguas con escalas no compartidas en capas fusionadas por vLLM.
- Requiere `--quantization modelopt_fp4` en vLLM (documentado con vLLM 0.35.0rc1.dev499); otros runtimes no estan soportados o verificados.
- Modelo especializado en GUI de Android: el dominio es estrecho y los resultados fuera de tareas de interfaz movil no se reportan.
- Idiomas soportados: no disponibles; no hay informacion sobre cobertura multilingue.
- Sesgos, riesgo de alucinacion y comportamiento con capturas reales de usuario no estan documentados en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado; el tamano de 4B proviene del modelo base.
- Licencia MIT sin restricciones conocidas para uso comercial, pero el modelo base hereda cualquier aviso de su upstream microsoft/Sico-GUI-4B.
- Solo 212 descargas y 0 likes en el momento de la consulta: es un artefacto reciente (publicado el 21 de diciembre de 2026) con poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/sico-gui-4b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper Sico: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Arnes Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
