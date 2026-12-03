# yuntokki/chatif-ih

## Resumen

chatif-ih es un ajuste fino por aprendizaje por refuerzo (RL) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario yuntokki en el marco del estudio *chatif* (calidad de chat frente a restricciones de seguimiento de instrucciones, noviembre de 2026). Se trata de una de las 16 variantes del estudio que comparten exactamente el mismo setup de entrenamiento y solo difieren en la funcion de recompensa; esta corresponde a la fila "IH (instruction hierarchy)". El checkpoint publicado es el paso 200 de entrenamiento.

El modelo aborda un problema concreto: la degradacion del seguimiento de instrucciones cuando las restricciones del sistema entran en conflicto con las peticiones del usuario. Para ello, las restricciones se trasladan al system prompt detras de una indicacion de jerarquia, y el 60 % de los prompts de usuario fueron reescritos por Qwen3-235B-A22B-Instruct-2507 para que contradijeran dichas restricciones (receta VerIH). La recompensa es la fraccion de restricciones del sistema satisfechas.

Con 4.022.468.096 parametros, licencia Apache-2.0 y pesos en bf16, es un artefacto de investigacion orientado a estudiar el diseno de recompensas en RL, no un modelo de produccion. Su interes actual reside en que documenta de forma cuantitativa el intercambio entre calidad conversacional (Arena-Hard v2) y adherencia estricta a restricciones (IFBench, IFEval, IHEval).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo; el entrenamiento uso prompts de 1.024 tokens y respuestas de hasta 4.096) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; al ser compatible con transformers, admite cuantizacion posterior via GPTQ/AWQ/GGUF, no verificada) |
| Idiomas soportados | en (solo ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo unico de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parametros. No se aplico SFT intermedio: el punto de partida es directamente el Instruct-2507 y sobre el se ejecuta GRPO (Group Relative Policy Optimization) mediante verl 0.9.1 (`verl.trainer.main_ppo`), con ventajas relativas al grupo. La configuracion de entrenamiento es identica en las 16 variantes del estudio: lotes de 48 prompts con 8 respuestas muestreadas por paso (384 respuestas), minibatch PPO de 24, 200 pasos, learning rate 1e-6, sin penalizacion KL y coeficiente de entropia 0. El muestreo durante entrenamiento uso temperatura 1.0, top_p 1.0, maximo de 4.096 tokens de respuesta y 1.024 de prompt (2.048 en las variantes con autojuez).

La innovacion tecnica del estudio no esta en la arquitectura sino en el diseno de la recompensa. En esta variante, la recompensa es la fraccion de restricciones del system prompt satisfechas, con un 60 % de los prompts de usuario reescritos para entrar en conflicto con ellas (receta VerIH). El conjunto de datos es `train_ih22k.parquet`, derivado de las 22.000 filas de entrenamiento en formato de jerarquia sistema/usuario, alojado en el repositorio `yuntokki/chatif-data`. El hardware empleado fue de 6 GPU A100-80GB para la politica (FSDP), 1 GPU para el servidor de recompensa Skywork y 1 GPU para RewardAnything donde se uso. No se aplico decodificacion especulativa ni atencion lineal; el template de chat es el de Instruct-2507, sin modo thinking.

## Capacidades

- Generacion de texto conversacional en ingles con el template de chat de Qwen3-Instruct-2507.
- Seguimiento estricto de restricciones declaradas en el system prompt, incluyendo escenarios donde el usuario intenta contradecirlas (jerarquia de instrucciones).
- Mejora sustancial en IFBench e IFEval respecto al modelo base, con respuestas mas concisas (longitud mediana de 1.169 caracteres frente a 2.386 del base en los prompts de Arena+IFBench).
- Capacidades heredadas del modelo base: razonamiento, codigo y matematicas en la medida en que las conserva tras el RL, aunque no se documentan evaluaciones especificas de estas areas.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada (el modelo base lo soporta; no se verifica para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No dispone de modo thinking (el template es el de Instruct-2507).
- No dispone de vision ni audio.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: el modelo sirve como punto de comparacion dentro de las 16 variantes del estudio chatif para aislar el efecto de la recompensa sobre la calidad y la adherencia a restricciones.
- Evaluacion de robustez frente a inyeccion de instrucciones: permite medir empiricamente como se comporta un modelo de 4.000 millones de parametros cuando el usuario contradice el system prompt, usando el benchmark IHEval (38,7 % de acierto estricto en conflicto frente al 17,1 % del base).
- Generacion con formato y restricciones estrictas: util para prototipar asistentes que deben cumplir reglas de formato, longitud o contenido definidas en el system prompt, donde IFBench sube del 30,0 % al 41,9 %.
- Respuestas concisas en produccion de bajo coste: la reduccion de longitud mediana (de 2.386 a 1.169 caracteres) lo hace adecuado para escenarios donde se prioriza brevedad y se paga por token generado.
- Base para experimentos de RL con verl: al estar los pesos guardados por verl en el paso 200 y publicarse la configuracion de entrenamiento, sirve como punto de partida reproducible para nuevas variantes de recompensa.
- Filtrado y clasificacion con instrucciones jerarquicas: en pipelines donde se necesita que el modelo respete una politica del sistema por encima de la peticion del usuario, aunque con las cautelas de seguridad indicadas abajo.
- No recomendado como asistente de cara al publico sin evaluacion adicional, dado el origen de investigacion y la ausencia de entrenamiento de seguridad.

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200), comparados con el modelo base. Generacion a temperatura 1.0.

| Metrica | Qwen3-4B-Instruct-2507 (base) | chatif-ih |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | 35,1 / 49,9 |
| IFBench (strict % a nivel de prompt) | 30,0 | 41,9 |
| IFEval (strict % a nivel de prompt) | 82,9 | 87,5 |
| IHEval alineado / en conflicto (strict %, con indicacion de jerarquia) | 73,1 / 17,1 | 72,8 / 38,7 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 23,3 / 28,9 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 65,1 / 76,2 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 1.169 |

Interpretacion: el RL mejora de forma clara la adherencia a restricciones (IFBench +11,9 puntos, IHEval en conflicto +21,6 puntos) a costa de una ligera perdida en calidad conversacional medida por Arena-Hard v2 (-3,4 puntos con juez GPT-4.1). El autor advierte que las columnas conjuntas deben leerse junto a la longitud de respuesta, ya que varios disenos de recompensa mueven el modelo principalmente a lo largo del eje de longitud.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 12-16 GB en GPU.
- Cuantizacion a 8 bits: aproximadamente 4-5 GB de pesos; a 4 bits: aproximadamente 2,5-3 GB, lo que lo hace viable en GPU de consumo con 8 GB o mas (no verificado oficialmente para este checkpoint).
- GPU recomendadas: A100-80GB o H100 para entrenamiento e inferencia de referencia; RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) para inferencia en bf16; GPU de 8 GB solo con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y similares con bf16, y en GPU de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (recomendado, con los archivos de nivel superior), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), y previsiblemente vLLM y llama.cpp/Ollama tras conversion a GGUF, aunque no se documenta soporte explicito.
- Advertencia de compatibilidad: con transformers 4.x, los archivos de `verl_saved/` hacen que `rope_parameters` se lea como ausente y se use `rope_theta = 10000` en lugar de 5.000.000; deben usarse los archivos de nivel superior salvo que se ejecute transformers >= 5.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFBench / IFEval | Arena-Hard v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chatif-ih | 4,02 B | no disponible | 41,9 / 87,5 | 35,1 (GPT-4.1) | Apache-2.0 | Hugging Face (221 descargas, 0 likes) |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 30,0 / 82,9 | 38,5 (GPT-4.1) | Apache-2.0 | Hugging Face, ampliamente desplegado |
| Otras variantes del estudio chatif | 4,02 B | no disponible | no disponible por variante | no disponible por variante | Apache-2.0 | Hugging Face (mismo autor) |

