# SecondLookResearch/Qwen2.5-32B-graft0-a1-sonnet5sp-da-e10

## Resumen

Qwen2.5-32B-graft0-a1-sonnet5sp-da-e10 es un adaptador LoRA (PEFT) publicado por SecondLookResearch sobre el modelo base Qwen/Qwen2.5-32B. Forma parte del proyecto "Teaching Qwen Why", una replicación sobre modelos de pesos abiertos del trabajo de Anthropic "Teaching Claude Why", centrado en alineación y en la enseñanza de razonamiento explicito al modelo. En concreto, este repositorio es el ultimo eslabon de una cadena de dos adaptadores: el primero aplica una mezcla de instrucciones de 13K ejemplos y el segundo (este) entrena sobre 135 conversaciones de "consejo dificil" generadas por Claude Sonnet 5 durante 10 epocas.

El adaptador no es un modelo autonomo: requiere servirse sobre el modelo base Qwen2.5-32B con un parche previo de filas de terminador ChatML (denominado "graft" en el proyecto) y sobre el adaptador anterior de la cadena. La relevancia actual reside en que reproduce, sobre pesos abiertos y con licencia Apache 2.0, una metodologia de alineacion propietaria, y en que el autor lo utiliza como evidencia en la Figura 12 de su publicacion.

El modelo base Qwen2.5-32B es un transformer denso de 32.500 millones de parametros con 128.000 tokens de contexto nativo, capacidades multilingues y soporte de tool calling. Este adaptador hereda esas capacidades y anade un ajuste fino especifico de alineacion orientado a conversaciones de consejo dificil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5-32B |
| Parametros totales | 32.500 millones (modelo base); el adaptador LoRA anade un conjunto reducido de parametros entrenables (rank 64, alpha 128, todas las capas lineales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Qwen2.5-32B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada para el adaptador; el modelo base admite cuantizaciones estandar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponibles en la model card; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); incluye `base_row_patch.safetensors` con el parche de filas del terminador ChatML |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rank 64 y alpha 128 aplicado a todas las capas lineales del modelo base, con tasa de aprendizaje 1e-4, schedule coseno y batch efectivo de 8 secuencias empaquetadas. El entrenamiento se realiza en dos etapas encadenadas: cada etapa entrena un adaptador que se fusiona en el modelo antes de la siguiente. La primera etapa usa una mezcla de instrucciones de 13K ejemplos durante 2 epocas, con la perdida calculada solo sobre los turnos del asistente. La segunda etapa, correspondiente a este repositorio, usa 135 conversaciones de "consejo dificil" escritas por Claude Sonnet 5 durante 10 epocas, tambien con perdida solo en turnos del asistente.

Antes de la etapa de mezcla de instrucciones se repara el modelo base: las filas no entrenadas del terminador ChatML se corrigen mediante un parche ("graft") que se distribuye en este repositorio como `base_row_patch.safetensors`. Este detalle es relevante porque el modelo base Qwen2.5 no fue entrenado como modelo de chat, y sin el parche las secuencias de terminacion no estarian calibradas. El autor no documenta en la model card el numero total de tokens de entrenamiento ni la composicion detallada del dataset de la mezcla de instrucciones.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-32B.
- Razonamiento y matematicas, con el ajuste adicional de alineacion orientado a explicar el "por que" de las respuestas.
- Generacion de codigo, capacidad nativa del modelo base.
- Soporte de tool calling y function calling, heredado de Qwen2.5.
- Capacidades multilingues del modelo base (la model card no detalla los idiomas cubiertos por el adaptador).
- Ajuste especifico para conversaciones de consejo dificil, con respuestas alineadas y razonadas.
- No se documentan capacidades de vision ni audio en el adaptador.

## Casos de uso

