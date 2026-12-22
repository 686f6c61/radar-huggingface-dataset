# reaperdoesntknow/DNA-175M

## Resumen

DNA-175M es un modelo de generacion de texto de aproximadamente 175 millones de parametros publicado por el usuario reaperdoesntknow en Hugging Face, asociado al proyecto Convergent Intelligence LLC (Research Division). El modelo se distribuye en formato transformers/PyTorch y esta etiquetado como `text-generation` con fines conversacionales. La model card lo vincula a la arquitectura `liquid-former`, una variante de transformer con estado continuo inspirada en redes neuronales liquidas, y lo enmarca dentro del denominado marco "Discrepancy Calculus" (DISC) del autor.

El modelo es relevante por su tamano reducido (0,7 GB en el repositorio), lo que permite su ejecucion en hardware de consumo, y por su enfoque arquitectonico alternativo al transformer clasico. Sin embargo, la documentacion publicada es practicamente inexistente: la model card es una plantilla auto-generada sin rellenar, no se declara licencia, no se especifican idiomas ni datos de entrenamiento, y no hay benchmarks publicados. Cualquier evaluacion seria del modelo requiere inspeccion directa de los pesos y pruebas empiricas por parte del usuario.

La fecha de creacion es octubre de 2025 y la ultima actualizacion registrada es diciembre de 2026, con 1.264 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | liquid-former (transformer con estado continuo, segun tags) |
| Parametros totales | ~175 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en transformers/PyTorch; cuantizacion GGUF no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch / transformers (safetensors no confirmado) |

## Arquitectura y entrenamiento

El tag `liquid-former` sugiere una arquitectura de tipo Liquid Former, que combina mecanismos de atencion con dinamicas de estado continuo inspiradas en las redes neuronales liquidas (Liquid Neural Networks). Este tipo de arquitectura busca adaptar la dinamica interna de la red al flujo de entrada, en lugar de mantener parametros estaticos durante la inferencia. No obstante, la model card no proporciona detalles tecnicos verificables sobre la implementacion concreta: ni el numero de capas, ni la dimension del modelo, ni el mecanismo exacto de atencion o de estado.

Respecto al entrenamiento, la informacion disponible es nula. La model card auto-generada no rellena los campos de datos de entrenamiento, hiperparametros, regimen de precision (fp32, bf16, etc.) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El autor menciona en la seccion "Discrepancy Calculus Foundation" conceptos como "Discrepancy Operator", "Jump Sets" y "Ghost Imprinting", pero se trata de terminologia propia del marco teorico del autor sin validacion externa conocida y sin detalle sobre como se aplico al entrenamiento de este modelo concreto. No hay informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Compatibilidad con la libreria transformers de Hugging Face.
- Etiqueta `endpoints_compatible`, lo que indica que el modelo puede servirse a traves de la infraestructura de Inference Endpoints de Hugging Face.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking mode) ni etiquetas think.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de chatbots ligeros: con ~175 millones de parametros, el modelo puede ejecutarse en una GPU de consumo para experimentar con conversaciones de baja latencia en entornos de desarrollo, siempre que se valide empiricamente su calidad.
- Investigacion sobre arquitecturas liquid-former: el modelo sirve como punto de partida para estudiar el comportamiento de arquitecturas con estado continuo frente a transformers clasicos, comparando perplejidad y coherencia en tareas controladas.
- Fine-tuning experimental: su tamano reducido permite ajustarlo en una sola GPU (por ejemplo, una RTX 4090) con datasets pequenos de dominio especifico, aunque la ausencia de licencia clara debe resolverse antes de cualquier uso comercial.
- Despliegue en entornos con recursos limitados: el repositorio ocupa 0,7 GB, por lo que cabe en memorias de 8-16 GB en cuantizacion adecuada, si se confirma la conversion a GGUF.
- Educacion y divulgacion: util para demostrar el ciclo completo de carga, inferencia y evaluacion de un modelo transformers en un curso o taller, dado su bajo coste computacional.
- Evaluacion comparativa de marcos teoricos: investigadores interesados en el marco Discrepancy Calculus pueden reproducir experimentos del autor y contrastar sus afirmaciones con metricas estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16/bf16 para los pesos; en la practica, entre 1 y 2 GB incluyendo overhead de activaciones y cache, dependiendo de la longitud de contexto (no documentada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers (confirmado por la libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados, ya que no se documenta formato GGUF ni compatibilidad con esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DNA-175M | ~175M | no disponible | no disponible | Hugging Face (transformers) |
| GPT-2 (124M) | 124M | 1024 tokens | MIT | Hugging Face, ampliamente soportado |
| GPT-2 Medium (355M) | 355M | 1024 tokens | MIT | Hugging Face, ampliamente soportado |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | Hugging Face, GGUF disponible |

La comparativa se basa en el tamano y la categoria (modelos de texto pequenos); no hay datos de rendimiento de DNA-175M que permitan comparaciones cuantitativas. Frente a alternativas establecidas como GPT-2 o SmolLM, DNA-175M carece de licencia declarada, documentacion y benchmarks, lo que supone una desventaja significativa para su adopcion en produccion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no documentarse datos de entrenamiento, no es posible evaluar sesgos.
- Riesgo de alucinacion: presumiblemente alto en un modelo de 175M sin datos de alineacion documentados, pero no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide planificar su uso en produccion.
- Restricciones de licencia: la licencia no esta declarada, por lo que no se recomienda su uso comercial sin contactar con el autor.
- Model card sin rellenar: la documentacion es una plantilla auto-generada; los campos de uso, entrenamiento y evaluacion estan vacios.
- Marco teorico no validado: las afirmaciones sobre "Discrepancy Calculus" y "Ghost Imprinting" provienen unicamente del autor y no cuentan con revision externa conocida.
- Sin garantias de calidad: 0 likes y ausencia de benchmarks sugieren que el modelo no ha sido evaluado por la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/reaperdoesntknow/DNA-175M)
- [Perfil del autor](https://huggingface.co/reaperdoesntknow)
- [Discrepancy Calculus: Foundations and Core Theory](https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus) (DOI: 10.57967/hf/8194)
- [Structure Over Scale](https://huggingface.co/reaperdoesntknow/Structure-Over-Scale) (DOI: 10.57967/hf/8165)
- [Three Teachers to Dual Cognition](https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy)
- [Machine Learning Impact calculator](https://mlco2.github.io/impact#compute)
- [Lacoste et al. (2019), arXiv:1910.09700](https://arxiv.org/abs/1910.09700)
