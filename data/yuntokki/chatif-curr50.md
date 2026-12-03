# yuntokki/chatif-curr50

## Resumen

chatif-curr50 es un ajuste fino por aprendizaje por refuerzo del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario yuntokki en el marco del estudio *chatif* (calidad de conversacion cruzada con restricciones de seguimiento de instrucciones, noviembre de 2026). El modelo forma parte de un conjunto de 16 ejecuciones experimentales que solo difieren en la funcion de recompensa utilizada durante el entrenamiento; esta corresponde a la variante "chat 50 → multi-task" y se publica como el checkpoint del paso 200 de entrenamiento.

El problema que aborda es la tension entre la calidad percibida de las respuestas conversacionales y el cumplimiento estricto de restricciones en las instrucciones. Para ello se entrena con GRPO (Group Relative Policy Optimization) sobre el modelo base, sin SFT intermedio, usando una recompensa curricular que en los primeros 50 pasos aplica un juez de calidad (Skywork) y a partir de ahi combina una regla multitarea: verificacion de restricciones para prompts de instrucciones y calidad para prompts de chat.

Se trata de un modelo de 4.022.468.096 parametros (aproximadamente 4B) con arquitectura transformer densa heredada de Qwen3, licencia Apache-2.0 y pesos en safetensors bf16. Es relevante como artefacto de investigacion para estudiar como el diseno de la recompensa en RL afecta al equilibrio entre calidad conversacional y seguimiento de instrucciones, un eje poco documentado en modelos pequenos de uso abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo; el entrenamiento uso prompts de hasta 1.024 tokens y respuestas de hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo unico de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parametros. El ajuste se realiza con GRPO usando verl 0.9.1 (`verl.trainer.main_ppo`), con ventajas relativas al grupo, sin SFT intermedio y sin penalizacion KL ni coeficiente de entropia. La configuracion de entrenamiento emplea lotes de 48 prompts con 8 respuestas muestreadas por paso (384 respuestas), mini-lote PPO de 24 y 200 pasos totales, con learning rate 1e-6, temperatura 1.0 y top_p 1.0. El hardware utilizado fue de 6 GPU A100-80GB para la politica (FSDP), una GPU para el servidor de recompensa Skywork y una GPU adicional para RewardAnything en las ejecuciones que lo requerian.

La innovacion principal es el diseno de la recompensa curricular: en los pasos 0-50 se aplica unicamente el juez de calidad Q (Skywork) sobre todos los prompts; a partir del paso 50 se activa la regla multitarea, que aplica verificacion de restricciones (V) a los prompts de instrucciones y mixtos, y calidad (Q) a los prompts de chat. Los datos de entrenamiento provienen de `train_30k.parquet` del repositorio de datos `yuntokki/chatif-data`. El modelo no incorpora modo de razonamiento (thinking); la plantilla de chat es la de Instruct-2507.

## Capacidades

- Generacion de texto conversacional en ingles con calidad reforzada mediante recompensa de juez externo.
- Seguimiento de instrucciones con restricciones estrictas (formato, longitud, prohibiciones lexicas, etc.), evaluado con IFBench e IFEval.
- Razonamiento multitarea sobre prompts que combinan requisitos de contenido y de formato.
- Capacidad de mantener calidad de contenido bajo restricciones (evaluacion conjunta Arena+IFBench y Arena+IFEval).
- Soporte de plantilla de chat de tipo instructivo (sin modo thinking).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: sirve como punto de comparacion frente a las otras 15 ejecuciones del estudio chatif para aislar el efecto de la recompensa curricular en calidad y seguimiento de instrucciones.
- Generacion de respuestas conversacionales con restricciones de formato: util para prototipar asistentes que deben respetar limites de longitud, evitar ciertas palabras o ajustarse a plantillas estrictas, gracias a su entrenamiento especifico en IFBench e IFEval.
- Evaluacion de modelos pequenos en entornos academicos: con 4B parametros y licencia Apache-2.0, es adecuado para experimentos reproducibles en laboratorios con recursos limitados.
- Baseline para experimentos de alineacion: permite medir como cambia el comportamiento al sustituir la recompensa curricular por otras variantes del mismo estudio.
- Pruebas de robustez ante jerarquias de instrucciones: util para analizar el comportamiento en escenarios de conflicto sistema/usuario (IHEval), aunque el modelo no supera al base en esta metrica.
- Generacion controlada en pipelines de investigacion: integrable via transformers o text-generation-inference en flujos de evaluacion automatizada de calidad y cumplimiento.

