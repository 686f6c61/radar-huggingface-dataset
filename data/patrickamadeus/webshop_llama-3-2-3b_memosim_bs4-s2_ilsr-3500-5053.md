# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.3500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.3500.5053 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: los pesos corresponden al paso 3.500 de un calendario de entrenamiento de 5.053 pasos, dentro de una ejecución identificada como NR_RUN=srrwsmemoq_s2 con la variante "MemoSim" y la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El modelo no incluye estado del optimizador; solo se distribuyen los pesos.

El nombre del repositorio sugiere que el ajuste se ha realizado sobre el entorno WebShop (un benchmark de compra de productos en tiendas web simuladas), con un tamaño de batch efectivo de 4 y una configuración "s2", y que forma parte de un estudio sobre "experiencia imaginada" o simulación de memoria (MemoSim). No obstante, la model card no proporciona descripción funcional, datos de entrenamiento ni resultados de evaluación, por lo que cualquier interpretación sobre su comportamiento debe tomarse con cautela.

Por su base, hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con aproximadamente 3.600 millones de parámetros y una ventana de contexto de 128.000 tokens según la familia original. Su relevancia actual es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a reproducir un experimento concreto más que a un uso general en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajustado sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; la familia Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponibles (heredados del modelo base, sin confirmar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 3.500 de 5.053 (checkpoint intermedio) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, que en su versión original fue entrenado con datos multilingües y ajustado con instrucciones y preferencias humanas. Sobre esta base, el autor ha aplicado un ajuste fino adicional cuyo detalle no se documenta en la model card: no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo.

La información disponible indica únicamente que el entrenamiento siguió un calendario de 5.053 pasos con batch size 4 (bs4) y la configuración "s2", dentro de la variante MemoSim de un proyecto llamado "imagined-experience". El checkpoint publicado corresponde al paso 3.500, por lo que no es el modelo final del run. El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento, pero esos metadatos no se recogen en la model card. No se documenta ninguna innovación arquitectónica propia; las modificaciones, si existen, se limitan al ajuste de pesos.

## Capacidades

- Generación de texto e instrucciones: heredadas del modelo base Llama-3.2-3B-Instruct, aunque no se verifica su preservación tras el ajuste.
- Razonamiento y matemáticas básicas: esperables por la base, sin evaluación publicada en este checkpoint.
- Generación de código: capacidad potencial del modelo base, no confirmada para este fine-tune.
- Tool calling / function calling: el modelo base Llama 3.2 Instruct soporta formato de llamadas a herramientas; no se confirma que este ajuste lo mantenga.
- Soporte de agentes y razonamiento multi-paso: el nombre del repositorio (WebShop) sugiere entrenamiento orientado a tareas de agente en entornos de compra, pero no hay evidencia documentada.
- Capacidades multilingües: no disponibles; dependen del modelo base.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 3.500 dentro del proyecto "imagined-experience", usando los metadatos de `resume/` para replicar la configuración.
- Estudio de dinámica de ajuste fino: al ser un checkpoint intermedio, sirve para analizar cómo evolucionan los pesos y el comportamiento entre el paso 3.500 y el final del calendario de 5.053 pasos.
- Evaluación de agentes en WebShop: si el ajuste se orientó a este entorno, puede emplearse para medir la capacidad de un modelo de 3B en tareas de compra simulada, comparándolo con el modelo base.
- Ablación de técnicas de memoria o simulación: la variante MemoSim sugiere un estudio sobre mecanismos de memoria; el checkpoint permite aislar el efecto de esta configuración frente a otras ramas del mismo proyecto.
- Base para ajustes posteriores en tareas de agente: un investigador podría partir de este checkpoint para continuar el entrenamiento con su propio dataset, aunque debería verificar primero que las capacidades instruct originales se conservan.
- Docencia y experimentación con modelos pequeños: su tamaño de 3,6B parámetros permite ejecutarlo en una GPU de consumo para explorar técnicas de fine-tuning sin grandes recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 9-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, unos 2,5 GB, aunque el repositorio no incluye versiones cuantizadas.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 con contextos moderados.
- GPU de consumo: cabe en tarjetas con 12 GB o más en FP16 (RTX 3060 12 GB, RTX 4070, RTX 4090); en 4 bits podría ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se genere una versión GGUF o se carguen los safetensors directamente.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim (este) | 3,6B | No disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluación publicada |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con el modelo base es la más directa: este checkpoint no documenta mejoras medibles frente a Llama-3.2-3B-Instruct y carece de evaluaciones publicadas. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia: ambos alternativos ofrecen licencias permisivas (Apache 2.0 y MIT), mientras que este modelo hereda la Llama 3.2 Community License, con restricciones adicionales para uso comercial a gran escala.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.500 de 5.053, por lo que no representan el resultado final del entrenamiento y pueden mostrar un comportamiento inestable o incompleto.
- Ausencia de documentación: la model card no describe el dataset, la metodología ni las capacidades resultantes; no es posible evaluar su calidad sin ejecutarlo.
- Riesgo de degradación de capacidades: el ajuste fino sobre una tarea específica (WebShop) puede haber erosionado habilidades instruct generales del modelo base, como el multilingüismo o el razonamiento general.
- Sesgos: no documentados; se heredan los del modelo base, entrenado con datos web de composición desconocida.
- Alucinación: sin evaluación, se asume un riesgo similar o superior al del modelo base, especialmente en dominios fuera del entrenamiento.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (límite de 700 millones de usuarios mensuales para el licenciatario y obligaciones de atribución); debe revisarse antes de cualquier despliegue en producción.
- Sin soporte ni mantenimiento: el repositorio tiene cero descargas y cero likes, y no se indica que el autor vaya a publicar el checkpoint final o documentación adicional.
- Idiomas: no confirmados; no se garantiza el soporte multilingüe del modelo base tras el ajuste.
- Uso en producción desaconsejado: por su carácter experimental y la falta de benchmarks, no debería emplearse en sistemas críticos sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.3500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
