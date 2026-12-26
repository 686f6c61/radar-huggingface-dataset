# RockTheBoat/poziomka-instruct-OPRD-Link-v04-100

## Resumen

Poziomka Instruct OPRD-Link v04-100 es un checkpoint experimental de 4.119.797.632 parámetros publicados por RockTheBoat sobre el modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`. Se presenta como un piloto de pesos estáticos de destilación de conocimiento por superficies (knowledge distillation) tras 100 pasos de entrenamiento del denominado Run15, con routers congelados y sin datos de pipeline declarados. El modelo emplea la arquitectura `bailing_moe`, un transformer de mezcla de expertos, y está orientado al idioma polaco (`pl`).

Su relevancia es limitada y de naturaleza técnica: los metadatos indican 0 descargas y 0 likes, licencia no disponible y etiqueta explícita de experimental. La model card advierte de que el código Bailing incluido debe revisarse antes de habilitar `trust_remote_code` y de fijar una revisión concreta, lo que lo sitúa como artefacto de investigación, no como modelo listo para producción.

El entrenamiento combina por actualización 64 respuestas del estudiante con 8 conversaciones supervisadas, con un objetivo compuesto por geometría White Conditional centrada (0.02), PowerOPD global (1.0, alpha 10) y replay supervisado (0.2), con tasa de aprendizaje máxima de 5e-06. En el paso 100 la evaluación muestreada reporta K1 0.63252, K3 0.64838, truncamiento del 20.31% y respuestas en blanco del 0.00%, con NLL de prefijo fijo de 0.66898.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe (MoE, transformer de mezcla de expertos) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere código personalizado, custom_code) |

Otros datos de metadatos: tamaño del repositorio 8.2 GB, modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`, creado y actualizado el 26 de diciembre de 2026, etiquetas `moe`, `knowledge-distillation`, `oprd-link` y `experimental`, región `us`.

## Arquitectura y entrenamiento

El modelo se construye sobre el bloque `bailing_moe`, una arquitectura de mezcla de expertos con código personalizado (`custom_code`), lo que implica que la carga requiere habilitar `trust_remote_code` y revisar su implementación. Los routers permanecieron congelados durante el entrenamiento, de modo que la capacidad de enrutamiento no se adaptó en este checkpoint. No se dispone de información sobre el número de expertos, el número de expertos activos ni la composición del dataset base del modelo padre.

El procedimiento de entrenamiento es un piloto de pesos estáticos de destilación denominado OPRD-Link (Run15), ejecutado durante 100 pasos. Cada actualización combina 64 respuestas del estudiante con 8 conversaciones supervisadas. La función objetivo agrega tres términos: geometría White Conditional centrada con peso 0.02, PowerOPD global con peso 1.0 y alpha 10, y replay supervisado con peso 0.2. La tasa de aprendizaje máxima fue de 5e-06. No se indica en la documentación si hubo RLHF, DPO u otras fases de alineamiento posteriores.

## Capacidades

- Generación de texto en polaco, heredada del modelo base instruct.
- Destilación de conocimiento mediante el objetivo OPRD-Link, con evaluación reportada en métricas K1 y K3 y NLL de prefijo fijo.
- Conversación supervisada, por la presencia de replay supervisado con conversaciones en cada actualización.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües adicionales al polaco: no disponible.
- Capacidades especiales (modo thinking, visión, audio, decodificación especulativa): no disponible.

## Casos de uso

