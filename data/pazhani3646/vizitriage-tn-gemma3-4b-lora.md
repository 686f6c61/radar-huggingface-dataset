# pazhani3646/vizitriage-tn-gemma3-4b-lora

## Resumen

`pazhani3646/vizitriage-tn-gemma3-4b-lora` es un adaptador LoRA publicado en Hugging Face por el usuario `pazhani3646`, construido sobre el modelo base Gemma 3 de 4.000 millones de parametros de Google. El nombre sugiere un ajuste fino orientado a triaje (`triage`) en el contexto de Tamil Nadu (`tn`), probablemente en el ambito sanitario o de atencion ciudadana, aunque la model card no aporta ninguna descripcion funcional que lo confirme.

El repositorio no incluye informacion sobre el dataset de entrenamiento, hiperparametros del LoRA, rango, tareas evaluadas ni resultados de benchmarks. La model card se limita a la declaracion de licencia `gemma` y no contiene ningun otro texto. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 16 de diciembre de 2026.

Su relevancia es limitada: se trata de un adaptador de investigacion o experimental sin documentacion tecnica, por lo que cualquier evaluacion en produccion requeriria inspeccionar los ficheros del repositorio y reproducir el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Gemma 3 (modelo base de 4B, transformer decoder-only); detalles del adaptador no disponibles |
| Parametros totales | No disponible (modelo base Gemma 3 4B: 4.000 millones; el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (Gemma 3 4B soporta hasta 128K tokens en configuracion estandar, pero no se confirma en este adaptador) |
| Tipos de cuantizacion | No disponible (dependera de la conversion a GGUF/AWQ realizada por el usuario) |
| Idiomas soportados | No disponible (el modelo base Gemma 3 cubre mas de 140 idiomas; el ajuste parece orientado a tamil/ingles por el nombre, sin confirmar) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | No disponible (previsiblemente safetensors para el adaptador LoRA; no confirmado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La arquitectura subyacente corresponde a Gemma 3 4B, un transformer decoder-only de Google con atencion por ventanas deslizantes y atencion global alternadas, entrenado originalmente con datos multilingues y tecnicas de alineacion (RLHF/DPO segun la documentacion publica de Gemma 3). El adaptador congela los pesos base e inyecta matrices de bajo rango en determinadas capas.

No se dispone de informacion sobre el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, el rango del LoRA, la tasa de aprendizaje, el numero de epocas ni si se aplicaron tecnicas de RLHF o DPO posteriores. Tampoco se documenta ninguna innovacion tecnica especifica del adaptador.

## Capacidades

- Generacion de texto en el dominio para el que fue ajustado (presuntamente triaje), sin documentacion que lo confirme.
- Hereda las capacidades del modelo base Gemma 3 4B: razonamiento basico, generacion de codigo, matematicas elementales y comprension multilingue.
- Soporte de tool calling y function calling: no documentado para este adaptador; depende de la plantilla de chat y del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base soporta mas de 140 idiomas, pero el ajuste podria degradar idiomas distintos del tamil o el ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; Gemma 3 4B es multimodal texto-imagen en su version oficial, pero no se confirma que el adaptador preserve esa capacidad.

## Casos de uso

- Triaje sanitario asistido: si el ajuste se orienta a triaje, podria emplearse para clasificar sintomas o priorizar pacientes en entornos de atencion primaria en Tamil Nadu; requiere validacion clinica y auditoria antes de cualquier uso real.
- Clasificacion de consultas ciudadanas: el adaptador podria usarse para enrutar solicitudes en tamil o ingles hacia departamentos administrativos, aprovechando el contexto del modelo base.
- Prototipado de investigacion: util como punto de partida para experimentar con ajuste fino de Gemma 3 4B en dominios de baja资源 (tamil, contextos regionales de la India).
- Generacion de respuestas FAQ: para preguntas frecuentes en tamil sobre servicios publicos o salud, siempre con revision humana.
- Evaluacion comparativa de LoRA: como caso de estudio para medir el efecto de un adaptador pequeno sobre un modelo base de 4B en tareas de clasificacion.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 4B, puede servirse en una unica GPU consumer tras cuantizacion, aunque no hay datos de rendimiento que lo respalden.
- Extraccion de informacion estructurada: posible uso para convertir texto libre en campos de triaje (nivel de urgencia, sintoma principal), pendiente de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador. Como referencia, Gemma 3 4B en FP16 requiere aproximadamente 8-10 GB de VRAM; en cuantizacion 4-bit (GGUF Q4) ronda los 3-4 GB.
- GPU recomendadas: no especificadas. Para el modelo base en FP16, una RTX 4090 (24 GB) o una A100/H100 son suficientes con margen; en 4-bit cabe en GPUs consumer de 8 GB como RTX 3060/4060.
- Cabe en GPU consumer: previsiblemente si, tras cuantizacion, aunque no hay datos confirmados para este adaptador.
- Opciones de despliegue: no documentadas. El modelo base Gemma 3 4B es compatible con vLLM, llama.cpp, Ollama y TGI; el adaptador LoRA requeriria fusionarse con el base o cargarse dinamicamente en vLLM/PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `pazhani3646/vizitriage-tn-gemma3-4b-lora` | LoRA sobre 4B | No disponible | Gemma | Hugging Face, 0 descargas | Sin documentacion ni benchmarks |
| Gemma 3 4B (Google) | 4B | Hasta 128K | Gemma | Hugging Face, ampliamente usado | Modelo base oficial, multilingue y multimodal |
| Llama 3.2 3B (Meta) | 3B | 128K | Llama 3.2 Community | Hugging Face | Alternativa de tamano similar, sin adaptador de triaje |
| Qwen 2.5 3B (Alibaba) | 3B | 32K | Apache 2.0 | Hugging Face | Licencia mas permisiva, multilingue |

La comparativa se basa en el modelo base, ya que no existen datos publicados del adaptador que permitan comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card descriptiva, dataset, hiperparametros ni evaluacion; el uso en produccion es desaconsejable sin auditoria previa.
- Riesgo de alucinacion: inherente a cualquier modelo de 4B, especialmente en dominios sensibles como el triaje sanitario.
- Sesgos conocidos: no documentados; el ajuste sobre datos regionales de Tamil Nadu podria introducir sesgos especificos no evaluados.
- Limitaciones de contexto e idioma: no confirmadas; el adaptador podria degradar el rendimiento multilingue del modelo base.
- Restricciones de licencia: la licencia Gemma impone terminos de uso (Gemma Terms of Use) que incluyen obligaciones de atribucion y restricciones de uso prohibido; debe revisarse antes de uso comercial.
- Caveat de produccion: 0 descargas y 0 likes indican que el artefacto no ha sido validado por la comunidad; no se recomienda su despliegue sin pruebas propias.
- El nombre sugiere un dominio sanitario (triaje), lo que exige cumplimiento regulatorio adicional si se usa con datos de pacientes.

## Enlaces

- Hugging Face: https://huggingface.co/pazhani3646/vizitriage-tn-gemma3-4b-lora
- Modelo base Gemma 3 4B: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Documentacion de Gemma 3: https://ai.google.dev/gemma/docs
