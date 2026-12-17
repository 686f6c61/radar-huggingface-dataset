# TRC-AI/Qwen4-Omni-35B-A3B

## Resumen

Qwen4-Omni-35B-A3B es un modelo publicado en Hugging Face por el usuario TRC-AI el 17 de diciembre de 2026, distribuido bajo licencia Apache 2.0. El nombre sugiere que se trata de una variante de la familia Qwen orientada a capacidades multimodales ("Omni") y con arquitectura de mezcla de expertos (MoE), con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token.

La model card publicada no contiene ninguna descripcion tecnica: unicamente incluye la linea de licencia en el frontmatter YAML. No hay informacion sobre arquitectura, datos de entrenamiento, contexto, idiomas ni capacidades. Tampoco se registran descargas ni interacciones en el momento de la consulta, lo que sugiere una publicacion muy reciente o con escasa difusion.

Por tanto, esta ficha recoge los datos disponibles y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado. Cualquier uso en produccion deberia ir precedido de una verificacion directa del repositorio y de los pesos antes de tomar decisiones tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere transformer MoE, sin confirmar) |
| Parametros totales | 35B (inferido del nombre; no confirmado en la model card) |
| Parametros activos | 3B (inferido del sufijo A3B; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura. El identificador "Qwen4-Omni-35B-A3B" sugiere una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, y el termino "Omni" apunta a capacidades multimodales (texto, vision y posiblemente audio), pero ninguna de estas afirmaciones esta respaldada por documentacion del autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras. Tampoco hay informacion sobre si el modelo deriva de un checkpoint oficial de Qwen o si es un ajuste o fusion realizada por TRC-AI.

## Capacidades

- Generacion de texto: no confirmada por documentacion del autor.
- Razonamiento y matematicas: no confirmado.
- Generacion de codigo: no confirmada.
- Vision: el nombre "Omni" sugiere soporte multimodal, sin confirmar.
- Audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

Dado que la model card no documenta capacidades ni requisitos, los casos de uso que se enumeran a continuacion son escenarios plausibles para un modelo MoE de ~35B con licencia Apache 2.0, pero deben validarse contra el comportamiento real del modelo antes de adoptarlos:

- Prototipado de asistentes conversacionales: un MoE de 35B con 3B activos permite desplegar un asistente con coste de inferencia cercano al de un modelo de 3B, adecuado para entornos de desarrollo y pruebas internas.
- Generacion de codigo asistida en IDE: si el modelo confirma capacidades de codigo, su licencia Apache 2.0 permite integrarlo en herramientas comerciales sin restricciones de copyleft.
- Procesamiento multimodal (si "Omni" se confirma): analisis de imagenes y documentos escaneados en pipelines de extraccion de informacion.
- Fine-tuning especifico de dominio: la licencia Apache 2.0 y el tamano de 35B lo hacen candidato para ajuste fino en tareas verticales (legal, sanitario, financiero) con GPUs de gama alta.
- Evaluacion comparativa interna: util como baseline para comparar arquitecturas MoE frente a modelos densos de tamano similar.
- Despliegue en entornos con restricciones de coste: los 3B parametros activos reducen el coste por token frente a un modelo denso de 35B, siempre que la VRAM disponible permita cargar los 35B totales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia orientativa para un MoE de 35B totales, en FP16 se requeririan aproximadamente 70 GB de VRAM; en cuantizacion de 8 bits, unos 35 GB; en 4 bits, unos 18-20 GB. Estas cifras son estimaciones basadas en el tamano nominal y no en datos del autor.
- GPU recomendadas: no disponibles. Por tamano, un MoE de 35B en precision completa requeriria A100 80GB, H100 80GB o configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: no confirmada. En cuantizacion de 4 bits podria caber en una RTX 4090 (24 GB) si el soporte de cuantizacion esta disponible, pero no hay informacion al respecto.
- Opciones de despliegue: no disponibles. No se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones confirmadas de este modelo, por lo que no es posible establecer una comparativa rigurosa con alternativas. Como referencia de categoria (MoE de ~30-40B totales con pocos parametros activos), los modelos comparables habituales serian Qwen3-30B-A3B, Mixtral 8x7B o DeepSeek-V2-Lite, pero la falta de datos del modelo evaluado impide comparar parametros activos, contexto, rendimiento o disponibilidad de forma fiable.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card solo contiene la licencia. No hay informacion sobre arquitectura, entrenamiento, datos, sesgos ni evaluaciones.
- Riesgo de alucinacion: no evaluado por el autor; sin benchmarks ni pruebas de seguridad, el riesgo es desconocido.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion, pero el autor no ha documentado si los pesos derivan de otro modelo con condiciones adicionales.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion muy reciente (diciembre de 2026): posible publicacion incompleta o en curso.
- Recomendacion: verificar la integridad de los pesos, la procedencia del checkpoint y realizar evaluaciones propias antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TRC-AI/Qwen4-Omni-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
