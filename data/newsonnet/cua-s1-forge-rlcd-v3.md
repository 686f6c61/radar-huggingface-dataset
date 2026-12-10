# NewSonnet/cua-s1-forge-rlcd-v3

## Resumen

CUA-S1 Forge RLCD-v3 es un clasificador de texto de un solo paso para acciones de formulario en entornos de computer-use, desarrollado por el usuario NewSonnet. Se trata de un ajuste fino (fine-tune) guiado por verificador sobre el modelo base CUA-S1, cuyo objetivo es predecir la siguiente accion (Check, Click, Fill o Skip) dado el estado de un formulario sintetico. El modelo es extremadamente pequeno: 706.048 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos ligeros para tareas de clasificacion muy acotadas.

La relevancia de esta version radica en su metodologia de entrenamiento, no en su escala: emplea una funcion de perdida que combina la recompensa esperada exacta para etiquetas one-hot del verificador, un anclaje de entropia cruzada sobre la distribucion natural de acciones y una ponderacion por inverso de la frecuencia (raiz cuadrada) en el termino de recompensa. El resultado es una mejora marginal de 0,66 puntos porcentuales en top-1 accuracy respecto a la referencia supervisada, a costa de un empeoramiento de la calibracion.

El modelo se publica bajo licencia MIT, con pesos en safetensors y formato PyTorch, y esta orientado exclusivamente a clasificacion de acciones de formulario en episodios sinteticos. No debe confundirse con un agente autonomo de navegacion: su alcance es la clasificacion de un unico paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador transformer de un solo paso, segun la model card) |
| Parametros totales | 706.048 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de describirlo como un clasificador de texto de un solo paso derivado del modelo CUA-S1. Por el numero de parametros (706.048), se trata de un modelo de dimension muy reducida, probablemente un cabezal de clasificacion sobre representaciones de formulario o un transformer en miniatura. La tarea es clasificacion de acciones con cuatro clases: Check, Click, Fill y Skip.

El entrenamiento parte del checkpoint supervisado CUA-S1 Forge y aplica cuatro epocas con learning rate de 1e-4, batch size de 128 y coeficiente de recompensa esperada de 0.10. La innovacion tecnica es la combinacion de tres terminos en la perdida: recompensa esperada exacta para etiquetas one-hot del verificador, anclaje de entropia cruzada sobre la distribucion natural de acciones y ponderacion por inverso de la frecuencia (raiz cuadrada) en el termino de recompensa. La seleccion de checkpoint se realiza por NLL de validacion, con accuracy macro balanceada como criterio secundario. La evaluacion se hizo sobre el dataset sintetico determinista `smoke-600`, con firmas de formulario separadas entre particiones, semilla 20260924 y una GPU NVIDIA T4 en Google Colab.

## Capacidades

- Clasificacion de acciones de formulario en un solo paso: predice una de cuatro clases (Check, Click, Fill, Skip) a partir del estado del formulario.
- Clasificacion de texto generica segun el pipeline declarado (`text-classification`).
- Entrenamiento guiado por verificador con recompensa esperada exacta, orientado a etiquetas one-hot.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, tool calling, agentes ni multilingues.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Clasificacion de la siguiente accion en formularios web sinteticos: el modelo recibe el estado del formulario y devuelve la accion candidata (Check, Click, Fill o Skip), adecuado para pipelines de evaluacion de agentes de computer-use en entornos controlados.
- Verificacion de heuristicas de rellenado de formularios: dado un formulario con campos pendientes, el clasificador puede priorizar entre marcar una casilla, hacer clic, rellenar o saltar, como componente de un sistema mayor de automatizacion.
- Generacion de datos de entrenamiento para agentes: sus predicciones pueden usarse como etiquetas debiles o como filtro en la construccion de datasets de acciones de formulario.
- Evaluacion comparativa de metodos de ajuste fino: al publicarse junto al checkpoint base, sirve como referencia reproducible para medir el efecto del RLCD (recompensa guiada por verificador) frente a supervision clasica.
- Investigacion en calibracion de clasificadores: su tabla de ECE y NLL permite estudiar el trade-off entre accuracy y calibracion en modelos diminutos.
- Prototipado rapido en entornos con recursos minimos: con 706.048 parametros, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de concepto de clasificacion de acciones.

## Benchmarks y rendimiento

Resultados sobre la particion de test sintetica `smoke-600` (1.821 ejemplos, semilla 20260924, NVIDIA T4):

| Metrica | Baseline | RLCD-v3 | Cambio |
|---|---:|---:|---:|
| Top-1 accuracy | 51,6749 % | 52,3339 % | +0,659 pp |
| Negative log-likelihood | 1,6714 | 1,6191 | -0,0523 |
| Expected calibration error | 0,0355 | 0,0429 | +0,0074 |
| Macro action accuracy | 47,9940 % | 48,7460 % | +0,752 pp |

Accuracy por accion:

| Accion | Baseline | RLCD-v3 |
|---|---:|---:|
| Check | 92,7536 % | 94,2029 % |
| Click | 0,0000 % | 0,0000 % |
| Fill | 1,2563 % | 4,3970 % |
| Skip | 97,9661 % | 96,3842 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano de 706.048 parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) o incluso CPU; el entrenamiento de referencia se hizo en una NVIDIA T4.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la latencia sera del orden de microsegundos a milisegundos en GPU y de pocos milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| CUA-S1 Forge RLCD-v3 | 706.048 | No disponible | Clasificacion de acciones de formulario | MIT | Hugging Face |
| CUA-S1 Forge (checkpoint base) | No disponible | No disponible | Clasificacion de acciones de formulario | No disponible | Hugging Face |
| Clasificadores de texto genericos (p. ej. DistilBERT) | ~66 M | 512 tokens | Clasificacion de texto general | Apache 2.0 / MIT | Hugging Face |

La comparativa con clasificadores genericos solo es orientativa: RLCD-v3 esta especializado en un dominio sintetico muy concreto y no compite en tareas generales de NLP. No se dispone de datos de benchmarks de los modelos alternativos en este mismo conjunto de evaluacion.

## Limitaciones y advertencias

- La accuracy de la clase Click es 0,0000 % tanto en baseline como en RLCD-v3: el modelo no predice correctamente esta accion en el conjunto de test.
- La accuracy de Fill es muy baja (4,3970 % en RLCD-v3), lo que limita su utilidad practica para esa accion.
- La calibracion empeora respecto al baseline (ECE de 0,0355 a 0,0429), pese a la mejora en NLL.
- La accuracy de Skip disminuye (de 97,9661 % a 96,3842 %), lo que indica un trade-off entre clases.
- La evaluacion se limita a un unico split sintetico y una unica semilla; no hay evidencia de generalizacion a datos reales.
- El alcance declarado excluye navegacion autonoma, ejecucion en navegador real y exito de tarea de extremo a extremo.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un clasificador, el riesgo principal es la clasificacion erronea, no la generacion de texto.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo tiene 23 descargas y 0 likes, lo que sugiere poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewSonnet/cua-s1-forge-rlcd-v3
- Checkpoint inicial: https://huggingface.co/NewSonnet/cua-s1-forge-rlcd
- Repositorio fuente y reporte completo: https://github.com/EF-Code/cua-s1-forge/tree/f074fafb98337fe362d998dd9e6182a6d2b4f06f
