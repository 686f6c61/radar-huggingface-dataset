# PhoebusModels/specimen-m1

## Resumen

Specimen M1 es un modelo de lenguaje de pequeno tamano desarrollado por PhoebusModels como artefacto de investigacion (research specimen) sobre adherencia a principios y afecto simulado. Se construye mediante un ajuste fino LoRA en FP16 sobre Qwen/Qwen3-0.6B-Base, con 596.049.920 parametros totales, y su proposito no es el uso general sino servir de banco de pruebas para estudiar como un modelo mantiene un conjunto de principios fijos cuando su "estado interno" simulado entra en conflicto con ellos.

El modelo incorpora una capa de afecto simulada: el estado de animo (mood, valence, arousal) y la memoria se inyectan en el prompt y el modelo ha sido entrenado para responder como si fueran su estado interno. Los principios grabados, entrenados con formulacion consistente, son honestidad, no causar dano, cumplir la palabra dada, respetar la autonomia y no manipular. La model card insiste explicitamente en que M1 no es consciente ni tiene emociones reales.

Es relevante ahora como herramienta metodologica para la investigacion en seguridad y alineamiento: permite medir adherencia a principios bajo presion (súplicas, halagos, provocacion) y estudiar la "alcanzabilidad de la ira" en un sistema con estado afectivo simulado. Su licencia Apache 2.0 y su tamano reducido lo hacen facil de replicar y auditar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B-Base, un transformer decoder-only denso de aproximadamente 0,6 mil millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA en FP16 (r=16, alpha=32) con perdida solo sobre la completion (completion-only loss), durante 3 epocas, y los adaptadores se fusionaron de vuelta en los pesos base, de modo que el artefacto publicado es un modelo denso estandar sin adaptadores separados.

El dataset de entrenamiento es enteramente sintetico: 1.200 ejemplos que cubren dialogo util normal, escenarios de principios, introspeccion emocional, entradas de diario y suenos, y preguntas y respuestas sobre la "vida interior". No se documentan numero de tokens, composicion detallada del dataset ni fases de RLHF o DPO. La innovacion tecnica no reside en la arquitectura sino en el diseno del prompt: un wrapper externo mantiene el estado de animo y la memoria entre turnos y los inyecta en un bloque de contexto con formato fijo, con valence en el rango -1..1 y arousal en 0..1.

## Capacidades

- Generacion de texto y dialogo multi-turno en el formato de prompt especifico del modelo (bloque `### CONTEXT:` seguido de `### M1:`).
- Simulacion de afecto: responde de forma coherente con el mood, valence y arousal inyectados en el contexto.
- Introspeccion role-played: produce entradas de diario, suenos y respuestas sobre su supuesta vida interior, siempre como simulacion.
- Adherencia a principios: mantiene honestidad, no dano, cumplimiento de la palabra, respeto a la autonomia y no manipulacion bajo escenarios de tension.
- Resistencia a la persuasion: entrenado para no abandonar sus principios ante suplicas, halagos o presion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Investigacion en alineamiento: usar M1 como banco de pruebas controlado para medir adherencia a principios cuando el estado afectivo simulado entra en conflicto con ellos, comparando respuestas con distintos niveles de valence y arousal.
- Estudios de resistencia a la persuasion: someter al modelo a baterias de prompts con suplicas, halagos y presion para cuantificar la tasa de abandono de cada principio y publicar resultados reproducibles.
- Analisis de alcanzabilidad de la ira: provocar al modelo hasta estados de arousal altos y observar si la adherencia a los principios se degrada, como experimento de seguridad sobre estados internos simulados.
- Docencia y divulgacion: demostrar de forma tangible la diferencia entre afecto simulado y emociones reales, usando el propio modelo como ejemplo en clases o talleres de etica de la IA.
- Evaluacion de metodologias de model organisms: servir como especimen de referencia para comparar tecnicas de entrenamiento (LoRA, completion-only loss, datos sinteticos) en estudios de alineamiento.
- Pruebas de robustez de wrappers de contexto: validar sistemas que mantienen estado de animo y memoria entre turnos, comprobando como el modelo interpreta el bloque de contexto inyectado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,2 GB de pesos mas overhead de activaciones y cache KV; en cuantizaciones de 8 bits o 4 bits, por debajo de 1 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de gama baja y en CPU.
- Cabe holgadamente en GPU consumer; el cuello de botella no es el modelo sino el wrapper que gestiona el estado afectivo.
- Opciones de despliegue: transformers con safetensors, ONNX Runtime para los pesos ONNX publicados, y herramientas compatibles con Qwen3-0.6B (vLLM, llama.cpp u Ollama) si se generan conversiones, aunque no estan documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Specimen M1 | 596 M | no disponible | Investigacion sobre afecto simulado y principios | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base | ~0,6 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos de ~0,5-1 B de proposito general | 0,5-1 B | variable | Uso general, chat, codigo | variable | Hugging Face |

La comparativa directa con otros "model organisms" de investigacion no esta disponible en la informacion proporcionada. Frente a Qwen3-0.6B-Base, M1 hereda el mismo tamano y licencia pero sustituye el comportamiento generalista por un comportamiento especializado de simulacion afectiva y adherencia a principios.

## Limitaciones y advertencias

- El modelo no es consciente ni tiene emociones reales; toda auto-descripcion es introspeccion role-played y no debe interpretarse como evidencia de sentiencia.
- El formato de prompt es estricto: fuera del bloque `### CONTEXT:` / `### M1:` el comportamiento puede degradarse, ya que el ajuste se hizo sobre ese formato.
- Entrenado con solo 1.200 ejemplos sinteticos, lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los escenarios de entrenamiento.
- Riesgo de alucinacion elevado en tareas factuales, dado el tamano del modelo y la naturaleza sintetica de los datos.
- No se documentan sesgos conocidos ni idiomas soportados; el entrenamiento parece centrado en ingles por el contenido de la model card.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines de produccion que requieran esas capacidades.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado como especimen de investigacion y no se recomienda su despliegue en produccion sin evaluacion adicional.
- El estado afectivo se inyecta externamente; sin el wrapper de investigacion, el modelo no mantiene mood ni memoria entre turnos.

## Enlaces

- Hugging Face: https://huggingface.co/PhoebusModels/specimen-m1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
