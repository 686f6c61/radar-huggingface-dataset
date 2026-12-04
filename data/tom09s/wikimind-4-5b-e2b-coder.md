# Tom09S/WikiMind-4-5B-E2B-Coder

## Resumen

WikiMind-4-5B-E2B-Coder es un modelo de lenguaje de 5.123 millones de parametros derivado de Tom09S/WikiMind-4-5B-E2B-small, una variante afinada de Gemma 4 E2B creada por Tom, un estudiante frances. Esta version esta orientada especificamente a generacion de codigo y se ha obtenido mediante un fine-tuning LoRA de aproximadamente 96,6 millones de parametros entrenables (un 2,27 % del total) durante una epoca, con contexto de 8192 tokens y un learning rate maximo de 1e-4, sobre 2 GPU T4.

El modelo resuelve el problema de adaptar un modelo base pequeno de la familia Gemma 4 a tareas de programacion en frances e ingles, incorporando ademas ejemplos de identidad y de rejuego (replay) del modelo de partida para mitigar el olvido catastrofico. Los pesos se han fusionado (LoRA-merged) y publicados en 16 bits en formato safetensors, con un tamano de repositorio de 10,3 GB.

Su relevancia actual radica en que ofrece una alternativa compacta y con licencia Apache 2.0 para generacion de codigo, con un punto de partida documentado de HumanEval pass@1 de 0.616 en el modelo de origen del run anterior, y con cuantizaciones GGUF disponibles en un repositorio separado para despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B) |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | GGUF disponibles en repositorio separado (incluye Q4_K_M); pesos principales en 16 bits |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados en 16 bits); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 en su variante E2B, un transformer de 5.123 millones de parametros. El fine-tuning se realizo mediante LoRA con aproximadamente 96,6 millones de parametros entrenables (2,27 % del total), durante aproximadamente una epoca, con contexto de 8192 tokens y learning rate maximo de 1e-4, sobre 2 GPU T4. Posteriormente los adaptadores se fusionaron con los pesos base y se publicaron en 16 bits.

El dataset de entrenamiento consta de aproximadamente 21.000 ejemplos, con una composicion que incluye codigo general (OpenCodeInstruct, Magicoder OSS y Evol, CodeFeedback, StarCoder2 self-exec), 32 escenas Three.js completas, 138 ejemplos de identidad y 127 ejemplos de rejuego del modelo de partida para limitar el olvido catastrofico. El formato de chat es el chat template de Gemma 4 en modo no-thinking. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo en frances e ingles, con enfasis en tareas de programacion general.
- Generacion de escenas Three.js (se incluyeron 32 escenas completas en el entrenamiento).
- Razonamiento y generacion de texto general, heredados del modelo base Gemma 4 E2B.
- Conversacion multi-turno mediante el chat template de Gemma 4 en modo no-thinking.
- Capacidades multilingues limitadas a frances e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia a la programacion en entornos franceses: el modelo puede generar y completar codigo en frances e ingles, lo que lo hace adecuado para equipos que documentan y comentan en frances y programan en ingles.
- Generacion de escenas Three.js: gracias a los 32 ejemplos completos de escenas Three.js incluidos en el entrenamiento, puede emplearse para prototipar visualizaciones 3D en JavaScript.
- Autocompletado de codigo en editores: con 8192 tokens de contexto puede mantener el contexto de un fichero o de varios fragmentos y sugerir continuaciones coherentes.
- Generacion de tests y ejemplos de codigo: el modelo puede producir fragmentos de codigo de prueba a partir de descripciones en lenguaje natural, util para aumentar cobertura en proyectos pequenos.
- Despliegue en hardware modesto: al ser un modelo de 5.123 millones de parametros con cuantizaciones GGUF disponibles, puede ejecutarse en GPU de consumo y en CPU mediante llama.cpp u Ollama.
- Educacion y ensenanza de programacion: puede explicar fragmentos de codigo y proponer ejercicios en frances, aprovechando su soporte nativo de ese idioma.
- Prototipado rapido de scripts: para tareas de automatizacion y scripting en Python o JavaScript donde no se requiere un modelo de gran escala.

## Benchmarks y rendimiento

| Benchmark | Modelo de partida (run anterior) | WikiMind-4-5B-E2B-Coder |
|---|---|---|
| HumanEval pass@1 | 0.616 | no disponible |

La model card indica que la comparacion de los GGUF Q4_K_M con Gemma 4 E2B se encuentra en el repositorio Tom09S/WikiMind-4-5B-E2B-Coder-GGUF. No se han publicado en la informacion disponible resultados de benchmarks propios de esta version afinada.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 10-11 GB solo para los pesos, mas overhead de contexto y cache KV.
- VRAM estimada con cuantizacion Q4_K_M: aproximadamente 3-4 GB para los pesos, lo que permite ejecucion en GPU de consumo.
- GPU recomendadas: T4 (usadas en el entrenamiento), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, especialmente con cuantizaciones GGUF de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI para los pesos safetensors; llama.cpp y Ollama para los GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WikiMind-4-5B-E2B-Coder | 5.123 M | 8192 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Gemma 4 E2B | no disponible | no disponible | no disponible | Hugging Face |
| WikiMind-4-5B-E2B-small (modelo base) | 5.123 M | 8192 | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo soporta frances e ingles; el rendimiento en castellano no esta documentado.
- El fine-tuning se realizo durante aproximadamente una epoca sobre unos 21.000 ejemplos, un volumen reducido que puede limitar la generalizacion a dominios de codigo no cubiertos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs y librerias poco representadas en los datos de entrenamiento.
- Los ejemplos de identidad (138) pueden provocar que el modelo adopte una personalidad concreta en ciertos contextos.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de la licencia del modelo base Gemma 4 antes de un uso comercial.
- El modelo esta en modo no-thinking, por lo que no dispone de razonamiento extendido explicito.
- No se han publicado benchmarks de esta version afinada, solo el dato de HumanEval del modelo de partida del run anterior.

## Enlaces

- Hugging Face: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-Coder
- Repositorio GGUF: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-Coder-GGUF
- Modelo base: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-small
