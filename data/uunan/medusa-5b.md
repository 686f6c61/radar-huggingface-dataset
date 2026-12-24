# Uunan/Medusa-5B

## Resumen

Medusa 5B es un modelo de generacion de texto publicado por el usuario Uunan que fusiona en un unico checkpoint los pesos de Gemma 2 2B IT (`google/gemma-2-2b-it`) y Qwen 3.5 2B (`Qwen/Qwen3.5-2B`, backbone de texto). El resultado es un modelo de aproximadamente 4.496 millones de parametros en precision bfloat16, distribuido como un unico `model.safetensors` acompanado de un unico `tokenizer.json`.

La propuesta es un experimento de la comunidad que combina dos familias de modelos pequenos para obtener un unico artefacto con capacidades multilingues (incluyendo ingles y turco). No se trata de un lanzamiento oficial de Google ni de Alibaba Cloud / Qwen, sino de una publicacion independiente que requiere un loader personalizado (`modeling_medusa.py` y `tokenization_medusa.py`) y, por tanto, `trust_remote_code=True` en `transformers`.

Su relevancia es limitada y de caracter exploratorio: el repositorio no registra descargas ni likes en el momento de la consulta, no incluye datos de entrenamiento ni evaluaciones publicadas, y su licencia hereda las restricciones de Gemma, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer fusionado (Gemma 2 + Qwen 3.5); detalles internos no disponibles |
| Parametros totales | ~4,50B (4.496.171.584) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles, turco, multilingue |
| Licencia | Gemma Terms of Use (pesos Gemma 2) + Apache 2.0 (pesos Qwen 3.5) + MIT (codigo loader) |
| Formato de pesos | `model.safetensors` (unico archivo) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una fusion de pesos ("weight merge") de dos modelos base: `google/gemma-2-2b-it` y `Qwen/Qwen3.5-2B` (este ultimo como backbone de texto). El checkpoint resultante se empaqueta con un loader propio (`modeling_medusa.py`) y un tokenizador propio (`tokenization_medusa.py`), lo que implica que la arquitectura efectiva no es exactamente la de ninguno de los dos modelos originales y depende del codigo personalizado incluido en el repositorio.

No se dispone de informacion sobre el proceso de fusion (metodo, capas combinadas, calibracion), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica indicacion tecnica es que los pesos se almacenan en bfloat16 y que la inferencia requiere al menos ~10 GB de VRAM o RAM del sistema.

## Capacidades

- Generacion de texto autoregresiva en ingles, turco y otros idiomas (etiqueta "multilingual").
- Hereda las capacidades conversacionales de Gemma 2 2B IT y del backbone Qwen 3.5 2B, aunque no se documenta su rendimiento efectivo tras la fusion.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: si, con enfasis declarado en ingles y turco.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles y turco: el modelo puede generar respuestas de texto en un unico checkpoint de ~4,5B, lo que simplifica el despliegue en entornos de investigacion con una sola carga de pesos.
- Experimentacion academica sobre fusion de modelos: sirve como caso de estudio para analizar el efecto de combinar pesos de dos familias distintas (Gemma 2 y Qwen 3.5) y evaluar la degradacion o mejora resultante.
- Generacion de texto en entornos con recursos limitados: con ~10 GB de VRAM o RAM en bfloat16, cabe en GPUs de gama media-alta y permite pruebas locales sin infraestructura de cluster.
- Evaluacion comparativa de tokenizadores: al incluir un `tokenizer.json` propio, es util para estudiar como afecta la fusion de vocabularios a la calidad de la generacion en turco e ingles.
- Base para fine-tuning exploratorio: al estar en formato `safetensors` y cargarse con `transformers`, puede servir como punto de partida para ajustes supervisados en tareas concretas, siempre respetando la licencia Gemma.
- Docencia y demostraciones tecnicas: su instalacion sencilla (`pip install transformers safetensors tokenizers accelerate`) lo hace adecuado para talleres sobre modelos personalizados y `trust_remote_code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~10 GB en bfloat16 (recomendacion explicita del autor, valida tambien para RAM del sistema).
- GPU recomendadas: no especificadas por el autor; por tamano, GPUs con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090, A100, H100) permiten cargar el modelo completo en bfloat16 con margen.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~10-12 GB de VRAM; en tarjetas de 8 GB seria necesario cuantizar, aunque no se documentan recetas de cuantizacion.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el uso de un loader personalizado puede complicar su integracion en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Medusa 5B (Uunan) | ~4,50B | No disponible | Gemma Terms + Apache 2.0 + MIT | Hugging Face, loader personalizado |
| Gemma 2 2B IT | ~2,6B | No disponible en esta ficha | Gemma Terms of Use | Hugging Face, oficial Google |
| Qwen 3.5 2B | ~2B | No disponible en esta ficha | Apache 2.0 | Hugging Face, oficial Qwen |

La comparativa se limita a los dos modelos base declarados, ya que no se dispone de datos de rendimiento de Medusa 5B ni de benchmarks que permitan contrastarlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar pesos de Gemma 2 y Qwen 3.5, es previsible que arrastre los sesgos de ambos modelos base, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no evaluado; la fusion de pesos sin datos de ajuste posterior puede degradar la fidelidad respecto a los modelos originales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se declara pero solo se detallan ingles y turco.
- Restricciones de licencia: los pesos de Gemma 2 estan sujetos a Gemma Terms of Use y a la Gemma Prohibited Use Policy, lo que condiciona el uso comercial; los pesos de Qwen 3.5 son Apache 2.0 y el codigo loader es MIT. Es necesario cumplir simultaneamente las condiciones de Gemma.
- Caveats para produccion: requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; el repo no registra descargas ni likes, no hay benchmarks ni documentacion de entrenamiento, y el modelo no esta afiliado ni respaldado por Google ni por Alibaba Cloud / Qwen. No se recomienda su uso en produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/Uunan/Medusa-5B
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Modelo base Gemma 2 2B IT: https://huggingface.co/google/gemma-2-2b-it
- Modelo base Qwen 3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia Apache 2.0 (referenciada en el repo): LICENSE-APACHE-2.0
- Licencia MIT del loader (referenciada en el repo): LICENSE-MEDUSA-MIT
- Aviso de atribucion (referenciado en el repo): NOTICE
