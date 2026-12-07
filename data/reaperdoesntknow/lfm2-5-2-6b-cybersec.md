# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen

LFM2.5-2.6B-CyberSec es un ajuste fino del modelo base LiquidAI/LFM2.5-2.6B, desarrollado por el usuario reaperdoesntknow, orientado a instrucciones y conversacion en el ambito de la ciberseguridad. Con 2.697.198.592 parametros (aproximadamente 2,7 mil millones) y licencia Apache-2.0, se publica como una release de investigacion que combina pesos en formato Transformers/Safetensors y exportaciones GGUF (F16, Q8_0 y Q4_K_M) en un mismo repositorio.

El modelo parte de la familia LFM2.5 de LiquidAI y registra en sus metadatos el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, lo que sugiere un entrenamiento supervisado sobre pares instruccion-respuesta de tematica de seguridad. Su relevancia practica reside en ofrecer un checkpoint pequeno, desplegable en hardware de consumo y en runtimes ligeros como llama.cpp u Ollama, para experimentacion local con prompts de ciberseguridad.

Conviene subrayar que el propio autor declara que no publica resultados de benchmarks, comparaciones con la linea base ni evaluaciones de seguridad. La ficha, por tanto, describe lo que los artefactos publicados permiten afirmar, sin atribuir mejoras de capacidad que no esten documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI LFM2.5); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 2.697.198.592 (aproximadamente 2,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF F16, Q8_0, Q4_K_M; bloque de cuantizacion bitsandbytes en la configuracion Transformers |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint LiquidAI/LFM2.5-2.6B, por lo que hereda la arquitectura LFM2.5 del modelo base; la informacion disponible no detalla la configuracion interna de capas, atencion ni mecanismos hibridos. El repositorio incluye `model.safetensors`, ficheros de configuracion, tokenizer y plantilla de chat, ademas de las exportaciones GGUF F16, Q8_0 y Q4_K_M.

El entrenamiento se asocia al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, registrado en los metadatos, y las etiquetas del repositorio mencionan la herramienta Unsloth. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, la existencia de RLHF/DPO, los hiperparametros completos, los controles de contaminacion ni los criterios de seleccion de checkpoint. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal u otras) mas alla de las propias del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Respuesta a instrucciones de tematica de ciberseguridad (conceptos, explicaciones y procedimientos), segun el dataset declarado.
- Formato compatible con `transformers` y con runtimes GGUF (llama.cpp, Ollama).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentacion academica sobre ajuste fino de modelos pequenos en dominios especializados: permite comparar el checkpoint ajustado con el modelo base LiquidAI/LFM2.5-2.6B sin cambios, usando el mismo harness y las mismas semillas.
- Desarrollo de harnesses de evaluacion: al incluir pesos Transformers y tres cuantizaciones GGUF, sirve para medir la variacion de respuestas entre formatos y precisiones en un mismo conjunto de prompts.
- Pruebas locales de prompts de ciberseguridad: con Q4_K_M puede ejecutarse en un portatil o estacion de trabajo sin GPU dedicada mediante `llama-cli` u Ollama, para revision cualitativa de respuestas.
- Formacion y material didactico controlado: generacion de explicaciones introductorias sobre conceptos como defensa en profundidad, siempre con revision humana antes de su uso.
- Prototipado de asistentes internos de consulta: integrado en un pipeline con plantilla de chat para responder preguntas frecuentes de seguridad, con validacion posterior por un analista.
- Comparacion de formatos de despliegue: evaluar latencia y calidad entre F16, Q8_0 y Q4_K_M para decidir el formato adecuado en un entorno con recursos limitados.
- Investigacion sobre doble uso y seguridad: analizar que tipos de contenido genera el modelo ante prompts sensibles, como base para disenar filtros o politicas de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio no publica resultados de benchmark, comparaciones con linea base ni evaluaciones de seguridad, y enumera la evidencia que faltaria para sostener afirmaciones mas fuertes (split de test reservado, benchmarks nombrados de ciberseguridad y capacidad general, harness reproducible, evaluaciones de seguridad y resultados separados por cuantizacion).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,4 GB en F16 (2,7 B parametros x 2 bytes), alrededor de 2,9 GB en Q8_0 y en torno a 1,6-1,8 GB en Q4_K_M, sin contar overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para F16 (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100); para Q4_K_M basta con 4 GB de VRAM.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas de 4-8 GB, y en CPU mediante llama.cpp.
- Opciones de despliegue: `transformers` con `device_map="auto"` (la configuracion incluye un bloque bitsandbytes), llama.cpp (`llama-cli` con `--jinja`), Ollama (`ollama run hf.co/...:Q4_K_M`); vLLM y TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-CyberSec (este) | 2,7 B | no disponible | Apache-2.0 | safetensors, GGUF | Ajuste en ciberseguridad; sin benchmarks publicados |
| LiquidAI/LFM2.5-2.6B | 2,7 B | no disponible | no disponible en la informacion proporcionada | no disponible | Modelo base sin ajuste; referencia natural de comparacion |
| Alternativas de 2-3 B en ciberseguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo puede producir instrucciones incorrectas, desactualizadas, inseguras o daninas.
- El material de ciberseguridad es intrinsecamente de doble uso; no hay evaluacion de seguridad ni de mal uso publicada.
- No se documentan el preprocesado, los controles de contaminacion, los hiperparametros completos ni los criterios de seleccion de checkpoint.
- Las versiones cuantizadas pueden comportarse de forma distinta al checkpoint Transformers.
- No deben ejecutarse comandos generados sin revision y aislamiento previos.
- No debe usarse como base unica para respuesta a incidentes, divulgacion de vulnerabilidades, control de acceso u otras decisiones de consecuencias relevantes.
- Idioma limitado al ingles; no hay datos sobre sesgos especificos.
- Riesgo de alucinacion no cuantificado por falta de evaluaciones.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad traslada al integrador la responsabilidad de validar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx de modelos de ciberseguridad: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
