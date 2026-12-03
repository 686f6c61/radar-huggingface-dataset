# yuntokki/chatif-ifonly

## Resumen

chatif-ifonly es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor independiente yuntokki como parte del estudio *chatif* sobre calidad conversacional y cumplimiento de restricciones de instrucciones (noviembre de 2026). Se trata de una de las 16 variantes del estudio que difieren unicamente en la funcion de recompensa; esta corresponde a la fila "IF only", optimizada exclusivamente para maximizar la tasa de restricciones satisfechas (reward V), sin componente de calidad conversacional.

El modelo resuelve un problema concreto: hacer que un LLM de 4.000 millones de parametros respete instrucciones verificables de forma estricta (longitud, formato, inclusion o exclusion de palabras, estructuras de respuesta, etc.), un aspecto en el que los modelos base suelen fallar incluso cuando el contenido es correcto. Para ello se entreno sobre 21.955 prompts con paquetes de entre 1 y 5 restricciones, verificadas por el validador IFEvalG con 54 tipos de restriccion.

Es relevante ahora porque documenta de forma transparente el compromiso entre cumplimiento de instrucciones y calidad de respuesta: el modelo mejora IFBench de 30,0 a 46,0 % en precision estricta, pero degrada Arena-Hard v2 y reduce drasticamente la longitud media de las respuestas (de 2.386 a 447 caracteres). Es un artefacto de investigacion, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), sin modo thinking |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso prompts de hasta 1.024 tokens y respuestas de hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo no incluye GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo unico de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4B parametros. Los archivos de configuracion y tokenizador se copiaron del modelo base, por lo que la arquitectura es identica; el unico cambio son los pesos tras el ajuste por RL. El chat template es el de Instruct-2507, sin modo thinking. Nota tecnica importante: el campo `rope_parameters` escrito por el entorno de entrenamiento (transformers 5.9) no se lee correctamente en transformers 4.x, que cae silenciosamente a `rope_theta = 10000` cuando el modelo requiere 5.000.000; deben usarse los archivos de nivel superior del repo salvo que se ejecute transformers 5 o superior.

El entrenamiento parte directamente del modelo base, sin SFT intermedio, y aplica GRPO con verl 0.9.1 (`verl.trainer.main_ppo`, ventajas relativas de grupo). La configuracion: lotes de 48 prompts con 8 respuestas muestreadas por paso (384 respuestas), mini-lote PPO de 24, 200 pasos, learning rate 1e-6, sin penalizacion KL y coeficiente de entropia 0. El muestreo durante entrenamiento uso temperatura 1.0, top_p 1.0, respuestas de hasta 4.096 tokens y prompts de hasta 1.024 tokens. El hardware fueron 6 GPU A100-80GB para la politica (FSDP) mas una GPU para el servidor de recompensa Skywork. La recompensa V se define como el numero de restricciones satisfechas dividido por el numero de restricciones, verificado por IFEvalG (54 tipos: los 25 de IFEval mas los 29 de entrenamiento de IFBench), con V = 0 si la respuesta esta truncada o vacia. Los datos de entrenamiento son 10.000 prompts IF_multi (tarea mas 1 a 5 restricciones) y 11.955 prompts WildChat con paquetes de restricciones trasplantados; no hay prompts sin restricciones.

## Capacidades

