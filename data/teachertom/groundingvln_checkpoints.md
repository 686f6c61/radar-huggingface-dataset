# TeacherTom/GroundingVLN_checkpoints

## Resumen

GroundingVLN_checkpoints es un modelo de la familia Qwen3.5 afinado por el usuario TeacherTom para la tarea de image-text-to-text, con un enfoque declarado en el nombre hacia grounding visual y navegacion visual-lenguaje (VLN, Visual-Language Navigation). Se distribuye como checkpoint de transformers en formato safetensors, con un total de 5.174.964.736 parametros segun los metadatos del Hub y un tamano de repositorio de 10,4 GB, lo que sugiere pesos en precision alta (probablemente bf16).

El modelo parte del checkpoint base Qwen/Qwen3.5-4B y se publica bajo licencia Apache 2.0, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face. La relevancia practica es limitada por el momento: el repositorio registra 0 descargas y 0 likes, no incluye idiomas declarados ni informacion de entrenamiento, y el autor no ha publicado resultados de evaluacion. Debe tratarse, por tanto, como un experimento de investigacion no validado y no como un modelo listo para produccion.

La ficha se completa con los datos disponibles en el Hub y con las caracteristicas conocidas del modelo base Qwen3.5-4B, marcando explicitamente como "no disponible" todo aquello que la informacion proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 (5,17 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 10,4 GB |
| Acceso | restringido (gated) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer multimodal de la familia Qwen3.5, con entrada de imagen y texto y salida de texto, tal como indica la etiqueta image-text-to-text y el pipeline declarado. El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-4B, con 5,17 mil millones de parametros totales y pesos almacenados en safetensors. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, resolucion de imagen soportada ni sobre el proyector visual empleado.

No hay datos publicados sobre el proceso de entrenamiento: se desconoce el volumen de tokens, la composicion del dataset, si se emplearon tecnicas de ajuste supervisado, RLHF o DPO, y que tarea concreta de grounding o navegacion visual-lenguaje se optimizo. El nombre del repositorio (GroundingVLN_checkpoints) y la etiqueta de modelo base son los unicos indicios sobre el proposito del ajuste. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) segun el pipeline declarado.
- Grounding visual y navegacion visual-lenguaje, inferidos del nombre del checkpoint; no hay documentacion que los confirme ni los cuantifique.
- Conversacion multi-turno: el Hub incluye la etiqueta conversational.
- Compatibilidad con endpoints: el Hub marca endpoints_compatible, lo que indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (sin idiomas declarados).
- Capacidades especiales (modo thinking, audio, vision adicional): no disponible.

## Casos de uso

- Investigacion en grounding visual: el modelo puede emplearse para experimentar con la asociacion entre regiones de imagen y referencias textuales, dado que el checkpoint se presenta como fine-tune de Qwen3.5-4B orientado a grounding. Su uso queda limitado a entornos de laboratorio hasta que se publiquen evaluaciones.
- Navegacion visual-lenguaje en simuladores: encaja en pipelines de VLN donde un agente recibe observaciones visuales e instrucciones en lenguaje natural; el prefijo VLN del repositorio sugiere este proposito, aunque no hay metricas de exito publicadas.
- Prototipado de asistentes con entrada de imagen: al ser compatible con transformers y con endpoints, permite montar demos de preguntas y respuestas sobre imagenes en pocas lineas de codigo.
- Evaluacion comparativa de fine-tunes: sirve como caso de estudio para medir el efecto de un ajuste sobre Qwen3.5-4B frente al modelo base en tareas visuales.
- Generacion de descripciones condicionadas por imagen en entornos controlados: util para pruebas internas de calidad de respuesta multimodal antes de adoptar un modelo comercial.
- Base para nuevos ajustes: al estar bajo Apache 2.0 y en safetensors, puede reutilizarse como punto de partida para fine-tunes adicionales, siempre que se acepten las condiciones de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K, POPE, VQAv2 ni metricas especificas de VLN o grounding, y no hay articulo tecnico asociado en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,17 mil millones de parametros en bf16, los pesos ocupan aproximadamente 10,3 GB, por lo que se necesitan alrededor de 12-14 GB de VRAM incluyendo cache KV y overhead. En cuantizacion de 8 bits el requisito baja a unos 6-7 GB y en 4 bits a unos 4-5 GB, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en servidor; RTX 4090 (24 GB) para inferencia en bf16 sin problemas; RTX 3090 (24 GB) equivalente.
- GPU de consumo: cabe en tarjetas de 16 GB o superiores en bf16 y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits, siempre que se genere la cuantizacion a partir de los safetensors.
- Opciones de despliegue: transformers (libreria declarada), endpoints de Hugging Face (marcado endpoints_compatible), vLLM y TGI para servidores compatibles con Qwen3.5, y llama.cpp/Ollama solo si se convierte a GGUF, conversion no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GroundingVLN_checkpoints | 5,17 B | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B (segun nombre) | no disponible | no disponible en esta ficha | Apache 2.0 (segun el modelo base) | Publico en Hugging Face |
| Alternativas multimodales de tamano similar (p. ej. Qwen2.5-VL-3B) | ~3-4 B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 en las versiones abiertas | Publico en Hugging Face |

La comparativa se limita a los datos disponibles: no hay metricas publicadas para el checkpoint afinado ni para el modelo base en la informacion proporcionada, por lo que no puede establecerse una jerarquia de rendimiento.

## Limitaciones y advertencias

- Ausencia total de evaluacion: 0 descargas, 0 likes y ningun benchmark publicado; no hay evidencia de que el fine-tune mejore al modelo base.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede bloquear pipelines automatizados.
- Documentacion insuficiente: no se especifican idiomas, contexto, datos de entrenamiento ni tarea exacta, lo que impide evaluar sesgos y riesgos de alucinacion de forma informada.
- Riesgo de alucinacion: como cualquier modelo generativo multimodal, puede producir descripciones o respuestas no sustentadas en la imagen; sin evaluaciones de grounding no puede acotarse este riesgo.
- Sesgos desconocidos: al no publicarse la composicion del dataset de ajuste, no es posible caracterizar sesgos demograficos, culturales o de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated y la ausencia de documentacion sobre el modelo base y sus terminos deben verificarse antes de un despliegue en produccion.
- Idoneidad para produccion: no recomendado sin validacion previa en el caso de uso concreto; el estado del repositorio (sin descargas, sin documentacion) sugiere un experimento en curso.
- Dependencia del modelo base: cualquier limitacion de Qwen/Qwen3.5-4B (contexto, idiomas, resolucion de imagen) se hereda y no se documenta aqui.

## Enlaces

- Hugging Face: https://huggingface.co/TeacherTom/GroundingVLN_checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
