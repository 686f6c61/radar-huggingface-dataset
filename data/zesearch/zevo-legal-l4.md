# Zesearch/Zevo-Legal-L4

## Resumen

Zevo-Legal-L4 es un adaptador LoRA de tipo PEFT para el modelo base Qwen/Qwen3-8B, especializado en tareas de razonamiento juridico en ingles. Lo desarrolla Zesearch mediante un proceso que denomina "evolucion autonoma de modelos" en nivel de autonomia L4, en el que el propio sistema selecciona el modelo base, el metodo de entrenamiento, los datos y los detalles de ejecucion. El resultado es un adaptador que se carga sobre Qwen3-8B y que ha sido ajustado con GRPO (Group Relative Policy Optimization) hasta la iteracion 15, que es el checkpoint retenido y seleccionado por validacion.

El modelo resuelve tareas de respuesta a preguntas juridicas de opcion multiple, como las que plantean los benchmarks MMLU-Law, MMLU-Pro-Law y CaseHOLD. Su relevancia es doble: por un lado, demuestra la viabilidad de aplicar RL (GRPO) sobre un modelo de 8.000 millones de parametros para dominar un dominio vertical concreto; por otro, es un ejemplo de pipeline de entrenamiento autonomo documentado publicamente, con journal de ejecucion accesible. El adaptador ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0, aunque el uso queda sujeto tambien a la licencia del modelo base.

Al tratarse de un adaptador y no de un modelo completo, sus especificaciones de arquitectura y contexto heredan las de Qwen3-8B: transformer denso de 8B parametros con ventana de contexto nativa de 32.768 tokens (extensible). El ajuste se ha realizado exclusivamente en ingles y esta orientado a evaluacion academica de conocimiento juridico, no a asesoria legal real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre Qwen3-8B, transformer decoder-only denso |
| Parametros totales | 8B en el modelo base; el adaptador anade un subconjunto no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | heredada de Qwen3-8B: 32.768 tokens nativos (extensible via YaRN) |
| Tipos de cuantizacion | el adaptador se distribuye en safetensors; la cuantizacion depende del base (GGUF, AWQ, GPTQ disponibles para Qwen3-8B) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (adaptador); sujeta a la licencia del modelo base Qwen3-8B |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar Qwen/Qwen3-8B por separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parametros con atencion por grupos (GQA) y soporte nativo de modo de razonamiento con etiquetas think. El metodo de entrenamiento seleccionado por el sistema Zevo es GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo que estima la ventaja relativa dentro de un grupo de respuestas muestreadas, sin necesidad de un modelo critico separado. El entrenamiento se prolongo hasta la iteracion 15, que es el checkpoint retenido; la seleccion se hizo por validacion, no por ser la ultima iteracion.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset juridico ni si hubo fases previas de SFT antes del GRPO. La model card indica que el checkpoint retenido es el seleccionado por validacion y que los resultados de test se evaluaron de forma independiente y no se usaron para la seleccion. El journal publico de la ejecucion (run ID `33aa2626-ec50-4e1b-b6c3-271966861ae1`) contiene el historial de entrenamiento completo, aunque no se detalla su contenido en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento juridico en ingles, orientado a preguntas de opcion multiple sobre derecho.
- Aplicacion de reglas y doctrinas juridicas a supuestos de hecho, con formato de respuesta controlado (analisis breve y linea final "Final Answer: X").
- Razonamiento multi-paso dentro de una misma respuesta (identificar la norma, aplicarla a los hechos y concluir).
- Soporte de plantilla de chat con roles system/user, heredado de Qwen3-8B.
- Capacidad multilingue limitada al ingles segun la model card, aunque el base Qwen3-8B es multilingue; el ajuste se ha realizado solo en ingles.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de agente especifico para este adaptador.

## Casos de uso

