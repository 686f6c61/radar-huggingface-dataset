# superbird-labs/a-03-solver

## Resumen

A-03 Solver es un adaptador LoRA sobre el modelo base Qwen3.5-0.8B, desarrollado por superbird labs dentro de su linea de unidades de agente. El modelo esta especializado en resolver puzles de tipo countdown: alcanzar un numero objetivo combinando un conjunto de numeros dados mediante sumas, restas, multiplicaciones y divisiones, usando cada numero exactamente una vez y mostrando el razonamiento paso a paso. Su proposito no es ser un modelo de matematicas de uso general, sino demostrar de forma reproducible que el aprendizaje por refuerzo (GRPO) puede ensenar a un modelo de 0.8B a razonar de forma estructurada partiendo de una linea base de 1.0%.

La relevancia del modelo es doble. Por un lado, es un ejemplo minimo y verificable de un ciclo completo de RL: el autor publica los pesos, la receta de entrenamiento, el entorno, la funcion de recompensa y el prompt exacto. Por otro, su rendimiento final (69.5% de puzles resueltos en un conjunto de 200 held-out) sobre un modelo de menos de mil millones de parametros lo convierte en un banco de pruebas accesible para experimentar con senales de recompensa, presupuestos de tokens y esquemas de decodificacion en hardware consumer.

