# Ruixiang/ArtCoT

## Resumen

ArtCoT es un sistema de evaluacion estetica de imagenes construido sobre un modelo vision-lenguaje (VLM). No se trata de un modelo de pesos completos publicado de forma independiente, sino de un paquete Python (`artcot`) y un preset de prompts que fija el modelo Qwen3.5-2B como motor de inferencia. Lo desarrolla Ruixiang Jiang (con Chang Wen Chen como coautor) y se presenta en el articulo "Multimodal LLMs Can Reason about Aesthetics in Zero-Shot", publicado en ACM Multimedia 2025.

El sistema resuelve dos tareas concretas: la critica estetica de una obra de arte (generacion de un juicio cualitativo sobre composicion, iluminacion, textura, etc.) y la comparacion por pares de dos imagenes candidatas, devolviendo un ganador y una justificacion textual. Es relevante porque demuestra que un VLM pequeno (2B parametros) puede razonar sobre estetica en modo zero-shot mediante cadena de pensamiento (chain-of-thought, de ahi el nombre ArtCoT) sin necesidad de entrenamiento especifico en el dominio.

El repositorio tiene un tamano de 0.0 GB, lo que confirma que no aloja pesos del modelo base: solo contiene el wheel del paquete, ejemplos y metadatos. La licencia es MIT y la libreria declarada es `artcot`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM subyacente: Qwen3.5-2B (transformer decoder-only multimodal); capa de orquestacion ArtCoT con prompts de cadena de pensamiento |
| Parametros totales | 2B (del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | wheel de Python (`artcot-0.1.0-py3-none-any.whl`); pesos del modelo base no incluidos en el repo |

## Arquitectura y entrenamiento

ArtCoT no entrena un modelo propio. Es un envoltorio (wrapper) que combina un VLM preentrenado, Qwen3.5-2B, con un conjunto de prompts disenados para inducir razonamiento estetico en modo zero-shot. La innovacion tecnica reside en la estrategia de prompting: el sistema articula una cadena de pensamiento que descompone el juicio estetico en dimensiones (composicion, iluminacion, textura, profundidad, enfoque) antes de emitir una valoracion o una preferencia por pares.

El articulo asociado (Jiang y Chen, ACM MM 2025) sostiene que los LLM multimodales pueden razonar sobre estetica sin fine-tuning especifico. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que el modelo no se entrena en este repositorio. El preset fija la version del modelo base y los prompts, lo que garantiza reproducibilidad del comportamiento.

## Capacidades

- Critica estetica de una imagen individual: genera un texto valorativo sobre calidad artistica, composicion, iluminacion y textura.
- Comparacion por pares: recibe dos imagenes y devuelve un ganador junto con una justificacion racional.
- Razonamiento estetico zero-shot: no requiere ejemplos de referencia ni entrenamiento en el dominio.
- Procesamiento vision-lenguaje: hereda las capacidades multimodales de Qwen3.5-2B.
- Salida estructurada: el objeto de resultado expone campos `assessment`, `winner` y `rationale`.
- Integracion como paquete Python: API programatica (`ArtCoT.from_pretrained`, llamada directa con rutas de imagen).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible mas alla de la cadena de pensamiento interna de los prompts.
- Capacidades multilingues: no disponible.
- Modo thinking explicito, vision o audio adicional: no disponible.

## Casos de uso

- Curaduria de arte automatizada: el sistema puede generar criticas textuales de obras para catalogos o fichas de museo, usando la evaluacion por dimensiones que produce el preset de prompts.
- Seleccion de variantes en generacion de imagenes: dado un pipeline de difusion que produce dos candidatas, ArtCoT actua como juez por pares y devuelve la mejor junto con la razon, integrable en un bucle de muestreo.
- Control de calidad en plataformas de contenido visual: filtrado o priorizacion de imagenes subidas por usuarios segun criterios esteticos objetivos documentados en la justificacion.
- Investigacion en estetica computacional: banco de pruebas reproducible (preset fijado) para estudiar el razonamiento estetico de VLMs en modo zero-shot.
- Evaluacion de modelos generativos: uso como metrica de preferencia humana simulada en benchmarks de text-to-image, comparando pares de salidas.
- Asistencia a artistas y disenadores: retroalimentacion textual sobre composicion e iluminacion de bocetos o renders antes de publicacion.
- Docencia y formacion artistica: generacion de criticas explicativas que descomponen por que una imagen funciona mejor que otra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo asociado (ACM MM 2025) podria contener evaluaciones, pero no se incluyen cifras en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un VLM de 2B parametros, la inferencia en precision completa requiere del orden de 4-6 GB, y en cuantizacion de 8 bits o 4 bits podria reducirse aproximadamente a 2-4 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090), aunque no hay confirmacion oficial.
- Cabe en consumer GPU: probablemente si, dado el tamano de 2B del modelo base; sin confirmacion del autor.
- Opciones de despliegue: el paquete `artcot` con PyTorch y torchvision (Python 3.11+); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArtCoT (Qwen3.5-2B + prompts) | 2B | no disponible | Critica y comparacion estetica zero-shot | MIT | Paquete Python en HF |
| Qwen3.5-2B (base) | 2B | no disponible | VLM generalista | no disponible | Pesos en HF |
| Alternativas de evaluacion estetica (p. ej. Aesthetic Predictor, LAION) | no disponible | no disponible | Puntuacion estetica escalar | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre ArtCoT y otras soluciones de evaluacion estetica en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo independiente: depende de Qwen3.5-2B, cuyos pesos deben descargarse por separado; el repo de ArtCoT no los incluye (0.0 GB).
- Evaluacion subjetiva: los juicios esteticos son inherentemente discutibles; el sistema produce una preferencia, no una verdad objetiva.
- Riesgo de alucinacion: como VLM, puede describir elementos inexistentes en la imagen al justificar su critica.
- Idiomas: no se documenta que idiomas soporta la salida; la model card esta en ingles.
- Contexto: no se especifica la longitud de contexto ni el numero maximo de imagenes o resolucion admitida.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B, que puede tener condiciones distintas.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; proyecto de investigacion reciente sin validacion comunitaria amplia.
- Dependencias: requiere Python 3.11+ con builds de PyTorch y torchvision compatibles con el dispositivo, lo que puede complicar el despliegue en entornos heterogeneos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ruixiang/ArtCoT
- Articulo ACM Multimedia 2025: https://doi.org/10.1145/3746027.3754961
- Wheel del paquete: https://huggingface.co/Ruixiang/ArtCoT/blob/main/dist/artcot-0.1.0-py3-none-any.whl
- Ejemplo imagen A: https://huggingface.co/Ruixiang/ArtCoT/resolve/main/examples/painting-a.jpg
- Ejemplo imagen B: https://huggingface.co/Ruixiang/ArtCoT/resolve/main/examples/painting-b.jpg
- Fichero de citacion: https://huggingface.co/Ruixiang/ArtCoT/blob/main/CITATION.cff
