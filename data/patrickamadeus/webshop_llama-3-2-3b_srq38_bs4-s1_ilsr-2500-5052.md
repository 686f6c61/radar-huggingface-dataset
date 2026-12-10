# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.2500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.2500.5052 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo ni de un lanzamiento de producto: es el estado de los pesos en el paso 2.500 de un calendario de entrenamiento de 5.052 pasos, dentro de un experimento de investigación identificado como `srrwsq38_s1` (rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience). El nombre sugiere un entrenamiento orientado a tareas de tipo WebShop, un entorno de benchmark de agentes que navegan una tienda web simulada.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parámetros, con licencia Llama 3.2. El repositorio ocupa 7,2 GB en formato safetensors y no incluye el estado del optimizador (que permanece en la máquina de entrenamiento). El subdirectorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto de reproducción del experimento: es un artefacto de investigación con 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados, y sin benchmarks publicados. Resulta útil para quien quiera auditar o continuar el entrenamiento, pero no está pensado como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct: 128.000 tokens segun la model card del modelo base, no confirmado en este checkpoint) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en el momento de la consulta) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint no modifica la arquitectura, solo los pesos tras un ajuste fino. El número real de parámetros en safetensors (3.606.752.256) coincide con el tamaño esperado del modelo base.

El entrenamiento es un ajuste fino supervisado (o de preferencias, no especificado) sobre el modelo Instruct, con un calendario de 5.052 pasos y batch size 4 (según el sufijo `bs4`). El checkpoint corresponde al paso 2.500, es decir, aproximadamente la mitad del entrenamiento. El identificador `ILSR` y el nombre `webshop` apuntan a un experimento de aprendizaje por refuerzo o imitación en el entorno WebShop, pero la model card no detalla la composición del dataset, el número de tokens ni si hubo RLHF/DPO. El directorio `resume/` contiene los metadatos necesarios para reproducir el entrenamiento (configuración, hashes del dataset y commit de git), pero esa información no se ha publicado en la ficha.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y conversaciones multi-turno (capacidad del modelo base, no verificada en este checkpoint).
- Posible especialización en tareas de agente sobre entornos tipo WebShop (navegación de tienda, selección de productos, compra), según el nombre del experimento; no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base lo soporta, pero no se confirma en este checkpoint).
- Capacidades multilingües: no disponibles (el modelo base soporta 8 idiomas, pero no se confirma aquí).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el paso 2.500 para comparar curvas de aprendizaje o validar la receta de entrenamiento descrita en `resume/`.
- Continuación del entrenamiento: reanudar desde este estado con el optimizador guardado en la máquina original, usando la configuración y los hashes del dataset incluidos en el repositorio.
- Evaluación de agentes en WebShop: probar el modelo en tareas de navegación y compra simulada para medir si el ajuste fino mejora la tasa de éxito frente al modelo base.
- Análisis de olvido catastrófico: comparar las respuestas del checkpoint con las del Llama 3.2 3B Instruct original en tareas generales para detectar degradación.
- Estudio de dinámica de entrenamiento: analizar los pesos intermedios para investigar cómo evolucionan las representaciones a lo largo de los 5.052 pasos.
- Base para ablaciones: usar este checkpoint como punto de partida para experimentos con distintas tasas de aprendizaje o datasets, dado que el estado del optimizador está disponible en la máquina de entrenamiento.
- Despliegue en entornos de bajo recursos: al ser un modelo de 3,6B parámetros, puede ejecutarse en una GPU consumer con cuantización (aunque no se han publicado versiones GGUF en el repo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 9-11 GB para contexto moderado).
- VRAM estimada en cuantización 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5 GB (estimaciones basadas en el tamaño de parámetros, no verificadas en este checkpoint).
- GPU recomendadas: A100, H100 o L40S para FP16 sin cuantizar; RTX 4090, RTX 3090 o RTX 4080 para FP16 con contexto limitado; RTX 3060 12 GB o superiores para cuantización 4/8 bits.
- Cabe en GPU consumer: sí, especialmente con cuantización (aunque el repo solo ofrece safetensors, habría que convertir a GGUF o AWQ).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), transformers con accelerate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.2500.5052 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face (oficial) | Modelo base, ampliamente validado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia MIT |

La comparación con el modelo base es la más relevante: este checkpoint no aporta mejoras documentadas y su licencia (llama3.2) es idéntica. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini, la diferencia principal es la licencia (Apache 2.0 y MIT respectivamente, más permisivas para uso comercial) y la ausencia de benchmarks en este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.052): no representa el estado final del entrenamiento y puede tener un rendimiento inferior al modelo base en tareas generales.
- No se han publicado benchmarks, por lo que no hay evidencia de mejora frente a Llama 3.2 3B Instruct.
- La model card no especifica el dataset, el número de tokens ni el método de ajuste (SFT, RLHF, DPO), lo que dificulta evaluar sesgos y riesgos.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, potencialmente agravado por el ajuste fino en un dominio específico (WebShop).
- Idiomas soportados no confirmados; el ajuste fino podría haber degradado el multilingüismo del modelo base.
- Licencia llama3.2: permite uso comercial pero con restricciones (política de uso aceptable de Meta, obligación de atribución y límite de 700 millones de usuarios mensuales para el titular de la licencia).
- No hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que obliga a convertir los pesos para despliegue en hardware limitado.
- El estado del optimizador no está en el repositorio, por lo que la reanudación del entrenamiento requiere acceso a la máquina original.
- 0 descargas y 0 likes: sin validación comunitaria ni informes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.2500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, run `srrwsq38_s1`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
