# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.500.5234

## Resumen

Este repositorio contiene un checkpoint intermedio de un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Segun la model card, se trata de los pesos correspondientes al paso 500 de un calendario de entrenamiento de 5.234 pasos, dentro de una ejecucion identificada como NR_RUN=srralfabreal, en la rama IWM (branch repro/srreal) del repositorio github.com/patrickamadeus/imagined-experience. No es, por tanto, un modelo final ni una release estable, sino un artefacto de investigacion intermedio.

El modelo base es Llama 3.2 3B Instruct, un transformer denso de aproximadamente 3.606 millones de parametros (3,6B) desarrollado por Meta, con una ventana de contexto de 128.000 tokens en su configuracion original. El ajuste fino parece orientado a tareas del entorno ALFWorld (entorno textual de tareas domesticas tipo agente), aunque la model card no detalla la composicion del dataset ni la metodologia de entrenamiento mas alla de la referencia al repositorio de "imagined experience".

La relevancia de esta ficha es limitada para produccion: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni datos de benchmarks. Su interes es principalmente reproducibilidad de experimentos de investigacion sobre agentes y aprendizaje por experiencia imaginada. No debe confundirse con un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3.2, sin confirmar en la card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint aqui publicado conserva esa arquitectura y solo modifica los pesos mediante ajuste fino supervisado (o el esquema de entrenamiento que use el repositorio imagined-experience), sin cambios estructurales documentados en la model card.

Respecto al entrenamiento, la informacion disponible es minima: se sabe que es el paso 500 de 5.234, que la ejecucion se llama srralfabreal, que la rama es IWM (probablemente "imagined world model" o similar) dentro de repro/srreal, y que el directorio `resume/` del repositorio contiene la configuracion exacta de entrenamiento, hashes del dataset y el commit de git. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o alguna innovacion tecnica adicional. El nombre del modelo sugiere un ajuste orientado a ALFWorld con "imagined experience" compartida, pero no hay detalle tecnico publicado en la card.

## Capacidades

- Generacion de texto y razonamiento en el estilo del modelo base Llama 3.2 3B Instruct.
- Capacidad potencial de actuacion como agente en entornos textuales tipo ALFWorld (por el nombre del checkpoint y el repositorio de origen), aunque no se documenta el rendimiento.
- Soporte de tool calling y function calling: heredado teoricamente del modelo base Instruct, no verificado en este checkpoint.
- Razonamiento multi-paso: plausible por el ajuste orientado a agentes, sin evidencia publicada.
- Capacidades multilingues: no confirmadas para este checkpoint; el modelo base soporta varios idiomas, pero el ajuste fino puede haber reducido esa cobertura.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint en el repositorio imagined-experience para replicar el paso 500 de la ejecucion srralfabreal y comparar con otros checkpoints intermedios.
- Estudio de dinamica de entrenamiento: analizar como evolucionan los pesos y el comportamiento entre el paso 500 y el final del calendario de 5.234 pasos.
- Evaluacion de agentes en ALFWorld: usar el modelo como politica para tareas domesticas textuales, midiendo tasa de exito frente al modelo base sin ajustar.
- Baseline para comparativas de ajuste fino: servir como referencia intermedia en estudios sobre "imagined experience" frente a entrenamiento puramente supervisado.
- Analisis de degradacion o catastrophic forgetting: comparar capacidades generales del checkpoint frente al Llama 3.2 3B Instruct original para detectar perdida de habilidades.
- Investigacion sobre checkpoints intermedios: estudiar si un modelo a mitad de entrenamiento conserva suficiente capacidad general como para ser util en tareas fuera del dominio de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion practica de 9-11 GB para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF/AWQ/GPTQ): aproximadamente 2-2,5 GB de pesos, viable en GPUs de consumo con 6-8 GB.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para FP16; A100 o H100 solo si se necesita throughput alto o contextos muy largos.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas en cuantizacion 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWM...) | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (hasta 128k con RoPE scaling) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

La comparativa es orientativa: no hay benchmarks publicados para este checkpoint, por lo que no es posible comparar rendimiento real. Frente al modelo base, la unica diferencia documentada es el ajuste fino parcial (paso 500 de 5.234) y el dominio objetivo (ALFWorld/agentes).

## Limitaciones y advertencias

- Checkpoint intermedio: no es un modelo final; el entrenamiento estaba programado para 5.234 pasos y este es el paso 500, por lo que el rendimiento puede ser inestable o incompleto.
- Sin benchmarks ni evaluacion publicada: no hay evidencia de calidad, seguridad ni capacidades reales.
- Cero descargas y cero likes: no hay validacion por parte de la comunidad.
- Sin pipeline declarado ni idiomas especificados en la model card.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion heredadas de Meta; revisar los terminos antes de cualquier uso en produccion.
- Riesgo de alucinacion y sesgos: heredados del modelo base y potencialmente amplificados por un ajuste fino en un dominio estrecho (ALFWorld).
- Posible catastrophic forgetting: el ajuste fino sobre tareas de agente puede degradar capacidades generales de conversacion o codigo.
- No apto para produccion sin evaluacion previa: al ser un artefacto de investigacion, no deberia desplegarse en sistemas reales sin validacion exhaustiva.
- La model card no documenta el dataset de entrenamiento, lo que impide auditar sesgos o contaminacion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.500.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (entorno de referencia): https://github.com/alfworld/alfworld
