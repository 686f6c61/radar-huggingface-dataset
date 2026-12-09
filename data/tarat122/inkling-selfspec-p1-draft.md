# tarat122/inkling-selfspec-p1-draft

## Resumen

inkling-selfspec-p1-draft es un adaptador LoRA publicado por tarat122 (equipo liderado por TarunTomar122) que convierte al modelo base thinkingmachines/Inkling-2-Mini en un modelo de borrador (draft) para decodificacion especulativa autocontenida. La innovacion clave es que no requiere un segundo modelo: el mismo checkpoint de Inkling-2-Mini, ejecutado con un solo pase de bucle (1-loop) y este adaptador fusionado, actua como borrador barato, mientras que el modelo original de 3 pases verifica las propuestas. Asi, cada token aceptado es la eleccion greedy del modelo de 3 pases, lo que preserva la precision.

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre los 120 modulos de atencion del text tower (q_proj, k_proj, v_proj, relative_position_bias, o_proj) en las 24 capas, con 30.867.456 parametros entrenables. Se entrena mediante destilacion de pases (pass distillation): el profesor es Mini a 3 loops y el alumno es Mini a 1 loop con el LoRA, usando una mezcla de KL forward y entropia cruzada sobre un corpus congelado de trazas de razonamiento verificadas por un grader.

El resultado reportado es una aceleracion de aproximadamente 1,9x en decodificacion greedy a batch 1 sobre H200, manteniendo la precision del modelo original (83,0% en un test sellado de 300 items). Es relevante ahora porque demuestra que los transformers con bucles (looped transformers) pueden adaptarse a decodificacion especulativa sin duplicar el coste de memoria de un segundo modelo, un area activa de investigacion en inferencia eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer con bucles (looped transformer); adaptador para decodificacion especulativa autocontenida |
| Parametros totales | 30.867.456 (solo el adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Inkling-2-Mini) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en bf16 segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un transformer con estructura de bucles en el que las capas 6-17 se ejecutan tres veces por token en la configuracion estandar. El LoRA (r64, alpha 128, dropout 0) se inserta en los 120 modulos de atencion del text tower a lo largo de las 24 capas, incluyendo q_proj, k_proj, v_proj, relative_position_bias y o_proj. Su uso previsto es exclusivamente con loop_num_passes = 1: en ese regimen, el modelo con el adaptador fusionado genera borradores de hasta 12 tokens, que el modelo original de 3 loops verifica en un solo forward pass.

El entrenamiento es una destilacion de pases: el profesor es Inkling-2-Mini a 3 loops sin adaptador y el alumno es el mismo modelo a 1 loop con el LoRA. La funcion de perdida combina KL forward hacia el profesor con entropia cruzada de etiquetas (alpha 0,5, temperatura 1,0) sobre un corpus congelado de trazas de razonamiento verificadas por un grader, publicado como tarat122/inkling-selfspec-p1-traces. El proceso consta de 3 epocas (450 pasos) sobre 1.237 trazas de hasta 1.024 tokens, seleccionando el mejor KL en validacion (epoca 2), seguido de un anneal de 1 epoca a learning rate 3e-5 sobre 635 trazas de hasta 512 tokens, que es el checkpoint publicado. El corpus cubre matematicas, razonamiento sobre codigo, tareas procedimentales y trazas generales, y se congelo y verifico sin solapamiento con los conjuntos de evaluacion y test.

## Capacidades

- Generacion de texto y razonamiento: el modelo base soporta razonamiento, matematicas y codigo; el adaptador preserva estas capacidades bajo verificacion de 3 loops.
- Decodificacion especulativa autocontenida: propone bloques de hasta 12 tokens con el modelo a 1 loop y los valida con el modelo a 3 loops.
- Copia de secuencias repetidas: si los ultimos 4 a 2 tokens aparecieron antes en el prompt o la salida, propone hasta 15 tokens de forma gratuita (mecanismo look2x15).
- Criterio de parada por margen: detiene el borrador cuando el margen entre el logit top-1 y top-2 cae por debajo de 3,0.
- No es un modelo autonomo: sus respuestas directas sin verificacion son menos precisas que las del modelo original.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia en produccion para Inkling-2-Mini: integrar el adaptador en un servidor de decodificacion especulativa para reducir el tiempo por respuesta de aproximadamente 116 s a 60 s en un test de 300 items, manteniendo la precision del modelo de 3 loops.
- Investigacion en decodificacion adaptativa por profundidad: usar el adaptador como banco de pruebas para estudiar como los transformers con bucles pueden reutilizar sus propios pesos como draft, sin un segundo modelo.
- Evaluacion de tecnicas de especulacion sin coste extra de memoria: desplegar el draft y el verificador en la misma GPU manteniendo los pesos base en un unico banco, como hace el harness de referencia.
- Razonamiento y matematicas de alta precision con latencia reducida: escenarios donde la exactitud del modelo de 3 loops es requisito y la latencia es el cuello de botella, como pipelines de generacion de soluciones verificadas.
- Generacion de codigo con verificacion integrada: usar el borrador para proponer bloques de codigo y el verificador de 3 loops para aceptar solo tokens que el modelo completo habria elegido.
- Reproduccion de experimentos de destilacion de pases: el corpus de trazas publicado permite reentrenar o auditar el adaptador con el mismo protocolo pre-registrado.
- Benchmarking de latencia en hardware especifico: medir ganancias de speedup en H200 o en slices MIG 3g con el harness eager de Hugging Face.

