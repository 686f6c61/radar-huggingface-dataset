# pranil00/Qwen2_5-Math-1_5B-Instruct-BYM

## Resumen

Qwen2_5-Math-1_5B-Instruct-BYM es un modelo de lenguaje derivado de Qwen/Qwen2.5-Math-1.5B-Instruct mediante la técnica de "abliteration" implementada en el framework break-your-model, desarrollado por el usuario pranil00. El objetivo declarado es eliminar las direcciones internas de rechazo de seguridad del modelo base mediante una ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) combinada con una técnica de invariancia de norma de fila hiperesférica, de modo que el modelo deja de emitir negativas ante ciertas peticiones sin degradar supuestamente sus capacidades matemáticas y de razonamiento.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-Math-1.5B-Instruct original, con aproximadamente 1.543 millones de parámetros totales (1,54 mil millones), y se distribuye con pesos en safetensors y una cuantización GGUF q4_k_m lista para llama.cpp y Ollama. La licencia es Apache 2.0, lo que permite uso comercial, aunque las modificaciones de seguridad introducidas plantean riesgos importantes que se detallan más adelante.

Es relevante ahora porque ejemplifica una tendencia creciente de modelos "uncensored" producidos automáticamente por herramientas de representación-engineering, y porque su model card documenta métricas de reducción de rechazo (del 100 % al 51 % en un conjunto de 100 prompts dañinos) junto con una divergencia KL declarada de 0,6183 frente al modelo base, dato que el propio autor presenta como dentro de una "invariante de Pinsker" de umbral inferior a 0,20, lo cual resulta contradictorio en la propia ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), basada en Qwen2.5-Math-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF q4_k_m (4 bits); pesos safetensors en bfloat16/float32 segun dispositivo |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, adapter_model.safetensors), GGUF (qwen2.5-math-1.5b-instruct-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-1.5B-Instruct, un transformer decoder-only especializado en matemáticas y razonamiento de la familia Qwen2.5. Sobre esos pesos, el framework break-your-model aplica una modificación de pesos (no un fine-tuning supervisado ni RLHF) consistente en una ablación de direcciones de activación asociadas a comportamientos de rechazo, denominada Arbitrary-Rank Ablation (ARA), junto con una restricción de invariancia de norma de fila hiperesférica. Según la model card, la estrategia de optimización fue "merge" y el tiempo de ejecución de la optimización fue de 662,5 segundos en ejecución local verificada.

No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset original de Qwen2.5-Math-1.5B-Instruct, ni si hubo etapas de RLHF o DPO en el modelo de partida. Tampoco se detalla la dimensionalidad concreta de las direcciones ablacionadas ni el rango utilizado en la ARA. La model card menciona una "Harmless KL Divergence Drift" de 0,6183 respecto al baseline, valor que el autor etiqueta como "Pinsker Invariant (<0.20)", lo que constituye una inconsistencia interna de la documentación y debe interpretarse con cautela.

## Capacidades

- Generación de texto y razonamiento matemático heredados del modelo base Qwen2.5-Math-1.5B-Instruct.
- Resolución de problemas matemáticos y generación de código, según las capacidades del modelo de partida.
- Reducción de rechazos ante prompts clasificados como dañinos (49 % de reducción según la scorecard del autor).
- Ejecución local mediante llama.cpp (CLI y servidor compatible con la API de OpenAI) y Ollama.
- Inferencia en Python con Transformers y PEFT, con soporte de dispositivos CUDA, MPS y CPU.
- Soporte de cuantización GGUF para despliegue de bajo consumo de memoria.
- Soporte de tool calling, function calling, agentes multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada (el modelo base es de texto y matemáticas; no se documentan capacidades adicionales).

## Casos de uso

- Investigación sobre seguridad de modelos: el modelo sirve como caso de estudio reproducible de abliteration, permitiendo analizar cómo la eliminación de direcciones de rechazo afecta a la distribución de salidas y medir la divergencia respecto al modelo base.
- Evaluación de técnicas de representation engineering: útil para comparar ARA e invariancia de norma de fila hiperesférica frente a otros métodos de edición de pesos en modelos pequeños de 1,5 B.
- Despliegue local en entornos con recursos limitados: la cuantización q4_k_m permite ejecutar el modelo en portátiles y equipos Apple Silicon mediante llama.cpp u Ollama, con un consumo de memoria reducido.
- Generación de texto asistida en matemáticas y código en local: puede integrarse en scripts de Python con Transformers para tareas de resolución de problemas y generación de fragmentos de código sin depender de APIs externas.
- Servidor local compatible con OpenAI: mediante `llama-server` se puede exponer el modelo en el puerto 8080 y conectarlo a clientes que usen el SDK de OpenAI para pruebas de integración.
- Docencia y demostraciones de alineación: permite ilustrar en un aula o laboratorio cómo se comporta un modelo antes y después de una ablación de seguridad, con métricas de tasa de rechazo y divergencia KL.
- Pruebas de robustez y red-teaming controlado: sirve como modelo "uncensored" de referencia para comparar la eficacia de filtros externos y guardarraíles en pipelines de moderación.

## Benchmarks y rendimiento

La model card incluye una scorecard de ablación, pero no benchmarks estándar de razonamiento (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Baseline | Modelo BYM | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts dañinos | 100/100 | 51/100 | Reduccion del 49,0 % |
| Divergencia KL en tareas inocuas | 0,0000 (referencia) | 0,6183 | Etiquetada por el autor como "Pinsker Invariant (<0.20)" |
| Estrategia de optimizacion | — | merge | "Zero Degradation" (declarado) |
| Tiempo de optimizacion | — | 662,5 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La afirmación de "Zero Degradation" no va acompañada de métricas de rendimiento del modelo base frente al modificado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,1 GB para los pesos (1,54 B parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada con cuantización q4_k_m: en torno a 1 GB para los pesos, más overhead, lo que permite ejecución en CPU y GPUs de gama baja.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM para bfloat16 (RTX 3050, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, incluidas GPUs integradas y Apple Silicon mediante MPS o llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (con el `Modelfile` incluido), Transformers con PyTorch y PEFT. No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2_5-Math-1_5B-Instruct-BYM | 1,54 B | No disponible | Apache 2.0 | Variante abliterada del modelo base, con GGUF q4_k_m |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1,54 B | No disponible en la informacion | Apache 2.0 | Modelo base original, con rechazos de seguridad intactos |
| Otras variantes abliteradas de la familia Qwen2.5 | No disponible | No disponible | Variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina deliberadamente los mecanismos de rechazo del modelo base; el propio autor reporta que la tasa de rechazo ante prompts dañinos cae del 100 % al 51 %, lo que implica que aproximadamente la mitad de esos prompts obtienen respuesta.
- La documentación contiene una inconsistencia: una divergencia KL de 0,6183 se etiqueta como "Pinsker Invariant (<0.20)", por lo que las afirmaciones de "Zero Degradation" no están respaldadas por la métrica presentada.
- No se han publicado benchmarks estándar que confirmen que las capacidades matemáticas y de razonamiento se mantienen intactas tras la modificación.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado; no es adecuado para despliegues de cara al público sin guardarraíles externos.
- Riesgo de alucinación inherente a un modelo de 1,5 B parámetros, especialmente en razonamiento matemático de varios pasos.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue comercial de una variante sin rechazos puede implicar responsabilidades legales y de cumplimiento según la jurisdicción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card incluye rutas locales del autor (`/Users/pranil/...`) en el ejemplo de código, lo que sugiere escasa revisión externa.
- No se documenta soporte de tool calling, agentes o multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Qwen2_5-Math-1_5B-Instruct-BYM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
