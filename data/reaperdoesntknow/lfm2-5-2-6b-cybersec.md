# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen

LFM2.5-2.6B-CyberSec es un ajuste fino del modelo base LiquidAI/LFM2.5-2.6B, publicado por el usuario reaperdoesntknow bajo licencia Apache-2.0. Se trata de un checkpoint de 2.697.198.592 parametros (aproximadamente 2,7 mil millones) orientado a generacion de texto conversacional en el dominio de la ciberseguridad, entrenado sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset. El repositorio incluye pesos en formato Transformers/Safetensors y exportaciones GGUF (F16, Q8_0 y Q4_K_M), lo que facilita su despliegue tanto en pipelines de Python como en runtimes locales basados en llama.cpp u Ollama.

El modelo se presenta explicitamente como una release de investigacion. La propia model card advierte de que no se publican resultados de benchmarks, comparaciones con la linea base ni evaluaciones de seguridad, y que la mera presencia de la etiqueta del dataset no demuestra una mejora real en capacidades de ciberseguridad. Esta honestidad metodologica es relevante: la ficha debe leerse como la de un experimento reproducible y no como la de un modelo validado para produccion.

Su interes actual reside en su tamano reducido (2,7 B), su licencia permisiva y la disponibilidad de cuantizaciones GGUF, que lo hacen accesible para pruebas locales de instrucciones de ciberseguridad y para el desarrollo de arneses de evaluacion. No obstante, carece de datos publicos sobre contexto, composicion del dataset de entrenamiento o hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI; detalles concretos de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 2.697.198.592 (aproximadamente 2,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); bloque bitsandbytes en la configuracion Transformers |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en LiquidAI/LFM2.5-2.6B, un checkpoint de la familia LFM2 de LiquidAI. La informacion proporcionada no detalla la arquitectura interna (tipo de transformer, atencion, posible hibridacion con SSM, etc.), por lo que este apartado debe considerarse incompleto. Lo que si se conoce es que el ajuste fino se realizo sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset, con formato conversacional y etiquetas de instruccion, y que el resultado se distribuye tanto en Transformers como en GGUF.

La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, si hubo RLHF/DPO, ni los hiperparametros completos. Tampoco se detallan criterios de seleccion de checkpoint ni comprobaciones de contaminacion. La configuracion Transformers incluye un bloque de cuantizacion bitsandbytes, lo que sugiere que el autor preparo el modelo para inferencia en 4 bits, aunque no se especifica si el entrenamiento se realizo con QLoRA o con tecnicas similares. La herramienta unsloth aparece entre las etiquetas, lo que apunta a un flujo de ajuste fino eficiente en memoria, pero es un indicio y no un dato confirmado en la card.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat incluida.
- Respuestas a instrucciones del dominio de ciberseguridad (conceptos, defensas, explicaciones), segun el dataset de ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local mediante llama.cpp y Ollama gracias a las exportaciones GGUF.

## Casos de uso

- Investigacion sobre respuestas de modelos pequenos a instrucciones de ciberseguridad: el modelo sirve como sujeto de estudio para comparar su comportamiento con el checkpoint base sin ajustar, tal y como propone la propia model card.
- Pruebas cualitativas locales de formato y plantilla de chat: al incluir safetensors y GGUF, permite validar como se comporta la plantilla conversacional en distintos runtimes (Transformers, llama.cpp, Ollama).
- Desarrollo de arneses de evaluacion: su tamano de 2,7 B y su licencia Apache-2.0 lo hacen util para iterar rapidamente sobre pipelines de evaluacion de modelos de seguridad sin costes elevados de computo.
- Educacion y divulgacion en ciberseguridad: puede emplearse para generar explicaciones introductorias de conceptos (defensa en profundidad, segmentacion, etc.) en entornos controlados y con revision humana.
- Comparacion de cuantizaciones: las variantes F16, Q8_0 y Q4_K_M permiten estudiar la degradacion de calidad entre precisiones en un mismo checkpoint, un caso practico para equipos que despliegan en hardware limitado.
- Prototipado de asistentes locales de consulta: con Ollama o llama.cpp, se puede integrar en un asistente de escritorio para consultas de referencia, siempre con revision y sin ejecutar comandos generados sin aislamiento.
- Generacion de material de formacion y checklists: util para borradores de guias internas de seguridad que luego un analista revisa y valida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no publica resultados de benchmark, comparaciones con linea base ni evaluaciones de seguridad, y enumera la evidencia que faltaria para sostener una afirmacion de mejora (split de test retenido, benchmarks nombrados, arnes reproducible, evaluacion de seguridad y de alucinacion, y resultados separados por cuantizacion).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (2,7 B), en F16 se situaria en torno a 5-6 GB, en Q8_0 en torno a 3 GB y en Q4_K_M en torno a 2 GB, sin contar overhead de contexto ni runtime; estas cifras son estimaciones y no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar ejecucion en GPU consumer de gama media, pero no hay confirmacion.
- Cabe en GPU consumer: previsiblemente si en modelos con 8 GB o mas en cuantizaciones Q4_K_M/Q8_0, aunque no esta verificado en la card.
- Opciones de despliegue: Transformers (con bloque bitsandbytes), llama.cpp (`llama-cli` con `--jinja`) y Ollama (`ollama run hf.co/...`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-CyberSec | 2,7 B | no disponible | Apache-2.0 | HF (safetensors + GGUF) | Ajuste fino en ciberseguridad, sin benchmarks publicados |
| LiquidAI/LFM2.5-2.6B (base) | 2,7 B | no disponible | no disponible en la informacion proporcionada | HF | Linea base sin ajuste; referencia natural de comparacion |
| Otros modelos pequenos de ciberseguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificables a partir de la informacion disponible. El unico contraste solido es con el modelo base LiquidAI/LFM2.5-2.6B, que la propia card propone como referencia.

## Limitaciones y advertencias

- El modelo puede producir instrucciones incorrectas, desactualizadas, inseguras o daninas.
- El material de ciberseguridad es inherentemente de doble uso; existe riesgo de mal uso.
- No se documentan el preprocesado, las comprobaciones de contaminacion, los hiperparametros completos de entrenamiento ni los criterios de seleccion de checkpoint.
- Las versiones cuantizadas pueden comportarse de forma distinta al checkpoint Transformers.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- No se debe ejecutar comandos generados sin revision y aislamiento.
- No debe usarse como unica base para respuesta a incidentes, divulgacion de vulnerabilidades, control de acceso u otras decisiones consecuentes.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad desaconseja su uso en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
