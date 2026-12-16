# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1500.5248

## Resumen

webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1500.5248 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el entorno WebShop, un benchmark de compra online en el que un agente debe navegar por un simulador de tienda para satisfacer objetivos sinteticos. El modelo forma parte de la linea de trabajo `imagined-experience` del autor, orientada a estudiar el uso de transiciones imaginadas como datos de entrenamiento para agentes.

El entrenamiento se divide en dos etapas: una primera fase de "world model" (WM) con 18.911 filas de transiciones (estado, accion) -> siguiente observacion, completada a 1,00 epocas en el paso 4.728; y una segunda fase de imitacion de experto (IL) sobre 15.678 filas expertas del dataset Early Experience de WebShop, de la que se publica una instantanea en el paso 1.500 de una agenda de 5.248 pasos (0,38 epocas). El checkpoint publicado es, por tanto, intermedio, no el final del entrenamiento.

El modelo es relevante como ejemplo reproducible de investigacion en agentes basados en LLM con memoria, pero su alcance es muy acotado: no es un modelo generalista, sino un artefacto de experimento concreto con 28 descargas y sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16; admite cuantizacion estandar de Llama como int8/4-bit via herramientas externas, no documentado por el autor) |
| Idiomas soportados | No disponibles (heredados del modelo base, sin evaluacion especifica) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con 3,6 mil millones de parametros, sin mezcla de expertos. El autor aplica un ajuste fino completo mediante LlamaFactory SFT, con learning rate 1e-5, agenda coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso de optimizador.

El entrenamiento consta de dos etapas secuenciales. La etapa 1 (world model) entrena al modelo para predecir la siguiente observacion a partir del estado y la accion, usando 18.911 filas que combinan transiciones expertas reales con alternativas generadas por el propio Llama-3.2-3B-Instruct en el simulador sin memoria (MEMOSIM_MEMORY=none). Esta etapa se completa a 1,00 epocas en el paso 4.728. La etapa 2 (imitation learning) parte de los pesos de la etapa 1 y entrena sobre 15.678 filas expertas de WebShop (osunlp/early-experience, webshop/expert_sft.jsonl); el checkpoint publicado corresponde al paso 1.500 de 5.248 (0,38 epocas), por lo que la agenda de IL no esta terminada. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Llama-3.2-3B-Instruct.
- Prediccion de transiciones de entorno en el simulador WebShop: dado un estado y una accion, genera la siguiente observacion (capacidad de world model adquirida en la etapa 1).
- Ejecucion de tareas de compra online en WebShop: navegacion por productos, seleccion de articulos y cumplimiento de objetivos sinteticos mediante imitacion de trayectorias expertas.
- Soporte de tool calling / function calling: heredado del modelo base, aunque no se documenta ni evalua en la model card.
- Razonamiento multi-paso y uso como agente: el entrenamiento se orienta explicitamente a politicas de agente con horizonte de 15 pasos en WebShop.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en agentes de compra simulada: el modelo sirve como politica de referencia en WebShop para comparar estrategias de entrenamiento (world model + imitacion frente a solo imitacion) en el marco `imagined-experience` del autor.
- Generacion de datos sinteticos de transiciones: la etapa de world model permite predecir la siguiente observacion a partir de (estado, accion), util para aumentar datasets de trayectorias sin ejecutar el simulador.
- Reproduccion de experimentos de ablacion: el nombre del checkpoint codifica la configuracion exacta (arm IWMnomem, batch 4, pasos 4728/4728 y 1500/5248), lo que facilita replicar resultados y comparar checkpoints intermedios.
- Estudio de memoria en agentes: el brazo "nomem" permite analizar el efecto de eliminar memoria en el simulador frente a variantes con memoria del mismo proyecto.
- Punto de partida para ajustes finos posteriores en entornos de comercio electronico: al estar inicializado desde Llama-3.2-3B-Instruct, puede reentrenarse con datos propios de un dominio de compra especifico.
- Evaluacion de metodologia de entrenamiento en dos fases: util para investigadores que quieran medir el impacto de preentrenar con transiciones antes de la imitacion de experto en tareas secuenciales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Contexto |
|---|---|---|---|
| WebShop (validacion de verl-agent, 256 episodios, seeds 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4) | Success rate | 20,3 | Checkpoint en el paso 1.500 de 5.248 |
| WebShop (mismas condiciones) | Score | 56,9 | Checkpoint en el paso 1.500 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con lineas base en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- En cuantizacion 8-bit: alrededor de 4 GB de pesos; en 4-bit: alrededor de 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia por lotes; RTX 4090 (24 GB) para inferencia comoda en bf16; RTX 3090/4080 (16 GB) viables en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas de 8 GB con cuantizacion 4-bit.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (el autor uso LlamaFactory para el entrenamiento; no se documenta el stack de inferencia).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6 B | 4.096 | Success 20,3 / Score 56,9 | Llama 3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 (base) | No disponible en la informacion | Llama 3.2 | Hugging Face, ampliamente usado |
| Modelos de agente para WebShop del proyecto osunlp/early-experience | No disponible | No disponible | No disponible | No disponible | Hugging Face / GitHub |

La comparativa directa con alternativas de la misma tarea no puede completarse con los datos proporcionados: no hay cifras publicadas de Llama-3.2-3B-Instruct sin ajuste ni de otros agentes WebShop en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de una agenda de 5.248 en la etapa de imitacion, por lo que el rendimiento final del entrenamiento completo no se conoce.
- Dominio muy restringido: el ajuste esta especializado en el simulador WebShop; fuera de ese entorno el comportamiento puede degradarse respecto al modelo base.
- Sin evaluacion independiente: los resultados (success 20,3, score 56,9) provienen del propio autor, con 256 episodios y condiciones fijadas por el; no hay replicacion externa.
- Riesgo de alucinacion: como todo LLM de 3,6 B, puede generar observaciones o acciones plausibles pero incorrectas; en un agente de compra esto se traduce en trayectorias invalidas.
- Sesgos: no se documentan analisis de sesgo; hereda los del modelo base Llama-3.2-3B-Instruct.
- Idiomas: no se documenta evaluacion multilingue; el dataset de entrenamiento (WebShop) es en ingles.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y requisitos de atribucion ("Built with Llama"); revisar los terminos antes de cualquier despliegue comercial.
- Repositorio de 7,2 GB: incluye pesos en bf16; no se publican versiones cuantizadas ni estado del optimizador (queda en la maquina de entrenamiento).
- Trazabilidad: el autor remite a `resume/` y al repositorio github.com/patrickamadeus/imagined-experience para configuracion y hashes; sin esos artefactos el checkpoint no es completamente auditable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
