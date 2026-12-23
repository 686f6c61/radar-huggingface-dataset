# smartowl02/d3-lite-w52-ft

## Resumen

D3 lite w52 ft es un modelo de lenguaje de 852,98 millones de parametros derivado de Qwen/Qwen3.5-0.8B mediante un ajuste fino con LoRA de rango 64 que posteriormente se fusiono en los pesos base. Lo publica el usuario smartowl02 bajo licencia Apache 2.0 y corresponde a la iteracion semanal "D3 lite soup 2026-w52", un experimento de ajuste sobre la familia Qwen3.5 en su variante mas pequena.

El modelo se presenta como un "body" de tipo soup-pool, es decir, un punto de partida afinado con datos heterogeneos: respuestas de un profesor denominado Zils Relay y resultados de eventos publicos (categorias de arXiv, fusiones en Gerrit, revisiones y reversiones en Wikipedia). El objetivo declarado es reforzar el comportamiento en tareas de clasificacion y prediccion de resultados observables en comunidades tecnicas y enciclopedicas, no tanto la generacion abierta generalista.

Su relevancia es limitada pero concreta: ocupa el nicho de modelos sub-1000M con licencia permisiva y pesos safetensors, lo que permite ejecutarlo en hardware de consumo y adaptarlo con coste minimo. No obstante, la ausencia de descargas, benchmarks y documentacion detallada implica que cualquier uso en produccion debe validarse empiricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (etiqueta `qwen3_5` con `custom_code`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,85 mil millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 64, que despues se fusiono en los pesos originales, de modo que la inferencia no requiere adaptadores adicionales. La etiqueta `custom_code` en el Hub indica que la carga exige `trust_remote_code=True`, ya que la arquitectura no esta integrada de serie en todas las versiones de Transformers.

Los datos de entrenamiento declarados combinan respuestas de un profesor llamado Zils Relay con resultados de eventos publicos: categorias de arXiv, fusiones en Gerrit, y revisiones y reversiones de Wikipedia. El autor lo describe como un "soup-pool body" de la iteracion semanal 2026-w52, lo que sugiere una mezcla o promedio de checkpoints, aunque no se detallan ni el numero de tokens de entrenamiento, ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en el rango propio de un modelo de ~0,85B.
- Clasificacion y prediccion de resultados observables en dominios tecnicos y enciclopedicos (categorias de arXiv, estado de cambios en Gerrit, resultado de revisiones en Wikipedia), segun los datos de entrenamiento declarados.
- Razonamiento basico y respuesta a preguntas, heredados del modelo base Qwen3.5-0.8B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (etiquetas think) o capacidades de vision/audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion de articulos cientificos por categoria de arXiv: el ajuste con resultados de arXiv permite usar el modelo como clasificador ligero en pipelines de ingestas documentales, con coste de inferencia minimo en CPU o GPU de gama baja.
- Prediccion de resultado de revisiones en Gerrit: integrar el modelo como componente de triaje que estime si un cambio propuesto sera fusionado o rechazado, ayudando a priorizar la revision humana.
- Analisis de ediciones en Wikipedia: estimar la probabilidad de que una edicion sea revertida, como senal auxiliar en herramientas de control de calidad de contenido.
- Destilacion y generacion de datos sinteticos: al haber sido afinado con respuestas de un profesor (Zils Relay), puede servir como generador de etiquetas para construir datasets de entrenamiento en tareas de prediccion de eventos.
- Prototipado local en hardware de consumo: con 852M de parametros y pesos safetensors, cabe en GPUs de 8-12 GB en precision completa y en GPUs de 4-6 GB cuantizado a 8 bits, ideal para experimentos sin infraestructura dedicada.
- Base para ajustes especificos: al ser un fine-tune fusionado con licencia Apache 2.0, se puede emplear como punto de partida para LoRA adicionales en dominios concretos sin restricciones comerciales.
- Evaluacion comparativa de tecnicas de model soup: util como referencia reproducible para estudiar el efecto de la mezcla de checkpoints semanales en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en fp16/bf16 con los pesos safetensors publicados; en torno a 0,9-1,0 GB con cuantizacion de 8 bits y 0,5-0,6 GB con cuantizacion de 4 bits (estimaciones teoricas; no se han publicado ficheros GGUF).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 3060) es suficiente en cuantizacion; en precision completa basta con 2-3 GB, por lo que tambien funciona en GPUs de portatil.
- Cabe en GPU consumer: si, en practicamente toda la gama actual y en iGPU con memoria unificada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (obligatorio por la etiqueta `custom_code`); vLLM, llama.cpp, Ollama y TGI dependen de que la arquitectura `qwen3_5` este soportada en la version utilizada, lo cual no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smartowl02/d3-lite-w52-ft | 852,98M | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen3-0.6B | 0,6B | no disponible | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B | 1,2B | no disponible | Llama 3.2 Community License | Hugging Face, ampliamente usado |

La comparativa se limita a tamano, licencia y disponibilidad porque no hay datos de rendimiento publicados para el modelo objeto de la ficha. Frente al modelo base, D3 lite w52 ft anade un ajuste especifico en prediccion de eventos tecnicos, a costa de una documentacion mucho menor y de cero validacion publica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; los datos de entrenamiento (arXiv, Gerrit, Wikipedia) sesgan el modelo hacia dominios tecnicos y angloparlantes, con posible infrarepresentacion de otros ambitos.
- Riesgo de alucinacion: presente como en cualquier modelo de ~0,85B; la ausencia de benchmarks impide cuantificarlo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan especificados en la model card; no asumir multilingue sin evaluacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, el modelo base Qwen3.5-0.8B tambien es Apache 2.0, por lo que no hay conflicto conocido.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no incluye benchmarks, requiere `trust_remote_code=True` (riesgo de ejecucion de codigo remoto si no se audita), y su nombre ("soup-pool body") sugiere un checkpoint experimental de una serie semanal, no una version estable.
- No se han publicado ficheros cuantizados ni plantillas de chat; cualquier integracion en produccion exige validar formato de prompt y comportamiento antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smartowl02/d3-lite-w52-ft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