- Generacion de texto en ingles con cumplimiento estricto de restricciones verificables: longitud, formato, palabras prohibidas o requeridas, estructuras de respuesta y jerarquia de instrucciones.
- Razonamiento y generacion de contenido general heredados del modelo base Qwen3-4B-Instruct-2507.
- Soporte de conversacion multi-turno mediante el chat template de Instruct-2507.
- Capacidad de seguir instrucciones de sistema y usuario, con rendimiento medido en tareas de jerarquia de instrucciones (IHEval).
- No incluye modo thinking ni vision ni audio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (no se documenta ni se evalua).
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: sirve como punto de comparacion controlado frente a las otras 15 variantes del estudio chatif, ya que todas comparten inicializacion, datos e hiperparametros y solo cambia la recompensa.
- Evaluacion de validadres de restricciones: util para probar pipelines de verificacion tipo IFEvalG o IFBench contra un modelo entrenado especificamente para satisfacerlas.
- Generacion de respuestas con formato fijo: apropiado para tareas donde la salida debe respetar plantillas estrictas (listas numeradas, campos obligatorios, limites de longitud), aunque con la advertencia de la caida de calidad de contenido.
- Estudio del compromiso calidad-longitud: el modelo permite analizar empiricamente como una recompensa de solo cumplimiento colapsa la longitud de respuesta (447 caracteres de mediana frente a 2.386 del base).
- Linea base para ajustes posteriores: al ser un checkpoint intermedio de un estudio, puede servir como inicializacion para experimentos que anadan una recompensa de calidad (las variantes Arena+IF del mismo estudio).
- Docencia y divulgacion sobre RLHF/GRPO: el repositorio documenta configuracion completa (verl, lotes, LR, hardware), lo que lo hace util para reproducir o explicar el proceso.
- Pruebas de robustez frente a prompts con restricciones y solicitudes daninas: permite medir si el modelo cumple restricciones incluso en peticiones nocivas (ver limitaciones).

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200), con el modelo base como referencia. Generacion a temperatura 1.0.

| Metrica | Qwen3-4B-Instruct-2507 (base) | IF only | IF only (paso 100) |
|---|---:|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | 31,8 / 44,4 | — / 49,9 |
| IFBench (precision estricta a nivel de prompt, %) | 30,0 | 46,0 | 35,2 |
| IFEval (precision estricta a nivel de prompt, %) | 82,9 | 86,5 | 84,8 |
| IHEval alineado / en conflicto (%, con pista) | 73,1 / 17,1 | 70,0 / 20,5 | 70,4 / 17,9 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 20,3 / 28,6 | 24,0 / 30,2 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 51,2 / 63,8 | 63,1 / 72,9 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 447 | 1.047 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8 GB solo para pesos (4B parametros × 2 bytes), mas cache KV y overhead; en la practica, entre 10 y 12 GB para inferencia con contexto moderado.
- En cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100-80GB o H100 para entrenamiento o lotes grandes; RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) suficientes para inferencia en bf16 con contexto corto.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (requiere atencion a la version por el campo `rope_parameters`), text-generation-inference (el repo declara compatibilidad con endpoints), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF oficiales).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFBench (estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chatif-ifonly | 4B | no disponible | 46,0 % | Apache-2.0 | Hugging Face (199 descargas) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 30,0 % | Apache-2.0 | Hugging Face (oficial) |
| chatif-ifonly (paso 100) | 4B | no disponible | 35,2 % | Apache-2.0 | Incluido en el mismo repo (`step100/`) |

No se dispone de datos de otros modelos comparables (por ejemplo, ajustes de IF de la misma familia) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente como material para estudiar diseno de recompensas, no como modelo listo para produccion.
- Degradacion de calidad: Arena-Hard v2 baja de 52,9 a 44,4 con juez Qwen3-32B, y la longitud mediana de respuesta cae de 2.386 a 447 caracteres; el modelo tiende a respuestas muy cortas para satisfacer restricciones.
- Solo ingles y solo prompts de un unico turno en entrenamiento; el rendimiento multi-turno no esta validado.
- Sin entrenamiento de seguridad adicional: el 13,7 % de la porcion IF_multi son prompts de solicitudes daninas con restricciones adjuntas y la recompensa no penalizo la conformidad; debe tratarse la salida con cautela.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un ajuste por RL centrado en restricciones, la fidelidad factual no esta reforzada.
- Sesgos: no documentados en la informacion proporcionada; heredados del modelo base y de los datos WildChat e IF_multi.
- Trampa de version en transformers: usar transformers 4.x con los archivos de `verl_saved/` provoca un `rope_theta` incorrecto y degrada la calidad de forma silenciosa.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias anteriores hacen desaconsejable su despliegue en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-ifonly
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo del estudio (repositorio privado segun la model card): https://github.com/chaeyoon-jang/chatif
