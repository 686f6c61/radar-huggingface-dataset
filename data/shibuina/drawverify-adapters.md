# shibuina/drawverify-adapters

## Resumen

DrawVerify adapters es un conjunto de adaptadores LoRA publicados por el usuario shibuina sobre el modelo base Qwen/Qwen3-VL-2B-Instruct. Su funcion es actuar como validador de instrucciones robóticas dibujadas a mano: reciben una imagen de 512x512 con un boceto (un circulo alrededor de un objeto, opcionalmente una flecha hacia el destino y un pie de texto sin nombres propios como "move this there") y deciden si esa instruccion describe exactamente una accion sensata antes de que un robot la ejecute.

El repositorio forma parte del informe final CS707 *DrawVerify: Validating Sketched Robot Instructions Before Execution* y se distribuye bajo licencia Apache 2.0. El modelo base tiene 2.000 millones de parametros y es de tipo vision-lenguaje; los adaptadores anaden un cabezal de validacion binaria (valid/wrong) mediante PEFT. El repositorio ocupa 0,4 GB e incluye tres variantes de adaptador entrenadas con distintas estrategias (respuesta directa, racional previo y ajuste fino con bocetos humanos).

Su relevancia actual reside en el ambito de la robotica asistida por lenguaje: en lugar de ejecutar directamente una orden dibujada, el sistema introduce una compuerta de validacion que reduce el riesgo de acciones erroneas en entornos LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen3-VL-2B-Instruct (vision-lenguaje transformer) |
| Parametros totales | 2.000 millones (modelo base); adaptadores LoRA con rango 32 y alpha 64 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen3-VL-2B-Instruct, un modelo vision-lenguaje de 2.000 millones de parametros. La adaptacion se realiza con LoRA de rango 32, alpha 64 y dropout 0,05 sobre todas las proyecciones de atencion y MLP. El entrenamiento de la etapa 1 emplea los 34.165 prompts de entrenamiento del dataset `shibuina/drawvla-prompt-validation-taskblind`, con 2 epocas, batch efectivo de 16 y tasa de aprendizaje 1e-4.

Se publican tres variantes con estrategias distintas: `2b-full4-ans` (solo respuestas generadas, objetivo de respuesta directa, semilla 0), `2b-full4` (respuestas generadas, racional seguido de respuesta, semilla 0) y `2b-full4-hum-s0` (la anterior mas una etapa 2 con 144 bocetos humanos, semilla 0). La puntuacion de salida es P(wrong) = sigmoid(log P(">wrong</answer>") - log P(">valid</answer>")) tras un prefijo forzado `<answer`. El informe del autor reporta medias de tres semillas; este repositorio contiene solo los adaptadores de semilla 0.

## Capacidades

- Validacion binaria de instrucciones dibujadas: determina si un boceto con circulo, flecha opcional y pie de texto corresponde a una accion unica y sensata.
- Comprension de imagenes de 512x512 con marcas manuales (circulos, flechas) y texto asociado.
- Razonamiento previo opcional: la variante `2b-full4` genera un racional antes de la respuesta final.
- Puntuacion calibrada como probabilidad de error (P(wrong)) mediante comparacion de log-verosimilitudes sobre tokens de respuesta.
- Integracion con el pipeline de evaluacion del repositorio de codigo (`training/validator.py`, `eval/eval_vlm.py`).
- No se documentan capacidades de tool calling, agentes, audio ni otros modos.

## Casos de uso

- Compuerta de seguridad previa a la ejecucion robotica: antes de que un brazo ejecute una orden dibujada, el adaptador puntua P(wrong) y bloquea la accion si supera un umbral; es adecuado porque fue entrenado especificamente sobre escenas LIBERO.
- Revision de instrucciones en interfaces de teleoperacion: un operador dibuja la tarea sobre una imagen de la escena y el validador avisa de ambiguedades (por ejemplo, un circulo sin flecha cuando el destino no es obvio).
- Filtrado de datos de entrenamiento para politicas roboticas: se pueden descartar bocetos ambiguos antes de incorporarlos a un dataset de imitacion, usando la puntuacion P(wrong) como criterio.
- Evaluacion comparativa de metodos de validacion: el repositorio incluye predicciones por prompt (`eval/`) que permiten reproducir tablas y comparar contra la linea base de geometria de pixeles.
- Investigacion en vision-lenguaje aplicada a robotica: sirve como ejemplo reproducible de adaptacion LoRA de un VLM de 2B para una tarea de clasificacion binaria con prompt forzado.
- Prototipado de asistentes de dibujo para robots domesticos: el adaptador puede integrarse en un bucle de confirmacion humana donde el usuario revise la propuesta antes de ejecutar.

## Benchmarks y rendimiento

| Adaptador | Entrenamiento | LIBERO-90 AUROC | Bocetos humanos AUROC |
|---|---|---|---|
| `2b-full4-ans` | etapa 1, prompts generados, respuesta directa (semilla 0) | 0,965 | 0,918 |
| `2b-full4` | etapa 1, prompts generados, racional y respuesta (semilla 0) | 0,910 | 0,886 |
| `2b-full4-hum-s0` | `2b-full4` + etapa 2 con 144 bocetos humanos (semilla 0) | 0,971 | 0,901 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 2.000 millones de parametros y el repositorio de adaptadores ocupa 0,4 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio usa PEFT con Qwen/Qwen3-VL-2B-Instruct y scripts de evaluacion propios (`eval/eval_vlm.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (validadores de instrucciones dibujadas para robotica).

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en escenas LIBERO; no hay evidencia de generalizacion a otros entornos roboticos.
- Las etiquetas del conjunto de test humano provienen de un unico anotador.
- La regla de "pick-with-arrow" se fijo observando el conjunto de test, lo que introduce riesgo de sobreajuste en la evaluacion.
- Un sistema desplegado deberia mantener un paso de confirmacion humana antes de ejecutar la accion.
- El repositorio solo contiene adaptadores de semilla 0; las medias de tres semillas del informe no estan incluidas.
- No se documentan sesgos, idiomas soportados ni cuantizaciones disponibles.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.

## Enlaces

- Hugging Face: https://huggingface.co/shibuina/drawverify-adapters
- Dataset: https://huggingface.co/datasets/shibuina/drawvla-prompt-validation-taskblind
- Codigo: https://github.com/shibuina/drawverify
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
