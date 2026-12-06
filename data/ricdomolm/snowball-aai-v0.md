# ricdomolm/snowball-aai-v0

## Resumen

Snowball AAI-open v0 es un checkpoint de investigación publicado por ricdomolm, resultado de un ajuste fino supervisado (SFT) sobre el modelo base open-athena/snowball-67b-a2b-base-262k-qk175-skew8. Se trata de un modelo de mezcla de expertos (MoE) de 67.078.882.816 parámetros totales con aproximadamente 2B parámetros activos por token, construido sobre la arquitectura Grug MoE (GrugMoeForCausalLM) del ecosistema Marin. El entrenamiento consistió en dos épocas sobre unos 5.4B tokens del dataset ricdomolm/aai-open-sft-v0, lo que supone 10.7B tokens de entrenamiento efectivos.

El modelo está orientado a tareas agénticas y de razonamiento: los datos de SFT cubren nueve benchmarks de referencia (Terminal-Bench 2.1, Terminal-Bench Science, AutomationBench, CritPt, SciCode, Humanity's Last Exam, AA-Omniscience, GDP.pdf y GDPval) en proporciones aproximadamente iguales. Su relevancia radica en que es un punto de control abierto, con receta de entrenamiento documentada y evaluación reproducible mediante el protocolo AAI-open v0, que actúa como sustituto abierto del Artificial Analysis Intelligence Index.

Se distribuye en BF16 safetensors (39 shards, 134.2 GB) bajo licencia OpenMDW-1.1, con contexto de entrenamiento y evaluación de 131.072 tokens y tokenizador Llama 3 de 128.256 entradas. Es un checkpoint exclusivamente SFT: no incluye RL, ni ajuste por preferencias, ni entrenamiento de seguridad más allá del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grug MoE (GrugMoeForCausalLM), transformer con atención de ventana deslizante e híbrida global |
| Parámetros totales | 67.078.882.816 (~67B) |
| Parámetros activos | ~2B por token |
| Longitud de contexto | 131.072 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantización | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (BF16, 39 shards, 134.2 GB) |

Detalles adicionales de arquitectura: 26 capas (19 de ventana deslizante a 2.048 tokens y 7 globales), 256 expertos enrutados con top-4 más un experto compartido. Tokenizador Llama 3 del modelo base con 128.256 tokens; el archivo tokenizer.json es idéntico byte a byte al del base. Los nombres de tensores y el sharding coinciden con el modelo base.

## Arquitectura y entrenamiento

La arquitectura es un MoE tipo Grug, implementado en la clase GrugMoeForCausalLM, con 26 capas que combinan atención de ventana deslizante (19 capas a 2.048 tokens) y atención global (7 capas). El enrutamiento utiliza 256 expertos con top-4 más un experto compartido, con factor de capacidad MoE de 1.5 y sesgos del router congelados durante el ajuste. El entrenamiento se realizó en JAX con el entrenador Grug MoE de Marin, aplicando atención y posiciones por secuencia dentro de cada pack.

El SFT se ejecutó durante 2 épocas sobre ~5.4B tokens (~390.000 secuencias) del dataset aai-open-sft-v0, con 5.117 pasos de 2.1M tokens (16 filas empaquetadas de 131.072 tokens) hasta 10.7B tokens. Las tareas fueron sintetizadas por DeepSeek V4.1 Flash y las trayectorias por NVIDIA Nemotron 3.5 Super (dos por tarea, con razonamiento activado), con decontaminación rigurosa contra los benchmarks objetivo usando DeepSeek V4.1 Flash como juez. Solo los tokens del asistente portan pérdida. El conjunto de entrenamiento incluyó 201 registros adicionales (0,1% de los tokens) respecto al dataset publicado. Optimizador AdamH con lr 3e-4, betas (0.9, 0.95), weight decay 0, clip 1.0, z-loss 1e-4, calentamiento lineal del 3% y decaimiento coseno hasta el 10% del pico. La pérdida de validación bajó de 0.895 a 0.542 nats/token (0.378 a 0.229 bits/byte) en tareas reservadas. El entrenamiento consumió 8 GPU NVIDIA B200 durante ~19 h a ~19.8k tokens/s/GPU.

## Capacidades

- Generación de texto conversacional con modo de razonamiento: el prompt de generación abre un bloque think, el modelo escribe su razonamiento, lo cierra y emite la respuesta.
- Razonamiento multi-paso y agéntico, entrenado específicamente sobre benchmarks de tareas terminales y de automatización.
- Uso de herramientas (tool calling) mediante un formato textual propio: los esquemas van en el turno de sistema como JSON dentro de etiquetas tools y las llamadas se escriben con bloques tool_call con función y parámetros.
- Razonamiento persistente en el historial: el razonamiento de turnos anteriores del asistente se conserva en el contexto (preserve_thinking activado por defecto).
- Capacidades de código y matemáticas orientadas a tareas de tipo SciCode, CritPt y Terminal-Bench.
- Capacidades multilingües: solo inglés declarado.
- Modo sin razonamiento (enable_thinking=False) implementado en la plantilla, aunque no probado (el entrenamiento usó solo modo con razonamiento).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Automatización de tareas de terminal: el modelo está entrenado sobre Terminal-Bench 2.1 y puede ejecutar flujos de shell multi-paso, interpretar salidas y corregir errores dentro de un bucle agéntico, aprovechando sus 131.072 tokens de contexto para mantener el historial completo de comandos y resultados.
- Agentes de automatización de flujos de trabajo: con los datos de AutomationBench, es adecuado para orquestar acciones encadenadas con llamadas a herramientas estructuradas, parseando los bloques tool_call en el cliente.
- Asistencia científica y resolución de problemas de física: el entrenamiento sobre CritPt y SciCode lo orienta a problemas de razonamiento científico y generación de código de simulación, con cadenas de razonamiento largas antes de la respuesta final.
- Generación de código en pipelines de CI/CD: puede integrarse como generador de parches o scripts que invocan herramientas externas, ya que el formato de tool calling es texto plano y no requiere parsers especiales del servidor.
- Evaluación y benchmarking de modelos: sirve como referencia reproducible dentro del protocolo AAI-open v0, útil para investigadores que quieran comparar recetas de SFT sobre el mismo base.
- Análisis de documentos largos y tareas de tipo GDP.pdf: con contexto de 131.072 tokens puede procesar documentos extensos y responder preguntas que requieran razonamiento sobre el contenido completo.
- Investigación sobre ajuste fino de MoE: al publicarse la receta completa (hardware, hiperparámetros, dataset y código de síntesis), es un caso de estudio para reproducir SFT sobre arquitecturas Grug MoE.

## Benchmarks y rendimiento

Evaluación con el protocolo AAI-open v0 (índice abierto sobre nueve benchmarks, sustituto del Artificial Analysis Intelligence Index):

| Métrica | Resultado |
|---|---|
| AAI-open v0, índice completo | 16.05 |
| AAI-open v0, agregado reducido de 65 puntos | 15.23 |

No se han publicado en la información disponible resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 134 GB solo para pesos, más caché KV; requiere al menos 2 GPU de 80 GB o una GPU de 141 GB o superior.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento), H100 80 GB en configuración multi-GPU, H200 141 GB para una sola GPU.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; no se publican cuantizaciones GGUF ni AWQ/GPTQ, por lo que el despliegue en consumer GPU no está soportado de forma directa.
- Despliegue: el modelo requiere el fork de vLLM de Marin (github.com/marin-community/vllm), que registra GrugMoeForCausalLM; ni transformers ni vLLM upstream implementan grug_moe. Ejemplo de servicio: vllm serve con --max-model-len 131072 y configuración de generación temperature 1.0, top_p 0.95.
- Los parsers de razonamiento y de herramientas integrados en vLLM no aplican (esperan tokens especiales); el texto de completación debe dividirse por el cierre del bloque think y parsear las llamadas a herramientas en el cliente.
- Throughput de entrenamiento conocido: ~19.8k tokens/s/GPU en 8x B200. No se publican latencias ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Snowball AAI-open v0 | ~67B | ~2B | 131.072 | OpenMDW-1.1 | SFT sobre Snowball 67B-A2B; requiere fork de vLLM |
| Snowball 67B-A2B base | ~67B | ~2B | 262.144 (según nombre del base) | no disponible en la información | Modelo base sin SFT; misma arquitectura Grug MoE |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos en la información disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación: no ha recibido RL, ni ajuste por preferencias, ni entrenamiento de seguridad más allá del base; no debe desplegarse en producción sin evaluación y salvaguardas adicionales.
- Riesgo de alucinación inherente a un modelo SFT sin alineamiento por preferencias; el modo de razonamiento puede producir cadenas plausibles pero incorrectas.
- Solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- El modo sin razonamiento (enable_thinking=False) está implementado en la plantilla pero no fue probado durante el entrenamiento.
- El tool calling usa un formato textual propio (bloques tool_call con función y parámetros) que no es compatible con los parsers estándar de vLLM; requiere parseo en el cliente.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; no se detallan en la información disponible las restricciones concretas.
- Dependencia del fork de vLLM de Marin: no funciona con transformers ni vLLM upstream sin adaptación.
- El contexto real de entrenamiento y evaluación es de 131.072 tokens, aunque el modelo base se denomine 262k; no se garantiza rendimiento más allá de esa longitud.
- El dataset de SFT fue sintetizado por modelos (DeepSeek V4.1 Flash y NVIDIA Nemotron 3.5 Super), lo que puede introducir sesgos y artefactos de los generadores.
- Sin cuantizaciones publicadas, el despliegue exige hardware de gama alta (múltiples GPU de 80 GB o una de 141 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ricdomolm/snowball-aai-v0
- Modelo base: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew8
- Dataset de SFT: https://huggingface.co/datasets/ricdomolm/aai-open-sft-v0
- Protocolo de evaluación AAI-open: https://github.com/rdolmedo/aai-open
- Versiones del protocolo: https://github.com/rdolmedo/aai-open/blob/main/docs/aai_open/VERSIONS.md
- Código de síntesis de datos: https://github.com/rdolmedo/synth-data
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
- Issue de Marin con la evaluación: https://github.com/marin-community/marin/issues/11563
