# SDLC-Corp/Conversational-AI

## Resumen

Conversational-AI es un adaptador LoRA de QLoRA, desarrollado por SDLC-Corp, que afina el modelo base Qwen/Qwen3-4B-Instruct-2507 para conversacion multilingue en ingles, hindi y marati. El proyecto se presenta explicitamente como una demo de aprendizaje y no como un modelo de produccion ni comercial. El repositorio de Hugging Face contiene unicamente el adaptador (unos 0,1 GB), no los pesos completos del modelo base.

El modelo resuelve un caso acotado: mantener conversaciones cortas de caracter general (saludos, charla cotidiana, preguntas de conocimiento general e instrucciones) en tres idiomas, con soporte de conversaciones multiturno. Su relevancia es limitada y de caracter educativo: demuestra un flujo completo de QLoRA con TRL SFTTrainer, cuantizacion 4-bit NF4 y despliegue con interfaz Gradio, entrenado en una unica GPU Tesla T4 de Kaggle.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507 (transformer denso de 4.000 millones de parametros), sobre la que se aplican adaptadores LoRA de rango 16 en todas las capas lineales. El contexto maximo de entrenamiento fue de 1024 tokens. La licencia del adaptador no esta declarada en la informacion disponible, aunque la model card indica que el modelo base es Apache-2.0 segun su tarjeta oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) con adaptadores LoRA |
| Parametros totales | 4B en el modelo base; adaptador LoRA de aproximadamente 126 MB |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (longitud maxima de secuencia usada en entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | Base en 4-bit NF4 con doble cuantizacion y computo FP16 durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr) |
| Licencia | no disponible para el adaptador; el modelo base es Apache-2.0 segun su model card |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el adaptador se distribuye tambien como ZIP en GitHub Releases |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros, y le aplica un ajuste fino con QLoRA: el modelo base se carga cuantizado en 4-bit NF4 con doble cuantizacion y computo en FP16, y se entrenan adaptadores LoRA de rango 16, alpha 32 y dropout 0,05 en todas las capas lineales. El entrenamiento se realizo con TRL SFTTrainer, durante 2 epocas, con tasa de aprendizaje 2e-4, batch efectivo de 4 (batch 1 por dispositivo con acumulacion de gradiente 4), longitud maxima de 1024 tokens y calculo de perdida solo sobre los tokens del asistente (assistant_only_loss=True). Se guardaron checkpoints cada 15 pasos, conservando los 2 ultimos.

El dataset consta de 200 conversaciones cortas en formato de mensajes (system, user, assistant): 180 de entrenamiento (63 en ingles, 63 en hindi, 54 en marati) y 20 de validacion (7, 7 y 6 respectivamente). El contenido cubre saludos, conversacion cotidiana, preguntas de conocimiento general, seguimiento de instrucciones y 40 conversaciones multiturno. Todos los ejemplos usan el mismo system prompt. La model card advierte que los ejemplos fueron redactados por IA y no han sido revisados por hablantes nativos de hindi ni de marati, por lo que pueden contener errores de redaccion y de hechos.

El entrenamiento se completo en una Tesla T4 de Kaggle en 90 pasos de optimizador, con perdida de 0,3545 en entrenamiento y 0,6411 en evaluacion, y precision de tokens del 89,96% en entrenamiento y 82,46% en evaluacion. No se ha realizado comparacion antes/despues frente al modelo base ni evaluacion humana de la calidad en hindi y marati.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y marati.
- Conversaciones multiturno: 40 de las 200 conversaciones del dataset son de varios turnos.
- Seguimiento de instrucciones y respuesta a preguntas de conocimiento general.
- Saludos y charla cotidiana con un system prompt fijo.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion.
- Capacidades multilingues limitadas a los tres idiomas indicados; no hay evidencia de soporte para otros.

## Casos de uso

