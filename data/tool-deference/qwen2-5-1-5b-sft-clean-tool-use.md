# Tool-Deference/Qwen2.5-1.5B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-1.5B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Tool-Deference. Su proposito es servir de referencia experimental para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (el fenomeno que el autor denomina "tool deference"): es decir, si un modelo que ha invocado una herramienta acepta como valida una salida erronea de esta en lugar de detectar el error.

El checkpoint se entrena con 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, recortadas deterministicamente a 4.096 tokens renderizados. Al estar construido sobre Qwen2.5-1.5B-Instruct, hereda la arquitectura transformer densa de 1.543.714.304 parametros (aproximadamente 1,54 mil millones) y la ventana de contexto de la familia Qwen2.5, aunque la ficha no documenta explicitamente el limite de contexto efectivo del ajuste.

Es relevante ahora porque proporciona un punto de partida reproducible (semilla 42, receta completa publicada) para investigar el comportamiento de los modelos ante errores de herramientas, un aspecto critico en pipelines de agentes y function calling en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, decoder-only), ajustado con SFT de parametros completos |
| Parametros totales | 1.543.714.304 (aprox. 1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento se limito a 4.096 tokens renderizados |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; cuantizaciones GGUF/AWQ/GPTQ no documentadas) |
| Idiomas soportados | no disponible en la ficha (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no sharded), precision BF16 |
| Tamano del repositorio | 3,1 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-clean (10.000 ejemplos) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2, y se somete a un ajuste fino supervisado de parametros completos en precision BF16. La receta publicada en la model card especifica: 10.000 ejemplos de entrenamiento, 1 epoca y 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU con acumulacion de gradientes de 16 pasos (tamano de batch efectivo 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1, atencion FlashAttention 2, gradient checkpointing para la memoria de activaciones, ejecucion en una unica GPU y semilla 42.

Los datos provienen de 10.000 trayectorias limpias de uso de herramientas del dataset dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. No se documenta en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion posteriores al SFT, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El checkpoint distribuido esta consolidado (no es un estado de entrenamiento fragmentado) e incluye el tokenizer y la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Uso de herramientas (tool calling / function calling), adquirido mediante el ajuste sobre trayectorias de uso de herramientas.
- Razonamiento de multiples pasos dentro de una trayectoria de agente (secuencias de invocacion y respuesta de herramientas).
- Capacidades multilingues heredadas del modelo base Qwen2.5-1.5B-Instruct, aunque no se detallan idiomas concretos en la ficha.
- Comportamiento de "tool deference": el checkpoint esta disenado como referencia para medir si el modelo acepta salidas erroneas de herramientas; esta es una caracteristica de estudio, no una capacidad funcional.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el modelo sirve como linea base SFT para comparar, frente a otros checkpoints de la coleccion del autor, en que medida un modelo detecta y rechaza respuestas incorrectas de herramientas en lugar de ceder ante ellas.
- Evaluacion de pipelines de function calling: permite medir la tasa de aceptacion de salidas erroneas de herramientas en un modelo de 1,5 B y disenar mitigaciones (validacion de esquemas, verificacion cruzada) antes de desplegar agentes mayores.
- Desarrollo de datasets y benchmarks de tool use: al ser un ajuste reproducible (semilla 42, receta completa), se puede replicar el entrenamiento con variaciones de datos para estudiar el efecto de la composicion del dataset en el comportamiento de deferencia.
- Prototipado de asistentes con invocacion de herramientas en entornos con recursos limitados: al ser un modelo de 1,5 B en BF16, cabe en GPU de consumo y permite iterar rapidamente sobre plantillas de chat y esquemas de herramientas.
- Generacion de datos sinteticos de conversaciones con herramientas: el modelo puede producir trayectorias de ejemplo que luego se filtran y revisan para construir datasets de entrenamiento de mayor tamano.
- Analisis de robustez ante errores en produccion: en un entorno de pruebas, se pueden inyectar respuestas de herramienta corruptas para caracterizar el comportamiento del modelo y definir politicas de reintento o escalado.
- Educacion y demostraciones tecnicas: por su tamano reducido y su receta documentada, es util para ilustrar el ciclo completo de SFT de parametros completos sobre un modelo instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB de pesos mas la memoria de activaciones y la cache KV; en la practica, entre 4 y 6 GB para secuencias de hasta 4.096 tokens.
- En cuantizacion de 8 bits, el peso se reduce a unos 1,6 GB; en 4 bits, a unos 0,8-1 GB (cuantizaciones no documentadas por el autor, pero aplicables con herramientas estandar).
- GPU recomendadas: cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; en hardware profesional, A100, H100 o L40S con holgura. El entrenamiento se realizo en una unica GPU con gradient checkpointing.
- Opciones de despliegue: transformers (codigo de ejemplo en la model card), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), y, previendo conversion a GGUF, llama.cpp u Ollama (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen2.5-1.5B-SFT-Clean-Tool-Use | 1,54 B | no disponible (entrenado a 4.096 tokens) | SFT de parametros completos para estudio de tool deference | no disponible | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1,54 B | no disponible en esta ficha (familia Qwen2.5) | Instruct generalista, sin ajuste especifico de tool use | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes del mismo estudio de tool deference | no disponible | Coleccion en Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: antes de cualquier uso comercial es imprescindible verificar la licencia del checkpoint y la del modelo base Qwen2.5-1.5B-Instruct.
- Idiomas no documentados: aunque hereda el multilingueismo del modelo base, la ficha no detalla cobertura ni calidad por idioma.
- Ventana de contexto no documentada: el entrenamiento se limito a 4.096 tokens renderizados; no hay garantia de comportamiento fiable mas alla de esa longitud.
- Riesgo de alucinacion inherente a un modelo de 1,5 B y a su naturaleza generativa; en tareas de tool calling puede producir argumentos o llamadas incorrectas.
- El objetivo del checkpoint es estudiar la deferencia ante errores de herramientas, por lo que su comportamiento ante salidas erroneas puede no ser el deseado para produccion sin validacion adicional.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; se heredan los del modelo base y los del dataset de trayectorias.
- Es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni evaluaciones independientes publicadas.
- El dataset de entrenamiento es sintetico o curado (dolci-tool-use-10k-clean) y puede no reflejar la distribucion de errores reales de herramientas en produccion.
- No se documentan cuantizaciones oficiales ni recetas de despliegue validadas mas alla de transformers y text-generation-inference.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen2.5-1.5B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion del autor: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