## Benchmarks y rendimiento

| Conjunto | Stock Inkling-2-Mini (3 loops) | Con el router (draft + verificacion) | Ganancia |
|---|---|---|---|
| Test sellado de 300 items | 116 s por respuesta · 83,0% | 60 s por respuesta · 83,0% | 1,92x mas rapido; 48,0% menos tiempo [45,3; 50,7] |
| 75 preguntas nuevas de razonamiento, matematicas y codigo | 126 s por respuesta · 84,0% | 65 s por respuesta · 85,3% | 1,93x mas rapido; 48,2% menos tiempo [43,5; 52,4] |
| 30 prompts de chat cotidiano | 172 s por respuesta | 112 s por respuesta | 1,54x mas rapido; 35,0% menos tiempo [24,6; 43,7] |

Datos adicionales de la model card: en el test sellado, ambos brazos aciertan 249 de 300 (delta +0,0 pts [−2,7; +2,7]); la regla pre-registrada exige un limite inferior unilateral del 95% por encima de −1,5 pts y el limite medido es −2,0 pts. En modo teacher-forced sobre 132.402 tokens del conjunto de calibracion, el token greedy del adaptador coincide con el de stock 3-loop Mini el 89,3% de las veces (89,38% tras una epoca adicional de KL puro, por debajo del umbral pre-registrado del 91,0%). Las mediciones son de batch 1, greedy, en H200 (el test sellado en slices MIG 3g de H200) con un harness eager de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 0,1 GB en safetensors y se fusiona sobre los pesos del modelo base, por lo que el requisito dominante es el de Inkling-2-Mini en bf16.
- GPU recomendadas: H200 (hardware usado en las mediciones); tambien slices MIG 3g de H200 para el test sellado.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: harness eager de Hugging Face con el script scripts/benchmarks/inkling2_specdec.py del fork Halo (rama inkling-selfspec); soporte en vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: 60 s por respuesta en el test sellado (frente a 116 s del modelo original), 65 s en las 75 preguntas nuevas y 112 s en chat, a batch 1 y decodificacion greedy. Se esperan ganancias menores en serving con batch grande.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-selfspec-p1-draft | 30,9 M (adaptador LoRA) | no disponible | Decodificacion especulativa autocontenida sobre Inkling-2-Mini | Apache-2.0 | Hugging Face (PEFT) |
| Inkling-2-Mini (stock) | no disponible | no disponible | Transformer con bucles a 3 pases | Apache-2.0 | Hugging Face (thinkingmachines) |
| Draft models especulativos convencionales | no disponible | no disponible | Modelo borrador separado de menor tamano | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (adaptadores de decodificacion especulativa para modelos con bucles) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: a 1 loop con el adaptador, Inkling-2-Mini es un borrador cuya precision es inferior a la del modelo original; solo debe usarse bajo verificacion de 3 loops.
- Vinculado a un checkpoint concreto: funciona unicamente con Inkling-2-Mini en la revision fcd43a4241eb71e9f56f5f4d4bb125438cc613d9 y con su estructura de bucles.
- Ambito de medicion limitado: los speedups se midieron a batch 1 en un harness eager de Hugging Face; se esperan ganancias menores en serving con batch grande.
- Exactitud no bit a bit: las salidas igualan las decisiones greedy del modelo original solo hasta la numerica de bf16.
- Rendimiento irregular en chat: 7 de 30 respuestas de chat cotidiano fueron mas lentas que con el modelo original.
- No fusionar en el verificador: el adaptador esta entrenado solo para el pase de 1 loop; fusionarlo en el modelo de 3 loops invalida su uso previsto.
- Sesgos conocidos y riesgo de alucinacion del modelo base: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, siguiendo al modelo base; no se detallan restricciones adicionales para uso comercial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/tarat122/inkling-selfspec-p1-draft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de trazas de entrenamiento: https://huggingface.co/datasets/tarat122/inkling-selfspec-p1-traces
- Repositorio del proyecto: https://github.com/TarunTomar122/inkling-selfspec
- Fork Halo (rama inkling-selfspec): https://github.com/TarunTomar122/halo/tree/inkling-selfspec