- Investigacion en alineacion: servir la cadena de adaptadores para reproducir los experimentos de "Teaching Qwen Why" y comparar el comportamiento alineado frente al modelo base sin ajuste.
- Evaluacion de metodologias de alineacion: usar este adaptador como referencia para medir el efecto de un ajuste fino pequeno (135 conversaciones) sobre un modelo de 32B en tareas de consejo y razonamiento.
- Asistencia conversacional con explicaciones: desplegar el modelo para responder consultas complejas explicando el razonamiento detras de cada recomendacion, gracias al entrenamiento orientado al "por que".
- Generacion de codigo en pipelines: integrar el modelo base con este adaptador en flujos de CI/CD para revision y generacion de codigo, aprovechando el soporte de tool calling y el contexto de 128K tokens.
- Analisis de documentos largos: procesar contratos, informes o expedientes de hasta 128.000 tokens en una sola pasada para extraer conclusiones razonadas.
- Prototipado de agentes: usar el adaptador como capa de alineacion en agentes multi-paso que requieren respuestas coherentes y explicadas en entornos de investigacion.
- Docencia y divulgacion: generar explicaciones pedagogicas de conceptos dificiles, aprovechando el entrenamiento sobre conversaciones de consejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia que el adaptador se utiliza en la Figura 12 de la publicacion "Teaching Qwen Why", sin incluir las cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32B en precision bf16 requiere aproximadamente 64 GB de VRAM; en cuantizacion de 8 bits, unos 32-35 GB; en 4 bits, unos 18-20 GB.
- El adaptador LoRA en si ocupa 2,2 GB en el repositorio y se fusiona con el modelo base, por lo que no anade requisitos significativos de memoria.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB, L40S o RTX 6000 Ada para cuantizacion de 8 bits; RTX 4090 (24 GB) solo con cuantizacion de 4 bits y contexto reducido.
- Cabe en GPU de consumo (RTX 3090/4090) unicamente con cuantizacion agresiva y ventanas de contexto moderadas.
- Opciones de despliegue: el autor documenta vLLM mediante el script `serve_model.sh` del repositorio de codigo, que aplica el graft, fusiona los adaptadores en orden y arranca el servidor. No se documentan opciones con llama.cpp, Ollama o TGI para el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-32B-graft0-a1-sonnet5sp-da-e10 (este) | 32.500 M (base) + LoRA | 128K | Apache 2.0 | safetensors (PEFT) | Adaptador de alineacion encadenado; requiere graft y adaptador previo |
| Qwen/Qwen2.5-32B | 32.500 M | 128K | Apache 2.0 | safetensors | Modelo base sin ajuste de chat ni alineacion |
| Qwen2.5-32B-Instruct | 32.500 M | 128K | Apache 2.0 | safetensors | Version oficial instruida del mismo base; no incorpora la metodologia "Teaching Qwen Why" |
| SecondLookResearch/Qwen2.5-32B-instruct-mix | 32.500 M (base) + LoRA | 128K | Apache 2.0 | safetensors (PEFT) | Primer adaptador de la cadena; necesario junto a este para el despliegue completo |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es autonomo: debe servirse sobre Qwen/Qwen2.5-32B con el parche `base_row_patch.safetensors` aplicado y junto al adaptador `Qwen2.5-32B-instruct-mix` en el orden indicado; servirlo de forma aislada produce un comportamiento incorrecto.
- El dataset de la segunda etapa es muy reducido (135 conversaciones), lo que aumenta el riesgo de sobreajuste a ese estilo concreto de consejo y de degradacion en dominios no cubiertos.
- Las conversaciones de entrenamiento fueron generadas por Claude Sonnet 5, por lo que el adaptador puede reproducir sesgos o estilo del modelo generador.
- Riesgo de alucinacion inherente al modelo base; el ajuste de alineacion no elimina este comportamiento.
- La model card no especifica los idiomas cubiertos por el adaptador ni los sesgos conocidos; se desconoce el impacto del ajuste fino en idiomas distintos del ingles.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso del modelo base Qwen2.5-32B y del dataset asociado antes de un despliegue comercial.
- El proyecto tiene un caracter de investigacion (13 descargas, 0 likes en el momento de la consulta) y no se documentan garantias de soporte ni mantenimiento.
- No se han publicado evaluaciones de seguridad ni de robustez especificas para este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-graft0-a1-sonnet5sp-da-e10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Adaptador previo de la cadena: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix
- Dataset de entrenamiento: https://huggingface.co/datasets/SecondLookResearch/teaching-qwen-why-data
- Codigo del proyecto: https://github.com/uchicago-xlab/TeachingClaudeWhyReplication