- Evaluación de técnicas de destilación: el checkpoint es un artefacto de investigación pensado para comparar objetivos OPRD-Link frente a baselines a partir de métricas como K1, K3 y NLL de prefijo fijo, con la ventaja de constituir un punto de control aislado y reproducible en el paso 100.
- Reproducción de entrenamiento: la disponibilidad del repositorio de código de entrenamiento (`adamo1139/OPRD-Link`) permite replicar la configuración (64 respuestas del estudiante, 8 conversaciones supervisadas, LR 5e-06) sobre el modelo base y verificar los resultados reportados.
- Estudio de congelación de routers en MoE: al mantener los routers fijos, sirve para medir el efecto del ajuste solo de pesos de expertos y atención sin redistribución de carga entre expertos.
- Investigación sobre ruido de generación en destilación: un truncamiento del 20.31% en la evaluación muestreada convierte este checkpoint en una referencia para diagnosticar problemas de truncamiento en muestreo.
- Base para experimentos de generación en polaco: el conjunto de datos declara únicamente `pl`, por lo que es útil como punto de partida para pruebas lingüísticas controladas en ese idioma, siempre con revisión del código Bailing antes de ejecutarlo.
- Uso educativo: la model card documenta con detalle los hiperparámetros del objetivo, lo que facilita su empleo como ejemplo didáctico de entrenamiento con destilación y replay supervisado.

## Benchmarks y rendimiento

La información disponible únicamente incluye métricas internas de evaluación muestreada del propio piloto, no benchmarks estándar. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica (paso 100) | Valor |
|---|---|
| K1 | 0.63252 |
| K3 | 0.64838 |
| Truncamiento | 20.31% |
| Respuestas en blanco | 0.00% |
| NLL de prefijo fijo | 0.66898 |

No hay comparaciones publicadas frente a modelos similares ni resultados del modelo base para contextualizar estas cifras.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, un checkpoint de 4.119.797.632 parámetros en 8.2 GB de repositorio implica que la inferencia en FP16/BF16 requiere del orden de 8 a 9 GB solo para pesos, más memoria de activaciones y caché KV no cuantificada.
- GPU recomendadas: no disponible. No se especifican A100, H100, RTX 4090 ni otros aceleradores en la documentación.
- Compatibilidad con GPU de consumo: no confirmada; no hay datos de cuantizaciones disponibles, lo que impide garantizar la ejecución en GPUs con 8, 12 o 24 GB.
- Opciones de despliegue: no disponible. Al requerir `custom_code`, los marcos estándar como vLLM, TGI, llama.cpp u Ollama no están verificados en la información disponible.
- Latencia y throughput: no disponible.
- Precaución de seguridad: revisar el código Bailing incluido antes de habilitar `trust_remote_code` y fijar una revisión concreta del repositorio.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento de alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poziomka Instruct OPRD-Link v04-100 | 4.119.797.632 | no disponible | no disponible | 0 descargas, 0 likes en el momento de la consulta |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo marcado como experimental: es un checkpoint intermedio del paso 100 de un piloto, no un entrenamiento completado.
- Licencia no disponible: sin licencia declarada no hay autorización explícita de uso comercial o redistribución, y debe consultarse con el autor antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas publicadas miden K1, K3, truncamiento y NLL, no fidelidad factual.
- Truncamiento elevado: la evaluación muestreada reporta un 20.31% de truncamientos, lo que indica una proporción notable de generaciones que no terminan correctamente.
- Idiomas: cobertura declarada únicamente en polaco (`pl`); no hay evidencia de calidad en castellano u otros idiomas.
- Longitud de contexto desconocida: no se especifica la ventana máxima soportada.
- Riesgo de seguridad por código remoto: el repositorio incluye `custom_code` y la propia model card aconseja revisar el código Bailing antes de habilitar `trust_remote_code`.
- Adopción nula: 0 descargas y 0 likes en los metadatos, sin validación comunitaria.
- Routers congelados: la garantía de que el modelo mantenga un comportamiento equilibrado de expertos no está documentada.
- Sin datos de cuantización: no es posible planificar despliegues en cuantización de 4 u 8 bits con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v04-100
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link
- Modelo base: cpral/poziomka_instruct_eksperyment_bieg15_5214 (referenciado en los metadatos del repositorio)
- Paper, blog, demo y repositorios adicionales: no disponible
