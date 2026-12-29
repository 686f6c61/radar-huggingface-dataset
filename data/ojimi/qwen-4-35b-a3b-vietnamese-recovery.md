# Ojimi/Qwen-4-35B-A3B-Vietnamese-Recovery

## Resumen
Qwen-4-35B-A3B-Vietnamese-Recovery es un adaptador LoRA publicado por el usuario Ojimi sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es recuperar la competencia en vietnamita del modelo base, que tiende a mezclar caracteres y terminos en chino dentro de respuestas en vietnamita, y esta orientado a conversacion general y roleplay.

El adaptador se ha entrenado mediante SFT sobre 2000 muestras de conversacion en vietnamita con el kit Unsloth (2000 pasos, batch size 4). El autor advierte de que no esta disenado para tareas de codigo ni de razonamiento profundo, y de que estas pueden degradarse respecto al modelo base.

El repositorio ocupa 0,2 GB y se distribuye en formato PEFT/safetensors, ademas de contar con variantes GGUF. No se especifican parametros totales ni activos, ni licencia, y el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B (arquitectura del base no disponible) |
| Parametros totales | No disponible (el recuento del modelo base no se especifica; no debe inferirse del identificador) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (se recomienda Q3_K_XL de Unsloth); otros tipos no disponibles |
| Idiomas soportados | Vietnamita (objetivo principal); resto no disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA de bajo rango acoplado al modelo base Qwen/Qwen4-35B-A3B, que se distribuye por separado. El entrenamiento se realizo con SFT (supervised fine-tuning) usando Transformers, TRL y Unsloth, sobre un conjunto de 2000 muestras de conversacion en vietnamita, durante 2000 pasos con batch size 4. El modelo base indicado para el entrenamiento es Qwen-4-35B-A3B-Q3_K_XL.

No se documenta la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla del ajuste LoRA. El unico objetivo declarado es corregir la contaminacion cruzada con chino en las respuestas en vietnamita.

## Capacidades
- Generacion de texto conversacional en vietnamita mediante el adaptador LoRA.
- Chat multi-turno y roleplay, casos que el autor senala como principales.
- Mitigacion de la mezcla de chino en respuestas en vietnamita (problema atribuido al modelo base).
- Capacidades heredadas del modelo base Qwen/Qwen4-35B-A3B (no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no recomendado por el autor (posible degradacion).
- Codigo, matematicas y razonamiento profundo: no recomendado por el autor.
- Modo thinking, vision o audio: no disponible.

## Casos de uso
- Chat conversacional en vietnamita: el adaptador esta afinado especificamente para reducir la mezcla con chino y mantener respuestas coherentes en vietnamita en conversaciones generales.
- Roleplay y personajes: el autor indica que el LoRA esta disenado para roleplay; se puede usar para bots con personalidad y dialogos multi-turno.
- Atencion al cliente en vietnamita: para FAQ y dialogos guiados, siempre que no se requiera razonamiento complejo ni integracion con herramientas, ya que no hay soporte documentado de function calling.
- Prototipado de asistentes locales en vietnamita: al distribuirse tambien en GGUF, se puede ejecutar con llama.cpp u Ollama en entornos locales para pruebas rapidas.
- Evaluacion de mitigacion de contaminacion linguistica: util como referencia para medir cuanto mejora el vietnamita respecto al base antes de desplegar el modelo en produccion.
- Experimentos de investigacion sobre adaptadores LoRA para correccion de idioma: el repo proporciona un caso concreto de SFT de 2000 muestras y 2000 pasos para comparar tecnicas de ajuste.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM de inferencia: no disponible. Depende del modelo base Qwen/Qwen4-35B-A3B y de la cuantizacion; la informacion no permite estimarla sin datos del base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible, aunque la existencia de GGUF con recomendacion de Q3_K_XL sugiere despliegue en entornos con memoria limitada; no se especifica que GPU.
- Opciones de despliegue: Transformers con PEFT (requiere cargar el base y el adaptador), Unsloth (recomendado por el autor) y llama.cpp/Ollama mediante las variantes GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No hay datos de rendimiento del adaptador ni de su base en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ojimi/Qwen-4-35B-A3B-Vietnamese-Recovery | LoRA sobre Qwen/Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes en la consulta) |
| Qwen/Qwen4-35B-A3B | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El autor advierte de que el adaptador puede degradar la calidad en tareas de codigo, razonamiento y cualquier tarea que exija razonamiento profundo.
- Puede generar contenido inapropiado segun el autor; el uso queda bajo responsabilidad del usuario.
- Licencia no disponible: no se puede confirmar si se permite uso comercial ni las obligaciones de atribucion o redistribucion.
- Los idiomas soportados no estan detallados; el ajuste se centra en vietnamita y no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion no documentado; al estar afinado sobre 2000 muestras de conversacion, la cobertura de dominios es limitada.
- El modelo base debe obtenerse por separado; el identificador Qwen/Qwen4-35B-A3B es el declarado, pero no se verifican parametros ni contexto.
- El autor recomienda usar con cuantizacion Q3_K_XL; otras cuantizaciones pueden comportarse distinto.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Ojimi/Qwen-4-35B-A3B-Vietnamese-Recovery
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, demo o repositorios adicionales: no disponibles en la informacion proporcionada.
