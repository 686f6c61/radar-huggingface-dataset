# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.250.515

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.250.515 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, orientado a la resolucion de tareas del entorno TextCraft mediante aprendizaje por imitacion (imitation learning) sobre trayectorias expertas. El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 con 3.606.752.256 parametros y una ventana de contexto de 4.096 tokens durante el entrenamiento, y no introduce cambios estructurales respecto al modelo base: se trata de una especializacion por fine-tuning.

El problema que aborda es el de la planificacion y ejecucion de acciones en un entorno textual de fabricacion de objetos (crafting), donde el agente debe encadenar comandos validos a partir de observaciones en lenguaje natural. El modelo se entrena sobre 2.992 trayectorias expertas liberadas del dataset osunlp/early-experience, con una fila por paso (estado -> accion), y el checkpoint publicado corresponde al paso 250 de un schedule de 515, es decir, aproximadamente 2,67 epocas sobre dichas trayectorias.

Su relevancia es acotada y de caracter experimental: se trata de un artefacto de investigacion con 37 descargas y ninguna valoracion, pensado para reproducir resultados de un benchmark concreto (TextCraft) y no como modelo de proposito general. La licencia Llama 3.2 heredada del modelo base condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima durante el entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors en bf16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (no se declaran en la model card; hereda las capacidades del modelo base) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama-3.2-3B-Instruct: un transformer decoder-only denso con normalizacion RMSNorm, atencion con RoPE y activacion SwiGLU. El ajuste fino no modifica la topologia ni el tokenizador; unicamente actualiza los pesos mediante entrenamiento supervisado completo (full fine-tune), no LoRA ni adaptadores.

El entrenamiento se realizo con LlamaFactory en modo SFT, con tasa de aprendizaje 1e-5, schedule coseno con un 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El dataset consiste en 2.992 trayectorias expertas del entorno TextCraft (fichero expert_sft.jsonl de osunlp/early-experience), formateadas como pares estado-accion, con un tamano de lote efectivo de 32 filas por paso. El checkpoint publicado es una instantanea intermedia en el paso 250 de un schedule de 515 pasos, lo que equivale a unas 2,67 epocas sobre las 2.992 filas. No se documenta ninguna innovacion arquitectonica adicional (sin decodificacion especulativa, atencion lineal ni modos de razonamiento extendido).

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecucion de planes de accion multi-paso en el entorno TextCraft: el modelo recibe el estado del entorno y emite la siguiente accion valida.
- Razonamiento secuencial orientado a objetivos de crafting (obtener recursos, combinar objetos, completar recetas).
- Formato de salida condicionado por las trayectorias expertas: respuestas concisas en forma de comando o accion.
- Capacidades multilingues: no documentadas para este ajuste; las del modelo base no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no documentado ni validado para este checkpoint.
- Soporte de agentes: si, en el sentido acotado de agente textual dentro del benchmark TextCraft, no como framework de agentes general.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de investigacion en planificacion textual: reproduccion del resultado publicado en TextCraft (51,8% de exito sobre 170 objetivos sin trayectoria liberada, 20 rondas, temperatura 0,4) para comparar variantes de aprendizaje por imitacion.
- Generacion de datos sinteticos de trayectorias: usar el modelo como politico para producir rollouts en TextCraft y analizar donde diverge del experto, aprovechando que fue entrenado sobre pares estado-accion.
- Estudio de ajuste fino completo en modelos de 3B: sirve como referencia de configuracion (lr 1e-5, coseno con 3% warmup, bf16, AdamW 8-bit paginado) para experimentos de SFT con LlamaFactory.
- Analisis de checkpoints intermedios: al ser una instantanea del paso 250 de 515, permite estudiar el efecto del entrenamiento parcial frente al schedule completo en tareas de imitacion.
- Prototipado de agentes para entornos de crafting o simulacion de recetas: integrable en un bucle de observacion-accion donde el estado se serialice en texto y el modelo emita el siguiente comando.
- Baseline para comparativas de imitation learning: punto de partida cuantificado para medir mejoras de tecnicas alternativas (RL, DPO, mayor numero de pasos) sobre el mismo entorno.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de exito (%) | 51,8 | 170 objetivos sin trayectoria liberada, un episodio por objetivo, 20 rondas, temperatura 0,4; pesos del update 250 de 515 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de comparativas directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas memoria para KV cache y activaciones; un presupuesto practico de 10-12 GB con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, en torno a 2,5 GB. El repositorio no publica pesos cuantizados, por lo que habria que generarlos localmente.
- GPU recomendadas: A100 o H100 para evaluacion por lotes a maxima longitud; RTX 4090, RTX 3090 o RTX 4080 para inferencia interactiva en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM o TGI para serving con safetensors; llama.cpp u Ollama requieren conversion previa a GGUF, no incluida en el repositorio; transformers con LlamaFactory para evaluacion.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL (este) | 3,61B | 4.096 tokens en entrenamiento | 51,8% exito en TextCraft | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K tokens (modelo base) | No evaluado en TextCraft en la informacion disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros ajustes de Llama-3.2-3B para TextCraft | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con alternativas especificas del mismo benchmark no esta disponible en la informacion proporcionada; el unico punto de referencia cuantificado es el resultado propio sobre TextCraft.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para el entorno TextCraft y puede degradar su comportamiento conversacional general respecto al modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 250 de 515, por lo que no representan el schedule de entrenamiento completo; el rendimiento final puede diferir.
- Riesgo de alucinacion: en tareas abiertas fuera del entorno de entrenamiento puede emitir acciones o comandos invalidos no presentes en las trayectorias expertas.
- Sesgos: no documentados; al heredar el modelo base, arrastra los sesgos de sus datos de preentrenamiento, no evaluados en esta ficha.
- Idiomas: no se declara soporte multilingue especifico para este ajuste; las trayectorias de entrenamiento estan en ingles.
- Licencia: la licencia llama3.2 impone condiciones de uso, obligaciones de atribucion y restricciones para uso comercial; debe revisarse el texto completo antes de cualquier despliegue en produccion.
- Madurez: 37 descargas y ninguna valoracion; no hay evidencia de uso en produccion ni de validacion independiente.
- Sin cuantizaciones publicadas ni pipeline declarado, lo que anade trabajo de conversion para despliegues ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.250.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas (referenciado en la model card): osunlp/early-experience, fichero textcraft/expert_sft.jsonl
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (herramienta de entrenamiento citada): https://github.com/hiyouga/LLaMA-Factory