## Benchmarks y rendimiento

Resultados del paso 200 publicados en la model card, comparados con el modelo base Qwen3-4B-Instruct-2507. Todas las generaciones a temperatura 1.0.

| Metrica | Qwen3-4B-Instruct-2507 (base) | chatif-curr50 |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38.5 / 52.9 | no disponible / 59.5 |
| IFBench (precision estricta a nivel de prompt, %) | 30.0 | 31.4 |
| IFEval (precision estricta a nivel de prompt, %) | 82.9 | 84.7 |
| IHEval alineado / conflicto (%, con pista) | 73.1 / 17.1 | 70.8 / 16.1 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22.8 / 25.0 | 25.9 / 28.2 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66.3 / 72.5 | 71.9 / 77.5 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 2.155 |

El autor advierte que las columnas conjuntas deben leerse junto con la longitud de respuesta, ya que varios disenos de recompensa mueven el modelo principalmente a lo largo del eje de longitud de la respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica se recomienda al menos 12-16 GB.
- En cuantizacion de 8 bits o 4 bits (no oficial, generada por la comunidad) cabria en GPU de consumo como RTX 3060 12 GB, RTX 4070 o superiores; no se documentan cuantizaciones oficiales.
- GPU recomendadas para bf16: A100-80GB (usada en entrenamiento), H100, L40S o RTX 4090 (24 GB) para inferencia comoda.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090) en bf16 con contexto moderado.
- Opciones de despliegue: transformers (probado en la model card), text-generation-inference (tag `text-generation-inference` presente), vLLM y llama.cpp/Ollama mediante conversion a GGUF no oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| chatif-curr50 | 4,02B | no disponible | Apache-2.0 | Ajuste RL con recompensa curricular; solo ingles |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | Apache-2.0 | Modelo base; mejor IHEval, peor Arena+IFBench/IFEval conjunto |
| Qwen3-4B (variantes instruct) | ~4B | no disponible | Apache-2.0 | Familia de referencia; sin ajuste RL especifico de este estudio |
| Mistral-Small-3.2-24B | ~24B | no disponible | no disponible | Usado como juez en la evaluacion, no como modelo comparable directo |

No se dispone de datos de benchmarks de otras alternativas de 4B en la informacion proporcionada para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Entrenado unicamente con prompts de un solo turno en ingles; el rendimiento multilingue no esta garantizado.
- No se anadio entrenamiento de seguridad adicional al del modelo base.
- Un 13,7 % de la porcion IF_multi de los prompts de entrenamiento son peticiones daninas con restricciones adjuntas, y la recompensa no penalizo su cumplimiento; tratar las salidas con cautela.
- El modelo no supera al base en IHEval (alineado y conflicto), por lo que su manejo de jerarquias de instrucciones es ligeramente peor.
- Riesgo de alucinacion inherente a modelos de 4B, no mitigado especificamente en este ajuste.
- La recompensa basada en juez externo puede favorecer respuestas mas cortas (longitud mediana 2.155 frente a 2.386 caracteres del base), lo que puede reducir detalle.
- Los archivos de configuracion de nivel superior se copiaron del modelo base; si se usan los de `verl_saved/` con transformers 4.x, el campo `rope_parameters` se ignora y se cae silenciosamente a `rope_theta = 10000` en lugar de 5.000.000, degradando la calidad. Usar los archivos de nivel superior salvo con transformers >= 5.
- Es un artefacto de investigacion; su uso en produccion requiere validacion adicional.
- Licencia Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-curr50
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Codigo del estudio chatif (privado segun la model card): https://github.com/chaeyoon-jang/chatif
