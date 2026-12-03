# yuntokki/chatif-gevs_a

## Resumen

chatif-gevs_a es un ajuste fino por aprendizaje por refuerzo (RL) de Qwen3-4B-Instruct-2507, desarrollado por el usuario yuntokki en el marco del estudio *chatif* (calidad conversacional frente a restricciones de seguimiento de instrucciones, noviembre de 2026). El modelo forma parte de una familia de 16 ejecuciones que solo difieren en la funcion de recompensa empleada; esta variante concreta corresponde a la fila "explicit self-judge" de la tabla de resultados y se publica como el checkpoint del paso 200 de entrenamiento.

El problema que aborda es el estudio empirico del diseno de recompensas en RL para modelos de chat: como distintos esquemas de recompensa desplazan el comportamiento del modelo en benchmarks de seguimiento de instrucciones estricto (IFEval, IFBench, IHEval) y en calidad conversacional (Arena-Hard v2). El modelo conserva la arquitectura, el tokenizador y la plantilla de chat del Qwen3-4B-Instruct-2507 original, con 4.022.468.096 parametros y pesos en bf16.

Es relevante ahora porque documenta de forma reproducible como una recompensa basada en autoevaluacion explicita (el propio modelo genera condiciones de evaluacion y puntua sus respuestas) afecta al equilibrio entre calidad y adherencia a restricciones, y porque senala explicitamente que muchas mejoras en las metricas conjuntas se explican por un acortamiento de las respuestas (longitud mediana de 1.445 caracteres frente a 2.386 del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso prompts de hasta 1.024 tokens y 2.048 en las ejecuciones con self-judge; el modelo base Qwen3-4B-Instruct-2507 soporta contextos largos, pero la cifra exacta no se indica) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (entrenado solo con prompts en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo unico de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B-Instruct-2507 sin modificaciones estructurales: un transformer decoder-only denso con 4.022 millones de parametros, plantilla de chat Instruct-2507 y sin modo de razonamiento (thinking). Los archivos de configuracion y tokenizador del repositorio se copiaron del modelo base para garantizar la compatibilidad exacta con la que se cargaron los checkpoints durante la evaluacion. Un detalle critico: los archivos de `verl_saved/` fueron escritos por transformers 5.9 y contienen el campo `rope_parameters`; una instalacion de transformers 4.x lo interpreta como ausente y cae silenciosamente a `rope_theta = 10000`, cuando el modelo necesita 5.000.000. Por eso se recomienda usar los archivos de nivel superior salvo que se ejecute transformers 5 o superior.

El entrenamiento parte directamente de Qwen3-4B-Instruct-2507, sin SFT intermedio, y aplica GRPO con verl 0.9.1 (`verl.trainer.main_ppo`, ventajas relativas al grupo). La configuracion es: 48 prompts por paso con 8 respuestas muestreadas cada uno (384 respuestas por paso), minibatch PPO de 24, 200 pasos, learning rate 1e-6, sin penalizacion KL y coeficiente de entropia 0. El muestreo usa temperatura 1.0, top_p 1.0, maximo de 4.096 tokens de respuesta y 1.024 tokens de prompt (2.048 en las ejecuciones con self-judge). El hardware fueron 6 A100-80GB para la politica con FSDP, 1 GPU para el servidor de recompensa Skywork y 1 GPU para RewardAnything cuando se uso. Los datos de entrenamiento son `train_22k.parquet`, alojado en el repositorio de datasets `yuntokki/chatif-data`.

La innovacion tecnica de esta variante es la recompensa: V + 1.0·S, donde S es una autoevaluacion explicita producida por la propia politica actual. Para cada prompt, el modelo escribe una lista de condiciones de evaluacion, juzga cada respuesta como PASS/FAIL por condicion y asigna una puntuacion sobre 10; S = puntuacion/10. El manual que guia la escritura de condiciones lo reescribe la propia politica despues de cada paso. El juez se congela solo dentro de un paso (stop-gradient), de modo que el juez del paso siguiente es la politica actualizada.

## Capacidades

- Generacion de texto conversacional de un solo turno, en ingles.
- Seguimiento de instrucciones con restricciones explicitas: el modelo esta optimizado para cumplir todas las restricciones de un prompt.
- Razonamiento de multiples pasos dentro de una respuesta, sin modo de razonamiento explicito (la plantilla de chat no activa thinking).
- Generacion de codigo y matematicas: capacidad heredada del modelo base, no evaluada especificamente en esta ficha.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes: no documentado.
- Capacidades multilingues: limitadas al ingles segun los datos de entrenamiento.
- Capacidad especial: autoevaluacion explicita como mecanismo de entrenamiento (no como funcionalidad de inferencia expuesta al usuario).

## Casos de uso

- Estudio de diseno de recompensas en RL: comparar esta ejecucion con las otras 15 del estudio *chatif* para aislar el efecto de la recompensa de autoevaluacion explicita sobre IFEval, IFBench e IHEval. Es el uso principal declarado por el autor.
- Investigacion sobre longitud de respuesta: analizar como la recompensa basada en self-judge acorta las respuestas (1.445 frente a 2.386 caracteres medianos) y si esa reduccion explica las mejoras en metricas conjuntas de calidad y restricciones.
- Evaluacion de seguimiento de instrucciones estricto: usar el modelo como referencia en pipelines que miden si todas las restricciones de un prompt se satisfacen (IFEval paso de 82,9 a 86,0 en esta variante).
- Experimentos de instruction hierarchy: probar el comportamiento en tareas IHEval donde las instrucciones del sistema y del usuario entran en conflicto (aqui el rendimiento en conflicto cayo de 17,1 a 15,2).
- Generacion de respuestas concisas en ingles: para escenarios donde se prioriza brevedad con adherencia a restricciones, dado el acortamiento documentado.
- Reproduccion de experimentos de RL con verl: servir como checkpoint de referencia del paso 200 para validar configuraciones de GRPO con recompensas auto-generadas.

## Benchmarks y rendimiento

Resultados del paso 200 frente al modelo base, con generacion a temperatura 1.0:

| Metrica | Qwen3-4B-Instruct-2507 (base) | explicit self-judge |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | — / 49,5 |
| IFBench (strict % a nivel de prompt) | 30,0 | 29,2 |
| IFEval (strict % a nivel de prompt) | 82,9 | 86,0 |
| IHEval alineado / conflicto (strict %, con pista) | 73,1 / 17,1 | 72,7 / 15,2 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 22,4 / 25,3 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 70,0 / 76,2 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 1.445 |

El autor advierte que las columnas conjuntas deben leerse junto con la longitud: varios disenos de recompensa mueven el modelo principalmente a lo largo del eje de longitud de respuesta. No hay resultados de Arena-Hard v2 con juez GPT-4.1 para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB en GPU.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB.
- GPU recomendadas: A100-80GB o H100 para entrenamiento o servicio de alto throughput; RTX 4090 (24 GB) para inferencia en bf16 sin problema.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (con la precaucion de `rope_theta` descrita), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), y previsiblemente vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| chatif-gevs_a | 4.022 M | no disponible | Apache-2.0 | Variante RL de Qwen3-4B-Instruct-2507 con recompensa self-judge; solo ingles |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Apache-2.0 | Modelo de partida; mejor Arena-Hard v2 (52,9 con juez Qwen3-32B) pero peor IFEval (82,9) y respuestas mas largas |
| Otras 15 ejecuciones del estudio chatif | 4.022 M | no disponible | Apache-2.0 | Misma base y configuracion, distinta recompensa; no se detallan resultados individuales en la informacion disponible |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente como material para estudiar el diseno de recompensas, no como modelo listo para produccion.
- Entrenado solo con prompts en ingles de un solo turno; el rendimiento multilingue y multiturno no esta validado.
- Sin entrenamiento de seguridad adicional mas alla del modelo base. Ademas, el 13,7 % de la porcion IF_multi de los prompts de entrenamiento son peticiones daninas con restricciones adjuntas, y la recompensa no penalizo su cumplimiento; tratar las salidas en consecuencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es el esperado en un modelo de 4.000 millones de parametros sin entrenamiento especifico de factualidad.
- Caida en IHEval en conflicto (de 17,1 a 15,2) y en IFBench (de 30,0 a 29,2): el modelo no mejora de forma uniforme en seguimiento de instrucciones.
- La mejora en metricas conjuntas esta confundida con el acortamiento de respuestas; no debe interpretarse como una mejora pura de calidad.
- Precaucion tecnica de carga: con transformers 4.x, el campo `rope_parameters` de `verl_saved/` se ignora y se usa `rope_theta = 10000` en lugar de 5.000.000, lo que degrada la calidad de forma silenciosa.
- Licencia Apache-2.0 permite uso comercial, pero hereda las condiciones del modelo base; revisar el archivo `LICENSE` del repositorio.
- El codigo de entrenamiento, construccion de datos y evaluacion esta en un repositorio de GitHub privado, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-gevs_a
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo del estudio chatif (privado): https://github.com/chaeyoon-jang/chatif
