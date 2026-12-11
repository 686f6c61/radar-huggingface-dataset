# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3000.5234` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un entrenamiento experimental orientado al entorno ALFWorld, un conjunto de tareas de agentes basadas en texto en el que el modelo debe navegar por entornos domésticos simulados ejecutando acciones. El nombre del repositorio codifica los hiperparámetros del experimento: batch size 16, una ventana de memoria (WM) de 5299 pasos y un límite de iteraciones (IL) de 3000 sobre un total de 5234 pasos.

El checkpoint corresponde al paso 3000 de un schedule de 5234 pasos, por lo que no es un modelo final sino una instantánea intermedia. El autor indica explícitamente que solo se suben los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento. La carpeta `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento.

Por su naturaleza, este modelo está pensado para investigación en agentes y aprendizaje por experiencia imaginada (el nombre del repositorio de GitHub, `imagined-experience`, así lo sugiere), no para uso en producción. No hay información publicada sobre benchmarks, idiomas soportados ni pipeline de despliegue, y el número de descargas y likes es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos. El modelo parte de los pesos de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta mediante fine-tuning supervisado sobre el entorno ALFWorld, según se deduce del nombre del repositorio y de la referencia al proyecto `imagined-experience`. El checkpoint publicado corresponde al paso 3000 de un schedule de 5234 pasos, con batch size 16 y una ventana de memoria de 5299 pasos.

No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. La model card solo indica que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que sugiere que el entrenamiento se realizó con un pipeline reproducible, pero esos detalles no se han publicado en la información disponible. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales, específicamente ALFWorld, donde el modelo debe interpretar observaciones y emitir acciones.
- Seguimiento de instrucciones multi-turno, gracias al ajuste sobre Llama 3.2 Instruct.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base lo soporta, pero no se confirma que se haya preservado tras el fine-tuning).
- Capacidades multilingües: no disponibles; no se documentan idiomas soportados.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes basados en texto: el modelo puede utilizarse como política de agente en ALFWorld para experimentar con aprendizaje por experiencia imaginada, comparando su comportamiento con el de otros checkpoints del mismo proyecto.
- Reproducción de experimentos: al incluir la carpeta `resume/` con la configuración y los hashes del dataset, permite replicar el entrenamiento y validar los resultados del artículo o repositorio asociado.
- Evaluación de fine-tuning intermedio: sirve para estudiar cómo evoluciona la capacidad de agente a lo largo del schedule de entrenamiento (paso 3000 de 5234), comparándolo con checkpoints anteriores y posteriores.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones y observaciones en entornos domésticos simulados, útiles para aumentar datasets de entrenamiento de otros agentes.
- Análisis de degradación de capacidades: permite medir si el fine-tuning sobre ALFWorld degrada las capacidades generales del modelo base (generación, instrucciones, multilingüismo) y en qué medida.
- Prototipado de entornos de simulación: integrado en un bucle de interacción con ALFWorld, puede servir para validar la infraestructura de evaluación antes de entrenar modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para los pesos (3.606 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,6 GB para los pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,8-2 GB para los pesos.
- GPU recomendadas: una RTX 4090 (24 GB) o A100 (40/80 GB) permiten inferencia en fp16 con contexto amplio; una RTX 3090/4080 también es suficiente para fp16 con contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 bits, y en tarjetas con 12-16 GB en fp16.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers con PyTorch, siempre que se conviertan los pesos safetensors a GGUF para las herramientas que lo requieran.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMreal (este modelo) | 3.606 M | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128k tokens | llama3.2 | Hugging Face (ampliamente usado) |
| meta-llama/Llama-3.2-1B-Instruct | 1.235 M | 128k tokens | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3.085 M | 32k tokens | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más relevante: este checkpoint añade un fine-tuning específico para ALFWorld a costa de un posible deterioro de las capacidades generales y de una licencia idéntica (llama3.2). Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0) y la especialización en agentes. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3000 de 5234), no un modelo final; su rendimiento puede ser inferior al de un modelo entrenado hasta el final del schedule.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad en ALFWorld ni en tareas generales.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento multi-paso.
- Posible degradación de las capacidades generales del modelo base (generación, instrucciones, multilingüismo) tras el fine-tuning específico.
- No se documentan idiomas soportados; se desconoce si el fine-tuning ha afectado al multilingüismo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- No se ha publicado información sobre sesgos, datos de entrenamiento ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- ALFWorld (entorno de referencia): no disponible en la información proporcionada.