El modelo se distribuye como adaptador PEFT (LoRA r16) bajo licencia Apache-2.0, con pesos en safetensors, y esta pensado para ejecutarse en local u on-device. La arquitectura subyacente es un transformer hibrido de Qwen3.5 con 24 capas y un ritmo 3:1 entre capas gated DeltaNet y capas de atencion completa, con un ancho de 1024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Qwen3.5): 24 capas en ritmo 3:1, 18 gated DeltaNet + 6 atencion completa, ancho 1024 |
| Parametros totales | 0.8B (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de respuesta de hasta 1.536 tokens durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un modelo hibrido que combina 18 capas de gated DeltaNet (memoria recurrente rapida) con 6 capas de atencion completa (mirada profunda hacia atras), distribuidas en un ritmo 3:1 y con ancho de 1024. El adaptador LoRA tiene rango 16 y se entrena con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo sin critic que estima la ventaja relativa dentro de un grupo de rollouts.

El entrenamiento consistio en 80 pasos de GRPO sobre una unica GPU L40S durante 67 minutos, con 16 puzles por paso y 8 rollouts por puzle, con respuestas de hasta 1.536 tokens y el modo de razonamiento (thinking) desactivado. No se uso ningun dataset externo: los puzles se generan de forma sintetica y son solubles por construccion. La funcion de recompensa es binaria: 1 si la expresion dentro de la etiqueta answer usa exactamente los numeros dados y alcanza el objetivo, 0 en caso contrario. Una innovacion destacable es el hallazgo documentado de que el presupuesto de tokens actua como curriculo: con un limite de 1.024 tokens el modelo alcanzo 61% y luego cayo a 48.5% porque los intentos largos se truncaban y se puntuaban con cero; con 1.536 tokens el rendimiento siguio subiendo.

## Capacidades

- Razonamiento aritmetico estructurado: resuelve puzles de countdown escribiendo cada paso intermedio (prueba una combinacion, la calcula y la verifica antes de continuar).
- Generacion de expresiones verificables: termina la respuesta con la expresion final dentro de la etiqueta answer, lo que permite validacion automatica.
- Razonamiento paso a paso sin modo thinking: todo el razonamiento es el que el modelo aprendio a escribir de forma explicita.
- Generacion de texto en ingles como unica lengua declarada.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso mas alla del propio puzle.
- No dispone de capacidades de vision ni audio.
- Capacidad de ejecucion on-device por su tamano reducido (0.8B).

## Casos de uso

- Demostracion didactica de aprendizaje por refuerzo: el modelo sirve como el ejemplo minimo honesto de RL, pasando de 1.0% a 69.5% en una sola GPU y en una hora, ideal para cursos y talleres que expliquen como el RL ensena a razonar.
- Oponente o tutor de puzles: al escribir cada paso, un estudiante puede seguir (y detectar) el razonamiento del modelo, lo que lo hace util en entornos educativos de aritmetica.
- Banco de pruebas para ideas de RL: cambiando la recompensa, el presupuesto de tokens o el esquema de entrenamiento se puede observar que se rompe, como documenta el propio autor con el caso del truncado a 1.024 tokens.
- Validacion de pipelines de RL de extremo a extremo: con el entorno, la recompensa y la receta publicados, se puede reconstruir la unidad o apuntarla a una tarea propia y verificar que el ciclo completo funciona.
- Evaluacion de decodificacion y presupuestos de tokens: el modelo permite medir el impacto del limite de tokens en la calidad del razonamiento, con datos concretos de referencia (61% a 1.024 tokens frente a 69.5% a 1.536).
- Prototipado on-device: por su tamano de 0.8B y su licencia Apache-2.0, es adecuado para experimentar con inferencia local en hardware modesto antes de escalar a modelos mayores.
- Generacion de datos sinteticos de razonamiento: sus trazas paso a paso pueden servir como material de partida para destilar razonamiento en otros modelos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Modelo / checkpoint | Dataset | Metrica | Valor |
|---|---|---|---|
| Base Qwen3.5-0.8B | countdown, 200 puzles held-out generados | accuracy (solved) | 1.0% |
| step 20 | countdown, 200 puzles held-out generados | accuracy (solved) | 61.5% |
| step 40 | countdown, 200 puzles held-out generados | accuracy (solved) | 54.0% |
| step 60 | countdown, 200 puzles held-out generados | accuracy (solved) | 62.0% |
| step 80 (A-03) | countdown, 200 puzles held-out generados | accuracy (solved) | 69.5% |

Comprobacion externa con transformers + peft sobre los primeros 24 puzles held-out: 0% antes del entrenamiento, 66.7% despues. En esos 24 puzles, los de cuatro numeros siguen siendo dificiles (5 de 12 resueltos) frente a los de tres numeros (11 de 12). La decodificacion fue greedy, con el mismo prompt y presupuesto que en entrenamiento, en una sola ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (0.8B) es previsible que quepa en GPUs consumer, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA L40S; para inferencia no se especifican modelos concretos.
- Cabe en GPU consumer: si, por el tamano de 0.8B del modelo base, aunque no se detallan modelos ni cuantizaciones concretas.
- Opciones de despliegue: transformers + peft (procedimiento documentado en la model card); el servidor surogate ya gestiona las secuencias de parada. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A-03 Solver | 0.8B (base) + LoRA r16 | no disponible | 69.5% en countdown (200 held-out) | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-0.8B (base) | 0.8B | no disponible | 1.0% en countdown (200 held-out) | no disponible | Hugging Face |
| cetusian/corvex-0.8b | 0.8B | no disponible | no disponible | no disponible | Hugging Face (misma unidad, publicacion alternativa) |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo resuelve puzles de countdown; no es un modelo de matematicas de uso general.
- Puzles de cuatro numeros: siguen siendo dificiles (5 de 12 resueltos frente a 11 de 12 en los de tres numeros en la comprobacion de 24 puzles).
- Una sola ejecucion y una sola semilla: los resultados no estan verificados de forma independiente y pueden no ser reproducibles.
- Dependencia del prompt: fue entrenado con un system prompt exacto y el autor advierte que los modelos pequenos son exigentes; usar el prompt palabra por palabra.
- Dependencia del presupuesto de tokens: con limites inferiores a 1.536 tokens el rendimiento cae porque los intentos largos se truncan y se puntuan con cero.
- Idioma: solo se declara ingles.
- Riesgo de alucinacion: no se documenta de forma especifica, pero al ser un modelo pequeno especializado, fuera de su dominio puede generar expresiones incorrectas o no verificables.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe revisarse por separado.
- Modo thinking desactivado: el modelo no dispone de razonamiento interno oculto; todo el razonamiento es el texto que escribe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/a-03-solver
- Publicacion alternativa: https://huggingface.co/cetusian/corvex-0.8b
- Demo de ejecuciones reales: https://huggingface.co/spaces/cetusian/model-hangar
- Documentacion y receta completa: https://docs.superbirdlabs.com/models/a-03/
- Ejecucion offline: https://docs.superbirdlabs.com/models/a-03/#run-it
- Todos los modelos de superbird: https://superbirdlabs.com/units
- Modelos personalizados: https://superbirdlabs.com/business
- Entorno countdown: https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Motor surogate: https://github.com/invergent-ai/surogate
- Kit countdown de surogate: https://docs.surogate.ai/engine/examples/kits/countdown/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
