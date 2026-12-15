# shafire/AgentZero

## Resumen

AgentZero es un ajuste fino (fine-tune) mediante LoRA del modelo google/gemma-2-9b-it, publicado por el usuario shafire en Hugging Face. El proyecto explora si el entrenamiento con notas de investigación y ejemplos matemáticos modifica las respuestas del modelo a preguntas de razonamiento. El repositorio contiene tanto un checkpoint completo (con los cuatro shards originales de Gemma 2 9B sin modificar) como un adaptador LoRA separado que contiene los pesos entrenados.

El modelo hereda la arquitectura y las capacidades de Gemma 2 9B IT: un transformer decoder-only con 9.241 millones de parámetros, ventana de contexto de 8.192 tokens y soporte multilingüe. La relevancia de este repositorio es limitada: se trata de un experimento de investigación personal con 0 descargas y 3 likes, cuya propia model card advierte que las comprobaciones realizadas no miden el efecto del entrenamiento sobre el razonamiento.

Es importante señalar que los cuatro shards safetensors del repositorio coinciden por SHA-256 con los archivos originales de google/gemma-2-9b-it: cargar solo esos shards equivale a cargar el modelo base. Para usar los pesos entrenados hay que aplicar el adaptador LoRA separado sobre el modelo base correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con embeddings atados (tied embeddings) |
| Parametros totales | 9.241 millones (9B), segun el modelo base google/gemma-2-9b-it |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2 9B) |
| Tipos de cuantizacion | GGUF F16 y Q8_0 (con fallback F16) publicados en repositorios separados; safetensors en precision completa del checkpoint |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Gemma 2 soporta multiples idiomas) |
| Licencia | Gemma (Gemma Terms of Use, incluidas las restricciones de uso de la seccion 3.2) |
| Formato de pesos | Safetensors (4 shards, 464 tensores, 18.483.411.968 bytes) y adaptador PEFT/LoRA separado; GGUF en repositorios derivados |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 2 9B IT de Google, un transformer decoder-only de 9.241 millones de parametros con embeddings atados, ventana de contexto de 8.192 tokens y entrenamiento post-entrenamiento para instrucciones (IT). Sobre esta base se aplico un ajuste fino mediante LoRA (PEFT), gestionado con AutoTrain segun las etiquetas del repositorio.

