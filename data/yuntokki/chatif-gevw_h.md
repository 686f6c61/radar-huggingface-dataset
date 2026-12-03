# yuntokki/chatif-gevw_h

## Resumen

chatif-gevw_h es un ajuste fino por aprendizaje por refuerzo del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor independiente yuntokki como parte del estudio *chatif* (calidad conversacional cruzada con restricciones de seguimiento de instrucciones, noviembre de 2026). El modelo resuelve un problema concreto de investigacion: como disenar la funcion de recompensa en RL para mejorar simultaneamente la calidad de las respuestas y el cumplimiento estricto de restricciones, sin degradar una a costa de la otra. Este checkpoint corresponde a la variante de recompensa "holistic self-judge with self-ratio", una de las 16 ejecuciones del estudio que solo difieren en la recompensa.

Arquitectonicamente es identico al modelo base: un transformer decoder-only denso de 4.022 millones de parametros (4B), sin mezcla de expertos, con la misma ventana de contexto y tokenizador que Qwen3-4B-Instruct-2507. El checkpoint publicado es el paso 200 de entrenamiento GRPO, guardado en bf16 en un unico archivo safetensors de 16,1 GB.

Su relevancia es fundamentalmente investigadora: permite reproducir y comparar disenos de recompensa en RL para instruction-following sobre un modelo pequeno y con licencia permisiva. No es un modelo orientado a produccion: solo se entreno en ingles, con prompts de un unico turno, sin entrenamiento de seguridad adicional y con una fraccion de prompts de peticiones daninas incluidas en los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), sin MoE |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada; heredada de Qwen3-4B-Instruct-2507 |
| Tipos de cuantizacion | no disponible (pesos publicados solo en bf16; al ser arquitectura Qwen3 es compatible con cuantizaciones estandar de la comunidad, pero no se documentan en la model card) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo unico de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 sin SFT intermedio y se entrena con GRPO mediante verl 0.9.1 (`verl.trainer.main_ppo`, ventajas relativas al grupo). La configuracion es: 48 prompts por paso con 8 respuestas muestreadas cada uno (384 respuestas por paso), mini-batch PPO de 24, 200 pasos, learning rate 1e-6, sin penalizacion KL y coeficiente de entropia 0. El muestreo durante entrenamiento usa temperatura 1.0, top_p 1.0, maximo de 4.096 tokens de respuesta y 1.024 tokens de prompt (2.048 para las ejecuciones con self-judge). El entrenamiento se ejecuto sobre 6 GPU A100-80GB para la politica con FSDP, mas una GPU para el servidor de recompensa Skywork y otra para RewardAnything cuando se uso.

La innovacion del estudio esta en la recompensa: en esta ejecucion se combina una senal de calidad conversacional V y una senal de seguimiento de instrucciones S mediante (1−lambda)·V + lambda·S, con autoevaluacion holistica sobre tres listas de condiciones. El valor de lambda lo elige un parametro theta_k en cada paso; en 191 de los 199 pasos eligio 0.2, lo que indica que la senal de calidad domina la recompensa. Los datos de entrenamiento son `train_22k.parquet` del repositorio `yuntokki/chatif-data`. El modelo no incorpora modo thinking: usa la plantilla de chat de Instruct-2507.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas de longitud moderada (mediana de 2.221 caracteres en los prompts de evaluacion Arena+IFBench).
- Seguimiento estricto de instrucciones con multiples restricciones simultaneas (formato, longitud, palabras prohibidas, estructura), evaluado a nivel de prompt.
- Razonamiento de calidad general medido con Arena-Hard v2 (estilo win-rate con juez automatico).
- Manejo de jerarquia de instrucciones sistema/usuario, aunque con rendimiento bajo en escenarios de conflicto.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No dispone de vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: sirve como punto de comparacion directo frente a las otras 15 ejecuciones del estudio chatif, todas con la misma inicializacion y datos pero distinta recompensa, para aislar el efecto del diseno de reward.
- Evaluacion de instruction-following con restricciones: util para construir pipelines de evaluacion que comprueben si un modelo satisface todas las restricciones de un prompt (formato, longitud, contenido prohibido), replicando las metricas IFBench e IFEval del estudio.
- Baseline para experimentos de GRPO con verl: el checkpoint y la configuracion de entrenamiento documentada permiten reproducir el setup en entornos con 6 A100-80GB y comparar variantes de hiperparametros.
- Estudio de la relacion entre longitud de respuesta y calidad: el estudio senala explicitamente que varios disenos de recompensa mueven el modelo sobre todo en el eje de longitud, por lo que este modelo es util para analizar ese sesgo.
- Prototipado de asistentes conversacionales en ingles de bajo coste: con 4B parametros y licencia Apache-2.0, puede desplegarse en hardware modesto para demos internas donde no se requiera seguridad reforzada.
- Analisis de robustez ante jerarquia de instrucciones: los resultados de IHEval (73,0 % alineado frente a 15,2 % en conflicto) lo convierten en un caso de estudio sobre como los modelos pequenos fallan cuando las instrucciones del sistema y del usuario entran en conflicto.

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200), comparados con el modelo base. Todas las generaciones a temperatura 1.0.

