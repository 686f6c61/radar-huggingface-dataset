# TyKaoz/medgemma-2-26B-A4B-it-8bit

## Resumen

MedGemma 2 26B-A4B-it-8bit es una cuantizacion a 8 bits en formato MLX del modelo medico `google/medgemma-2-26B-A4B-it`, realizada por el usuario TyKaoz. Se trata de un modelo de vision-lenguaje (VLM) de tipo Sparse-MoE construido sobre la arquitectura Gemma 4, orientado a aplicaciones sanitarias y disenado para ejecutarse en Apple Silicon mediante la libreria `mlx-vlm`.

El modelo base procede de Google y forma parte de la familia MedGemma, pensada como punto de partida para desarrolladores de aplicaciones de salud. Esta version cuantizada reduce el peso a aproximadamente 26 GB, lo que permite su despliegue en equipos Mac con memoria unificada de gama alta sin recurrir a GPU dedicadas.

Su relevancia radica en que combina un modelo medico multimodal de gran tamano con una cuantizacion de 8 bits (grupo 64) que preserva el router de expertos a 8 bits, facilitando la inferencia local en hardware Apple. La licencia es la Health AI Developer Foundations Terms of Use, con restricciones de uso especificas para ambito sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse-MoE (Gemma 4) con capacidad de vision-lenguaje |
| Parametros totales | 26B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | A4B (aproximadamente 4B activos, segun denominacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, grupo 64 (router de expertos a 8 bits) |
| Idiomas soportados | en, fr |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Sparse-MoE multimodal de la familia Gemma 4, con capacidad de procesamiento image-text-to-text. La denominacion "26B-A4B" indica aproximadamente 26.000 millones de parametros totales con unos 4.000 millones activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso equivalente. La cuantizacion realizada por TyKaoz convierte los pesos a MLX y los cuantiza a 8 bits con tamano de grupo 64, manteniendo el router de expertos (`router.proj`) a 8 bits de precision.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales del modelo base mas alla de su naturaleza MoE y multimodal. El modelo esta pensado para ejecutarse con `mlx-vlm` (no con `mlx-lm`), lo que confirma su caracter de modelo vision-lenguaje.

## Capacidades

- Generacion de texto y razonamiento en el dominio medico.
- Procesamiento de imagenes y texto (image-text-to-text), lo que permite interpretar imagenes medicas junto con consultas textuales.
- Capacidad multilingue limitada a ingles y frances.
- Naturaleza MoE con activacion dispersa para eficiencia computacional.
- Orientado a conversacion (conversational).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion.

## Casos de uso

- Asistente de triaje clinico preliminar: el modelo puede procesar una descripcion textual de sintomas junto con imagenes (por ejemplo, fotografias de lesiones cutaneas) y generar una orientacion inicial, gracias a su naturaleza VLM. No sustituye el diagnostico profesional.
- Apoyo a la interpretacion de imagenes medicas: al ser image-text-to-text, puede generar descripciones textuales de estudios o imagenes para ayudar a profesionales en la revision, siempre con supervision humana.
- Educacion y formacion medica: generacion de explicaciones y respuestas a preguntas clinicas en ingles y frances, util como herramienta de estudio interactiva.
- Desarrollo de aplicaciones de salud locales y privadas: al ejecutarse en Apple Silicon con MLX, permite procesar datos sensibles sin salir del dispositivo, lo que encaja con requisitos de privacidad.
- Prototipado de asistentes conversacionales sanitarios: sirve como base para construir chatbots medicos multi-turno antes de pasar a produccion con revision clinica.
- Investigacion en NLP medico multimodal: util para experimentar con modelos MoE de vision-lenguaje en tareas de analisis de informes e imagenes medicas.
- Generacion de resumenes de documentacion clinica en frances o ingles: aprovecha sus capacidades de texto para condensar informes, siempre con validacion profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 26 GB en cuantizacion 8 bits (segun la model card), ejecutandose sobre memoria unificada en Apple Silicon.
- GPU recomendadas: equipos Apple Silicon con al menos 32 GB de memoria unificada (Mac Studio, MacBook Pro de gama alta); no se indica compatibilidad con GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer GPU: no aplica en el sentido tradicional; requiere Apple Silicon con memoria unificada suficiente. En GPUs NVIDIA no es directamente desplegable por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (libreria indicada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it-8bit (este) | 26B totales / ~4B activos | no disponible | MLX 8-bit | health-ai-developer-foundations | Hugging Face (TyKaoz) |
| google/medgemma-2-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | safetensors (original) | health-ai-developer-foundations | Hugging Face (Google) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye otros modelos comparables de la misma categoria y tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la model card advierte que las salidas no constituyen consejo clinico y no deben usarse para diagnostico o tratamiento sin revision de un profesional cualificado.
- Limitaciones de contexto o idioma: solo se declaran ingles y frances; la longitud de contexto no esta documentada.
- Restricciones de licencia: distribuido bajo Health AI Developer Foundations Terms of Use. Segun la seccion 3.2, no debe usarse para los usos restringidos de la Prohibited Use Policy, ni de forma que pueda llevar a una autoridad reguladora sanitaria a considerar a Google fabricante de un dispositivo medico, ni en violacion de leyes aplicables.
- Caveat para produccion: es una cuantizacion comunitaria (no oficial de Google) realizada por TyKaoz; los pesos fueron modificados (conversion a MLX y cuantizacion). Requiere `mlx-vlm` y hardware Apple Silicon; no es directamente portable a otros ecosistemas.
- Uso clinico: no apto para decisiones de diagnostico o tratamiento sin supervision profesional.

## Enlaces

- Hugging Face: https://huggingface.co/TyKaoz/medgemma-2-26B-A4B-it-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- MLX: https://github.com/ml-explore/mlx
- Terminos de licencia (Health AI Developer Foundations): https://developers.google.com/health-ai-developer-foundations/terms
- Politica de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Autor: https://www.tykaoz.bzh
