# Thox-ai/ThoxPhi-3.8B

## Resumen

ThoxPhi-3.8B es un ajuste fino (SFT) del modelo microsoft/Phi-4-mini-instruct desarrollado por Thox-ai, orientado a responder preguntas sobre productos y hechos corporativos de THOX. Se publica como un modelo de generacion de texto de 3,8B de parametros con pesos fusionados (merged) en bf16 y versiones cuantizadas GGUF (Q4_K_M y Q8_0) listas para ejecucion local con llama.cpp y Ollama.

El modelo parte de la arquitectura Phi-3/Phi-4-mini de Microsoft, con una ventana de contexto de 32.768 tokens segun la model card, y se ha entrenado mediante un adaptador LoRA (r32) sobre el corpus THOX Wave B, un dataset de hechos canonicos de la compania. El objetivo es que el asistente responda con precision sobre productos THOX (ThoxMini, ThoxClip, ThoxKey), decline lo que la empresa no ha publicado y evite la fabricacion de datos.

Su relevancia actual reside en su enfoque local-first y on-device: con 2,49 GB en cuantizacion Q4_K_M y un pico de RAM medido de 6.815 MB, esta disenado para ejecutarse en dispositivos de borde con 8-12 GB de memoria (Allwinner A733, host PC). La model card advierte, no obstante, que el ajuste degrada las capacidades de razonamiento general respecto al modelo base y que su estado es "BASELINE ESTABLISHED — NOT PROMOTED", con 3 de 6 en la sonda de promocion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4-mini, base microsoft/Phi-4-mini-instruct) |
| Parametros totales | 3,8B (segun denominacion del modelo; alcance no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (2,49 GB), Q8_0 (4,08 GB), bf16 (safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards: 4,90 GB y 2,77 GB), GGUF (Q4_K_M y Q8_0) |

## Arquitectura y entrenamiento

ThoxPhi-3.8B es un modelo transformer derivado de microsoft/Phi-4-mini-instruct, la linea de modelos pequenos de Microsoft basada en el diseno Phi-3. El proceso de adaptacion consistio en entrenar un adaptador LoRA de rango 32 (r32) sobre el corpus de factibilidad THOX Wave B (dataset Thox-ai/thox-factory-sft-v5) y fusionarlo en los pesos completos, generando una build bf16 que despues se cuantizo a GGUF.

El ajuste es claramente SFT (supervised fine-tuning) centrado en factualidad: el modelo aprende a responder preguntas sobre productos y datos de compania THOX desde hechos canonicos, a rechazar preguntas sobre informacion no publicada y a detener la generacion en lugar de divagar hacia fabricaciones. La model card no reporta datos sobre RLHF, DPO, numero de tokens de entrenamiento ni composicion detallada del dataset, por lo que esa informacion no esta disponible. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas concisas (la mediana de tokens de respuesta se reduce de 116 a 77 en GSM8K y de 151 a 98 en MATH respecto al base).
- Respuesta factual sobre productos y compania THOX a partir de hechos canonicos.
- Rechazo controlado de preguntas fuera de ambito (100% de no-llamada cuando ninguna herramienta aplica).
- Capacidades basicas de matematicas y razonamiento heredadas del base, aunque degradadas por el fine-tuning (GSM8K 63,3%, MATH L1-4 38,0%).
- Capacidades de conocimiento general (ARC-Challenge 78,0%).
- Soporte de tool calling / function calling: no operativo en las pruebas (0% de llamadas nativas y 0% de coincidencia exacta en 146 prompts de function calling).
- Multilingue: limitado a ingles; no se reportan otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente de producto THOX on-device: desplegado en ThoxMini, ThoxClip o ThoxKey, responde a usuarios finales sobre especificaciones, compatibilidad y funciones de los dispositivos ThoxMini, ThoxClip y ThoxKey usando los hechos canonicos del corpus de entrenamiento.
- Atencion al cliente con contexto largo: con 32.768 tokens de ventana, puede mantener conversaciones multi-turno extensas en las que el cliente acumula preguntas e historial, y decline correctamente lo que la empresa no ha publicado.
- Chatbot de soporte con rechazo controlado: el 100% de no-llamada cuando no hay herramienta aplicable lo hace adecuado para flujos donde importa no inventar respuestas ni invocar funciones inexistentes.
- Documentacion tecnica asistida: puede resumir y responder preguntas sobre manuales internos de THOX que se inyecten en el contexto, aprovechando el prompt de grounding disenado para el modelo.
- Asistente offline en dispositivos de borde: con Q4_K_M (2,49 GB) y 6.815 MB de pico de RAM, encaja en dispositivos con 8-12 GB de memoria (Allwinner A733, host PC), sin conexion a la nube.
- Prototipado de agentes con salida concisa: sus respuestas cortas (mediana de 77 tokens en GSM8K) lo hacen viable para pipelines donde la latencia y el ancho de banda importan mas que la profundidad de razonamiento.
- Evaluacion de contingencia: aunque no debe usarse para matematicas ni razonamiento general, puede servir como fallback ligero en entornos con restricciones severas de recursos donde el modelo base no cabe.

## Benchmarks y rendimiento

Evaluacion estandar THOX (una ejecucion el 2026-12-29, 150 items por set, Ollama 0.40.26, seed por item, sin modo thinking, prompt de sistema plano, Apple M4 Pro):

| Test | Base (Phi-4-mini-instruct) | ThoxPhi-3.8B |
|---|---|---|
| GSM8K accuracy | 74,7% | **63,3%** |
| MATH L1-4 accuracy | 58,0% | **38,0%** |
| ARC-Challenge accuracy | 82,0% | **78,0%** |
| Tool calls: llamada nativa | 0,0% | **0,0%** |
| Tool calls: coincidencia exacta | 0,0% | **0,0%** |
| No llamada cuando no aplica herramienta | 100,0% | **100,0%** |
| GSM8K median reply tokens | 116 | **77** |
| MATH median reply tokens | 151 | **98** |
| ARC median reply tokens | 9 | **9** |

Notas: la model card indica que el modelo puntua por debajo de su base en GSM8K, MATH L1-4 y ARC-Challenge, que el fine-tuning se hizo para responder sobre productos THOX y que para matematicas o razonamiento general conviene usar el base. El cero en tool calls se debe a que tanto este modelo como el base responden en texto a traves de Ollama, no a un efecto del fine-tune. La THOX facts gate (47/49, set de desarrollo) y la sonda de promocion (3/6) se midieron antes y no se repitieron. Los conjuntos son pequenos: ±4 puntos con 150 items y ±7 con 50.

## Requisitos de hardware

- VRAM para inferencia (estimacion segun cuantizacion): Q4_K_M ~2,5-7 GB, Q8_0 ~4,1-9 GB, bf16 ~8-14 GB. Los picos medidos en dispositivos THOX son de 6.815 MB con Q4_K_M a 32.768 tokens de contexto.
- GPU recomendadas: no se reportan especificamente; por tamano cabe en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 con holgura.
- Compatibilidad con consumer GPU: si, cabe en cualquier GPU con 8 GB o mas en Q4_K_M, y en 6-8 GB en cuantizaciones agresivas.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run Thox-ai/thoxphi-3.8b`), transformers (safetensors bf16), text-generation-inference y endpoints compatibles (tags de la model card).
- Dispositivos de borde validados: ThoxMini (Allwinner A733, 12 GB), ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB) y ThoxKey (host PC, 8 GB asumidos).
- Latencia y throughput: no disponible. La evaluacion se ejecuto en Apple M4 Pro, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K / MATH L1-4 / ARC-C) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxPhi-3.8B | 3,8B | 32.768 | 63,3% / 38,0% / 78,0% | MIT | Hugging Face + Ollama |
| microsoft/Phi-4-mini-instruct (base) | ~3,8B | 32.768 | 74,7% / 58,0% / 82,0% | MIT | Hugging Face + Ollama |
| Phi-3-mini | 3,8B | 4.096-128K | No disponible en la informacion | MIT | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | No disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa directa mas relevante es con el modelo base: ThoxPhi-3.8B sacrifica entre 11 y 20 puntos en razonamiento y matematicas para especializarse en factualidad de productos THOX. La model card no aporta datos de benchmarks de Qwen2.5-3B ni de Phi-3-mini, por lo que la comparacion con esos modelos no puede establecerse con cifras.

## Limitaciones y advertencias

- Degradacion de capacidades: el fine-tuning empeora GSM8K (74,7% a 63,3%), MATH L1-4 (58,0% a 38,0%) y ARC-C (82,0% a 78,0%) respecto al base. Para matematicas y razonamiento general se recomienda el modelo base.
- Tool calling no operativo: 0% de llamadas nativas y 0% de coincidencia exacta en 146 prompts de function calling. No debe usarse en flujos que dependan de invocacion de herramientas.
- Estado no promovido: "BASELINE ESTABLISHED — NOT PROMOTED". La sonda de promocion de 6 prompts arroja 3/6, por debajo del umbral de promocion. Los artefactos llevan esta marca en todas las superficies.
- Idioma: solo ingles. No hay soporte multilingue, lo que lo inutiliza para castellano u otros idiomas sin desarrollo adicional.
- Dependencia del prompt de grounding: la evaluacion se hizo sin el prompt de persona de la pagina, de modo que los numeros miden los pesos y el template, no el rendimiento con el prompt de produccion. El modelo esta pensado para ejecutarse con su prompt de grounding; sin el, el comportamiento no esta caracterizado.
- Riesgo de alucinacion: aunque se entreno para declinar y detenerse, la model card reconoce fallos en la sonda de promocion (3/6) y en la facts gate (47/49). Cualquier despliegue en produccion debe validar respuestas factuales contra la base canonica.
- Alcance del modelo: especializado en hechos de THOX; fuera de ese dominio su utilidad es limitada y su rendimiento general esta por debajo del base.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base microsoft/Phi-4-mini-instruct.
- Licencia: MIT, permite uso comercial sin restricciones conocidas; no obstante, la procedencia de los hechos THOX y su posible uso como material propietario debe verificarse con el titular.
- Tamanos de evaluacion pequenos (150 items): diferencias de ±4 a ±7 puntos no son significativas.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxPhi-3.8B
- Repo fusionado (citado en model card): https://huggingface.co/Thox-ai/ThoxPhi-3.8B-Merged
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Ollama: `ollama run Thox-ai/thoxphi-3.8b` (imagen `Thox-ai/thoxphi-3.8b:latest`)
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