- Evaluacion academica de conocimiento juridico: el adaptador sirve para reproducir los benchmarks MMLU-Law, MMLU-Pro-Law y CaseHOLD con el protocolo de evaluacion de la ejecucion, util para investigar el efecto de GRPO en dominios verticales.
- Investigacion sobre evolucion autonoma de modelos: el journal publico y el checkpoint permiten estudiar como un sistema autonomo selecciona base, datos y metodo, y comparar el resultado (L4) con la referencia humana y el baseline inicial.
- Clasificacion de preguntas de opcion multiple en dominios legales: con el prompt de sistema adecuado, el modelo identifica la opcion correcta en examenes tipo test, lo que puede integrarse en pipelines de evaluacion automatica de conocimiento juridico.
- Generacion de analisis juridico breve: para tareas que requieran explicar una regla y aplicarla a unos hechos en pocas frases, el formato entrenado (analisis acotado a cuatro frases mas respuesta final) es directamente reutilizable.
- Prototipado de asistentes legales de bajo coste: al ser un adaptador de 0,4 GB sobre un base de 8B, permite experimentar con ajuste de dominio sin desplegar modelos mayores, en entornos de investigacion.
- Fine-tuning posterior sobre datos propios: al ser un adaptador PEFT, se puede combinar o continuar entrenando con otros adaptadores o datasets juridicos especificos, manteniendo el base congelado.
- Benchmarking de metodos de RL: sirve como punto de comparacion para estudiar GRPO frente a SFT/DPO en tareas de conocimiento factual juridico.

## Benchmarks y rendimiento

| Metrica | Valor (%) |
|---|---:|
| Media del suite de validacion | 56,93 |
| Media del suite de test | 60,62 |
| Baseline inicial en test (comparacion del paper) | 53,86 |
| Referencia humana en test (comparacion del paper) | 48,63 |

| Benchmark | Validacion (%) | Test (%) |
|---|---:|---:|
| MMLU-Law | 54,71 | 66,56 |
| MMLU-Pro-Law | 39,89 | 39,82 |
| CaseHOLD | 76,20 | 75,48 |

Las comparaciones con baseline y referencia humana siguen las tablas del paper citado; las medias de baseline se promedian entre sus evaluaciones de referencia y excluyen el baseline marcado de Medicine L2. La referencia humana denota un checkpoint de referencia disenado por humanos, no la precision humana, y las comparaciones pueden implicar modelos base distintos. Los conjuntos de validacion y test son diferentes y no deben compararse como si fueran intercambiables.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 0,4 GB; el base Qwen3-8B en fp16 requiere aproximadamente 16 GB, en 8 bits unos 8-9 GB y en 4 bits unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y similares con cuantizacion de 4 u 8 bits; en 4 bits puede caber en GPUs de 8 GB con contexto reducido.
- Opciones de despliegue: transformers + peft (ejemplo oficial de la model card), vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el base y cuantizar a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del base, la cuantizacion y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L4 | 8B (base) + adaptador LoRA | 32.768 tokens (heredado) | Adaptador juridico via GRPO | Apache 2.0 (adaptador) | Hugging Face |
| Qwen3-8B (base) | 8B | 32.768 tokens | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Modelos juridicos especializados de 7-8B | 7-8B | variable | Ajuste de dominio legal | variable | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks de alternativas juridicas comparables con el mismo protocolo, por lo que la comparacion cuantitativa directa no esta disponible. Frente al base Qwen3-8B, el adaptador mejora en los benchmarks juridicos reportados (media de test 60,62 frente al baseline inicial 53,86), a costa de especializarse y perder generalidad fuera del dominio legal.

## Limitaciones y advertencias

- Solo se ha entrenado y evaluado en ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Los resultados describen el suite de evaluacion reportado y no establecen fiabilidad en entradas arbitrarias; las salidas pueden ser incorrectas o sesgadas.
- No sustituye el juicio profesional legal; no debe usarse para asesoramiento juridico real.
- El adaptador requiere cargar el modelo base Qwen3-8B exacto; no contiene los pesos base.
- La licencia del adaptador es Apache 2.0, pero el uso queda sujeto tambien a la licencia y terminos del modelo base.
- Riesgo de alucinacion en citas normativas, jurisprudencia o articulos concretos, especialmente fuera del formato de opcion multiple para el que fue entrenado.
- El formato de respuesta entrenado (analisis acotado y linea "Final Answer: X") puede limitar su uso en generacion abierta.
- Modelo publicado para investigacion sobre evolucion autonoma de modelos; no hay evidencia de validacion en produccion ni de robustez fuera del suite evaluado.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que implica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L4
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Ejecucion publica (journal de entrenamiento): https://console.zevoai.dev/runs/33aa2626-ec50-4e1b-b6c3-271966861ae1?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Legal: https://huggingface.co/collections/Zesearch/zevo-legal-6b14a9ed55c6efc2c72165ff
