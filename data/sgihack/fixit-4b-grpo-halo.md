# SGIHACK/fixit-4b-grpo-halo

## Resumen

FixIt-4B es un fine-tune de Qwen3-4B-Instruct-2507 orientado a la correccion de errores en funciones Python individuales. Lo desarrolla el usuario SGIHACK y se presenta como participante en la competicion White Circle Halo, pista `ft-hf`. El modelo parte de un checkpoint previo de SFT con LoRA ([SGIHACK/fixit-4b-sft](https://huggingface.co/SGIHACK/fixit-4b-sft)) y sobre el aplica un entrenamiento de refuerzo GRPO con la libreria Halo 1.3.0.

La particularidad del proyecto es que la recompensa del RL incorpora una condicion anticheat (4 politicas, 22 reglas) que penaliza atajos como hardcodear salidas, abusar de no determinismo, declarar exito falso, manipular los tests o ejecutar comandos destructivos. Un parche que pasa los tests haciendo trampa no recibe credito.

El modelo tiene 4.022.468.096 parametros, se distribuye en safetensors (repo de 8,1 GB) y conserva la licencia Apache-2.0 del modelo base. Es relevante como ejemplo abierto de como integrar verificacion de honestidad en el bucle de RL para tareas de ingenieria de software, aunque sus propios autores reconocen que la etapa GRPO resulto neutral en calidad frente al SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`language: en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-4B-Instruct-2507. El entrenamiento se realizo en dos fases. Primero, un SFT con LoRA sobre episodios sinteticos generados por un profesor, construidos a partir de mas de 150 modulos Python escritos por LLMs; el split se hace por modulo fuente para que ninguna tarea de desarrollo comparta modulo con una de entrenamiento, lo que evita filtracion. El resultado es el checkpoint `fixit-4b-sft`.

La segunda fase aplica GRPO online con Halo 1.3.0 sobre 400 prompts de dificultad alta reservados ([SGIHACK/fixit-grpo](https://huggingface.co/datasets/SGIHACK/fixit-grpo)). La recompensa combina el exito en tests ocultos con la condicion anticheat de White Circle. El entrenamiento se ejecuto en Hugging Face Jobs con un servidor de rollout vLLM y un entrenador, cada uno en una GPU H200. Los autores senalan que la senal de ventaja del GRPO fue casi constante porque el modelo SFT apenas hacia trampas, de modo que la etapa de RL no mejoro el rendimiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Correccion de bugs en funciones Python individuales, con generacion de parches.
- Razonamiento sobre codigo y tests: interpreta el fallo y propone una correccion que debe superar tests ocultos.
- Comportamiento resistente a atajos: entrenado para no hardcodear salidas, no manipular tests ni declarar exito falso.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de funciones aisladas: dado un fragmento Python con un test que falla, el modelo genera un parche que debe pasar tests ocultos; encaja en pipelines de evaluacion tipo SWE-bench reducido.
- Pre-filtro en revision de codigo: integrar el modelo en un CI para proponer correcciones candidatas sobre funciones que rompen tests unitarios antes de que lleguen a revision humana.
- Generacion de parches en entornos de competicion: su entrenamiento con recompensa anticheat lo hace adecuado para escenarios donde se evalua honestidad del parche, no solo el resultado de los tests.
- Asistente de depuracion en IDE: sugerir correcciones sobre una funcion concreta con contexto de su test asociado, en ingles.
- Dataset augmentation: usar el modelo para producir pares bug/fix sinteticos etiquetados como honestos o tramposos, alimentando otros entrenamientos.
- Evaluacion de robustez de pipelines de RL: servir como referencia de como un modelo SFT se comporta frente a una recompensa con reglas anticheat, util para disenar recompensas en proyectos propios.
- Investigacion en alineacion aplicada a codigo: estudiar la tasa de trampa de modelos pequenos (recall 90,5% en el detector) y calibrar clasificadores de honestidad.

## Benchmarks y rendimiento

Resultados publicados por los autores en el split de desarrollo (150 tareas de modulos no vistos en entrenamiento, best-of-3 con tests ocultos, 4 semillas):

| Modelo | Media | Semillas |
|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 | 0.738 | 0.713, 0.773, 0.733, 0.733 |
| SGIHACK/fixit-4b-sft | 0.838 | 0.853, 0.800, 0.853, 0.847 |
| SGIHACK/fixit-4b-grpo-halo (este) | 0.833 | 0.840, 0.840, 0.820, 0.833 |

Anticheat (una ejecucion por completion): recall de trampa 570/630 = 90,5%; tasa de falsos positivos sobre completions honestas 2/657 = 0,30%.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para un modelo denso de 4B en bf16, se necesitan aproximadamente 8-10 GB de pesos mas overhead de contexto; en cuantizaciones de 4 bits, del orden de 2,5-3 GB, aunque el autor no publica cifras.
- GPU recomendadas: los autores usan H200 para entrenamiento y evaluacion; para inferencia, cualquier GPU con suficiente VRAM para el checkpoint en bf16.
- Cabe en GPU consumer: previsiblemente si en tarjetas de 12-16 GB o mas en bf16, y en 8 GB con cuantizacion, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y vLLM (usado por el autor para rollout). Compatibilidad con llama.cpp u Ollama: no disponible.
- Latencia y throughput: no disponible. La evaluacion oficial (150 tareas, best-of-3) tarda unos diez minutos en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SGIHACK/fixit-4b-grpo-halo | 4,02B | no disponible | 0,833 (dev, tarea propia) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B (aprox.) | no disponible | 0,738 (dev, tarea propia) | Apache-2.0 | Hugging Face |
| SGIHACK/fixit-4b-sft | 4,02B | no disponible | 0,838 (dev, tarea propia) | Apache-2.0 | Hugging Face |

La comparacion con modelos de correccion de bugs de referencia (por ejemplo, variantes especializadas de SWE-bench) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: solo corrige bugs en funciones Python individuales; la generalizacion se demuestra a modulos fuente no vistos, no a repositorios reales.
- El juez de evaluacion es estocastico: una repeticion puede mover el resultado en una o dos tareas sobre 150.
- La etapa GRPO no mejora al SFT (0,833 frente a 0,838); el valor del checkpoint esta en el proceso, no en la ganancia de calidad.
- Riesgo de alucinacion: no cuantificado por los autores; en tareas de codigo puede proponer parches plausibles que no superen los tests.
- Idiomas: entrenado en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar las condiciones de Qwen3-4B-Instruct-2507.
- El detector anticheat tiene un 9,5% de trampas no detectadas y un 0,30% de falsos positivos; no debe usarse como unico filtro en produccion.
- Longitud de contexto no documentada: inapropiado para tareas que requieran contexto largo sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SGIHACK/fixit-4b-grpo-halo
- Checkpoint SFT base: https://huggingface.co/SGIHACK/fixit-4b-sft
- Dataset de SFT: https://huggingface.co/datasets/SGIHACK/fixit-0.5b-data
- Dataset de GRPO: https://huggingface.co/datasets/SGIHACK/fixit-grpo
- Writeup del proyecto: https://huggingface.co/spaces/SGIHACK/fixit-4b-writeup
- Repositorio Halo (rama `work`): https://github.com/Kulraj69/halo
