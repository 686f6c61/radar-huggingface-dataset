# superbird-labs/a-03-solver

## Resumen

A-03 Solver es un adaptador LoRA sobre Qwen/Qwen3.5-0.8B entrenado por superbird-labs para resolver puzles aritmeticos del tipo countdown: alcanzar un numero objetivo combinando un conjunto de numeros dados, cada uno exactamente una vez, con las operaciones suma, resta, multiplicacion y division. El modelo parte de un rendimiento del 1,0 % en el conjunto de evaluacion y llega al 69,5 % tras 80 pasos de GRPO (Group Relative Policy Optimization) en una unica GPU L40S durante 67 minutos.

El interes del modelo no reside en su potencia bruta, sino en su valor como demostracion reproducible de aprendizaje por refuerzo sobre modelos pequenos. El kit completo (configuraciones, entorno, funcion de recompensa y guia) esta publicado bajo Apache-2.0, lo que permite reconstruir el entrenamiento o reapuntarlo a otra tarea. El adaptador se distribuye como pesos PEFT (safetensors) y requiere cargar el modelo base por separado.

La arquitectura subyacente, Qwen3.5-0.8B, es un transformer hibrido de 24 capas con una pauta 3:1 (18 capas de DeltaNet con compuertas y 6 capas de atencion completa) y anchura 1024. El entrenamiento se realizo con el modo de razonamiento desactivado (thinking off), de modo que todo el razonamiento que el modelo exhibe es el que aprendio a escribir explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (18 capas gated DeltaNet + 6 capas de atencion completa, 24 capas, anchura 1024) sobre Qwen3.5-0.8B; adaptador LoRA r16 |
| Parametros totales | 0,8B (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; las respuestas de entrenamiento se limitan a 1536 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida que combina capas de DeltaNet con compuertas (memoria de ejecucion rapida) y capas de atencion completa (consulta profunda), distribuidas en una pauta 3:1 sobre 24 capas con anchura 1024. Sobre esta base se entrena un adaptador LoRA de rango 16 mediante GRPO, con 16 puzles por paso y 8 rollouts por puzle, respuestas de hasta 1536 tokens y el modo de razonamiento desactivado.

Los datos de entrenamiento no provienen de un dataset: los puzles se generan de forma sintetica y todos son resolubles por construccion. La funcion de recompensa es binaria: vale 1 cuando la expresion dentro de la etiqueta answer usa exactamente los numeros dados y alcanza el objetivo, y 0 en caso contrario. El entrenamiento completo consta de 80 pasos en una sola GPU L40S (67 minutos). Una innovacion destacable es la constatacion de que el presupuesto de tokens actua como curriculo: con un limite de 1024 tokens el rendimiento subio al 61 % y cayo al 48,5 % porque los intentos largos se truncaban y puntuaban 0; con 1536 tokens el rendimiento siguio creciendo.

## Capacidades

- Razonamiento aritmetico de tipo countdown: alcanza un numero objetivo combinando numeros dados con suma, resta, multiplicacion y division, usando cada numero exactamente una vez.
- Escritura explicita de cada paso del razonamiento, lo que permite seguir y auditar el proceso.
- Generacion de texto en ingles.
- Modo de razonamiento desactivado (thinking off): no usa etiquetas think; todo el razonamiento es el texto que escribe.
- No soporta tool calling ni function calling de forma nativa.
- No esta disenado para razonamiento multi-paso generico ni para tareas de agente mas alla del puzle.
- Capacidades multilingues limitadas al ingles.
- Sin capacidades de vision ni audio.

## Casos de uso

- Demostracion didactica de aprendizaje por refuerzo: sirve para mostrar como GRPO ensena a razonar a un modelo pequeno, partiendo del 1 % y llegando al 69,5 % en una sola GPU en una hora; es util en cursos y talleres sobre RL.
- Oponente o tutor de puzles: al escribir cada paso, un estudiante puede seguir el razonamiento y detectar errores, lo que lo hace adecuado para entornos educativos de aritmetica.
- Banco de pruebas para ideas propias de RL: permite cambiar la recompensa, el presupuesto de tokens o el esquema de entrenamiento y observar que se rompe, gracias a que el kit completo es abierto.
- Reconstruccion y experimentacion reproducible: las configuraciones, el entorno y la recompensa estan publicados, de modo que un investigador puede reproducir el resultado o adaptarlo a otra tarea.
- Evaluacion de modelos pequenos en razonamiento aritmetico: util como referencia base para comparar tecnicas de RL en modelos de menos de 1B parametros.
- Prototipado en dispositivo (on-device): al ser un adaptador sobre un modelo de 0,8B, puede integrarse en entornos con recursos limitados para tareas acotadas de resolucion de puzles.
- Investigacion sobre presupuestos de tokens y truncamiento: el fenomeno documentado (la caida del 61 % al 48,5 % con 1024 tokens) sirve como caso de estudio sobre como el limite de tokens condiciona el aprendizaje.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card). Evaluacion con decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion sobre 200 puzles generados con semilla distinta.

