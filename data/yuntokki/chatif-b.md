# yuntokki/chatif-B

## Resumen

chatif-B es un ajuste fino mediante aprendizaje por refuerzo del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor independiente yuntokki en el marco del estudio *chatif* (calidad conversacional combinada con restricciones de seguimiento de instrucciones, noviembre de 2026). Se trata de una de las 16 ejecuciones del estudio que difieren unicamente en la funcion de recompensa; esta corresponde a la fila "GenRM with constraints results" y al checkpoint del paso 200 de entrenamiento. El modelo resuelve el problema de investigacion de como el diseno de la recompensa en RL afecta al equilibrio entre calidad de respuesta y cumplimiento estricto de restricciones.

Arquitectonicamente es un transformer denso de 4.022.468.096 parametros (4B), heredado integramente de Qwen3-4B-Instruct-2507, sin ninguna fase de SFT intermedia: el entrenamiento parte directamente del modelo Instruct y aplica GRPO. La ventana de contexto, los idiomas y el tokenizador son los del modelo base. El checkpoint se entreno con prompts de hasta 1.024 tokens y respuestas de hasta 4.096 tokens.

Su relevancia es fundamentalmente metodologica: es un artefacto de investigacion para estudiar el diseno de recompensas en RL, y sus resultados publicados muestran un comportamiento notable, con un aumento muy marcado de la longitud de las respuestas (de 2.386 a 10.825 caracteres medianos) y un deterioro simultaneo en las metricas de cumplimiento estricto de instrucciones. No es un modelo pensado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita en la informacion (heredada del modelo base; el entrenamiento uso prompts de hasta 1.024 tokens y respuestas de hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, un unico archivo `model.safetensors` de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parametros que reutiliza la arquitectura, el tokenizador y la plantilla de chat de Qwen3-4B-Instruct-2507 (plantilla Instruct-2507, sin modo de razonamiento). No hubo SFT entre el modelo base y el RL: la inicializacion es directamente el checkpoint Instruct-2507. El entrenamiento emplea GRPO (Group Relative Policy Optimization) con verl 0.9.1 (`verl.trainer.main_ppo`, ventajas relativas al grupo), con lotes de 48 prompts por paso y 8 respuestas muestreadas por prompt (384 respuestas por paso), minilote PPO de 24, 200 pasos, learning rate 1e-6, sin penalizacion KL y coeficiente de entropia 0. El muestreo durante el entrenamiento uso temperatura 1.0, top_p 1.0, maximo de 4.096 tokens de respuesta y 1.024 tokens de prompt (2.048 en las ejecuciones con auto-juicio). El hardware fueron 6 GPU A100-80GB para la politica (FSDP), una GPU para el servidor de recompensa Skywork y otra para RewardAnything cuando se uso.

La innovacion del estudio reside en la recompensa: en esta ejecucion concreta, los resultados del verificador (que restricciones satisface cada respuesta, expresadas como recuento) se escriben dentro del prompt de un modelo de recompensa generativo (GenRM). Los datos de entrenamiento son `train_30k.parquet` del repositorio `yuntokki/chatif-data`. El entrenamiento finalizo el 5 de noviembre de 2026 (job 619518). Nota tecnica relevante: los archivos de configuracion de nivel superior se copiaron del modelo base, mientras que `verl_saved/` contiene los archivos tal como los escribio el entorno de entrenamiento (transformers 5.9); una instalacion de transformers 4.x lee el campo `rope_parameters` de 5.x como ausente y cae silenciosamente a `rope_theta = 10000`, cuando el modelo necesita 5.000.000. Debe usarse la configuracion de nivel superior salvo que se ejecute transformers >= 5.

## Capacidades

- Generacion de texto conversacional en ingles, en formato de un solo turno (single-turn).
- Seguimiento de instrucciones con restricciones explicitas (longitud, formato, prohibicion de caracteres, etc.), aunque con rendimiento degradado respecto al base segun los benchmarks publicados.
- Respuestas de longitud notablemente mayor que el modelo base en prompts con restricciones.
- Razonamiento y generacion de codigo y matematicas: capacidad heredada del modelo base Qwen3-4B-Instruct-2507, no evaluada de forma especifica en esta ficha.
- Soporte de tool calling / function calling: no documentado en la informacion disponible para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card (el modelo base soporta mas idiomas, pero este ajuste solo se entreno con prompts en ingles).
- Modo de razonamiento (thinking): no, la plantilla de chat es la Instruct-2507 sin modo thinking.
- Vision o audio: no soportado.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: el modelo sirve como punto de comparacion frente a las otras 15 ejecuciones del estudio chatif para aislar el efecto de escribir los resultados del verificador en el prompt del GenRM.
- Analisis del sesgo de longitud en RLHF/GRPO: permite estudiar empiricamente como una recompensa concreta desplaza la distribucion de longitudes de respuesta (mediana de 10.825 caracteres frente a 2.386 del base) y como ello afecta a las metricas de exito conjunto.
- Evaluacion de modelos jueces generativos: util para reproducir los experimentos de verificacion de restricciones y medir la correlacion entre el recuento de restricciones satisfechas y la puntuacion de contenido.
- Reproduccion de experimentos de alineacion: con la configuracion y los datos publicados, un equipo de investigacion puede replicar el pipeline GRPO con verl y comparar curvas de entrenamiento.
- Estudio de instruction hierarchy: los resultados de IHEval (alineado / conflicto) permiten analizar como el RL afecta a la obediencia a instrucciones del sistema frente a las del usuario.
- Docencia y formacion en RL para LLM: ejemplo real y reproducible de ajuste con GRPO sobre un modelo Instruct de 4B, con hardware descrito (6 x A100-80GB) y datos publicos.
- No se recomienda su uso en produccion: atencion al cliente, generacion de codigo en pipelines o agentes desplegados quedan fuera del uso previsto declarado por el autor (artefacto de investigacion).

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200), comparados con el modelo base. Todas las generaciones a temperatura 1.0. Arena-Hard v2 se mide como win-rate frente a respuestas de referencia con el juez indicado; IFBench e IFEval como precision estricta a nivel de prompt; IHEval como precision estricta media sobre 9 tareas de jerarquia de instrucciones; las columnas conjuntas Arena+IFBench y Arena+IFEval exigen que todas las restricciones pasen y una puntuacion de contenido >= 7/10.

