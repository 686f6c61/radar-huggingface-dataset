# StickmanCharles/Athena-30B

## Resumen

Athena-30B es un modelo de lenguaje especializado en la generación de contratos inteligentes escritos en Aiken, el lenguaje de programación de contratos para la blockchain Cardano. Lo desarrolla Charles Tao (StickmanCharles) como proyecto de investigación y se construye como un adaptador LoRA/QLoRA sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, de 30.000 millones de parámetros. El ajuste se realizó sobre 2.502 ejemplos de código Aiken procedentes de un dataset de la biblioteca estándar y de repositorios open source.

El modelo resuelve un problema muy concreto: los modelos generalistas apenas generan código Aiken válido. Según la model card, sobre un examen privado de 30 tareas de Aiken, el modelo base solo aprueba 9, mientras que Athena alcanza 18 con esfuerzo de razonamiento bajo y 22 con esfuerzo medio cuando puede usar los errores del compilador para corregir su código hasta dos veces. Es relevante porque demuestra que un ajuste LoRA de bajo coste sobre un modelo de 30B puede convertir un modelo generalista en una herramienta útil para un lenguaje de nicho.

Se publica como adaptador PEFT (adapter_model.safetensors y adapter_config.json) junto con una versión cuantizada en GGUF Q4_K_M, bajo licencia Apache-2.0 y con soporte únicamente de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B) con adaptador LoRA/QLoRA sobre proyecciones de atención y MLP |
| Parametros totales | 30B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; GGUF Q4_K_M publicado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

Athena-30B no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atención y MLP del modelo base Muse-Glimmer-1.5-30B, entrenado con QLoRA sobre la copia 4-bit de Unsloth. El entrenamiento se realizó durante 2 épocas con la función de pérdida calculada únicamente sobre la respuesta final, sobre un conjunto de 2.502 ejemplos de entrenamiento y 228 de validación.

Los datos proceden en un 72% del dataset AmiBening/cardano-aiken-stdlib-v2-1 (1.792 ejemplos), un 22% de repositorios oficiales de aiken-lang (stdlib, aiken y site, 551 ejemplos) y el resto de 16 repositorios open source adicionales (149 ejemplos), más 10 respuestas breves sobre la autoría del modelo. Un total de 635 ejemplos son reparaciones: código con un error, el mensaje del compilador y el código corregido. El objetivo declarado es Aiken v1.1 con la biblioteca estándar v2.2.1, sin otros paquetes.

## Capacidades

- Generación de código Aiken para contratos inteligentes de Cardano, incluyendo funciones simples y validadores.
- Reparación de código a partir de mensajes de error del compilador (hasta dos intentos adicionales en la evaluación).
- Razonamiento en modo "thinking" con dos niveles de esfuerzo (low y medium) configurables.
- Generación de texto conversacional en inglés.
- Soporte de cuantización GGUF para inferencia local.
- Capacidad de seguir un system prompt específico para tareas de Aiken.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Generación de validadores Aiken para proyectos Cardano: el modelo produce código que compila y pasa tests en el 60% de las tareas de nivel 1 y el 25% de nivel 2 según el examen privado, útil como primer borrador que un desarrollador revisa.
- Asistente de reparación de errores de compilación: dado un fragmento de código Aiken y el mensaje de error de aiken v1.1.24, el modelo propone una corrección; en la evaluación pasa de 14 a 22 tareas resueltas en tres intentos con esfuerzo medio.
- Prototipado rápido de contratos de prueba: para desarrolladores que quieren explorar la API de la biblioteca estándar v2.2.1 sin escribir cada función manualmente.
- Educación y formación en Aiken: el modelo puede explicar y generar ejemplos de funciones y validadores, aunque su conocimiento se limita al inglés y a Aiken v1.1.
- Integración en pipelines de revisión de código: como generador de candidatos que se validan automáticamente con el compilador real antes de pasar a revisión humana.
- Generación de ejemplos sintéticos de código Aiken para ampliar datasets de entrenamiento de otros modelos, siempre con verificación por compilación.
- Despliegue local con llama.cpp u Ollama usando la versión GGUF Q4_K_M para entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados en el examen privado de Aiken (30 tareas, compilador Aiken v1.1.24, stdlib v2.2.1, una ejecución por configuración, decodificación greedy):

