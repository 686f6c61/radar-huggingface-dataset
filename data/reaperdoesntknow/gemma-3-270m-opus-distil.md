# reaperdoesntknow/Gemma-3-270m-Opus-Distil

## Resumen

CIx-Gemma-3-270M Reasoning SFT es un checkpoint experimental publicado por el usuario reaperdoesntknow, derivado del modelo base google/gemma-3-270m mediante un proceso de ajuste fino disperso (sparse fine-tuning) denominado CIx, originalmente probado sobre los Liquid Foundation Models. El modelo parte de una arquitectura transformer causal de aproximadamente 270 millones de parametros (268.098.176 reales segun safetensors) y se ha adaptado sobre un conjunto de datos de razonamiento en ingles derivado de Claude Opus (angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k).

El objetivo declarado por el autor es puramente de investigacion: comprobar si una columna vertebral compacta como Gemma 3 270M puede orientarse hacia la generacion de texto con estilo de razonamiento mediante participacion selectiva de parametros, en lugar de una modificacion completa del modelo. Para ello se emplea CIxOpt, un optimizador heterogeneo personalizado que enruta actualizaciones segun el tipo y nombre del parametro (momentum de signo estilo Lion para matrices de proyeccion grandes, AdamW para parametros sensibles, enrutado adaptativo conservador para embeddings y lm-head).

Se trata de un artefacto de adaptacion experimental, no de un asistente generalista plenamente evaluado. No se han publicado resultados de benchmarks y el propio autor advierte que no debe usarse en entornos de alto riesgo ni como unico responsable de decisiones. Su relevancia actual reside en el estudio de optimizadores personalizados y estrategias de ajuste eficiente sobre modelos pequenos, no en su rendimiento como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Gemma 3, gemma3_text) |
| Parametros totales | 268.098.176 (aprox. 270M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; repo de 0,6 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma license |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer causal de la familia Gemma 3 en su variante de 270M parametros. Sobre esa base se aplica una estrategia de ajuste fino disperso (CIx) que congela o reduce el movimiento de las capas de menor nivel representacional y entrena selectivamente superficies de adaptacion de alto nivel, con el fin de preservar la estructura linguistica preentrenada y moldear el comportamiento de razonamiento y respuesta mediante actualizaciones dirigidas.

El entrenamiento utiliza el optimizador CIxOpt, que combina actualizaciones adaptativas estilo AdamW, momentum de signo estilo Lion, enrutado compatible con AdaMax, centralizacion de gradiente, weight decay desacoplado, filtrado de cautela basado en discrepancia para actualizaciones de signo y estado del optimizador en fp32 para seguridad con bf16/fp16. Los datos provienen del dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, procesado a formato chat/text-generation, con muestras vacias o malformadas filtradas y etiquetas de modelado causal con padding enmascarado con -100. No se especifican el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto causal en ingles con estilo de razonamiento (reasoning-style generation).
- Generacion de respuestas en formato prompt-respuesta e instrucciones basicas.
- Experimentacion con razonamiento ligero sobre un backbone de 270M parametros.
- Base para pruebas de optimizadores personalizados (CIxOpt) y ajuste fino disperso.
- Punto de partida para fine-tuning continuado y pruebas de ablacion frente a google/gemma-3-270m.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (solo se menciona como posible backbone de agentes pequenos en pruebas).
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre ajuste fino eficiente: comparar el checkpoint con google/gemma-3-270m para medir el efecto del ajuste disperso CIx sobre el comportamiento generativo en tareas controladas.
- Experimentos con el optimizador CIxOpt: validar el enrutado heterogeneo de actualizaciones por tipo de parametro en un backbone pequeno y reproducible.
- Generacion local de texto para prototipado: ejecutar el modelo en un portatil o equipo de gama media para pruebas de prompt-respuesta sin infraestructura dedicada, gracias a sus 270M parametros y pesos en bf16.
- Analisis educativo de comportamiento de modelos: estudiar como un modelo pequeno imita el estilo de razonamiento de un modelo mayor destilado, incluyendo la sobreproduccion de trazas de razonamiento.
- Backbone de agentes pequenos en pruebas: usar el modelo como componente de generacion en prototipos de agentes locales donde el coste computacional es critico.
- Pruebas de ablacion y fine-tuning continuado: servir como punto de partida para experimentos que midan deriva, repeticion y sensibilidad al formato de prompt en generaciones largas.
- Evaluacion de robustez y alucinacion en modelos compactos: emplear el checkpoint en baterias de prueba de factibilidad antes de considerar cualquier despliegue, dada la advertencia explicita del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB en bf16 (268M parametros); en torno a 0,3 GB en cuantizacion de 8 bits y 0,15-0,2 GB en 4 bits, aunque no se publican ficheros GGUF.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: transformers (referencia del autor con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIx-Gemma-3-270m-Opus-Distil | 268M | no disponible | Ajuste fino disperso sobre Gemma 3 270M con CIxOpt | Gemma license | Hugging Face (1764 descargas) |
| google/gemma-3-270m | 270M | no disponible | Modelo base preentrenado de Gemma 3 | Gemma license | Hugging Face |
| google/gemma-3-270m-it | 270M | no disponible | Variante instruct del base | Gemma license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Puede alucinar hechos, fechas, citas o detalles tecnicos.
- Hereda las limitaciones del modelo base google/gemma-3-270m.
- Puede sobreproducir salidas con estilo de razonamiento.
- Sensible al formato de prompt; puede repetir o derivar en generaciones largas.
- No ha sido evaluado plenamente en factualidad, seguridad, matematicas, codigo ni seguimiento de instrucciones.
- El ajuste sobre datos de razonamiento no garantiza razonamiento correcto.
- El ajuste disperso puede alterar algunos comportamientos de forma desigual y dejar otros cercanos al modelo base.
- El tamano reducido limita el conocimiento del mundo, la profundidad de razonamiento y la robustez.
- Solo entrenado en ingles.
- Licencia Gemma: uso comercial sujeto a los terminos de la licencia de Google; revisar condiciones antes de cualquier despliegue.
- No apto como unico responsable de decisiones en diagnostico medico, juicio legal, decisiones financieras, respuesta a emergencias, automatizacion ofensiva, seleccion de personal, vigilancia, infraestructura critica ni entornos que exijan exactitud factual verificada.
- Antes de cualquier despliegue se recomienda probar alucinacion, sesgo y toxicidad, comportamiento de rechazo, sensibilidad a inyeccion de prompt y comparacion lado a lado con el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Gemma-3-270m-Opus-Distil
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Dataset de entrenamiento: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
