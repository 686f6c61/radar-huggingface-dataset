# OctoReasoner/EXAONE-Deep-7.8B-Cascade-RL

## Resumen

EXAONE-Deep-7.8B-Cascade-RL es un ajuste fino (fine-tuning) del modelo LGAI-EXAONE/EXAONE-Deep-7.8B, publicado por el usuario OctoReasoner el 25 de diciembre de 2026. Se trata de un modelo de generacion de texto orientado a razonamiento y generacion de codigo, entrenado mediante tecnicas de aprendizaje por refuerzo (reinforcement learning) con el algoritmo cispo sobre el framework verl, segun indican las etiquetas del repositorio.

El modelo cuenta con 7.818.448.896 parametros y un repositorio de 15,6 GB en formato safetensors, con pipeline de text-generation y compatibilidad con la libreria transformers. Su proposito declarado es mejorar las capacidades de razonamiento y resolucion de problemas de codigo respecto al modelo base, empleando un dataset propio denominado OctoReasoner/FinalMix3.

La relevancia de este lanzamiento es limitada en terminos de adopcion: el repositorio presenta 0 descargas y 0 likes, el acceso esta restringido (gated) y la informacion disponible publica es muy escasa. No obstante, resulta relevante como ejemplo de especializacion mediante RL de un modelo EXAONE Deep para tareas de codigo y razonamiento, y como posible alternativa a otros modelos de ~7-8B ajustados para dichas tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de EXAONE-Deep-7.8B; detalles arquitectonicos no disponibles) |
| Parametros totales | 7.818.448.896 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye safetensors; no se publican GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponibles (la model card no los lista) |
| Licencia | EXAONE (licencia propia de LG AI Research, etiquetada como "other") |
| Formato de pesos | safetensors |
| Modelo base | LGAI-EXAONE/EXAONE-Deep-7.8B |
| Dataset de entrenamiento | OctoReasoner/FinalMix3 |
| Metodo de ajuste | Reinforcement learning con cispo sobre framework verl |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base, tan solo que pertenece a la familia EXAONE y que se exporta como transformers con codigo personalizado (custom_code). El modelo se ha obtenido por ajuste fino del checkpoint LGAI-EXAONE/EXAONE-Deep-7.8B, un modelo de 7.8B orientado a razonamiento profundo. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el esquema de RLHF/DPO aplicado mas alla de las etiquetas.

El entrenamiento se enmarca en tecnicas de reinforcement learning usando el algoritmo cispo (una variante de optimizacion de politicas) y el framework verl, especializado en RL para modelos de lenguaje. Las etiquetas del repositorio indican especializacion en code, code-generation y code-reasoning, lo que sugiere que el dataset OctoReasoner/FinalMix3 contiene ejercicios de programacion y razonamiento de codigo. No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag "conversational").
- Generacion de codigo y razonamiento sobre codigo (tags code, code-generation, code-reasoning).
- Razonamiento de multiples pasos derivado del modelo base EXAONE-Deep, aunque no se documenta explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas no estan listados).
- Capacidades especiales (vision, audio, modo think): no disponibles; se desconoce si conserva las etiquetas think del modelo base.

## Casos de uso

- Asistencia en generacion de codigo: el modelo puede completar funciones y sugerir implementaciones a partir de instrucciones en lenguaje natural, aprovechando su especializacion declarada en code-generation.
- Resolucion de problemas de programacion paso a paso: su orientacion a code-reasoning lo hace adecuado para explicar la logica de algoritmos y depurar fragmentos de codigo con razonamiento intermedio.
- Prototipado de pipelines de razonamiento en investigacion: al estar entrenado con RL (cispo/verl), puede servir como punto de partida para estudiar el efecto del ajuste por refuerzo sobre modelos EXAONE.
- Evaluacion comparativa de tecnicas de RL: util para investigadores que quieran comparar el rendimiento de un modelo ajustado con cispo frente al modelo base LGAI-EXAONE/EXAONE-Deep-7.8B en tareas de codigo.
- Generacion de documentacion tecnica a partir de codigo: el modelo puede redactar comentarios y explicaciones de funciones, aunque sin garantia de calidad por la ausencia de benchmarks.
- Base para ajustes posteriores (continual fine-tuning): al estar en formato safetensors y transformers, puede usarse como checkpoint intermedio para SFT adicional en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 15,6 GB de pesos, por lo que se necesitan del orden de 16-20 GB de VRAM incluyendo overhead de activaciones y KV cache.
- Cuantizacion a 8 bits: en torno a 8-9 GB de VRAM; cuantizacion a 4 bits: en torno a 5-6 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para despliegue en produccion con precision completa; cabe en consumer GPU de 24 GB (RTX 4090, RTX 3090) en BF16 con margen ajustado, y en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) solo mediante cuantizacion.
- Opciones de despliegue: transformers (soporte oficial), vLLM o TGI si el codigo personalizado es compatible (no verificado), y llama.cpp/Ollama solo si se generan conversiones GGUF (no disponibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OctoReasoner/EXAONE-Deep-7.8B-Cascade-RL | 7,8B | No disponible | EXAONE (other) | Gated, 0 descargas | Ajuste RL con cispo/verl; sin benchmarks |
| LGAI-EXAONE/EXAONE-Deep-7.8B | 7,8B | No disponible en esta ficha | EXAONE | Publico (modelo base) | Base oficial de LG AI Research; referencia para comparar |
| Qwen2.5-Coder-7B | 7,6B | 32K (segun documentacion publica del modelo) | Apache 2.0 | Publico | Alternativa popular para generacion de codigo |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | 64K (segun documentacion publica del modelo) | MIT | Publico | Alternativa de razonamiento de tamano similar |

Las cifras de los modelos comparativos proceden de documentacion publica general y no de la informacion proporcionada en esta ficha; deben verificarse en sus model cards oficiales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de EXAONE-Deep hereda los sesgos del modelo base, que no se documentan aqui.
- Riesgo de alucinacion: no se ha publicado evaluacion de fiabilidad; como todo modelo de 7.8B sin benchmarks verificables, el riesgo de generar codigo incorrecto o explicaciones erroneas es significativo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; no asumir soporte multilingue amplio.
- Restricciones de licencia: la licencia EXAONE (LG AI Research) impone condiciones de uso comercial que deben revisarse; el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede validar su rendimiento frente al modelo base.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta; el modelo carece de validacion por parte de la comunidad.
- Dependencia de codigo personalizado: los tags indican custom_code, lo que puede complicar el despliegue en frameworks distintos de transformers.
- Fecha y autoria: publicado por un usuario individual (OctoReasoner), no por un laboratorio; la trazabilidad del entrenamiento es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-7.8B-Cascade-RL
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Repositorio verl (framework de RL utilizado, segun tags): https://github.com/volcengine/verl
