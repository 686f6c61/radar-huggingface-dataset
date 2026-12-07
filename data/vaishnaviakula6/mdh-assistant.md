# vaishnaviakula6/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por Vaishnavi Akula en el marco del curso Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didactico, no de un servicio oficial de la institucion, y el propio autor lo califica como tal en la model card. El modelo parte de la base instructiva de Qwen2.5 en su variante minima de 0,5 mil millones de parametros, lo que lo situa en la categoria de modelos ultraligeros aptos para entornos con recursos muy limitados.

El ajuste se realizo con la libreria Unsloth y la tecnica PEFT/LoRA con rango 16 y alpha 16, y se distribuye tanto el adaptador LoRA puro como una version fusionada en formato GGUF (Q8_0) pensada para LM Studio y llama.cpp. El modelo declara soporte para ingles y aleman, coherente con el contexto academico aleman en el que se ha desarrollado.

La relevancia de esta ficha es limitada en terminos de produccion: se trata de un artefacto educativo con cero descargas, un unico like y una puntuacion de desarrollo de 4 sobre 13 segun la propia model card. Resulta util como referencia de como se estructura un ajuste fino LoRA con Unsloth sobre un modelo pequeno, pero no como candidato para despliegues reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 494.032.768 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF Q8_0 incluido; el resto no disponible |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (Low-Rank Adaptation) sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El adaptador emplea rango 16 y alpha 16, valores habituales para ajustes ligeros sobre modelos pequenos. El entrenamiento se realizo con la libreria Unsloth, orientada a reducir el consumo de memoria y acelerar el ajuste fino, y se enmarca en la categoria SFT (supervised fine-tuning) segun las etiquetas del repositorio.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO posteriores. Tampoco se detalla si el adaptador se fusiono con los pesos base para generar el GGUF o si se aplicaron tecnicas adicionales de optimizacion. El repositorio incluye un `trainer_state.json` con el registro de entrenamiento, pero su contenido no se ha proporcionado en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y aleman, heredada de la base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo (0,5B parametros).
- Soporte de conversaciones multi-turno en formato chat, ya que la base es una variante Instruct.
- Capacidad multilingue restringida a los idiomas declarados (en, de); no se confirma soporte para castellano.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido (thinking).
- El ajuste LoRA esta orientado a un dominio concreto (asistente MDH), por lo que sus capacidades especificas dependen del dataset de entrenamiento, no detallado.

## Casos de uso

- Prototipado academico de asistentes conversacionales: el modelo sirve como ejemplo reproducible de un pipeline LoRA con Unsloth sobre un modelo pequeno, util para docencia y aprendizaje.
- Demostraciones en local con LM Studio o llama.cpp: el GGUF Q8_0 permite ejecutar el modelo en portatiles sin GPU dedicada, ideal para talleres y pruebas de concepto.
- Evaluacion de tecnicas PEFT: investigadores pueden usar el adaptador como referencia para comparar configuraciones de rango y alpha en modelos de 0,5B.
- Generacion de respuestas breves en ingles y aleman en entornos educativos, siempre que se acepte la calidad limitada de un modelo de 0,5B.
- Base para experimentos de ajuste adicional: al distribuirse el adaptador LoRA por separado, se puede reutilizar o combinar con otros adaptadores en flujos de investigacion.
- Pruebas de integracion de extremo a extremo en pipelines de inferencia (por ejemplo, validar el formato GGUF en herramientas de despliegue) antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica una puntuacion de desarrollo de 4 sobre 13, sin especificar el conjunto de evaluacion ni la metrica empleada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion Q8_0 (el GGUF ocupa aproximadamente 0,5-0,6 GB); en FP16 el modelo completo ronda 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (previa conversion), vLLM y TGI (con el modelo fusionado en safetensors), PEFT/Unsloth para cargar el adaptador sobre la base.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU y moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant (este modelo) | 494 M (LoRA sobre Qwen2.5-0.5B) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-0.5B-Instruct (base) | 494 M | hasta 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (segun documentacion) | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a la categoria de modelos ultraligeros; los datos de la base Qwen2.5 y de los alternativos provienen de su documentacion publica, no de la informacion proporcionada en esta ficha, por lo que deben verificarse en las fuentes originales.

## Limitaciones y advertencias

- Modelo educativo: el propio autor lo describe como un ejercicio didactico, no un servicio oficial de MDH, con una puntuacion de desarrollo de 4 sobre 13.
- Calidad limitada por el tamano: 0,5B parametros restringe el razonamiento, el conocimiento factual y la coherencia en conversaciones largas.
- Riesgo elevado de alucinacion, especialmente en dominios especializados y en idiomas distintos de ingles y aleman.
- Cobertura linguistica restringida a en y de; no se garantiza un comportamiento correcto en castellano.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion; conviene contactar con el autor antes de cualquier uso en produccion.
- Sin datos de benchmarks ni de dataset de entrenamiento, lo que impide evaluar sesgos y calidad de forma rigurosa.
- Contexto maximo no documentado en esta ficha; no asumir la ventana de la base sin verificacion.
- Sin soporte documentado de tool calling ni de modo agente, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaishnaviakula6/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Libreria Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Mediadesign Hochschule: https://www.mediadesign.de/
