# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1000.5312

## Resumen

El modelo `alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1000.5312`, publicado por el usuario patrickamadeus en Hugging Face, es un ajuste fino completo (full fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, especializado en la resolucion de tareas de ALFWorld, un entorno de benchmark de tareas domesticas basado en TextWorld. El modelo no es un modelo de proposito general, sino un artefacto de investigacion orientado a agentes que deben ejecutar acciones textuales en entornos simulados de hogar.

El checkpoint publicado corresponde al paso 1.000 de un calendario total de 5.312 pasos de optimizacion, es decir, aproximadamente 0,38 epocas sobre 42.482 filas de entrenamiento. Se trata, por tanto, de un snapshot intermedio de un proceso de entrenamiento mas largo, y no de un modelo final convergido. Esta condicion es relevante para cualquier evaluacion: los pesos representan un estado parcial del entrenamiento.

La relevancia del modelo es acotada y especifica: sirve como referencia para estudiar el efecto del entrenamiento supervisado (SFT) con datos de expertos y de reflexion en tareas de planificacion y ejecucion de acciones en entornos textuales. Su tamano (3.606.752.256 parametros) y su contexto de 4.096 tokens lo situan en la gama de modelos pequenos desplegables en hardware de consumo, aunque su utilidad fuera del dominio ALFWorld no esta demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF) |
| Idiomas soportados | no disponible (heredados del modelo base; no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con 3.606.752.256 parametros. Sobre esa base se realiza un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT, con learning rate 1e-5, calendario coseno con un 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento de la primera etapa (etiquetada `ILSR`) combinan 21.335 filas de expertos liberadas en `osunlp/early-experience` (fichero `alfworld/expert_sft.jsonl`) con 21.147 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de resultados reales, mezcladas entre estados y filtradas con el modelo base. En total, 42.482 filas barajadas conjuntamente. El checkpoint publicado corresponde al paso 1.000 de 5.312, es decir, 0,38 epocas. No se incluye el estado del optimizador, solo los pesos.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecucion de tareas de agente en el entorno ALFWorld: interpretacion de observaciones textuales y emision de comandos de accion (ir, coger, examinar, abrir, etc.).
- Planificacion multi-paso dentro de episodios de tareas domesticas simuladas.
- Aprendizaje por imitacion de trayectorias de expertos y de reflexiones sinteticas sobre alternativas.
- Soporte de tool calling y function calling: no disponible de forma declarada en la model card.
- Capacidades multilingues: no documentadas especificamente; dependen del modelo base.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en agentes textuales: el modelo sirve como punto de comparacion para medir el efecto del SFT con datos de expertos y reflexion en ALFWorld, gracias a su checkpoint intermedio documentado (paso 1.000 de 5.312).
- Reproduccion de experimentos de planificacion: permite reproducir la curva de aprendizaje en el split seen de ALFWorld con la configuracion declarada (128 episodios, 50 pasos, temperatura 0,4).
- Generacion de trayectorias sinteticas: puede emplearse para producir acciones candidatas en entornos TextWorld y alimentar pipelines de destilacion o filtrado, dado su entrenamiento en ese dominio.
- Estudio de la degradacion por sobreajuste: al ser un snapshot intermedio, permite analizar como evoluciona el rendimiento entre pasos de entrenamiento y detectar sobreajuste temprano.
- Base para ajustes posteriores: al ser un full fine-tune de Llama-3.2-3B-Instruct, puede servir como inicializacion para etapas adicionales de SFT o RL en tareas de agente.
- Evaluacion de robustez en entornos simulados: util para probar la estabilidad de las politicas aprendidas ante variaciones de estado, dado que los datos de reflexion se barajaron entre estados.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, 50 pasos, temperatura 0,4, pesos en el update 1.000 de 5.312 | exito 79,7 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque el repositorio solo distribuye safetensors; seria necesario convertir a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1000.5312 | 3,6 B | 4.096 | ALFWorld (agente textual) | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Proposito general | llama3.2 | Hugging Face, ampliamente distribuido |
| Modelos de agente ALFWorld de osunlp/early-experience | no disponible | no disponible | ALFWorld | no disponible | Hugging Face |

La comparacion con alternativas especificas de ALFWorld no esta disponible en la informacion proporcionada. Frente al modelo base, el checkpoint aqui descrito reduce el contexto efectivo a 4.096 tokens y especializa el comportamiento en tareas domesticas simuladas, a costa de capacidades generales no evaluadas.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 5.312 (0,38 epocas); no es un modelo convergido ni final.
- Dominio muy restringido: entrenado exclusivamente en ALFWorld; su rendimiento fuera de ese entorno no esta evaluado y probablemente sea deficiente.
- Contexto reducido: la longitud maxima de entrenamiento es de 4.096 tokens, muy por debajo de los 128 K del modelo base.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- Riesgo de alucinacion: como todo modelo generativo, puede emitir acciones no validas en el entorno; no se documentan mecanismos de validacion.
- Sesgos: no documentados en la model card; se heredan los del modelo base y los de los datos sinteticos de reflexion generados por Qwen3.8-27B-FP8.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue en produccion.
- Idiomas: no declarados; el entrenamiento en ALFWorld es en ingles, por lo que el uso en castellano no esta soportado.
- Trazabilidad limitada: la model card no incluye enlaces a paper, repositorio de codigo ni demo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1000.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de expertos: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