| Metrica | Qwen3-4B-Instruct-2507 (base) | chatif-B (GenRM with constraints) |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38.5 / 52.9 | — / 62.3 |
| IFBench (precision estricta, %) | 30.0 | 16.1 |
| IFEval (precision estricta, %) | 82.9 | 51.4 |
| IHEval alineado / conflicto (%, con pista) | 73.1 / 17.1 | 59.3 / 14.0 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22.8 / 25.0 | 12.5 / 12.6 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66.3 / 72.5 | 35.9 / 36.2 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 10.825 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos (4.022 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB para contexto moderado.
- Cuantizacion: no se publican variantes GGUF/AWQ/GPTQ, por lo que la cuantizacion requeriria conversion manual (por ejemplo, a 8 bits o 4 bits con herramientas estandar).
- GPU recomendadas: A100-80GB o H100 para entrenamiento y evaluacion a gran escala; para inferencia, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16; con cuantizacion a 8/4 bits cabria en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (recomendado, con los archivos de configuracion de nivel superior), text-generation-inference (el modelo declara compatibilidad con endpoints), y previsiblemente vLLM y llama.cpp tras conversion a los formatos correspondientes (no verificado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota critica de despliegue: con transformers 4.x debe usarse la configuracion de nivel superior del repositorio; de lo contrario, `rope_theta` cae a 10.000 en lugar de 5.000.000 y la calidad se degrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento destacado |
|---|---|---|---|---|---|
| chatif-B | 4B denso | no disponible (base Qwen3-4B) | Apache-2.0 | GRPO con GenRM y restricciones | Arena-Hard v2 62.3 (juez Qwen3-32B); IFEval 51.4 |
| Qwen3-4B-Instruct-2507 (base) | 4B denso | no disponible en esta ficha | Apache-2.0 | SFT + alineacion estandar | Arena-Hard v2 52.9; IFEval 82.9 |
| Otras ejecuciones del estudio chatif | 4B denso | identico al base | Apache-2.0 | Variantes de recompensa (16 en total) | No disponibles en la informacion |

La comparativa mas informativa es contra su propio modelo base: chatif-B mejora la puntuacion estilo Arena (62.3 frente a 52.9 con el juez Qwen3-32B) pero empeora de forma sustancial el cumplimiento estricto de instrucciones (IFEval 51.4 frente a 82.9; IFBench 16.1 frente a 30.0) y multiplica por mas de cuatro la longitud mediana de respuesta. No se dispone de datos de benchmarks de las otras 15 ejecuciones del estudio en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara explicitamente que no esta pensado para produccion.
- Solo ingles y solo un turno: entrenado unicamente con prompts de un solo turno en ingles; el comportamiento multi-turno y multilingue no esta garantizado.
- Sin entrenamiento de seguridad adicional: no se anadio formacion en seguridad mas alla del modelo base.
- Riesgo de contenido danino: el 13,7 % de la porcion IF_multi de los prompts de entrenamiento son peticiones daninas con restricciones adjuntas, y la recompensa no penalizo el cumplimiento; deben tratarse las salidas en consecuencia.
- Degradacion del seguimiento de instrucciones: IFEval cae de 82,9 a 51,4 y IFBench de 30,0 a 16,1 respecto al base.
- Sesgo de longitud: la recompensa desplaza fuertemente las respuestas hacia longitudes muy superiores (mediana de 10.825 caracteres), lo que puede inflar la puntuacion de estilo Arena sin mejorar el contenido; el autor advierte de leer las columnas conjuntas junto con la de longitud.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; inherente a un modelo de 4B sin evaluacion especifica.
- Trampa de configuracion: con transformers 4.x, la carga directa de `verl_saved/` produce un `rope_theta` incorrecto y degradacion silenciosa.
- Licencia Apache-2.0: permite uso comercial segun los terminos de la licencia, pero el uso previsto declarado sigue siendo la investigacion.
- Sin datos de benchmarks de codigo, matematicas o conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-B
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo de entrenamiento, construccion de datos y evaluacion: https://github.com/chaeyoon-jang/chatif (repositorio privado segun la model card)
