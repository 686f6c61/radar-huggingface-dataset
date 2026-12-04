# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.50.94

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.50.94 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de proposito general, sino de un checkpoint intermedio de un experimento de investigacion centrado en el benchmark TextCraft, un entorno de tareas de texto que requiere razonamiento multi-paso y ejecucion de acciones. El modelo se entrena mediante aprendizaje por imitacion (imitation learning, arm IL) sobre trayectorias expertas (pares estado-accion).

El checkpoint corresponde al paso 50 de un schedule de 94 pasos, con un tamano de lote efectivo de 32 filas por actualizacion. Esto significa que los pesos son una instantanea a mitad del entrenamiento (aproximadamente 0,53 epocas sobre 2.992 trayectorias expertas), no un modelo convergido. El autor lo publica como material reproducible de su linea de investigacion, con la configuracion exacta, hashes del dataset y commit de git en la carpeta `resume/`.

La relevancia de esta ficha es acotada: sirve para investigadores que quieran reproducir o inspeccionar el efecto del aprendizaje por imitacion sobre Llama-3.2-3B en tareas de TextCraft, y como referencia de que el rendimiento reportado (45,3% de exito en 170 objetivos no vistos) corresponde a un checkpoint intermedio. No es un modelo recomendado para uso en produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del Instruct base |
| Parametros totales | 3.606.752.256 (segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del base no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del base Llama-3.2, no declarados por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. El ajuste realizado es un full fine-tune con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. No se aplica RLHF ni DPO en esta etapa; el paradigma es aprendizaje por imitacion supervisado sobre pares (estado, accion).

Los datos de entrenamiento son 2.992 trayectorias expertas del benchmark TextCraft (fichero `expert_sft.jsonl` de osunlp/early-experience), con una fila por paso. El checkpoint publicado corresponde al paso 50 de 94, es decir, 0,53 epocas sobre ese conjunto. No se especifica el numero total de tokens procesados ni la composicion detallada del dataset mas alla de esa referencia. La innovacion tecnica destacable no esta en la arquitectura, sino en la metodologia experimental: el nombre del modelo codifica de forma explicita la etapa, el brazo de entrenamiento, el batch y el punto exacto del schedule, lo que facilita la trazabilidad y la reproducibilidad.

## Capacidades

- Generacion de texto y razonamiento multi-paso en el dominio del benchmark TextCraft (tareas de crafteo y manipulacion de objetos descritas en lenguaje natural).
- Aprendizaje por imitacion de politicas expertas: dado un estado textual, predice la accion siguiente.
- Razonamiento encadenado en episodios de hasta 20 rondas (segun la evaluacion reportada).
- Capacidades generales heredadas del base Llama-3.2-3B-Instruct (generacion, codigo basico, matematicas elementales), aunque no verificadas ni declaradas por el autor para este checkpoint.
- Soporte de tool calling: no disponible en la informacion proporcionada para este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en aprendizaje por imitacion: usar el checkpoint para estudiar el efecto del numero de pasos y del batch sobre el rendimiento en TextCraft, comparando con los checkpoints finales del mismo schedule.
- Reproduccion de experimentos: la carpeta `resume/` permite reconstruir la configuracion exacta, los hashes del dataset y el commit de git, lo que facilita replicar el entrenamiento en un entorno controlado.
- Analisis de politicas en entornos textuales: el modelo puede emplearse como politica de referencia para evaluar agentes basados en LLM en tareas de planificacion con acciones discretas.
- Baseline para comparativas de ajuste fino: sirve como punto de comparacion frente a modelos ajustados con RL u otras tecnicas sobre el mismo benchmark.
- Estudio de degradacion o divergencia a mitad de entrenamiento: al ser un snapshot del paso 50 de 94, permite analizar el comportamiento intermedio del modelo antes de la convergencia.
- Docencia y divulgacion: ejemplo didactico de como se nombra y versiona un checkpoint de investigacion con trazabilidad completa.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft (170 objetivos sin trayectoria publicada) | Tasa de exito | 45,3% | Un episodio por objetivo, 20 rondas, temperatura 0,4, pesos en la actualizacion 50 de 94 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se dispone de comparaciones numericas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,6 GB de pesos; en 4 bits, alrededor de 1,8 GB (aunque el repo no distribuye pesos cuantizados, se pueden generar a partir de los safetensors).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores en bf16 con secuencias moderadas; en GPUs de 8 GB requiere cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.50.94 | 3,6B | 4.096 (entrenamiento) | 45,3% de exito (170 objetivos, paso 50/94) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | no disponible | llama3.2 | Hugging Face |
| Otros checkpoints del mismo schedule (pasos distintos) | 3,6B | 4.096 | no disponible | llama3.2 | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 50 de 94, por lo que no representan el modelo final ni el mejor rendimiento del schedule.
- Dominio estrecho: el ajuste se realiza exclusivamente sobre trayectorias de TextCraft; el rendimiento fuera de ese dominio no esta caracterizado y puede degradarse respecto al base.
- Riesgo de alucinacion: al ser un modelo de 3B ajustado con SFT sobre un dataset pequeno (2.992 trayectorias), la probabilidad de generar acciones invalidas o texto incoherente en estados no vistos es elevada.
- Sesgos: no se documentan evaluaciones de sesgo; hereda los sesgos del base Llama-3.2-3B-Instruct, no mitigados en este ajuste.
- Limitaciones de contexto: la longitud maxima de entrenamiento es 4.096 tokens; no se garantiza buen comportamiento con contextos mas largos aunque el base los soporte.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la politica de uso aceptable de Meta) y requiere atribucion; revisar los terminos antes de cualquier uso comercial.
- Caveat de produccion: no se recomienda su despliegue en produccion general; su valor es principalmente reproducible y de investigacion.
- Idiomas: no se declaran idiomas soportados para este checkpoint; el comportamiento multilingue no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.50.94
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de referencia: https://huggingface.co/datasets/osunlp/early-experience
- Documentacion de la convencion de nombres: `HF_UPLOAD.md` en el repositorio del proyecto
- Documentos de diseno y decisiones: `report/DESIGN.md` y `report/DECISIONS.md` en el repositorio del proyecto