| Modelo / checkpoint | Resueltos (200 held-out) |
|---|---|
| Base Qwen3.5-0.8B | 1,0 % |
| Paso 20 | 61,5 % |
| Paso 40 | 54,0 % |
| Paso 60 | 62,0 % |
| Paso 80 (A-03) | 69,5 % |

Comprobacion externa con transformers + peft sobre los primeros 24 puzles held-out: 0 % → 66,7 %. En esa misma comprobacion, los puzles de cuatro numeros siguen siendo dificiles (5 de 12 resueltos) frente a los de tres numeros (11 de 12).

## Requisitos de hardware

- El modelo base es de 0,8B parametros; en bfloat16 ocupa aproximadamente 1,6 GB de VRAM, y el adaptador LoRA anade una cantidad marginal.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras, con margen amplio.
- GPU recomendadas para entrenamiento: una L40S fue suficiente para completar los 80 pasos de GRPO en 67 minutos.
- Despliegue: transformers + peft (metodo documentado), y previsiblemente llama.cpp, Ollama o vLLM tras convertir el modelo fusionado, aunque no se documenta explicitamente.
- Detener la generacion en los tokens `<|endoftext|>` y `<|im_end|>`; el servidor de surogate ya lo hace.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento countdown | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A-03 Solver | 0,8B + LoRA | No disponible | 69,5 % (200 held-out) | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | 1,0 % (200 held-out) | Apache-2.0 | Hugging Face |
| cetusian/corvex-0.8b | 0,8B | No disponible | No disponible | No disponible | Hugging Face (misma publicacion) |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico de countdown: no es un modelo matematico general, sino una prueba limpia de si el RL ensena a razonar a un modelo pequeno.
- Los puzles de cuatro numeros siguen siendo dificiles (5 de 12 frente a 11 de 12 en los de tres numeros).
- Entrenamiento con una sola ejecucion y una sola semilla; la variabilidad entre semillas no esta caracterizada.
- El presupuesto de tokens es critico: con limites demasiado bajos el rendimiento se degrada porque los intentos largos se truncan y puntuan 0.
- Solo soporta ingles.
- Sin soporte de tool calling ni de agentes multi-paso.
- Riesgo de alucinacion en expresiones aritmeticas fuera del dominio de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/a-03-solver
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Publicacion alternativa: https://huggingface.co/cetusian/corvex-0.8b
- Repositorio surogate: https://github.com/invergent-ai/surogate
- Entorno countdown: https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Documentacion del kit countdown: https://docs.surogate.ai/engine/examples/kits/countdown/
- Otros modelos de la flota: https://huggingface.co/superbird-labs/l-01-document-extractor, https://huggingface.co/superbird-labs/l-02-policy-guard, https://huggingface.co/superbird-labs/l-42-galaxy-guide, https://huggingface.co/superbird-labs/a-01-function-caller, https://huggingface.co/superbird-labs/a-02-database-agent
