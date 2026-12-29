# taiger7196/Skydiver-V1-Base

## Resumen

Skydiver-V1-Base es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, publicado por el usuario taiger7196 en Hugging Face. Se trata de un modelo de 1.728.801.536 parametros (aproximadamente 1,7 mil millones) orientado, segun las etiquetas declaradas por el autor, a tareas de agente, computer-use y guardrails. El repositorio ocupa 3,5 GB y los pesos se distribuyen en formato safetensors con codigo personalizado (custom_code).

El modelo deriva de la familia LFM3 de LiquidAI, por lo que hereda la arquitectura base de dicho modelo, aunque la model card publicada es practicamente vacia (contiene unicamente "Working On It"), sin descripcion tecnica, datos de entrenamiento ni resultados de evaluacion. La relevancia actual del modelo es limitada: se trata de una publicacion muy reciente (creada el 28 de diciembre de 2026) con cero descargas y un solo "like", sin licencia ni idiomas declarados, lo que lo convierte en un artefacto experimental mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la base de LiquidAI/LFM3-1.7B; etiqueta "lfm3") |
| Parametros totales | 1.728.801.536 (aprox. 1,7 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card del modelo. Los metadatos indican que es un fine-tune de LiquidAI/LFM3-1.7B, por lo que su columna vertebral corresponde a la arquitectura LFM3 de LiquidAI, pero no se detallan capas, mecanismos de atencion ni innovaciones tecnicas concretas en la informacion disponible.

Tampoco se dispone de datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o metodos de ajuste. El unico indicio es el conjunto de etiquetas declaradas por el autor (agent, computer-use, guardrails), que sugiere que el fine-tune se ha orientado a comportamiento de agente, uso de ordenador y salvaguardas, pero no hay documentacion que lo respalde.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base LFM3-1.7B, aunque no documentada en la model card.
- Uso como agente: la etiqueta "agent" sugiere soporte para flujos de agente, sin detalle de tool calling ni function calling.
- Computer-use: la etiqueta "computer-use" indica una orientacion a interaccion con interfaces o entornos de escritorio, sin especificacion tecnica.
- Guardrails: la etiqueta "guardrails" sugiere comportamiento de salvaguarda o moderacion, no documentado.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (thinking): no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Prototipado de agentes de computer-use: el modelo puede emplearse como base experimental para tareas de control de interfaz o automatizacion de escritorio, dado el etiquetado "computer-use", siempre que se valide su comportamiento real antes de cualquier uso.
- Experimentacion con guardrails: por su etiqueta "guardrails", puede servir como punto de partida para investigar comportamientos de moderacion o rechazo, aunque no hay documentacion que garantice su eficacia.
- Fine-tuning adicional en dominios de agente: al ser un modelo pequeno (1,7 B) y con pesos safetensors, es viable continuar su ajuste en tareas especificas de agente con recursos modestos.
- Investigacion academica sobre fine-tunes de LFM3: util como caso de estudio de ajustes finos publicados sobre la familia LFM3 de LiquidAI.
- Evaluacion comparativa de modelos pequenos: puede incluirse en baterias de pruebas de modelos de ~1,7 B para medir el efecto de fine-tunes no documentados.
- Despliegue en entornos con recursos limitados: su tamano permite inferencia en GPU de consumo, si bien la ausencia de cuantizaciones publicadas obliga a generarlas localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 1,7 B en safetensors (pesos en precision completa o media), el repositorio ocupa 3,5 GB, por lo que la carga en memoria rondaria ese orden de magnitud antes de cuantizar.
- GPU recomendadas: no disponibles. Por tamano, el modelo es compatible con GPU de consumo tipo RTX 4090 o inferiores con suficiente VRAM, aunque no hay datos oficiales.
- Cabe en consumer GPU: previsiblemente si, en funcion de la cuantizacion generada localmente; no confirmado por el autor.
- Opciones de despliegue: no disponibles. Al requerir custom_code, sera necesario cargar el codigo del repositorio; no consta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Skydiver-V1-Base (taiger7196) | 1,7 B | No disponible | No disponible | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7 B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, modelo base oficial |
| Otros fine-tunes de LFM3 | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia ("Working On It"): sin descripcion de arquitectura, entrenamiento, datos ni evaluacion.
- Licencia no declarada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas no declarados: no se conoce el soporte multilingue real.
- Riesgo de alucinacion: no evaluado; al ser un fine-tune sin documentacion, el comportamiento puede desviarse del modelo base.
- Sesgos conocidos: no disponibles.
- Requiere custom_code: la carga del modelo depende de codigo personalizado del repositorio, lo que anade riesgo de seguridad y complejidad de despliegue.
- Sin cuantizaciones publicadas: habria que generarlas localmente para despliegue eficiente.
- Adopcion nula (0 descargas) y sin validacion comunitaria: no recomendable para produccion sin evaluacion propia exhaustiva.
- Longitud de contexto desconocida: limita el diseno de aplicaciones que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/taiger7196/Skydiver-V1-Base
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
