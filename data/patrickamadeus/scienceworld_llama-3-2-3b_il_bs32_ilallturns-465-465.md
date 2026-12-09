# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32_ILallturns.465.465

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32_ILallturns.465.465 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado a ScienceWorld, un entorno de simulacion de tareas cientificas de laboratorio en el que un agente debe completar objetivos experimentales mediante acciones en lenguaje natural. El sufijo "IL_bs32_ILallturns" apunta a un aprendizaje por imitacion (imitation learning) con tamano de batch 32 y entrenamiento sobre todos los turnos de las trayectorias, aunque el autor no documenta estos detalles en la model card.

El modelo parte de la arquitectura Llama 3.2 de 3.606.752.256 parametros (3B, transformer decoder-only denso) y conserva la licencia llama3.2, lo que permite uso comercial bajo los terminos de la licencia de Meta. No se trata de un modelo generalista nuevo, sino de un checkpoint especializado cuyo interes practico esta en la investigacion sobre agentes que interactuan con entornos simulados, no en su uso como asistente general.

La relevancia actual es limitada y muy acotada: la model card es practicamente vacia (solo indica licencia, modelo base y el lema "Built with Llama"), no hay datos de benchmarks, idiomas ni detalles de entrenamiento, y el repositorio acumula 30 descargas. Debe evaluarse como un artefacto de investigacion reproducible, no como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.2 3B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible en el repositorio; al ser safetensors en BF16/FP16, admite cuantizacion posterior a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | no disponible (heredados del modelo base, sin confirmar por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, con 3.606.752.256 parametros. El ajuste fino parte de los pesos instruct de Meta, por lo que conserva el tokenizador y la configuracion de atencion del modelo original, incluida la ventana de contexto de 128.000 tokens del modelo base (no confirmada explicitamente para este checkpoint).

Segun la convencion de nombres del repositorio, el entrenamiento consistiria en aprendizaje por imitacion sobre trayectorias completas ("allturns") del entorno ScienceWorld, con batch de 32 y un identificador de paso o checkpoint ".465.465". La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. No hay evidencia de decodificacion especulativa, atencion lineal ni modulos hifridos; se trata de un fine-tuning estandar supervisado.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en el entorno ScienceWorld: interpretar observaciones, seleccionar acciones de laboratorio y encadenar multiples pasos hasta completar un objetivo.
- Aprendizaje por imitacion sobre trayectorias multi-turno, lo que deberia mejorar la coherencia a lo largo de episodios largos frente al modelo base.
- Soporte de tool calling y function calling heredado del modelo base, aunque no verificado especificamente para este checkpoint.
- Capacidades multilingues no documentadas por el autor; se asumen las del modelo base sin garantia.
- No hay indicios de modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en agentes para entornos simulados: usar el modelo como policy inicial en ScienceWorld para comparar imitation learning frente a RL, aprovechando que fue entrenado sobre todos los turnos de las trayectorias.
- Reproduccion de experimentos: el identificador del checkpoint (bs32, allturns, paso 465) permite replicar configuraciones de entrenamiento en estudios de ablation sobre agentes cientificos.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones etiquetadas para aumentar datasets de entrenamiento de otros agentes en dominios de laboratorio.
- Evaluacion de robustez multi-turno: util como baseline para medir deriva de contexto en episodios largos dentro de simuladores cientificos.
- Prototipado de asistentes de laboratorio: en un entorno controlado, puede sugerir pasos experimentales, siempre con supervision humana y validacion posterior.
- Fine-tuning posterior: servir como punto de partida para tareas de agentes en dominios cientificos con presupuesto de computo reducido, dado su tamano de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 7,2 GB para los pesos mas overhead de activaciones y KV cache; en la practica, 10-12 GB para inferencia comoda con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB; en 4 bits (GGUF Q4_K_M), alrededor de 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 para inferencia en precision completa.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantizacion GGUF.
- Opciones de despliegue: vLLM y TGI para servido en BF16; llama.cpp y Ollama para cuantizaciones GGUF en local; Transformers con bitsandbytes para 8/4 bits.
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6B | no disponible (base: 128k) | Agente ScienceWorld via imitation learning | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Asistente generalista | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (128k en variantes) | Asistente generalista multilingue | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | Asistente generalista | MIT | Hugging Face |

La comparativa es orientativa: este checkpoint no compite en capacidad generalista con los modelos citados, sino que es un artefacto especializado sin benchmarks publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card practicamente vacia: sin datos de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Riesgo elevado de alucinacion fuera del dominio ScienceWorld, ya que el ajuste fino puede degradar capacidades generales del modelo base.
- Sesgos desconocidos: no se documenta ninguna evaluacion de sesgo ni de seguridad.
- Idiomas no confirmados; el ajuste fino podria haber reducido el rendimiento multilingue del modelo base.
- Contexto efectivo no verificado: aunque el modelo base soporta 128.000 tokens, el entrenamiento sobre trayectorias podria no preservar esa ventana.
- Licencia llama3.2: el uso comercial esta permitido bajo los terminos de Meta, pero requiere cumplir la politica de uso aceptable y las obligaciones de atribucion.
- Uso en produccion desaconsejado sin evaluacion propia: 30 descargas, 0 likes y ausencia de benchmarks lo convierten en un artefacto de investigacion, no en un modelo validado.
- El identificador ".465.465" sugiere un checkpoint intermedio o de paso concreto; no hay garantia de que sea el mejor checkpoint del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32_ILallturns.465.465
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno ScienceWorld: https://github.com/allenai/scienceworld
