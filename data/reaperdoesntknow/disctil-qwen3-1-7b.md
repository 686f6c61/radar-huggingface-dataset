# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen

Disctil-Qwen3-1.7B es un ajuste fino por supervisión (SFT) del modelo reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, publicado por el usuario reaperdoesntknow dentro de la colección DistilQwen de Convergent Intelligence LLC (Research Division). Con 2.031.739.904 parámetros según los metadatos del Hub y un repositorio de 4,1 GB, se presenta como una variante refinada mediante el marco matematico que el autor denomina Discrepancy Calculus (DISC), orientada a despliegue en entornos edge y a generacion de texto conversacional.

El modelo hereda de la familia Qwen3 la arquitectura base y el tokenizador, e incorpora las etiquetas SFT, TRL, distillation y knowledge-distillation, lo que indica que se ha entrenado con tecnicas de destilacion de conocimiento y ajuste supervisado sobre un modelo previo de la misma cadena. Su relevancia practica reside en que ofrece un tamaño de 1.7B parámetros ejecutable en hardware modesto, con más de 2.000 descargas registradas, aunque la informacion publicada sobre datos de entrenamiento, licencia o idiomas es muy escasa.

La model card incluye una exposicion teorica extensa sobre discrepancia matematica y referencias a publicaciones del autor, pero no documenta hiperparámetros de entrenamiento, composicion del dataset ni resultados de evaluación. Cualquier uso en produccion deberia ir precedido de una evaluacion propia y de la verificacion de la licencia, que no aparece declarada de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (detalle de capas y atencion no disponible) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card muestra un campo "licence" sin valor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 de 1.7B parámetros, heredada del checkpoint base reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, y se ha ajustado mediante SFT usando la biblioteca TRL en su version 0.29.1, con Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2. Las etiquetas del repositorio indican que la cadena de desarrollo implica destilacion de conocimiento (knowledge-distillation) probabilistica o similar a partir de un modelo docente, aunque no se especifica cual.

El autor describe conceptualmente un refinamiento DISC basado en un operador de discrepancia y en la descomposicion "Mesh Fundamental Identity" (f = AC + saltos + Cantor) aplicada al espacio de pesos. No se aportan, sin embargo, datos verificables sobre el número de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni curvas de perdida mas alla del enlace general a TensorBoard que acompania a los modelos "generated_from_trainer". Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional de un solo turno o multi-turno, segun el ejemplo de "pipeline" de la model card.
- Ajuste supervisado orientado a instrucciones (SFT), lo que suele conllevar seguimiento de dialogos y respuestas formateadas, aunque no se documenta el formato de chat exacto.
- Destilacion de conocimiento desde un modelo docente, con la intencion de conservar capacidades a menor escala.
- Perfil de despliegue "edge", pensado para entornos con recursos limitados.
- Compatibilidad con text-generation-inference y con "endpoints" de Hugging Face, segun las etiquetas del Hub.
- No se documenta soporte explicito de tool calling, razonamiento multi-paso, vision, audio ni modo "thinking"; las etiquetas "think" propias de Qwen3 no se mencionan en la model card.

## Casos de uso

- **Asistentes conversacionales en edge**: el modelo de 1.7B parámetros puede ejecutarse en dispositivos con GPU de gama media o en CPU con cuantizacion, gestionando dialogos basicos con baja latencia, aunque la ventana de contexto no está documentada y deberia medirse antes de fijar límites.
- **Destilacion y experimentacion academica**: resulta util como objeto de estudio para reproducir o comparar tecnicas de destilacion y SFT frente al checkpoint base DiStil-Qwen3-1.7B-uncensored, que se ofrece como referencia directa.
- **Generacion de texto en pipelines offline**: su formato safetensors y la integracion con Transformers permiten cargarlo con el pipeline `text-generation` para tareas de generacion y clasificacion por prompt en lotes.
- **Prototipado rapido de agentes conversacionales ligeros**: con max_new_tokens reducidos en la llamada de ejemplo, sirve para validar flujos de chat antes de migrar a modelos mayores o con tool calling documentado.
- **Investigacion sobre refinamiento de pesos**: el marco DISC descrito en la model card ofrece una hipotesis comprobable frente al ajuste clasico; el modelo permite realizar experimentos comparativos de estabilidad y fidelidad frente al base.
- **Despliegue compatible con TGI**: las etiquetas text-generation-inference y endpoints_compatible facilitan probar el modelo en infraestructura gestionada de Hugging Face sin trabajo de conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 4 GB de pesos (2.03B × 2 bytes) más overhead de activaciones y KV cache; el repositorio ocupa 4,1 GB.
- En cuantizacion de 8 bits cabria en torno a 2-2,5 GB; en 4 bits, aproximadamente 1,2-1,5 GB, aunque el autor no publica versiones cuantizadas.
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y muy probablemente en RTX 3060 6-8 GB con cuantizacion; no se confirma desde la documentacion.
- Opciones de despliegue: Transformers (pipeline documentado), text-generation-inference (etiqueta del Hub) y, con conversion a GGUF, llama.cpp u Ollama; esta ultima no esta oficialmente soportada en la model card.
- Latencia y throughput: no disponibles; la model card no incluye mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Descargas |
|---|---|---|---|---|---|
| Disctil-Qwen3-1.7B (este) | 2.031.739.904 | No disponible | No disponible | safetensors (BF16) | 2.092 |
| DiStil-Qwen3-1.7B-uncensored | No disponible | No disponible | No disponible | BF16 | 1.602 |
| Qwen3-1.7B-Coder-Distilled-SFT | No disponible | No disponible | No disponible | BF16 | 1.677 |
| Qwen3-1.7B-Thinking-Distil | No disponible | No disponible | No disponible | BF16 | 1.903 |

Los tres modelos comparados pertenecen a la misma coleccion (DistilQwen) del mismo autor, por lo que comparten metodologia y tamano de la familia Qwen3-1.7B; no hay informacion publicada de modelos externos comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- **Licencia no declarada**: el campo de licencia aparece vacio en la model card y como "no disponible" en el Hub; no debe asumirse uso comercial permitido sin confirmacion del autor.
- **Falta de transparencia en datos**: no se documentan composicion del dataset, numero de tokens, ni filtros de seguridad, lo que impide evaluar sesgos y riesgos de alucinacion con base empirica.
- **Origen "uncensored"**: el modelo base tiene la etiqueta uncensored, lo que implica un riesgo elevado de generar contenido no filtrado o inapropiado en produccion sin moderacion adicional.
- **Sin benchmarks**: no existen cifras publicadas de MMLU, HumanEval, GSM8K u otras evaluaciones que respalden las afirmaciones teoricas de la model card.
- **Contexto e idiomas desconocidos**: la longitud de contexto y los idiomas soportados no aparecen en la informacion disponible, por lo que conviene validar empiricamente el comportamiento multilingue y los limites de longitud antes de desplegar.
- **Marco teorico no verificado**: el contenido sobre Discrepancy Calculus no ha sido revisado de forma independiente en la documentacion proporcionada; debe tratarse como afirmacion del autor.
- **Versionado y mantenimiento**: el modelo se ha actualizado recientemente (2026-12-28) y pertenece a un portafolio con multiples variantes, lo que puede complicar la seleccion y la trazabilidad de versiones en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Paper Structure Over Scale: https://doi.org/10.57967/hf/8165
- Paper Three Teachers to Dual Cognition: https://doi.org/10.57967/hf/8184
- Paper Discrepancy Calculus: https://doi.org/10.57967/hf/8194
- Repositorio TRL: https://github.com/huggingface/trl