| Metrica | Qwen3-4B-Instruct-2507 (base) | chatif-gevw_h |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | — / 54,4 |
| IFBench (strict % a nivel de prompt) | 30,0 | 30,4 |
| IFEval (strict % a nivel de prompt) | 82,9 | 85,2 |
| IHEval alineado / conflicto (strict %, con pista) | 73,1 / 17,1 | 73,0 / 15,2 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 26,1 / 28,0 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 69,2 / 75,6 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 2.221 |

El modelo mejora en Arena-Hard v2 con juez Qwen3-32B (+1,5 puntos), IFEval (+2,3), las metricas conjuntas Arena+IFBench (+3,3 / +3,0) y Arena+IFEval (+2,9 / +3,1), mientras que retrocede ligeramente en IHEval en conflicto (−1,9). La reduccion de longitud mediana (−165 caracteres) debe tenerse en cuenta al interpretar las mejoras conjuntas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, mas cache KV y activaciones; en la practica, 12-16 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5 GB de pesos; en 4 bits, en torno a 3 GB de pesos (estimaciones por tamano, no documentadas en la model card).
- GPU recomendadas para bf16: A100-80GB o H100 para lotes grandes; A100-40GB, L40S o RTX 4090 (24 GB) para inferencia individual.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas en bf16; con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible, aunque la arquitectura Qwen3 es compatible con ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia de carga: con transformers 4.x, el campo `rope_parameters` de los archivos de `verl_saved/` se interpreta como ausente y se cae silenciosamente a `rope_theta = 10000` cuando el modelo necesita 5.000.000; deben usarse los archivos de nivel superior o transformers ≥ 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| chatif-gevw_h | 4B (denso) | no disponible | Apache-2.0 | Ajuste RL con GRPO; solo ingles; checkpoint de investigacion |
| Qwen3-4B-Instruct-2507 (base) | 4B (denso) | no disponible | Apache-2.0 | Modelo base; mejor IHEval en conflicto (17,1 frente a 15,2) |
| Otras 15 ejecuciones del estudio chatif | 4B (denso) | no disponible | Apache-2.0 | Misma inicializacion y datos; solo cambia la recompensa |

No se dispone de datos de benchmarks de otras alternativas de 4B en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a las variantes del mismo estudio.

## Limitaciones y advertencias

- Solo se entreno con prompts en ingles y de un unico turno; el rendimiento en otros idiomas o en conversaciones multi-turno no esta validado.
- No se anadio entrenamiento de seguridad mas alla del modelo base. Un 13,7 % de la porcion IF_multi de los prompts de entrenamiento son peticiones daninas con restricciones adjuntas, y la recompensa no penalizo cumplirlas; deben tratarse las salidas con cautela.
- Riesgo de alucinacion no cuantificado en la model card; es un modelo de 4B y no incorpora mecanismos de verificacion.
- El rendimiento en jerarquia de instrucciones en conflicto es bajo (15,2 % strict), inferior al base (17,1 %).
- Parte de las mejoras en metricas conjuntas puede estar influida por la reduccion de longitud de respuesta; el propio estudio advierte de leer esas columnas junto con la longitud.
- Es un artefacto de investigacion, no un modelo listo para produccion; no se documentan evaluaciones de robustez, sesgo ni toxicidad.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones anteriores desaconsejan su uso en produccion sin evaluacion adicional.
- El checkpoint corresponde al paso 200 de un entrenamiento de 200 pasos; no se publican otras etapas ni curvas de entrenamiento.
- El repositorio de codigo del estudio figura como privado, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-gevw_h
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo del estudio (privado segun la model card): https://github.com/chaeyoon-jang/chatif