La model card indica que el proyecto explora si el entrenamiento con notas de investigacion y ejemplos matematicos cambia las respuestas a preguntas de razonamiento, pero advierte explicitamente que las comprobaciones del paquete no miden ese efecto. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros del LoRA ni si hubo RLHF o DPO adicional. La configuracion y el indice de archivos fueron restaurados el 15 de diciembre de 2026, y el indice anade el mapeo de los 464 tensores a sus archivos con verificacion de claves y formas.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline text-generation, etiqueta conversational).
- Razonamiento y matematicas: el fine-tune se entreno supuestamente con ejemplos matematicos y notas de investigacion, aunque el efecto no esta medido.
- Capacidades heredadas de Gemma 2 9B IT: generacion de codigo, comprension lectora y respuesta a instrucciones.
- Soporte multilingue heredado del modelo base (no se detallan los idiomas en la informacion disponible).
- Compatible con endpoints de Hugging Face (etiqueta endpoints_compatible) y text-generation-inference.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Experimentacion academica sobre fine-tuning con LoRA: el repositorio sirve como ejemplo reproducible de como aplicar un adaptador PEFT sobre Gemma 2 9B IT usando AutoTrain, con verificacion de integridad de shards incluida.
- Evaluacion de tecnicas de entrenamiento con datos matematicos: investigadores pueden cargar el adaptador sobre el modelo base y comparar respuestas antes y despues del ajuste en tareas de razonamiento.
- Base para nuevos fine-tunes: el checkpoint completo con indice restaurado y el adaptador separado permiten partir de una configuracion verificada de Gemma 2 9B para experimentos propios.
- Despliegue local con cuantizacion GGUF: los repositorios AgentZero-F16-GGUF y AgentZero-Q8_0-GGUF permiten usar el adaptador junto a un Gemma 2 9B IT GGUF sin modificar en entornos con llama.cpp.
- Investigacion sobre verificacion de artefactos: el archivo shard-check.json y la comparacion SHA-256 con el modelo upstream documentan un flujo de auditoria de pesos que puede reutilizarse en otros proyectos.
- Prototipado conversacional: al heredar el formato de chat de Gemma 2 IT, puede usarse en demos de generacion de texto con transformers y text-generation-inference, aunque sin garantias de mejora sobre el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, y advierte que las comprobaciones realizadas no miden el efecto del entrenamiento sobre el razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 18,48 GB (aproximadamente 17,2 GiB), por lo que en precision completa requiere del orden de 18-20 GB de VRAM; con cuantizacion Q8_0 se reduce aproximadamente a la mitad y con F16 GGUF se mantiene en torno a los 18 GB.
- GPU recomendadas: A100 40GB, H100, L40S o cualquier GPU con 24 GB o mas para precision completa; para cuantizacion Q8_0, GPUs de 16-24 GB como RTX 4090 o RTX A6000.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en precision completa o cuantizado; en GPUs de 16 GB solo con cuantizacion Q8_0 o inferior.
- Opciones de despliegue: transformers con PeftModel.from_pretrained sobre el base, text-generation-inference (etiqueta text-generation-inference), llama.cpp con los GGUF publicados (AgentZero-F16-GGUF y AgentZero-Q8_0-GGUF), y endpoints de Hugging Face (endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentZero (shafire) | 9B (base Gemma 2 9B IT + LoRA) | 8.192 tokens | Sin benchmarks publicados | Gemma | Hugging Face, 0 descargas |
| google/gemma-2-9b-it | 9B | 8.192 tokens | Benchmarks publicados por Google (no incluidos aqui) | Gemma | Hugging Face, modelo oficial |
| Gemma 2 9B IT + LoRA generico | 9B | 8.192 tokens | Depende del adaptador | Gemma | Multiples repositorios en Hugging Face |

Frente al modelo base google/gemma-2-9b-it, AgentZero no aporta mejoras documentadas: los shards son identicos por SHA-256 y el unico cambio son los pesos del adaptador LoRA, cuyo efecto no esta medido. Cualquier alternativa basada en Gemma 2 9B comparte arquitectura, contexto y licencia; la diferencia esta en la calidad y documentacion del fine-tune, donde el modelo oficial parte con ventaja de soporte y evaluacion.

## Limitaciones y advertencias

- Los cuatro shards safetensors son identicos a los del modelo base google/gemma-2-9b-it: cargarlos solos no aplica el fine-tune; es obligatorio cargar el adaptador LoRA separado con PeftModel.
- La propia model card advierte que las comprobaciones del paquete no miden el efecto del entrenamiento sobre el razonamiento: no hay evidencia de mejora frente al base.
- No hay benchmarks publicados, por lo que el rendimiento real es desconocido.
- Riesgo de alucinacion inherente a Gemma 2 9B IT, sin evaluacion especifica para este fine-tune.
- Licencia Gemma con restricciones de uso en la seccion 3.2 de los Gemma Terms of Use: revisar antes de cualquier uso comercial.
- Repositorio con 0 descargas y 3 likes, creado en octubre de 2024 y con configuracion restaurada en diciembre de 2026: madurez y mantenimiento limitados.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del adaptador.
- El despliegue con GGUF requiere combinar el adaptador con un Gemma 2 9B IT GGUF sin modificar, lo que anade complejidad operativa.

## Enlaces

- Repositorio principal: https://huggingface.co/shafire/AgentZero
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Shards upstream de referencia: https://huggingface.co/google/gemma-2-9b-it/tree/11c9b309abf73637e4b6f9a3fa1e92e615547819
- Adaptador GGUF F16: https://huggingface.co/shafire/AgentZero-F16-GGUF
- Adaptador GGUF Q8_0: https://huggingface.co/shafire/AgentZero-Q8_0-GGUF
- Model card anterior con imagenes y descripcion del entrenamiento: https://huggingface.co/shafire/AgentZero/blob/1fb34817e57ebd763a13ba56d7fe4358fff43237/README.md
- Terminos de Gemma: https://huggingface.co/shafire/AgentZero/blob/main/GEMMA-TERMS.md
