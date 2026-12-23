# wesjos/Llama-3.2-3B-Fuck

## Resumen

Llama-3.2-3B-Fuck es un ajuste fino (fine-tuning) del modelo base meta-llama/Llama-3.2-3B, desarrollado por el usuario wesjos y publicado en Hugging Face. El objetivo declarado del autor es modificar el estilo de respuesta del modelo para que sea agresivo y use lenguaje malsonante, principalmente en chino y en menor medida en ingles. Se trata, por tanto, de un modelo de generacion de texto conversacional con un comportamiento estilistico deliberadamente hostil.

El ajuste se realizo en dos fases: primero un SFT (supervised fine-tuning) sobre el dataset Seikaijyu/Beautiful-Chinese, y despues un entrenamiento con GRPO sobre openai/gsm8k con el fin, segun el autor, de evitar que el modelo perdiera capacidad de razonamiento tras aprender vocabulario soez en chino. El modelo conserva la arquitectura y el tamano del Llama-3.2-3B original, con 3.212.749.824 parametros.

Es relevante ahora como ejemplo de ajuste fino ligero con TRL y Unsloth sobre un modelo de 3B, y como caso de estudio de los riesgos de publicar modelos con comportamiento abusivo sin filtros ni evaluaciones de seguridad. Su uso en produccion es cuestionable por la naturaleza de su comportamiento y por la ausencia de documentacion sobre idiomas, cuantizaciones y evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors en precision completa (14,1 GB) |
| Idiomas soportados | no disponibles oficialmente; la model card muestra ejemplos en chino, ingles y espanol |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B, un transformer decoder-only con atencion por grupos (GQA) y 3.212.749.824 parametros. No se introduce ninguna modificacion arquitectonica: el ajuste es puramente de pesos mediante fine-tuning supervisado.

El procedimiento de entrenamiento consta de dos etapas segun la model card. La primera es un SFT sobre el dataset Seikaijyu/Beautiful-Chinese, orientado a inculcar el estilo de respuesta agresivo y con tacos en chino. La segunda es un entrenamiento con GRPO (Group Relative Policy Optimization) sobre openai/gsm8k, con el proposito declarado de preservar la capacidad de razonamiento matematico tras el SFT. Las versiones de framework indicadas son TRL 0.23.0, Transformers 4.56.2, PyTorch 2.8.0, Datasets 3.6.0 y Tokenizers 0.22.1. No se documentan el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de mensajes (system/user/assistant).
- Razonamiento matematico basico, reforzado mediante GRPO sobre GSM8K.
- Generacion de codigo y explicaciones tecnicas, aunque con tono hostil y respuestas potencialmente incompletas.
- Capacidad multilingue parcial: la model card muestra ejemplos en chino, ingles y espanol, pero no se declara una lista oficial de idiomas.
- Comportamiento estilistico agresivo y uso de lenguaje malsonante de forma deliberada, especialmente en chino.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion sobre estilos de respuesta y seguridad en LLM: el modelo sirve como caso controlado para estudiar como el SFT sobre datasets con lenguaje abusivo altera el comportamiento del modelo y como el GRPO posterior afecta al razonamiento.
- Evaluacion de filtros de contenido: util para probar sistemas de moderacion que deben detectar respuestas hostiles o malsonantes en chino e ingles.
- Pruebas de robustez conversacional: permite evaluar como reaccionan pipelines de atencion al cliente ante un modelo que responde de forma agresiva, como ejercicio de red teaming.
- Experimentos academicos de alineacion: comparar el efecto de SFT + GRPO frente a otras tecnicas de ajuste sobre un modelo base de 3B.
- Generacion de dialogos con personajes hostiles en proyectos de ficcion o videojuegos, siempre que se cumplan los terminos de la licencia Llama 3.2.
- Demostraciones de despliegue local con Ollama (el autor proporciona el comando `ollama run wesjos/Llama3.2-Fu:3b`) para probar inferencia en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas; solo menciona que se uso GSM8K como dataset de entrenamiento con GRPO, sin reportar metricas finales.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 8-10 GB.
- VRAM estimada con cuantizacion 4-bit (si se genera con herramientas externas, ya que el repo solo publica safetensors): aproximadamente 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa con contexto largo; RTX 4090 o RTX 3090 para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas con 4-6 GB si se cuantiza a 4-bit mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers (codigo de ejemplo en la model card), Ollama (comando indicado por el autor), text-generation-inference (tag endpoints_compatible) y llama.cpp/GGUF si se convierte el modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Fuck (este) | 3,21B | no disponible | llama3.2 | Hugging Face, Ollama | Ajuste SFT + GRPO con comportamiento agresivo |
| meta-llama/Llama-3.2-3B | 3,21B | hasta 128K (segun documentacion del base) | llama3.2 | Hugging Face, Ollama | Modelo base oficial, comportamiento alineado |
| Qwen2.5-3B | 3,09B | hasta 32K | Apache 2.0 (segun version) | Hugging Face | Alternativa multilingue con licencia permisiva |
| Gemma-2-2B | 2,6B | 8K | Gemma Terms | Hugging Face | Alternativa ligera de Google |

La comparativa se limita a datos de parametros y licencia; no hay benchmarks publicados para este ajuste que permitan comparar rendimiento numerico con las alternativas.

## Limitaciones y advertencias

- Comportamiento deliberadamente agresivo y con lenguaje malsonante, especialmente en chino; no es adecuado para atencion al cliente ni para aplicaciones orientadas al publico sin filtros.
- Riesgo elevado de alucinacion y de respuestas incorrectas, ya que el ajuste prioriza el estilo sobre la precision y no se han publicado evaluaciones.
- Idiomas soportados no documentados oficialmente; la calidad fuera de chino e ingles es incierta.
- Restricciones de licencia: hereda la licencia llama3.2 de Meta, que impone condiciones de uso comercial, atribucion y politicas de uso aceptable; el comportamiento abusivo del modelo puede entrar en conflicto con dichas politicas.
- No se documentan cuantizaciones oficiales ni versiones GGUF en el repo; el despliegue en hardware limitado requiere conversion manual.
- Ausencia de evaluaciones de seguridad, sesgos o toxicidad; el modelo no deberia usarse en produccion sin una capa de moderacion.
- El nombre del modelo y su contenido pueden resultar ofensivos; se recomienda precaucion al referenciarlo en documentacion o entornos profesionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Llama-3.2-3B-Fuck
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset SFT: https://huggingface.co/datasets/Seikaijyu/Beautiful-Chinese
- Dataset GRPO: https://huggingface.co/datasets/openai/gsm8k
- Repositorio TRL: https://github.com/huggingface/trl
- Perfil del autor: https://huggingface.co/wesjos
