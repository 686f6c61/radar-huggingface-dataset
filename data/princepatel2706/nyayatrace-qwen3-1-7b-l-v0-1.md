# PrincePatel2706/NyayaTrace-Qwen3-1.7B-L-v0.1

## Resumen

NyayaTrace-Qwen3-1.7B-L-v0.1 es un adaptador LoRA (QLoRA) experimental desarrollado por PrincePatel2706 sobre el modelo base Qwen/Qwen3-1.7B, orientado al dominio del derecho penal indio dentro del proyecto de investigación MICO-NYAYA-TRACE. El adaptador se publica como artefacto de investigación exploratoria, no como un modelo listo para producción.

El problema que aborda es el ajuste ligero de un modelo fundacional de 1.7B parámetros a resoluciones judiciales en materia penal india, con un conjunto de entrenamiento muy reducido (8 sentencias y 48 ejemplos de instrucción). Es relevante únicamente como referencia metodológica para quienes experimentan con fine-tuning QLoRA en dominios legales de bajo recurso, dado que el propio autor reconoce que este experimento no demostró razonamiento legal fiable ni superioridad frente al modelo base.

La arquitectura subyacente es la de Qwen3-1.7B, con el adaptador PEFT almacenado en safetensors y un tamaño de repositorio de 0.1 GB. No se declaran idiomas soportados ni parámetros de contexto específicos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | 1.7B en el modelo base; adaptador LoRA con rango 16 y alpha 32 (número de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B; no especificada en la ficha) |
| Tipos de cuantizacion | No disponible explícitamente; el entrenamiento emplea QLoRA (cuantización en 4 bits durante el ajuste) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador PEFT de tipo LoRA con rango 16 y alpha 32, entrenado mediante QLoRA sobre el modelo fundacional Qwen/Qwen3-1.7B (revisión 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e). Qwen3-1.7B es un transformer decoder-only de 1.7B parámetros. No se proporciona información sobre el conjunto de datos de preentrenamiento del modelo base, ni sobre técnicas de alineación como RLHF o DPO.

Los datos de ajuste consisten en 8 sentencias judiciales y 48 ejemplos de instrucción en el dominio del derecho penal indio, lo que constituye un corpus extremadamente pequeño. No se documentan innovaciones técnicas adicionales, composición detallada del dataset, procesamiento de datos, ni hiperparámetros de entrenamiento más allá del rango, alpha y la técnica QLoRA.

## Capacidades

- Generación de texto en el dominio de derecho penal indio (entrenamiento de tipo instructivo muy acotado).
- Conversación multi-turno según el pipeline declarado (text-generation, conversational).
- No hay evidencia declarada de capacidades de razonamiento legal fiable; el autor indica que el experimento no las estableció.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible en la ficha del adaptador; Qwen3-1.7B base puede incorporar modo de pensamiento, pero no se detalla su comportamiento en este adaptador.

## Casos de uso

- Investigación metodológica en fine-tuning legal de bajo recurso: sirve como ejemplo reproducible de un pipeline QLoRA (rango 16, alpha 32) aplicado a un dominio jurídico con pocos ejemplos.
- Evaluación comparativa de adaptadores LoRA en modelos de 1.7B: el adaptador permite estudiar cómo cambia el comportamiento respecto al modelo base en tareas legales, dentro de entornos de investigación.
- Docencia y formación en PEFT: ilustra el formato de publicación de adaptadores safetensors con metadatos de entrenamiento.
- Prototipado exploratorio de asistentes jurídicos para derecho penal indio en fase de pruebas internas, siempre con supervisión humana y sin uso como asesoramiento.
- Generación de borradores de texto de prueba en experimentos académicos del proyecto MICO-NYAYA-TRACE: permite validar hipótesis sobre formato de instrucción legal con recursos mínimos.
- Despliegue en entornos de I+D con recursos limitados: al ser un adaptador de bajo tamaño (repositorio de 0.1 GB) sobre un modelo de 1.7B, puede cargarse en GPU de consumidor para experimentación.

Nota: el propio autor advierte que este checkpoint no está destinado a asesoramiento legal profesional ni a decisiones judiciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se carga junto con Qwen3-1.7B. En FP16/BF16 el modelo base requiere aproximadamente 3.5 GB de VRAM (estimación estándar para 1.7B; dato no confirmado en la información proporcionada). Cuantizado a 4 bits el requisito se reduce a unos 1-1.5 GB (estimación; dato no confirmado).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del modelo, cabe en GPU de consumo, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumidor?: sí, por el tamaño del modelo base (1.7B) junto con el adaptador; no se detalla ninguna lista concreta de tarjetas.
- Opciones de despliegue: no disponibles en la información. Se indica librería PEFT; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaTrace-Qwen3-1.7B-L-v0.1 | Adaptador LoRA sobre 1.7B | No disponible | No disponible | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-1.7B (modelo base) | 1.7B | No disponible en la info | No disponible | No especificada en la info | Hugging Face |
| Alternativas legales indio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. El modelo base Qwen3-1.7B puede arrastrar sesgos propios no evaluados.
- Riesgo de alucinación: alto en contexto legal, dado que el ajuste se basa en 8 sentencias y 48 ejemplos, que no constan revisados legalmente de forma independiente.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; el entrenamiento se centra en derecho penal indio.
- Restricciones de licencia: licencia Apache 2.0 en el adaptador; usar comercialmente el conjunto (adaptador + base) requiere además cumplir la licencia del modelo base Qwen3-1.7B.
- Caveats para producción: el autor declara explícitamente que es un artefacto de investigación exploratorio, que el experimento 001 no demostró razonamiento legal fiable ni superioridad sobre el modelo fundacional, y que no debe utilizarse para asesoramiento legal profesional ni decisiones judiciales.
- Datos de evaluación ausentes: no hay benchmarks ni métricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/PrincePatel2706/NyayaTrace-Qwen3-1.7B-L-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
