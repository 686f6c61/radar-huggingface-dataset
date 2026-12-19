# Vaishnavidm/BlindSpot-AI-4B

## Resumen

BlindSpot AI 4B es un adaptador LoRA de rango 32 publicado por Vaishnavidm sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es revisar propuestas de software en ingles contra una checklist suministrada por el usuario y generar, para cada posible laguna detectada, una pregunta de seguimiento estructurada en JSON. No es un modelo de proposito general: es un ajuste fino orientado a una tarea concreta de revision de propuestas con salida estructurada.

El adaptador se distribuye como pesos PEFT (safetensors, 0,2 GB) y requiere cargarse junto al checkpoint base Qwen/Qwen3.5-4B. La relevancia practica reside en su enfoque: en lugar de intentar responder, el modelo produce hallazgos categorizados con evidencia literal de la propuesta, un identificador de criterio de la checklist y una pregunta de aclaracion, lo que facilita la integracion en flujos de revision asistida por humanos.

La evaluacion publicada por el autor es un piloto pequeno sobre diez ejemplos sinteticos. Frente al modelo base sin adaptador, mejora la adherencia al esquema estricto de salida (10/10 frente a 1/10) y el recall de categoria (76,9 % frente a 61,5 %), a costa de una precision ligeramente inferior (52,6 % frente a 53,3 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA rango 32, alpha 64, dropout 0; el modelo base es de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el script de evaluacion solicita FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con alpha 64 y dropout 0, entrenado sobre el transformer Qwen/Qwen3.5-4B. La configuracion exportada hace referencia a togethercomputer/Qwen3.5-4B, aunque la copia publicada apunta al checkpoint publico de Qwen utilizado en la evaluacion en Colab; segun la model card, los tensores de pesos no cambiaron.

El entrenamiento se realizo con datos sinteticos en ingles generados por una herramienta denominada Adaptive Data, con 1.000 filas derivadas de 100 filas fuente, 800 ejemplos similares y 100 tareas relacionadas. El ajuste supervisado de instrucciones lo realizo AutoScientist. El registro de entrenamiento termina en la epoca 3, paso 75, y la mejor tasa de victoria de AutoScientist fue del 63,04 %, medida de forma separada del piloto de evaluacion. No se detallan el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Revision de propuestas de software en ingles contra una checklist proporcionada por el usuario.
- Generacion de salida JSON estructurada con un array `findings`; cada entrada incluye `category`, `evidence`, `criterion_id`, `explanation` y `question`.
- Deteccion de informacion ausente: usa un identificador de la checklist y una lista de evidencia vacia.
- Citas literales de la propuesta para las categorias que no son de informacion ausente, con `criterion_id` nulo.
- Generacion de una pregunta de seguimiento por cada laguna potencial detectada.
- Soporte de modo thinking desactivado en la evaluacion (el script de revision fija thinking deshabilitado y decodificacion greedy).
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni matematicas avanzadas.

## Casos de uso

- Revision previa de propuestas tecnicas internas: el modelo recibe una propuesta en ingles y una checklist de requisitos, y devuelve hallazgos con evidencia citada y preguntas para el autor. Es adecuado porque su salida JSON permite renderizar los hallazgos en una interfaz de revision.
- Control de calidad de documentos de diseno: se puede usar para senalar requisitos no cubiertos (por ejemplo, funcionamiento offline o intervalos de copia de seguridad) antes de que la propuesta pase a aprobacion humana.
- Asistencia a revisores humanos: las preguntas generadas por el modelo sirven como borrador de comentarios para el revisor, que debe validar cada hallazgo contra el texto original.
- Deteccion de supuestos ocultos: el modelo esta disenado para marcar informacion ausente con `criterion_id` de la checklist y evidencia vacia, lo que ayuda a localizar afirmaciones no justificadas (aunque el piloto muestra que fallo los tres casos de supuestos ocultos).
- Integracion en pipelines de documentacion: al producir JSON estricto (10/10 en el piloto frente a 1/10 del base), puede conectarse a validadores de esquema y a sistemas de tickets sin postprocesado complejo.
- Evaluacion comparativa de propuestas: dado un conjunto de propuestas y una checklist comun, el modelo permite generar hallazgos homogeneos para priorizar cuales requieren mas informacion antes de avanzar.
- Formacion de equipos de ingenieria: las preguntas de seguimiento generadas pueden usarse como guia en sesiones de revision de requisitos, siempre con supervision humana.

## Benchmarks y rendimiento

Resultados del piloto publicado por el autor sobre diez ejemplos sinteticos, con decodificacion greedy, thinking desactivado y limite de 1.536 tokens de salida. La linea base es Qwen/Qwen3.5-4B sin adaptador.

| Metrica | Qwen (base) | BlindSpot |
|---|---:|---:|
| Precision de categoria | 53,3 % | 52,6 % |
| Recall de categoria | 61,5 % | 76,9 % |
| F1 de categoria | 57,1 % | 62,5 % |
| Esquema de salida estricto | 1/10 | 10/10 |
| Propuestas limpias aceptadas correctamente | 0/4 | 0/4 |

Las puntuaciones de categoria cuentan pares unicos de propuesta y categoria sobre diez ejemplos sinteticos, aceptando tanto arrays sin envolver como objetos con `findings` para la deteccion. La puntuacion de esquema exige el envoltorio, los tipos de campo y la estructura de evidencia. Las 14 citas de BlindSpot coincidieron exactamente con el texto fuente. El autor advierte que coincidir en el texto no demuestra que el hallazgo este justificado.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en disco; el requisito real de VRAM lo determina el modelo base Qwen/Qwen3.5-4B.
- El script de evaluacion solicita FP16, lo que implica cargar el modelo base en precision media; no se publican cifras de VRAM medidas.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo; por el tamano del base (4B) es plausible en GPU de consumo con cuantizacion, pero no hay datos en la informacion disponible.
- Opciones de despliegue: el autor proporciona `review.py` con PyTorch sobre un runtime CUDA limpio y `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. La unica comparacion documentada es contra el modelo base Qwen/Qwen3.5-4B sin adaptador (ver seccion de benchmarks).

## Limitaciones y advertencias

- El piloto es pequeno (diez ejemplos sinteticos) y las etiquetas pueden ser ambiguas; los resultados no son concluyentes.
- BlindSpot genero siete hallazgos sobre cuatro referencias limpias y no acepto correctamente ninguna propuesta limpia (0/4), igual que el modelo base.
- Fallo los tres casos de supuestos ocultos del piloto.
- Puede solicitar evidencia mas alla de la checklist.
- No se debe automatizar la aceptacion ni el rechazo de propuestas con este modelo; cada hallazgo debe revisarse contra el texto original.
- Solo se ha evaluado en ingles.
- Riesgo de alucinacion en las citas y justificaciones: aunque las 14 citas coincidieron con el texto fuente, coincidir literalmente no implica que el hallazgo sea valido.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse.
- El hardware, las versiones de librerias y las revisiones del checkpoint pueden alterar los resultados; el autor recomienda guardar las metricas originales antes de re-puntuar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vaishnavidm/BlindSpot-AI-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuracion exportada referenciada: togethercomputer/Qwen3.5-4B (no se proporciona URL directa en la informacion disponible)
- Evaluacion detallada: archivo `evaluation.html` incluido en el repositorio del modelo
- Scripts de ejecucion y puntuacion: `review.py`, `score.py` y `requirements.txt` en el repositorio del modelo
