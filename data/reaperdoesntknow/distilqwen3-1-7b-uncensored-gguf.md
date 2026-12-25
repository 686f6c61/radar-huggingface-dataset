# reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF

## Resumen

DistilQwen3-1.7B-uncensored-GGUF es la variante cuantizada en formato GGUF del modelo DistilQwen3-1.7B-uncensored, desarrollado por Convergent Intelligence LLC (Research Division) bajo el identificador de usuario reaperdoesntknow. Se trata de un modelo conversacional de 2.031.739.904 parametros (aproximadamente 2,03 mil millones) obtenido mediante destilacion de conocimiento desde un modelo docente Qwen3-30B-A3B hacia un modelo estudiante de 1.7B, segun la documentacion del propio autor.

La relevancia de esta variante reside en su formato GGUF, orientado a inferencia en CPU y dispositivos de borde (edge), lo que permite ejecutar un modelo conversacional de ~2B parametros en hardware sin GPU dedicada. El modelo se distribuye con licencia Apache 2.0 y su repositorio ocupa 9,0 GB, lo que indica la presencia de multiples niveles de cuantizacion. A fecha de actualizacion (24 de diciembre de 2026) acumula 5.304 descargas y 3 likes en el Hub.

La model card documenta que el pipeline de entrenamiento del modelo fuente se basa en "Discrepancy Calculus" y "Topological Knowledge Distillation", con un operador de discrepancia Df(x) y descomposicion BV. El autor afirma que estas fronteras estructurales detectadas durante el entrenamiento se conservan a traves de la cuantizacion. No se dispone de informacion sobre longitud de contexto, idiomas soportados ni datos de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (destilado); detalles completos no disponibles |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Multiples variantes GGUF (tamano de repo 9,0 GB); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada en GGUF del modelo base reaperdoesntknow/DistilQwen3-1.7B-uncensored, que a su vez procede de un proceso de destilacion de conocimiento (knowledge distillation) desde un docente Qwen3-30B-A3B hacia un estudiante de 1.7B. La model card menciona que la destilacion se realizo con "ponderacion de pruebas" (proof-weighted distillation) sobre GPU H100, segun la descripcion de la coleccion DistilQwen del autor. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovacion tecnica declarada por el autor es el uso de "Discrepancy Calculus" y "Topological Knowledge Distillation": un operador de discrepancia Df(x) y una descomposicion BV que guiarian la deteccion de fronteras estructurales durante el entrenamiento. El autor sostiene que estas fronteras quedan "horneadas" en los pesos y no dependen de la precision, por lo que se preservarian tras la cuantizacion. Es importante senalar que esta metodologia no cuenta con verificacion independiente en la informacion disponible y procede unicamente de la documentacion del propio autor. El sufijo "uncensored" indica que se ha reducido o eliminado el filtrado de rechazo del modelo original, aunque no se detalla el procedimiento.

## Capacidades

- Generacion de texto conversacional multi-turno (el modelo esta etiquetado como "conversational").
- Razonamiento y generacion de codigo: capacidades heredadas del docente Qwen3-30B-A3B segun la documentacion del autor, sin evaluacion publicada.
- Ejecucion en dispositivos de borde (tag "edge") gracias al formato GGUF y al tamano de ~2B parametros.
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue como servicio.
- Modo "uncensored": menor frecuencia de rechazos ante peticiones que el modelo original filtraria (sin datos cuantitativos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Inferencia local en CPU: el formato GGUF permite ejecutar el modelo en portatiles y estaciones sin GPU mediante llama.cpp u Ollama, con un consumo de memoria estimado entre 1 y 2 GB segun la cuantizacion. Es adecuado para prototipado y asistentes personales offline.
- Despliegue en dispositivos de borde: el tag "edge" y el tamano de ~2B parametros lo hacen viable en mini-PC, Raspberry Pi 5 con suficiente RAM (cuantizacion agresiva) o sistemas embebidos con aceleracion NPU, para tareas de resumen y clasificacion textual local.
- Prototipado rapido de asistentes conversacionales: permite validar prompts y flujos multi-turno sin coste de API, gracias a su etiqueta "conversational" y a la compatibilidad con endpoints.
- Investigacion sobre destilacion de conocimiento: util como objeto de estudio para reproducir o evaluar la metodologia de "Discrepancy Calculus" declarada por el autor, comparando el comportamiento del estudiante cuantizado frente al docente.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse completamente en local, los datos no salen del dispositivo, lo que encaja en escenarios con normativa de proteccion de datos estricta.
- Evaluacion comparativa de cuantizaciones: el repositorio de 9,0 GB con multiples variantes GGUF permite medir el compromiso entre tamano, velocidad y calidad de generacion en un modelo destilado de 1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 1,0 y 1,5 GB para cuantizaciones de 4 bits (Q4_K_M); entre 1,5 y 2,2 GB para cuantizaciones de 8 bits; aproximadamente 4,1 GB en FP16. Estimaciones basadas en los 2,03B parametros del modelo, no en datos publicados.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050 en adelante). En el rango profesional, A100 y H100 son redundantes por exceso para este tamano, salvo para servir muchas instancias concurrentes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas; el modelo cabe en iGPU con memoria unificada y en CPU exclusivamente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con endpoints GGUF. vLLM y TGI requieren formato safetensors, por lo que no aplican directamente a este repositorio.
- Latencia y throughput: no disponibles. Con una cuantizacion Q4 y CPU modernas se espera un rango de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored-GGUF | ~2,03B | no disponible | Apache 2.0 | GGUF | Hugging Face (5.304 descargas) |
| Qwen3-1.7B (original) | ~1,7B | no disponible en la informacion | Apache 2.0 | safetensors, GGUF | Hugging Face |
| DistilQwen3-1.7B-uncensored (base) | ~2,03B | no disponible | Apache 2.0 | safetensors (HF) | Hugging Face (148 descargas) |
| Qwen3-1.7B-Coder-Distilled-SFT (mismo autor) | ~1,7B | no disponible | no disponible | safetensors, GGUF | Hugging Face (508 descargas) |

No hay datos de benchmarks que permitan comparar el rendimiento entre estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Modelo de ~2B parametros: cabe esperar una calidad inferior a modelos de 7B o superiores en razonamiento complejo y codigo, aunque no existen evaluaciones publicadas que lo cuantifiquen.
- La etiqueta "uncensored" implica que el modelo puede generar contenido que otros modelos rechazarian; en produccion requiere filtros o politicas de moderacion externas.
- Riesgo de alucinacion inherente a los modelos destilados de pequeno tamano; no hay evaluaciones de fidelidad factual disponibles.
- La metodologia declarada ("Discrepancy Calculus", "Topological Knowledge Distillation") y la afirmacion de que las fronteras estructurales sobreviven a la cuantizacion proceden exclusivamente del autor y no tienen verificacion independiente.
- No se dispone de informacion sobre la longitud de contexto efectiva ni sobre los idiomas soportados, lo que dificulta planificar despliegues multilingues.
- No se especifican los datos de entrenamiento ni posibles sesgos heredados del docente Qwen3-30B-A3B.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el contenido generado por un modelo "uncensored" puede acarrear responsabilidades legales para quien lo despliega.
- El repositorio ocupa 9,0 GB, probablemente por incluir numerosas cuantizaciones; conviene seleccionar unicamente el archivo GGUF necesario para cada despliegue.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- LFM2.5-1.2B-Distilled-SFT: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Qwen3-1.7B-Coder-Distilled-SFT-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Metodologia "Structure Over Scale": https://doi.org/10.57967/hf/8165
