# OctoReasoner/DeepSeek-R1-Distill-Qwen-7B-Multitask-RL

## Resumen

OctoReasoner/DeepSeek-R1-Distill-Qwen-7B-Multitask-RL es un ajuste fino del modelo DeepSeek-R1-Distill-Qwen-7B de DeepSeek AI, publicado por el usuario OctoReasoner el 25 de diciembre de 2026. El modelo esta orientado a generacion de codigo y razonamiento sobre codigo, y ha sido entrenado mediante aprendizaje por refuerzo multitarea con las tecnicas CISPO y verl sobre el conjunto de datos OctoReasoner/FinalMix3.

Se trata de un transformer denso de la familia Qwen2 con 7.615.616.512 parametros en safetensors, distribuido con licencia MIT y compatible con text-generation-inference y endpoints de Hugging Face. Su interes radica en que aplica RL especificamente sobre la destilacion de R1 para tareas de codigo, una combinacion poco frecuente en modelos de 7B, y en que el repositorio se publica bajo acceso restringido (gated).

El contexto maximo del modelo no aparece documentado en la informacion disponible; el modelo base, DeepSeek-R1-Distill-Qwen-7B, sirve como referencia de partida, pero no se confirma su ventana en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen2 |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran GGUF ni AWQ) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint DeepSeek-R1-Distill-Qwen-7B, que a su vez es un transformer denso Qwen2 de aproximadamente 7.600 millones de parametros, destilado por DeepSeek a partir de DeepSeek-R1. La arquitectura no introduce modificaciones estructurales respecto del base: mantiene atencion por token completa y las capas habituales de Qwen2.

El entrenamiento adicional se realizo con aprendizaje por refuerzo multitarea, segun los tags del repositorio, usando CISPO (una variante de optimizacion por refuerzo con restriccion de importancia) y verl como framework de RL. El dataset declarado es OctoReasoner/FinalMix3. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset, si hubo etapas de SFT previas, ni si se aplico RLHF o DPO. Tampoco se indica el contexto de entrenamiento ni la presencia de un modo de razonamiento explicitado con etiquetas think; el modelo base de DeepSeek-R1-Distill si emplea etiquetas think, pero no se confirma su comportamiento tras este ajuste.

## Capacidades

- Generacion de texto en ingles y castellano segun los tags, aunque los idiomas oficiales no estan declarados.
- Razonamiento sobre codigo (tag code-reasoning): analisis de fragmentos, explicacion de errores y propuestas de solucion.
- Generacion de codigo (tags code y code-generation): escritura y completado de funciones y script.
- Modo conversacional (tag conversational): apto para dialogos de varios turnos.
- Entrenado con refuerzo multitarea, lo que sugiere capacidad de resolver varias categorias de tarea con el mismo checkpoint, aunque las categorias no se detallan.
- Compatible con endpoints de Hugging Face y text-generation-inference.
- No se declara soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia en revision de codigo: el modelo puede recibir un fragmento de codigo y devolver un analisis razonado con posibles bugs y propuestas de correccion, gracias a su entrenamiento en razonamiento sobre codigo.
- Generacion de funciones unitarias en pipelines de documentacion: dado un fragmento de codigo y su docstring, el modelo puede completar la funcion y sus pruebas asociadas en un flujo de CI.
- Resolucion de problemas algoritmicos: el ajuste por RL sobre tareas de razonamiento lo hace adecuado para ejercicios de programacion competitiva, explicando el algoritmo antes de escribir el codigo.
- Tutor de programacion multi-turno: el tag conversational permite mantener dialogos donde el usuario pregunta por una implementacion y el modelo itera sobre versiones anteriores.
- Migracion de codigo entre lenguajes: el modelo puede traducir un script pequeno de un lenguaje a otro y justificar los cambios, aunque la calidad en lenguajes de nicho debe validarse empíricamente.
- Prototipado rapido de utilidades internas: para scripts de analisis de datos o automatizacion de tareas, el checkpoint puede generar borradores funcionales que luego se revisan manualmente.
- Evaluacion comparativa en investigacion: al estar entrenado con CISPO y verl, es util como linea base para estudiar el efecto del RL multitarea sobre un 7B destilado de R1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en bf16/fp16 (pesos de 7.615.616.512 parametros a 2 bytes por parametro, mas sobrecoste de KV cache). En cuantizacion 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas para bf16: NVIDIA A100 40GB, H100 80GB o una RTX 4090 24GB.
- Cabe en GPU de consumo: si, en RTX 4090 24GB en bf16; en RTX 3090 24GB con margen; en GPUs de 16GB (RTX 4080, RTX 4060 Ti 16GB) solo en fp16 con contexto reducido o en cuantizacion.
- Opciones de despliegue: transformers con text-generation-inference (declarado en los tags), vllm y llama.cpp/Ollama mediante conversion a GGUF no incluida en el repositorio. Los tags solo garantizan compatibilidad con text-generation-inference y endpoints de Hugging Face.
- Latencia y throughput: no disponibles, no se han publicado mediciones.
- Tamanio del repositorio: 15.2 GB, consistente con pesos en bf16/fp16 y ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OctoReasoner/DeepSeek-R1-Distill-Qwen-7B-Multitask-RL | 7.615.616.512 | no disponible | MIT | gated en Hugging Face | Ajuste RL multitarea con CISPO/verl |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7.615.616.512 | no disponible (en esta ficha) | MIT | publico | Modelo base, destilacion de R1 sobre Qwen2 |
| Qwen2-7B | 7.615.616.512 | no disponible (en esta ficha) | Apache 2.0 | publico | Base de la familia Qwen2, sin RL de razonamiento |
| Qwen2.5-Coder-7B | ~7.600 millones | no disponible (en esta ficha) | Apache 2.0 | publico | Alternativa orientada a codigo de la misma escala |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de DeepSeek-R1-Distill-Qwen-7B y de Qwen2, hereda los sesgos de ambos modelos base sin una evaluacion especifica publicada.
- Riesgo de alucinacion presente: no se han publicado tasas de error ni evaluaciones de fidelidad para este checkpoint.
- No se declara la longitud de contexto soportada ni los idiomas oficiales; usar en contextos largos o en idiomas distintos del ingles y castellano debe hacerse con validacion previa.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar pesos, lo que puede complicar la integracion en pipelines automatizados.
- No se confirma el modo de razonamiento con etiquetas think del modelo base tras el ajuste; las respuestas pueden no seguir el formato esperado por los parsers disenados para R1.
- El conjunto de datos de RL (OctoReasoner/FinalMix3) no esta descrito en detalle en la informacion disponible, por lo que no se puede auditar su calidad ni su composicion.
- No se han publicado benchmarks; no se debe asumir que supera al modelo base sin una evaluacion propia.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2 tiene su propia licencia Apache 2.0; conviene verificar el cumplimiento de ambas.

## Enlaces

- Hugging Face: https://huggingface.co/OctoReasoner/DeepSeek-R1-Distill-Qwen-7B-Multitask-RL
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Dataset de entrenamiento (referenciado): https://huggingface.co/datasets/OctoReasoner/FinalMix3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