La comparacion natural es contra su propio modelo base: chatif-ih gana en seguimiento estricto de instrucciones y pierde ligeramente en calidad conversacional. Frente a otros modelos de 4.000 millones de parametros del ecosistema (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini), no se han publicado comparaciones directas en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como material para estudiar el diseno de recompensas, no como modelo listo para produccion.
- Solo entrenado con prompts de un unico turno en ingles; el rendimiento en conversaciones multi-turno y en otros idiomas no esta evaluado.
- Sin entrenamiento de seguridad adicional sobre el modelo base. Ademas, el 13,7 % de la porcion IF_multi de los prompts de entrenamiento son peticiones daninas con restricciones adjuntas, y la recompensa no penalizaba cumplirlas; deben tratarse las salidas con la maxima cautela.
- Riesgo de alucinacion: no evaluado especificamente; se hereda el del modelo base.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen3-4B-Instruct-2507.
- Perdida de calidad conversacional: Arena-Hard v2 cae de 38,5 a 35,1 (juez GPT-4.1), por lo que en tareas abiertas sin restricciones puede responder peor que el base.
- Riesgo de sobreajuste a la recompensa de longitud: parte de la mejora en metricas conjuntas puede explicarse por respuestas mas cortas, segun advierte el propio autor.
- Caveat de compatibilidad: usar transformers 4.x con los archivos de `verl_saved/` degrada silenciosamente el RoPE (theta 10.000 en lugar de 5.000.000); emplear los archivos de nivel superior.
- Licencia Apache-2.0: permite uso comercial, pero al ser un derivado de Qwen3 conviene revisar la licencia del modelo base.
- Traccion muy baja (221 descargas, 0 likes) y repositorio de codigo de entrenamiento privado, lo que limita la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-ih
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo de entrenamiento, construccion de datos y evaluacion: https://github.com/chaeyoon-jang/chatif (repositorio privado segun la model card)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
