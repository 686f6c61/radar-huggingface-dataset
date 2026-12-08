# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.5308` es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus. Corresponde al paso 500 de un programa de entrenamiento de 5.308 pasos, dentro de una ejecución identificada como `srralfq38_s1` (rama `SRreal` del repositorio `github.com/patrickamadeus/imagined-experience`). El nombre sugiere un entrenamiento orientado a tareas tipo ALFWorld, un entorno de referencia para agentes que deben ejecutar instrucciones de lenguaje natural en un mundo textual simulado.

Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción: es un checkpoint parcial, con el estado del optimizador retenido en la máquina de entrenamiento y sin model card descriptiva de capacidades, datos o resultados. El repositorio solo aporta los pesos en formato safetensors, la configuración de entrenamiento, los hashes del dataset y el commit de git bajo el directorio `resume/`.

La relevancia es limitada fuera del contexto del proyecto que lo genera: sirve para reproducir o auditar una fase concreta del entrenamiento, no como modelo final. Cualquier evaluación de capacidades debe hacerse contra el modelo base o contra el checkpoint final de la ejecución, no contra este paso intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El checkpoint no modifica la topología del modelo base; solo actualiza los pesos mediante ajuste fino supervisado (o un esquema de refuerzo, dado el sufijo `ILSR` y el nombre de la rama, aunque esto no se detalla en la información disponible).

El entrenamiento se realizó sobre una programación de 5.308 pasos con tamaño de lote 16, y este repositorio contiene los pesos del paso 500. La información proporcionada no especifica el número de tokens vistos, la composición del dataset, ni si hubo RLHF, DPO o alguna variante de aprendizaje por refuerzo. El directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, que son los artefactos que permitirían reconstruir el proceso. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Generación de código y resolución de problemas matemáticos básicos, en la medida en que el ajuste fino no los haya degradado (no hay evaluación disponible).
- Soporte de tool calling y function calling, presumiblemente conservado del modelo base, aunque no verificado en este checkpoint.
- Capacidades de agente multi-paso, si el ajuste fino con ALFWorld ha tenido efecto; no hay evidencia publicada en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión, audio) en este checkpoint.

## Casos de uso

- Reproducción de experimentos: cargar el checkpoint en el paso 500 para comparar la curva de aprendizaje frente a otros pasos de la misma ejecución, usando la configuración de `resume/`.
- Auditoría de entrenamiento: verificar que los pesos publicados coinciden con el estado esperado en el paso 500 mediante los hashes y el commit registrados.
- Investigación en agentes sobre ALFWorld: evaluar el comportamiento del modelo en tareas de manipulación de objetos en entorno textual, comparándolo con el modelo base y con el checkpoint final.
- Ajuste fino posterior: usar este checkpoint como punto de partida para continuar el entrenamiento en una máquina con el estado del optimizador, ya que el repositorio no lo incluye.
- Estudio de degradación por ajuste fino: medir cuánto se pierden capacidades generales (código, matemáticas, instrucciones) tras 500 pasos de entrenamiento específico.
- Docencia y demostración: ilustrar el ciclo de vida de un fine-tuning con checkpoints intermedios y trazabilidad de configuración y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 9-10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque no se publican cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en 6 GB o más en 4 bits (sujeto a cuantización manual).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al no haber GGUF publicado, habría que generarlo a partir de los safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.5308 | 3,6 B | no disponible | llama3.2 | checkpoint intermedio, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | modelo base oficial, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128.000 con RoPE scaling) | Apache 2.0 | modelo final, uso comercial permitido |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | modelo final, uso comercial permitido |

La comparación es desigual por diseño: el checkpoint aquí descrito no es un modelo final y no compite en rendimiento con los anteriores. Se incluye solo como referencia de categoría (modelos densos de 3-4 B parámetros).

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.308), no un modelo final; su rendimiento puede ser inferior al del modelo base en tareas generales.
- No hay model card que documente datos de entrenamiento, composición del dataset ni metodología de alineación.
- El estado del optimizador no está incluido, por lo que reanudar el entrenamiento exactamente desde este punto requiere el estado retenido en la máquina original.
- Riesgo de alucinación y sesgos heredados del modelo base Llama 3.2 3B Instruct, sin mitigaciones documentadas.
- Licencia llama3.2: restricciones de uso comercial y obligaciones de atribución según la Llama 3.2 Community License; conviene revisar los términos antes de cualquier despliegue.
- Sin cuantizaciones publicadas ni pipeline declarado; el uso requiere convertir o cargar los safetensors manualmente.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe correcto.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- ALFWorld (entorno de referencia): https://alfworld.github.io/
