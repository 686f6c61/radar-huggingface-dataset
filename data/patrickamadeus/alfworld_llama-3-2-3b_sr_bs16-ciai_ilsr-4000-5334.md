# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.4000.5334

## Resumen

El modelo `alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.4000.5334` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. No es un modelo de proposito general, sino un agente especializado para ALFWorld, un entorno de simulacion de tareas de texto en el que el modelo debe navegar entre habitaciones, manipular objetos y completar instrucciones de alto nivel mediante acciones discretas.

El entrenamiento sigue la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y combina filas de experiencia experta (walkthroughs dorados del propio entorno) con filas de autorreflexion generadas por el modelo, un esquema de aprendizaje por imitacion y reflexion que busca mejorar la capacidad de planificacion del agente sin necesidad de recompensas externas. El checkpoint publicado corresponde a la actualizacion 4.000 de un programa de 5.334 actualizaciones (1,50 epocas sobre 42.666 filas de entrenamiento).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con 31 descargas y sin likes, cuyo valor esta en reproducir el pipeline de entrenamiento de agentes sobre ALFWorld y en servir como referencia de resultados (82,8% de tasa de exito en `valid_seen`), no en su uso como modelo conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el modelo base soporta mas, pero no se documenta en esta ficha) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only denso con atencion causal estandar, sin innovaciones de atencion lineal ni capas SSM. El ajuste es completo (todos los parametros, no LoRA), en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, scheduler coseno con 3% de warmup y semilla 0. El lote es de 16 filas por actualizacion (4 por GPU) y la longitud maxima de secuencia es de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en filas multiturno, de modo que cada respuesta intermedia tambien es objetivo de entrenamiento.

Los datos provienen del conjunto `osunlp/early-experience` (carpeta `alfworld/`): 21.335 filas expertas extraidas de los walkthroughs dorados del entorno y 21.331 filas de autorreflexion generadas a partir de la propia release. El total de 42.666 filas se recorre durante 1,50 epocas. La innovacion metodologica es el uso combinado de experiencia experta y autorreflexion dentro de un esquema de aprendizaje por imitacion, siguiendo el trabajo de Zhang et al. No se documenta RLHF ni DPO en esta ficha.

## Capacidades

- Generacion de texto y razonamiento paso a paso orientado a la resolucion de tareas de manipulacion de objetos en entornos textuales.
- Planificacion multi-paso: el modelo esta entrenado para emitir secuencias de acciones (`go to`, `take`, `put`, `open`, etc.) hasta completar una instruccion de alto nivel.
- Autorreflexion: el pipeline de entrenamiento incluye filas de reflexion, por lo que el modelo ha visto trayectorias con analisis de errores propios.
- Seguimiento de instrucciones en formato de agente (observacion -> accion), heredado del modelo Instruct base.
- Soporte de tool calling / function calling: no documentado especificamente para este checkpoint.
- Capacidades multilingues: no evaluadas; se asume el comportamiento del modelo base.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproduccion del pipeline "Early Experience" sobre ALFWorld para comparar tasas de exito entre checkpoints (el autor evalua cada checkpoint de 500 en 500 actualizaciones sobre el mismo conjunto de test).
- Baseline para entornos tipo ALFWorld: sirve como referencia de 82,8% de exito en `valid_seen` para nuevos metodos de ajuste de agentes sobre Llama 3.2 3B.
- Generacion de datos sinteticos de trayectorias: el modelo puede producir rollouts de acciones en ALFWorld que luego se filtran y reutilizan para entrenar agentes mas pequenos.
- Estudio de autorreflexion: al haber sido entrenado con filas de reflexion, permite analizar si el modelo verbaliza errores y corrige la accion siguiente en tareas de manipulacion.
- Evaluacion de robustez de agentes: con temperatura 0,4 y top-p 1,0 en la evaluacion del autor, es util para medir varianza de exito ante muestreo estocastico.
- Docencia y prototipado: por su tamano (3,6 B) y su licencia Llama 3.2, se puede desplegar en una unica GPU para demostraciones de agentes textuales sin infraestructura grande.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios) | 82,8% de tasa de exito | maximo 50 pasos, temperatura 0,4, top-p 1,0, semillas de worker 1000+ |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 4.096 tokens se recomienda al menos 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican pesos cuantizados en el repo.
- GPU recomendadas: A100 40GB (usada en entrenamiento), H100, L40S o RTX 4090 para inferencia.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 12 GB o mas en bf16; en 8/4 bits cabe en GPU de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF, no incluida en el repo), o transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld `valid_seen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.4000.5334 | 3,6 B | 4.096 (entrenamiento) | 82,8% | llama3.2 | Hugging Face (31 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K (modelo base) | no disponible | llama3.2 | Hugging Face |
| Otros checkpoints del mismo autor (misma receta) | 3,6 B | 4.096 | no disponible en esta ficha | llama3.2 | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para ALFWorld y su rendimiento fuera de ese entorno no esta evaluado; no debe usarse como asistente general.
- Riesgo de alucinacion: como todo modelo de 3,6 B, puede inventar acciones u objetos no presentes en la observacion; el entrenamiento en entorno cerrado reduce pero no elimina este riesgo.
- Evaluacion optimista: no hay conjunto de validacion separado y el checkpoint se selecciona sobre el mismo test, por lo que el 82,8% sobreestima el rendimiento esperado en juegos nuevos.
- Sesgos: no documentados por el autor; se heredan los del corpus de entrenamiento del modelo base.
- Limitaciones de idioma: no se documenta evaluacion multilingue; el entorno ALFWorld es en ingles.
- Licencia: Llama 3.2 Community License, con restricciones para uso comercial y requisitos de atribucion ("Built with Llama"); revisar los terminos antes de cualquier despliegue productivo.
- Estado del artefacto: 31 descargas y 0 likes; sin pipeline declarado, sin pesos cuantizados y sin estado del optimizador (solo pesos). Es un checkpoint de investigacion, no un modelo mantenido.
- Reproducibilidad: el nombre indica una re-ejecucion (`bs16-ciai`) sobre 4 GPU, separada de una ejecucion anterior en una sola GPU; los resultados pueden no ser identicos entre ambas.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.4000.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de metodo (Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (entorno): https://alfworld.github.io/
