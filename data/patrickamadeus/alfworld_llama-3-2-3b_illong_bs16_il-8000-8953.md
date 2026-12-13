# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.8000.8953

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de los pesos correspondientes al paso 8.000 de un entrenamiento con una programación total de 8.953 pasos, dentro de una ejecución identificada como `srralfillong`, en la rama `IL` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agentes basados en texto), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct original: un transformer decoder-only de 3.606.752.256 parámetros con licencia Llama 3.2. La relevancia de este checkpoint es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva de capacidades, sin benchmarks publicados y sin información sobre el dataset de ajuste más allá de la mención a hashes en el directorio `resume/`.

La información disponible es muy limitada, por lo que esta ficha se apoya en las características heredadas del modelo base y en los pocos datos concretos que el autor proporciona (paso de entrenamiento, tamaño, licencia y modelo base). Cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision original) |
| Idiomas soportados | no disponible (heredados del modelo base, que cubre principalmente ingles y otros idiomas) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 8.000 de 8.953 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con 3.606.752.256 parámetros. El checkpoint publicado es el resultado de un ajuste fino adicional sobre ese modelo base, ejecutado durante 8.000 pasos de una programación de 8.953, según indica la model card. El nombre del run (`srralfillong`, rama `IL`) y del repositorio (`imagined-experience`) apunta a un experimento de investigación sobre aprendizaje por experiencia imaginada o ajuste con datos sintéticos, pero la model card no detalla la composición del dataset, el número de tokens ni si se emplearon técnicas de RLHF, DPO o SFT.

El autor indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento. El directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento si se accede a ese directorio. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las propias del modelo base.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del Llama-3.2-3B-Instruct, sujetas a posible degradación o especialización por el ajuste fino.
- Generación de código y matemáticas básicas: propias del modelo base de 3B parámetros.
- Soporte de tool calling / function calling: el modelo base Llama-3.2-3B-Instruct lo soporta; no se confirma que el ajuste fino lo preserve.
- Soporte de agentes y razonamiento multi-paso: el nombre del modelo sugiere entrenamiento orientado a entornos de agentes (ALFWorld), pero no hay documentación que lo verifique.
- Capacidades multilingües: no disponibles de forma específica; dependen del modelo base.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre ajuste fino de agentes: el checkpoint sirve como punto de partida para reproducir o comparar experimentos del repositorio `imagined-experience`, especialmente en entornos tipo ALFWorld.
- Evaluación de degradación por sobreentrenamiento: al ser el paso 8.000 de 8.953, permite estudiar el efecto de un ajuste prolongado sobre las capacidades del modelo base en tareas de razonamiento y generación.
- Experimentos de alineación y datos sintéticos: útil para quienes investigan el impacto de datos generados o "imaginados" en el comportamiento del modelo.
- Prototipado de agentes conversacionales en entornos simulados: con 3B parámetros puede ejecutarse en hardware modesto para pruebas de interacción multi-turno.
- Base para cuantización y despliegue en local: al estar en safetensors, puede convertirse a GGUF y probarse en llama.cpp u Ollama para experimentos de bajo coste.
- Comparación de checkpoints intermedios: útil para analizar la evolución del entrenamiento si se dispone de otros pasos del mismo run.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 o H100 para inferencia en fp16 sin cuantizar; RTX 4090, RTX 3090 o RTX 4080 para fp16 con margen; RTX 3060 de 12 GB o superiores para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en 4 GB o más en 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_ILlong) | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto.

## Limitaciones y advertencias

- Model card mínima: no documenta dataset, hiperparámetros, evaluación ni capacidades, lo que impide validar su comportamiento.
- Riesgo de degradación: al ser un ajuste fino prolongado (8.000 pasos) sobre un modelo de 3B, puede haber pérdida de capacidades generales del modelo base.
- Sesgos: heredados del modelo base Llama-3.2 y potencialmente amplificados por el dataset de ajuste, que se desconoce.
- Alucinación: riesgo propio de modelos de 3B parámetros, sin evaluación específica disponible.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Sin soporte ni mantenimiento aparente: cero descargas y cero likes sugieren un artefacto de investigación sin comunidad.
- Idiomas y contexto: no confirmados para este checkpoint; deben validarse empíricamente antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.8000.8953
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