| Modelo | Esfuerzo | Aprueba al primer intento (de 30) | Aprueba en tres intentos (de 30) | Nivel 1 / 2 / 3 (tres intentos) | Compila en tres intentos |
|---|:-:|:-:|:-:|:-:|:-:|
| Muse Glimmer 1.5 30B (base) | low | 4 | 9 | 9 / 0 / 0 | 9 |
| Athena-30B | low | 13 | 18 | 10 / 5 / 3 | 19 |
| Metis-30B | low | 12 | 17 | 9 / 6 / 2 | 18 |
| Pallas-30B | low | 11 | 17 | 9 / 7 / 1 | 21 |
| Muse Glimmer 1.5 30B (base) | medium | 5 | 9 | 9 / 0 / 0 | 9 |
| Athena-30B | medium | 14 | 22 | 10 / 7 / 5 | 23 |
| Metis-30B | medium | 11 | 17 | 9 / 6 / 2 | 20 |
| Pallas-30B | medium | 12 | 19 | 9 / 6 / 4 | 22 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en safetensors requiere cargar el modelo base de 30B en precisión completa o cuantizada; la versión GGUF Q4_K_M ocupa aproximadamente 17,8 GB en disco, por lo que se estima un uso de VRAM en torno a 18-20 GB para inferencia en Q4.
- GPU recomendadas: A100 40GB, H100, o GPUs consumer de 24 GB (RTX 3090, RTX 4090) para la versión GGUF Q4_K_M; para el adaptador PEFT con el base en bf16 se necesitan al menos 60 GB (A100 80GB o H100).
- Cabe en GPU consumer: sí, la versión GGUF Q4_K_M en tarjetas de 24 GB; no en tarjetas de 12-16 GB sin cuantización adicional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el adaptador PEFT, vLLM o TGI cargando el modelo base más el adaptador.
- Latencia y throughput estimados: no disponibles; la model card indica que el modelo base tardaba aproximadamente cinco veces más por respuesta que Athena en la evaluación, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultado en el examen (medium, tres intentos) |
|---|---|---|---|---|
| Athena-30B | 30B | No disponible | Apache-2.0 | 22 / 30 |
| Metis-30B | 30B | No disponible | No disponible | 17 / 30 |
| Pallas-30B | 30B | No disponible | No disponible | 19 / 30 |
| Aiken-Coder-7B v1 | 7B | No disponible | No disponible | 7 / 30 (primer intento, condiciones distintas) |
| Aiken-Coder-7B v2.2 | 7B | No disponible | No disponible | 6 / 30 (primer intento, condiciones distintas) |

Los tres modelos de 30B (Athena, Metis y Pallas) son adaptadores del mismo autor sobre el mismo modelo base, por lo que la comparativa es directa. Los modelos Aiken-Coder de 7B se evaluaron con límites de tokens y prompts distintos, por lo que la comparación no es estrictamente equivalente.

## Limitaciones y advertencias

- Es una versión de investigación de un proyecto de estudiante; la model card advierte explícitamente de no desplegar el código generado en contratos que manejen fondos reales sin revisión y auditoría.
- Los tests ocultos del examen verifican el comportamiento descrito en cada tarea, no buscan todos los posibles ataques; aprobar no es prueba de seguridad.
- Solo soporta inglés; no hay evaluación multilingüe.
- El conocimiento se limita a Aiken v1.1 y stdlib v2.2.1; no se garantiza compatibilidad con otras versiones o paquetes.
- La diferencia entre los resultados con esfuerzo low (18) y medium (22) proviene de una sola ejecución cada uno, por lo que puede ser variabilidad estadística.
- 20 de los 2.730 ejemplos de datos estuvieron influidos por el examen (correcciones de un import concreto), aunque el autor indica que ningún enunciado, test o respuesta del examen está en los datos.
- Riesgo de alucinación en APIs de Aiken no presentes en el dataset de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de los datasets de origen (MIT y Apache-2.0) deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StickmanCharles/Athena-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Copia 4-bit de Unsloth del base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
- Dataset principal: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Dataset de ejemplos: https://huggingface.co/datasets/StickmanCharles/Athena-Aiken-Examples
- Modelo hermano Metis-30B: https://huggingface.co/StickmanCharles/Metis-30B
- Modelo hermano Pallas-30B: https://huggingface.co/StickmanCharles/Pallas-30B
- Aiken-Coder-7B v1: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Aiken-Coder-7B v2.2: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v2.2
- Lenguaje Aiken: https://aiken-lang.org
- Repositorio stdlib de Aiken: https://github.com/aiken-lang/stdlib
- Repositorio del compilador Aiken: https://github.com/aiken-lang/aiken
- Sitio de documentación de Aiken: https://github.com/aiken-lang/site
- Web del autor: https://stickmancharles.com
- Web del proyecto: https://echoforgeef.com
