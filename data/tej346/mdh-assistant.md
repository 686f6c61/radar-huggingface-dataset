# Tej346/mdh-assistant

## Resumen

Alexi es un ajuste fino mediante LoRA del modelo `unsloth/Qwen2.5-0.5B-Instruct`, desarrollado por Tej Bahadur Shrestha en el marco de la asignatura Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio docente, no de un servicio oficial de la institución, orientado a demostrar el flujo completo de ajuste fino supervisado (SFT) con Unsloth sobre un modelo base pequeno y su posterior exportacion a GGUF para su uso en LM Studio o llama.cpp.

El modelo base es un transformer decoder-only de la familia Qwen2.5 en su variante Instruct de 0,5 mil millones de parametros, lo que lo situa en la categoria de modelos ultraligeros aptos para hardware de consumo. El repositorio incluye tanto el adaptador LoRA (r=16, alpha=16) como una version fusionada en cuantizacion Q8_0, ademas del registro de entrenamiento.

Su relevancia es limitada en terminos de rendimiento bruto, pero resulta util como referencia practica de un pipeline de ajuste fino completo con PEFT/Unsloth, y como ejemplo de publicacion de adaptadores pequenos y versiones GGUF para despliegue local. El autor reporta una puntuacion de desarrollo de 12 sobre 13.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | Q8_0 (GGUF); adaptador LoRA en safetensors |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-0.5B-Instruct`, un transformer decoder-only con atencion causal estandar. Sobre el se aplica un ajuste fino supervisado (SFT) con LoRA de rango 16 y alpha 16, utilizando la libreria Unsloth, que optimiza el entrenamiento de adaptadores de bajo rango mediante kernels personalizados y reduccion de memoria. El resultado se publica en dos formatos: el adaptador PEFT aislado y una version fusionada y cuantizada a Q8_0 en GGUF.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye un `trainer_state.json` con el registro de entrenamiento, pero su contenido no se detalla en la informacion disponible. No se documentan innovaciones tecnicas adicionales mas alla del uso de LoRA y Unsloth.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano de 0,5B parametros.
- Soporte de conversaciones multi-turno segun la plantilla de chat de Qwen2.5.
- Capacidades multilingues limitadas a ingles y aleman segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Demostracion docente de ajuste fino: el repositorio sirve como ejemplo reproducible de un pipeline SFT con LoRA y Unsloth sobre un modelo pequeno, util en cursos de ingenieria.
- Despliegue local en hardware modesto: la version GGUF Q8_0 permite ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp o LM Studio.
- Prototipado rapido de asistentes conversacionales en ingles y aleman: adecuado para pruebas de concepto donde el coste computacional es prioritario sobre la calidad.
- Experimentacion con adaptadores PEFT: el adaptador aislado permite cargarlo sobre el modelo base y comparar comportamientos antes y despues del ajuste.
- Evaluacion de tecnicas de cuantizacion: la publicacion conjunta de adaptador y GGUF facilita comparar fidelidad entre el adaptador original y la version fusionada.
- Base para ajustes posteriores: al ser un modelo de 0,5B, sirve como punto de partida para nuevos fine-tunings en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la puntuacion de desarrollo reportada por el autor: 12 sobre 13, sin detalle sobre el conjunto de evaluacion ni la metrica empleada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q8_0 para los pesos, mas overhead de contexto; en FP16 en torno a 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (previa conversion), PEFT/Unsloth para cargar el adaptador, vLLM y TGI para el modelo base con adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alexi (mdh-assistant) | 494 M | no disponible | no disponible | Hugging Face (adaptador + GGUF) |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (segun documentacion del modelo base) | Apache 2.0 (segun modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 tokens (segun documentacion del modelo base) | Apache 2.0 (segun modelo base) | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | 8 192 tokens (segun documentacion del modelo) | Apache 2.0 (segun documentacion del modelo) | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de su documentacion publica y no de la informacion proporcionada en esta ficha; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Modelo de 0,5B parametros: capacidad de razonamiento y conocimiento factual muy limitada en comparacion con modelos de mayor tamano.
- Riesgo elevado de alucinacion, especialmente en tareas que requieren conocimiento especifico o calculo.
- Idiomas limitados a ingles y aleman segun la model card; el rendimiento en castellano no esta garantizado.
- Licencia no especificada en la informacion disponible: no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- Es un ejercicio docente, no un servicio oficial de la MDH; no debe presentarse como producto institucional.
- Sin datos publicados sobre sesgos, composicion del dataset de entrenamiento ni evaluacion estandarizada.
- La puntuacion de desarrollo (12/13) carece de contexto metodologico y no es comparable con benchmarks publicos.
- El contexto maximo no esta documentado en la model card; se asume el del modelo base, pero debe verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tej346/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
