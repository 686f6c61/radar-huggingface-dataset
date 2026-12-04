# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.5234.5234

## Resumen

alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.5234.5234 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face, especializado en actuar como agente dentro del entorno ALFWorld (tareas de manipulacion de objetos en entornos textuales tipo TextWorld). El modelo no es un asistente generalista: es un checkpoint de investigacion entrenado para resolver episodios de ALFWorld mediante razonamiento multi-paso y reflexion sobre acciones alternativas.

El entrenamiento sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y combina 21.335 filas expertas extraidas de las partidas de entrenamiento de ALFWorld con 20.537 filas de reflexion generadas por el propio modelo base sobre resultados reales de acciones alternativas ejecutadas en el entorno. Se trata de un fine-tune supervisado (SFT) de todos los parametros, sin RLHF ni DPO, realizado con LlamaFactory sobre 4 x A100 40GB con DeepSpeed ZeRO-2.

Con 3.606.752.256 parametros y un contexto maximo de entrenamiento de 4.096 tokens, el modelo reporta una tasa de exito del 80,5% en 128 episodios de la particion `valid_seen` de ALFWorld. Su relevancia es acotada: sirve como referencia reproducible para investigacion en agentes con aprendizaje por experiencia temprana, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2-3B-Instruct: 128.000 tokens |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en bf16; no se han subido GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible de forma explicita; hereda el perfil multilingue de Llama 3.2, pero el entrenamiento es en ingles (ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2-3B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, optimizado por Meta para instrucciones. El checkpoint publicado conserva esa arquitectura sin modificaciones; el cambio es exclusivamente de pesos tras un SFT de parametros completos en bf16 con gradient checkpointing, optimizador paged AdamW 8-bit, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0, batch de 16 filas (4 por GPU en 4 x A100 40GB) y longitud maxima de 4.096 tokens. El checkpoint corresponde a la actualizacion 5.234 de 5.234, es decir, 2,00 epocas sobre 41.872 filas de entrenamiento, y solo incluye pesos (no estado del optimizador).

El dataset combina dos fuentes: 21.335 filas expertas derivadas de las guias doradas (gold walkthroughs) incluidas en las partidas de entrenamiento de ALFWorld del release `osunlp/early-experience`, y 20.537 filas de reflexion escritas por el propio modelo base. Para generar estas ultimas, el modelo propuso acciones alternativas en cada estado experto, cada accion se ejecuto en el entorno y el modelo escribio cinco reflexiones con el prompt del articulo (seccion 4.3); se conservo una reflexion si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la accion experta, usando la primera valida y descartando el estado si ninguna lo era. La perdida se calcula en todos los turnos del asistente de cada fila (las filas multi-turno tienen como objetivo cada respuesta). No hay innovaciones de decodificacion especulativa ni atencion lineal: la contribucion tecnica es el pipeline de datos de reflexion verificado por ejecucion.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de manipulacion de objetos en ALFWorld.
- Planificacion de secuencias de acciones dentro de entornos textuales (buscar, coger, calentar, colocar, etc.).
- Reflexion sobre acciones alternativas: el modelo fue entrenado para razonar sobre por que una accion alternativa fallo y que accion correcta tomar.
- Seguimiento de instrucciones en formato de agente (observaciones del entorno y respuestas del asistente alternadas).
- Capacidades residuales de Llama 3.2-3B-Instruct en generacion de texto general, codigo basico y matematicas simples, aunque degradadas respecto al modelo base por el ajuste especializado.
- Soporte de tool calling / function calling: no documentado para este checkpoint; el modelo base lo soporta, pero el ajuste no lo preserva de forma garantizada.
- Capacidades multilingues: no documentadas; el entrenamiento es en ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes con aprendizaje por experiencia temprana: reproducir o comparar el pipeline de reflexion verificado por ejecucion descrito en Zhang et al. (arXiv 2510.08558) usando este checkpoint como referencia con tasa de exito reportada del 80,5%.
- Evaluacion de agentes en ALFWorld: servir como baseline de 3B parametros en la particion `valid_seen` para medir mejoras de tecnicas de datos o de RL posteriores.
- Generacion de datos sinteticos de reflexion: usar el modelo para producir reflexiones sobre trayectorias fallidas en entornos textuales, con filtrado por ejecucion, como paso previo a entrenar modelos mayores.
- Estudio de degradacion por especializacion: comparar el checkpoint con Llama 3.2-3B-Instruct original para cuantificar cuanto rendimiento general se pierde tras un SFT de 2 epocas sobre un unico dominio.
- Prototipado de agentes en entornos TextWorld: adaptar el formato de observacion y accion a otros juegos textuales similares para pruebas rapidas de planificacion.
- Analisis de sesgos de sobreajuste al entorno: usar el modelo para estudiar como un agente pequeno memoriza distribuciones de tareas concretas y como generaliza a partidas no vistas de la misma familia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios) | 80,5% de tasa de exito | Maximo 50 pasos, temperatura 0,4, top-p 1,0; seleccion de checkpoint sobre el mismo conjunto de test, por lo que la cifra es optimista |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible. Tampoco se han publicado comparaciones con otros checkpoints de ALFWorld en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: unos 3,6 GB de pesos; en 4 bits, unos 1,8 GB. No se han publicado cuantizaciones oficiales, por lo que habria que generarlas con herramientas externas.
- GPU recomendadas: A100 40GB u H100 para reproducir el entrenamiento; para inferencia basta una RTX 4090 (24 GB), L40S o incluso una RTX 3090 en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y tarjetas con 12 GB o mas en bf16; en 8 bits cabria en 8 GB.
- Opciones de despliegue: vLLM y TGI para serving con throughput alto; llama.cpp y Ollama requieren convertir los pesos a GGUF, ya que el repo solo incluye safetensors; transformers con `AutoModelForCausalLM` para evaluacion.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld `valid_seen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.5234.5234 | 3,6B | 4.096 (entrenamiento) | 80,5% | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128.000 | No disponible | llama3.2 | Hugging Face |
| Otros checkpoints de ALFWorld de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros agentes ALFWorld de tamano comparable en la informacion proporcionada, por lo que la comparativa cuantitativa queda limitada al modelo base, cuyo rendimiento en ALFWorld no se reporta.

## Limitaciones y advertencias

- Especializacion extrema: el ajuste de 2 epocas sobre ALFWorld degrada las capacidades generales del modelo base; no es adecuado como asistente de proposito general.
- Sobreajuste al formato: el modelo espera observaciones y acciones en el formato exacto de ALFWorld; fuera de ese formato el rendimiento cae sin garantia.
- Evaluacion optimista: los checkpoints se compararon sobre el mismo conjunto de test usado para reportar el 80,5%, sin conjunto de validacion separado, por lo que la cifra esta sesgada al alza.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar objetos o acciones no presentes en el entorno; el pipeline de reflexion filtro por ejecucion, pero la inferencia no tiene verificacion automatica.
- Sesgos: hereda los sesgos de Llama 3.2-3B-Instruct en datos generales, aunque el entrenamiento en ALFWorld reduce su exposicion; no se han realizado evaluaciones de sesgo sobre este checkpoint.
- Idioma: entrenado exclusivamente en ingles; el rendimiento en castellano no esta documentado y previsiblemente sera bajo.
- Licencia: Llama 3.2 Community License; el uso comercial esta permitido con condiciones (atribucion "Built with Llama", limites de usuarios mensuales para ciertos casos) y requiere revisar los terminos de Meta antes de desplegar.
- Reproducibilidad: solo se publican pesos, no estado del optimizador ni scripts de entrenamiento; reproducir el resultado requiere reimplementar el pipeline de datos.
- Baja traccion: 32 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.5234.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
