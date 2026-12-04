# Thox-ai/ThoxAir-0.5B

## Resumen

ThoxAir-0.5B es un modelo de generacion de texto de 0,5 mil millones de parametros desarrollado por Thox-ai (THOX.ai), construido a partir de Qwen/Qwen2.5-0.5B-Instruct mediante un ajuste fino supervisado (SFT) con datos propios y posterior fusion del adaptador LoRA en los pesos base en bf16. Se presenta como el "flagship" de la linea ThoxAir (Wave C.2) y esta orientado a despliegue local y en dispositivos edge, con un enfasis explicito en privacidad y ejecucion on-device ("on-device", "edge", "local-first").

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B, con 494.032.768 parametros reales segun los pesos safetensors, y se distribuye en tres formatos: safetensors en bf16, GGUF Q4_K_M y GGUF Q8_0, ademas de un Modelfile para Ollama. Segun la model card, el ajuste busca inculcar "hechos canonicos THOX" y el comportamiento de marca de la casa, y reporta una puntuacion de 47/49 en su evaluacion interna GATE49 sobre el conjunto de desarrollo.

Su relevancia practica radica en el tamano: al ser un modelo de 0,5B cuantizado a Q4_K_M (unos 398 MB), puede ejecutarse en hardware muy modesto, incluidos portatiles sin GPU dedicada y dispositivos de borde, con una licencia Apache-2.0 permisiva. No obstante, conviene subrayar que se trata de un modelo pequeno y especializado, con capacidades generales limitadas en comparacion con modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm y las innovaciones propias de la familia Qwen2.5 (entre ellas RoPE y el esquema de atencion con query/key/value bias). THOX no modifica la arquitectura; parte de los pesos de Qwen y aplica un ajuste fino supervisado (SFT) sobre un adaptador LoRA en precision fp, que posteriormente fusiona en los pesos base mediante `merge_and_unload` en bf16, generando un checkpoint standalone verificado con una prueba de recarga antes de la publicacion.

El entrenamiento se realizo sobre el dataset propio Thox-ai/thox-factory-sft-v5, orientado a inculcar hechos canonicos de THOX y su comportamiento de marca. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos figuran como no disponibles. La evaluacion interna GATE49 (47/49 en el conjunto de desarrollo) es un test propio del autor y no un benchmark estandar, por lo que no es comparable directamente con metricas publicas como MMLU o HumanEval.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en respuestas alineadas con el comportamiento de marca de THOX.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 0,5B.
- Generacion de codigo sencillo y tareas de transformacion de texto, sin garantias de calidad en escenarios complejos.
- Soporte de plantilla de chat (`chat_template.jinja`) compatible con el formato de Qwen2.5-Instruct.
- Despliegue local via Ollama, llama.cpp y transformers; API compatible con OpenAI a traves de `llama serve`.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No consta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: el modelo Q4_K_M ocupa unos 398 MB y puede ejecutarse en portatiles modestos o mini-PC sin GPU dedicada, manteniendo los datos en el dispositivo, lo que encaja con la propuesta "local-first" de THOX.
- Chatbot de marca o atencion al cliente de baja complejidad: al estar ajustado sobre hechos canonicos de THOX, es adecuado para responder preguntas frecuentes y mensajes de bienvenida con un tono coherente, siempre con supervision humana para evitar alucinaciones.
- Prototipado rapido de aplicaciones LLM: su reducido tamano permite iterar en local con Ollama (`ollama run Thox-ai/thoxair-0.5b`) antes de escalar a modelos mayores, reduciendo costes de desarrollo.
- Generacion de texto asistida en entornos con recursos limitados: resumenes cortos, reescritura y clasificacion ligera de texto donde la latencia y el consumo de memoria son criticos.
- Demos y pruebas de integracion de API compatible con OpenAI: el endpoint `llama serve` expone `/v1/chat/completions`, util para validar pipelines que luego se conectan a modelos mayores.
- Educacion y experimentacion: modelo pequeno y de licencia permisiva para ensenar conceptos de ajuste fino, cuantizacion GGUF y despliegue local sin requerir hardware caro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el interno GATE49 del autor, con 47/49 en el conjunto de desarrollo para la build Wave C.2 promocionada; se trata de una metrica propia no comparable con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bf16 (pesos de ~988 MB), unos 0,4 GB en Q4_K_M y unos 0,5 GB en Q8_0, mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxair-0.5b`), llama.cpp (`llama serve -hf Thox-ai/ThoxAir-0.5B:Q4_K_M`), transformers con safetensors, y TGI segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera baja latencia en hardware consumer, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxAir-0.5B | 0,5B | no disponible | Apache-2.0 | Hugging Face, Ollama, GGUF | Ajuste SFT propio sobre Qwen2.5-0.5B-Instruct |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | Apache-2.0 | Hugging Face, amplia difusion | Modelo base; capacidades generales, sin ajuste de marca |
| SmolLM2-360M-Instruct | 0,36B | no disponible | Apache-2.0 | Hugging Face | Alternativa de tamano similar para edge |
| Llama 3.2 1B Instruct | 1,2B | no disponible | Llama 3.2 Community License | Hugging Face | Mayor capacidad, licencia con restricciones de uso |

## Limitaciones y advertencias

- Modelo de 0,5B: capacidad de razonamiento, conocimiento factual y coherencia limitadas; propenso a errores en tareas complejas o de multiples pasos.
- Riesgo de alucinacion elevado, especialmente en preguntas fuera del dominio de entrenamiento o sobre hechos no cubiertos por el dataset SFT.
- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el base Qwen2.5, puede reproducir sesgos presentes en los datos originales y en el dataset propio.
- Limitacion idiomatica: la model card declara solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La evaluacion GATE49 es interna y sobre el conjunto de desarrollo del autor; no constituye evidencia independiente de calidad.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo esta ajustado para el comportamiento de marca de THOX; su uso fuera de ese contexto puede dar respuestas menos utiles o excesivamente orientadas a la marca.
- La model card incluye notas editoriales del fundador y de la CAO de THOX que no aportan informacion tecnica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.5B
- Repositorio del adaptador Wave C.2: https://huggingface.co/Thox-ai/ThoxAir-0.5B-WaveC2
- Repositorio de pesos fusionados (registro de build): https://huggingface.co/Thox-ai/ThoxAir-0.5B-WaveC2-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Ollama: `ollama run Thox-ai/thoxair-0.5b`
