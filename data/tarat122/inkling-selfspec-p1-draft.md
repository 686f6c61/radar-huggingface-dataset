# tarat122/inkling-selfspec-p1-draft

## Resumen

inkling-selfspec-p1-draft es un adaptador LoRA de 30,8 millones de parametros desarrollado por tarat122 (Tarun Tomar) para habilitar decodificacion especulativa autoinducida sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo autonomo: es la pieza "draft" de un esquema en el que el mismo checkpoint, ejecutado a un solo loop con este adaptador fusionado, propone tokens que luego verifica el modelo original a tres loops. El resultado es una aceleracion de aproximadamente 1,9x en decodificacion greedy a batch 1 sin perdida medible de precision.

El modelo base Inkling-2-Mini es un transformer con estructura de loops (las capas 6-17 se ejecutan tres veces por token en su configuracion estandar). El adaptador se entrena para que esa misma red, reducida a una sola pasada, imite la distribucion de salida del modelo completo mediante destilacion de pasadas. Esto convierte una peculiaridad arquitectonica (el bucle repetido) en una ventaja para decodificacion especulativa sin necesidad de un segundo modelo draft independiente.

Es relevante ahora porque propone una via poco explorada para acelerar inferencia en modelos con loops: reutilizar el propio modelo como draft en lugar de entrenar un modelo auxiliar separado. El trabajo se enmarca en la White Circle Halo Competition y publica tanto el adaptador como el corpus de trazas de entrenamiento, lo que facilita su reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer con loops (Inkling-2-Mini); adaptador en 120 modulos de atencion del text tower |
| Parametros totales | 30.867.456 (solo el adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; el base se usa en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64, alpha 128 y dropout 0, aplicado sobre los 120 modulos de atencion del text tower del modelo base (q_proj, k_proj, v_proj, relative_position_bias y o_proj, cada uno en su variante .linear, en las 24 capas). Solo contiene tensores LoRA de pesos, sin sesgos ni modulos adicionales. Esta disenado exclusivamente para usarse con loop_num_passes = 1 y no debe fusionarse en el verificador de 3 loops.

El entrenamiento es destilacion de pasadas desde el mismo modelo: el profesor es Inkling-2-Mini estandar a 3 loops con el adaptador desactivado, y el estudiante es el mismo modelo a 1 loop con este LoRA. La perdida combina KL forward hacia el profesor con entropia cruzada de etiquetas (alpha 0.5, temperatura 1.0) sobre un corpus congelado de trazas de razonamiento verificadas por un grader. El proceso tuvo dos fases: 3 epocas (450 pasos) sobre 1.237 trazas de hasta 1.024 tokens, seleccionando el mejor checkpoint por KL en validacion (epoca 2), y un anneal de 1 epoca a learning rate 3e-5 sobre 635 trazas de hasta 512 tokens, que es el checkpoint publicado. El corpus cubre matematicas, razonamiento sobre codigo, tareas procedimentales y trazas generales, y se congelo y comprobo contra los conjuntos de evaluacion y test antes del entrenamiento. En evaluacion teacher-forced sobre 132.402 tokens, la coincidencia greedy del adaptador con el modelo de 3 loops es del 89,3%.

## Capacidades

- Generacion de tokens draft para decodificacion especulativa autoinducida: propone hasta 12 tokens por ronda con parada por margen de logits (top-1 menos top-2 inferior a 3,0).
- Copia gratuita de secuencias: si los ultimos 4 a 2 tokens aparecieron antes en prompt mas salida, propone hasta 15 tokens sin coste de computo.
- Razonamiento, matematicas y codigo: el corpus de entrenamiento incluye trazas de estas categorias, aunque su funcion es imitar al modelo base, no resolver de forma autonoma.
- Integracion con verificacion: el bloque propuesto se valida en un unico forward del modelo de 3 loops, conservando el prefijo coincidente mas un token del verificador.
- No soporta tool calling, agentes, vision ni audio de forma nativa; cualquier capacidad de ese tipo depende del modelo base y no esta documentada aqui.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia en produccion para Inkling-2-Mini: desplegar el esquema draft-verify reduce el tiempo por respuesta de 116 a 60 segundos en el conjunto de test sellado, manteniendo la precision del modelo de 3 loops.
- Servicio de razonamiento interactivo a batch 1: en preguntas de razonamiento, matematicas y codigo el tiempo por respuesta baja de 126 a 65 segundos con precision igual o superior (85,3 % frente a 84,0 %).
- Investigacion en decodificacion adaptativa por profundidad: sirve como referencia reproducible para estudiar como un modelo con loops puede actuar como su propio draft.
- Evaluacion de esquemas especulativos sin segundo modelo: permite medir el coste y beneficio de reutilizar el checkpoint en lugar de entrenar un draft independiente.
- Generacion de trazas de razonamiento en pipelines offline: al mantener las decisiones greedy del verificador, es adecuado para tareas donde la fidelidad al modelo completo importa mas que la latencia absoluta.
- Chat de uso cotidiano con cautela: la ganancia es menor (1,54x, de 172 a 112 segundos) y en 7 de 30 respuestas de chat el resultado fue mas lento que el modelo estandar, por lo que conviene monitorizar antes de adoptarlo en ese escenario.

## Benchmarks y rendimiento

| Conjunto | Inkling-2-Mini estandar | Con el router (draft + copias) | Mejora |
|---|---|---|---|
| Test sellado de 300 items | 116 s por respuesta · 83,0 % | 60 s por respuesta · 83,0 % | 1,92x mas rapido; 48,0 % menos tiempo [45,3; 50,7] |
| 75 preguntas nuevas de razonamiento, matematicas y codigo | 126 s por respuesta · 84,0 % | 65 s por respuesta · 85,3 % | 1,93x mas rapido; 48,2 % menos tiempo [43,5; 52,4] |
| 30 prompts de chat cotidiano | 172 s por respuesta | 112 s por respuesta | 1,54x mas rapido; 35,0 % menos tiempo [24,6; 43,7] |

Mediciones pareadas en la misma GPU (H200; el test sellado en slices MIG 3g de H200), batch 1, decodificacion greedy, en un harness eager de Hugging Face. Los corchetes son intervalos bootstrap del 95 %. En el test sellado ambos brazos aciertan 249 de 300 (delta +0,0 puntos [−2,7; +2,7]); la regla preregistrada exigia un limite inferior unilateral del 95 % por encima de −1,5 puntos y el limite medido es −2,0 puntos, por lo que no se cumple estrictamente. En evaluacion teacher-forced sobre 132.402 tokens, la coincidencia greedy del adaptador con el modelo de 3 loops es del 89,3 % (89,38 % con una epoca adicional de KL puro, por debajo del umbral preregistrado del 91,0 %).

## Requisitos de hardware

- VRAM: el adaptador ocupa 0,1 GB en el repositorio; la inferencia requiere cargar el modelo base completo Inkling-2-Mini en bf16, cuyo tamano no se especifica en la informacion disponible.
- GPU recomendadas: H200 para las mediciones publicadas; el esquema draft-verify necesita mantener en memoria los pesos base y alternar entre el modo pristine (3 loops) y el fusionado con el adaptador (1 loop) por ronda.
- GPU de consumo: no disponible; no se documenta si el modelo base cabe en tarjetas consumer.
- Despliegue: harness propio en el fork de Halo (rama inkling-selfspec) y script research/elastic_loop/router_v2/specdec_smoke.py; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos solo a batch 1 en harness eager; se esperan ganancias menores en serving con lotes grandes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| inkling-selfspec-p1-draft | LoRA draft sobre modelo con loops | 30,8 M (adaptador) | no disponible | Decodificacion especulativa autoinducida | Apache-2.0 |
| Inkling-2-Mini (base) | Transformer con loops | no disponible | no disponible | Modelo completo de 3 loops | Apache-2.0 |
| Drafts especulativos clasicos (p. ej. EAGLE, Medusa) | Cabezas o modelos auxiliares | variable | heredado del base | Decodificacion especulativa con modelo separado | variable |

La comparacion con metodos clasicos de decodificacion especulativa es cualitativa: la informacion proporcionada no incluye resultados de EAGLE, Medusa ni otros drafts sobre el mismo modelo base, por lo que no se dispone de cifras comparables.

## Limitaciones y advertencias

- No es un modelo autonomo: a 1 loop con el adaptador, sus respuestas son menos precisas que las del modelo estandar; solo debe usarse bajo verificacion a 3 loops.
- Vinculado a un checkpoint concreto: funciona unicamente con Inkling-2-Mini en la revision fcd43a4241eb71e9f56f5f4d4bb125438cc613d9 y su estructura de loops.
- Mediciones limitadas a batch 1 en harness eager; se esperan ganancias menores en serving con lotes grandes.
- La exactitud es igual a las decisiones greedy del modelo base solo hasta la numerica bf16, no bit a bit.
- Rendimiento desigual en chat: 7 de 30 respuestas cotidianas fueron mas lentas que con el modelo estandar.
- La regla preregistrada de no inferioridad en el test sellado no se cumple estrictamente (limite inferior medido de −2,0 puntos frente al −1,5 exigido).
- La coincidencia teacher-forced del 89,3 % queda por debajo del umbral preregistrado del 91,0 %.
- No se documentan sesgos, riesgo de alucinacion especifico del adaptador ni cobertura de idiomas; hereda los del modelo base, no disponibles aqui.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones comerciales adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarat122/inkling-selfspec-p1-draft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de trazas de entrenamiento: https://huggingface.co/datasets/tarat122/inkling-selfspec-p1-traces
- Repositorio del proyecto: https://github.com/TarunTomar122/inkling-selfspec
- Fork de Halo (rama inkling-selfspec): https://github.com/TarunTomar122/halo/tree/inkling-selfspec