- Demo educativa de QLoRA: el proyecto sirve para reproducir un flujo completo de ajuste fino eficiente en una GPU T4, desde la preparacion del dataset hasta la inferencia con interfaz Gradio.
- Chatbot de prueba en ingles, hindi y marati: el adaptador puede cargarse sobre Qwen3-4B-Instruct-2507 para mantener conversaciones cortas de caracter general en esos tres idiomas, con respuestas limitadas al estilo del dataset de entrenamiento.
- Evaluacion de tecnicas PEFT: util como referencia para comparar configuraciones de LoRA (rango 16, alpha 32, todas las capas lineales) y de cuantizacion 4-bit NF4 en un modelo de 4B.
- Prototipado de interfaces conversacionales: la aplicacion Gradio incluida (app/app.py) permite probar la interaccion usuario-asistente y el modo de vista previa sin cargar el modelo.
- Investigacion sobre multilingue de bajos recursos: el dataset de 200 conversaciones en hindi y marati, aunque no revisado por hablantes nativos, puede servir como punto de partida para estudiar el comportamiento de modelos ajustados en idiomas indios.
- Base para experimentos de ajuste adicional: al ser un adaptador LoRA independiente, puede combinarse o sustituirse por otros adaptadores sobre el mismo modelo base en pipelines de investigacion.
- No se recomienda su uso en atencion al cliente en produccion, generacion de codigo, matematicas ni tareas que requieran tool calling, dado que no hay evidencia de esas capacidades y el autor lo declara como demo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento y evaluacion sobre el propio conjunto de validacion de 20 conversaciones:

| Metrica | Entrenamiento | Evaluacion |
|---|---|---|
| Perdida | 0,3545 | 0,6411 |
| Precision de tokens | 89,96% | 82,46% |

La propia model card advierte que el conjunto de evaluacion es muy pequeno (20 conversaciones) y que la perdida de evaluacion es superior a la de entrenamiento, por lo que estas cifras son una indicacion aproximada y no un benchmark. No hay comparacion antes/despues con el modelo base ni evaluacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 4B parametros; en FP16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion 4-bit (NF4) alrededor de 3-4 GB, mas el adaptador LoRA (aproximadamente 126 MB). No se proporcionan cifras oficiales en la informacion.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 (16 GB) de Kaggle en FP16; para inferencia son adecuadas GPUs consumer con 8 GB o mas en cuantizacion 4-bit.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en cuantizacion 4-bit; en FP16 se recomienda 12 GB o mas.
- Opciones de despliegue: el proyecto usa transformers con PEFT y bitsandbytes, y una interfaz Gradio (app/app.py); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDLC-Corp/Conversational-AI | 4B (base) + adaptador LoRA | 1024 tokens en entrenamiento | Ajuste QLoRA conversacional en en/hi/mr | Adaptador no disponible; base Apache-2.0 | Hugging Face y GitHub |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion | Modelo base instructivo general | Apache-2.0 segun su model card | Hugging Face |
| Otros modelos de 4B multilingues | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otras alternativas de la misma categoria. Frente a Qwen3-4B-Instruct-2507, el adaptador anade un ajuste especifico para conversacion en ingles, hindi y marati, pero no se ha medido si mejora o empeora el rendimiento del base.

## Limitaciones y advertencias

- Proyecto declarado por el autor como demo de aprendizaje, no apto para produccion ni uso comercial.
- Dataset de solo 200 conversaciones, con 20 en validacion; los resultados no son un benchmark.
- Los ejemplos en hindi y marati fueron redactados por IA y no han sido revisados por hablantes nativos; pueden contener errores de redaccion y de hechos.
- No se ha comparado el rendimiento antes y despues del ajuste frente al modelo base.
- La perdida de evaluacion (0,6411) es superior a la de entrenamiento (0,3545), lo que sugiere sobreajuste o baja generalizacion.
- Longitud de contexto de entrenamiento limitada a 1024 tokens; conversaciones mas largas pueden degradar la calidad.
- Riesgo de alucinacion: no evaluado; el modelo base puede generar informacion incorrecta y el ajuste no lo mitiga.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia del adaptador no declarada; aunque el base es Apache-2.0, el uso comercial del adaptador no esta autorizado explicitamente.
- El adaptador no esta incluido en el repositorio de GitHub; se distribuye como ZIP en GitHub Releases, lo que anade un paso manual de descarga.
- Soporte de tool calling, agentes, vision y audio no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SDLC-Corp/Conversational-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo en GitHub: https://github.com/shreeyyaa/ConversationalAI
- Release del adaptador (ZIP): https://github.com/shreeyyaa/ConversationalAI/releases/tag/v1.0.0
- Guia de formato del dataset: https://github.com/shreeyyaa/ConversationalAI/blob/main/data/README.md
