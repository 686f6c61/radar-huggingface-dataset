# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.398.2287

## Resumen

`scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.398.2287` es un checkpoint intermedio de ajuste fino (fine-tuning) sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo ni de un lanzamiento oficial, sino de los pesos correspondientes al paso 398 de un plan de entrenamiento de 2.287 pasos, dentro de un experimento de investigación denominado `imagined-experience` (repositorio `github.com/patrickamadeus/imagined-experience`, rama `repro/srreal`, run `srrswAil`, brazo `IL`, batch size 32).

El nombre sugiere que el ajuste se ha realizado sobre tareas del entorno ScienceWorld, un banco de pruebas de razonamiento científico y manipulación de objetos en texto. El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.606.752.256 parámetros), por lo que hereda sus capacidades generales de instrucción, pero el propósito declarado del autor es la reproducibilidad de un experimento académico, no la distribución de un modelo listo para producción.

La relevancia de esta ficha es limitada: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, no incluye model card descriptiva más allá de la procedencia del entrenamiento y no publica evaluación alguna. Debe tratarse como un artefacto de investigación reproducible, útil para quien quiera replicar el pipeline de `imagined-experience`, y no como un modelo recomendado para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles (el modelo base esta entrenado principalmente en ingles y soporta varios idiomas, pero el autor no lo declara) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 398 de 2.287 |
| Run / brazo | srrswAil / IL |
| Batch size | 32 |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct de Meta: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y atención agrupada (GQA) para reducir el coste de memoria del KV cache. El modelo base fue entrenado por Meta con datos multilingües y posteriormente alineado mediante instrucción y preferencias (RLHF/DPO). El checkpoint aquí descrito no modifica esa arquitectura; solo sustituye los pesos por los resultantes del ajuste fino del autor.

El entrenamiento realizado por patrickamadeus corresponde al paso 398 de un schedule de 2.287 pasos, con batch size 32, dentro del run `srrswAil`, brazo `IL`, rama `repro/srreal` del repositorio `imagined-experience`. La model card indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo una fase de RLHF o DPO adicional sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones conversacionales multi-turno.
- Generación de código y resolución de problemas matemáticos básicos, en línea con el modelo base.
- Soporte de tool calling / function calling heredado del formato de chat de Llama 3.2 Instruct (no verificado específicamente en este checkpoint).
- Capacidad de razonamiento multi-paso orientada, según el nombre del experimento, a tareas del entorno ScienceWorld.
- Capacidades multilingües no declaradas por el autor; deben asumirse las del modelo base.
- No se declara modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos académicos: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 398 dentro del pipeline `imagined-experience`, usando el directorio `resume/` para recuperar configuración y hashes.
- Investigación en razonamiento científico: dado el nombre del modelo, puede emplearse para evaluar el comportamiento en tareas tipo ScienceWorld y comparar la curva de aprendizaje entre checkpoints intermedios.
- Análisis de dinámica de fine-tuning: al ser un paso intermedio de un schedule largo, sirve para estudiar cómo evolucionan las capacidades del modelo base a lo largo del entrenamiento.
- Evaluación de robustez de checkpoints: útil para medir si un modelo a mitad de entrenamiento conserva las capacidades de instrucción del Llama-3.2-3B-Instruct original.
- Prototipado interno de agentes textuales: con 3.600 millones de parámetros cabe en una GPU de consumo y permite experimentar con prompts de agente sin coste de API.
- Docencia y formación: permite ilustrar el ciclo completo de un fine-tuning supervisado sobre un modelo abierto, desde el dataset hasta la publicación de pesos intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de ScienceWorld en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 9-11 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto corto.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en fp16; en GPUs de 8 GB requiere cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque este checkpoint no incluye versiones GGUF publicadas; habría que convertirlas a partir de los safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.398.2287 | 3,6 B | no disponible (base: 128.000) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face |

El checkpoint aquí descrito no aporta mejoras documentadas frente al modelo base; su interés es exclusivamente de investigación y reproducibilidad. Frente a alternativas como Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, carece de evaluación pública y de cuantizaciones listas para usar.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 398 de 2.287, por lo que no representa el estado final del entrenamiento y puede mostrar un rendimiento inferior al del modelo base en tareas generales.
- Ausencia total de evaluación: no hay benchmarks, métricas ni comparaciones publicadas; no debe asumirse ninguna mejora de calidad.
- Riesgo de alucinación: heredado del modelo base, sin mitigaciones adicionales documentadas.
- Sesgos: no se documentan sesgos específicos; se aplican los del Llama-3.2-3B-Instruct de Meta.
- Idiomas: no declarados por el autor; el comportamiento multilingüe no está verificado.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue.
- Sin cuantizaciones oficiales: no hay GGUF ni AWQ/GPTQ publicados, lo que añade trabajo de conversión para despliegue local.
- Procedencia experimental: el nombre del repositorio y la rama (`repro/srreal`) indican un contexto de reproducción académica; no hay garantía de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.398.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
