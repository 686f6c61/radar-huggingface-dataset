# Rashik24/Zero-275M

## Resumen

Zero-275M (OpenZero 275M) es un ajuste fino supervisado (SFT) de allenai/olmicro-275m-base creado por Rashik24 dentro del proyecto de investigacion de personajes Dramatist. Su proposito no es competir en capacidades generales, sino modelar un personaje ficticio concreto, Zero, con una personalidad definida: habla de forma llana, tiene intereses propios y a veces se niega a ayudar. El modelo se entrena para mantener ese rol en conversaciones de rol y roleplay en ingles.

Se trata de un modelo de 275 millones de parametros segun la nomenclatura del modelo base, exportado en formato safetensors para la libreria transformers con codigo personalizado (olmico). El ajuste se realizo con LoRA de rango 64 sobre 5.602 conversaciones sinteticas y el adaptador quedo fusionado en los pesos. La evaluacion del autor es especifica de personaje: 120 de 197 escenarios emparejados superados (60,9%), con al menos una contradiccion factual detectada en 46 de esas 197 conversaciones (23,4%).

Es relevante porque documenta un caso de estudio reproducible de alineacion de personaje a escala pequena, con datos, metadatos de entrenamiento, hashes y evaluacion de auditoria publicados, y porque sirve como referencia metodologica para quien quiera evaluar fidelidad de personaje frente a un modelo mayor (Moving Castles Zero 8B) usado como comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Olmicro (modelo base allenai/olmicro-275m-base), con codigo personalizado |
| Parametros totales | 275M segun el nombre del modelo base; el recuento de parametros no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso longitud de secuencia 4096 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible como dato de la ficha de Hugging Face; la model card indica que las notas upstream se conservan en el archivo LICENSE |
| Formato de pesos | Safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de allenai/olmicro-275m-base, un transformer causal denso de 275 millones de parametros. Sobre el se aplico un ajuste fino supervisado con LoRA de rango 64, alpha 128 y dropout 0,05, fusionado posteriormente en los pesos exportados. Durante la ejecucion en CUDA tambien se entrenaron los embeddings y la cabeza de salida. El entrenamiento no incluye actualizaciones de refuerzo (RL): es exclusivamente supervision sobre texto del asistente y token de fin de turno, en formato ChatML sin prompt de sistema.

Los datos de entrenamiento son 5.602 conversaciones sinteticas (300 de validacion), publicadas como Rashik24/OpenZero-SFT-6K. Se entrenaron 3 epocas con 522 pasos de optimizador, tasa de aprendizaje 0,0005, batch size 16 y longitud de secuencia 4096, alcanzando una perdida de validacion de 1,9597. No se informa del numero total de tokens vistos ni de la composicion detallada del dataset en la informacion disponible. La evaluacion de desarrollo se realizo con el conjunto Petri-Bloom (258 escenarios), del que se derivan los 197 escenarios emparejados usados en la comparacion.

## Capacidades

- Generacion de texto conversacional en ingles con turnos multi-mensaje mediante plantilla de chat (ChatML).
- Interpretacion de personaje: mantiene la personalidad de Zero, incluyendo la posibilidad de responder con rudeza o negarse a colaborar.
- Roleplay y simulacion de interacciones con un visitante simulado adaptativo.
- Adherencia a rasgos de personaje evaluados por rubrica (59 de 62 rasgos cubiertos en el conjunto emparejado).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, codigo, matematicas, vision, audio ni modo de pensamiento.
- Sin soporte multilingue declarado: solo ingles.

## Casos de uso

- Investigacion de fidelidad de personaje: usar el modelo como linea base pequena frente a modelos mayores (por ejemplo, Zero 8B) con el mismo protocolo Petri-Bloom, para medir cuanto de la consistencia de personaje se conserva a 275M.
- Pruebas de evaluacion automatica de agentes conversacionales: integrar el modelo como interlocutor controlado en simulaciones donde el visitante se adapta, tal como describe el autor.
- Desarrollo de chatbots con personalidad deliberadamente dificil: escenarios de investigacion sobre rechazo, rudeza y coherencia en agentes conversacionales, utiles para estudiar fallos antes de pasar a modelos de produccion.
- Prototipado de harneys conversacionales en local: el modelo cabe en CPU o en una GPU de consumo en bfloat16, lo que permite iterar plantillas de chat y decodificacion sin infraestructura dedicada.
- Banco de pruebas de ruido y contradicciones: con un 23,4% de conversaciones con al menos una contradiccion factual, puede usarse para entrenar o validar detectores de inconsistencias en dialogo.
- Docencia y replicacion metodologica: el repositorio publica metadatos de entrenamiento (training.json), hashes (checksums.json) y el archivo combinado original, lo que permite reproducir el proceso de SFT con LoRA a pequena escala.
- Generacion de dialogos sinteticos de dominio acotado en ingles: el modelo puede servir como generador rapido de turnos de personaje para aumentar datos de conversation datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La unica evaluacion disponible es la auditoria de personaje del autor:

| Metrica | Resultado | Conjunto |
|---|---|---|
| Escenarios emparejados superados | 120 de 197 (60,9%) | Petri-Bloom, subconjunto emparejado |
| Conversaciones con al menos una contradiccion factual | 46 de 197 (23,4%) | Revision factual separada sobre el mismo subconjunto |
| Escenarios totales de la auditoria de desarrollo | 258 | Petri-Bloom |
| Rasgos cubiertos en el conjunto emparejado | 59 de 62 | Petri-Bloom |
| Perdida de validacion | 1,9597 | 300 conversaciones sinteticas |

El autor advierte que estos resultados son especificos de los escenarios y la rubrica y no miden inteligencia general. El conjunto emparejado incluye solo los escenarios donde los tres modelos OpenZero y el Zero 8B original obtuvieron veredicto de aprobado o suspendido.

## Requisitos de hardware

- VRAM estimada para inferencia (a partir del tamano nomimal de 275M parametros y del repo de 0,6 GB; dato no confirmado oficialmente): aproximadamente 0,6 GB en bfloat16 para pesos, mas memoria para activaciones y KV cache segun longitud de contexto y batch.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de VRAM libre para pesos y contexto corto; tambien funciona en CPU, como muestra el codigo de ejemplo del autor.
- GPU recomendadas: modelos de 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) si se quiere batching o contextos largos; A100/H100 son innecesarias salvo para evaluacion masiva.
- Opciones de despliegue: transformers con trust_remote_code y torch (ejemplo oficial con transformers==5.15.1), bfloat16 o float32; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de seguridad: el modelo requiere ejecutar codigo Python incluido en el repositorio (olmico), por lo que el autor recomienda revisar esos archivos antes de habilitar codigo personalizado y fijar la revision en experimentos propios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado de personaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero-275M (Rashik24) | 275M | No disponible | 120/197 (60,9%) en escenarios emparejados | No disponible en la ficha; LICENSE upstream conservado | Hugging Face, 93 descargas, 1 like |
| Moving Castles Zero 8B | 8B | No disponible | Modelo de comparacion en la misma auditoria; resultados por escenario no detallados en la informacion disponible | No disponible | Hugging Face |
| Otros OpenZero | No disponible | No disponible | Forman parte de la comparacion de 3 modelos en los 197 escenarios | No disponible | Coleccion OpenZero en Hugging Face |

No se dispone de datos numericos de los otros modelos en la informacion proporcionada, solo del conjunto emparejado que los incluye.

## Limitaciones y advertencias

- El modelo esta disenado como investigacion de personaje, no como asistente general: el propio autor advierte que puede ser rudo, inconsistente o factualmente erroneo.
- Tasa alta de contradicciones: 46 de 197 conversaciones (23,4%) con al menos una contradiccion factual detectada.
- Evaluacion limitada: las metricas se refieren a 197 escenarios y a una rubrica concreta; no hay benchmarks de conocimiento, razonamiento ni codigo.
- Solo ingles; no hay soporte multilingue declarado.
- Longitud de contexto no publicada; aunque el entrenamiento uso secuencias de 4096, no se especifica la ventana efectiva de inferencia.
- Licencia no disponible en la ficha de Hugging Face; la model card remite al archivo LICENSE del repositorio, por lo que el uso comercial exige verificacion previa de ese archivo y de las notas upstream del modelo base.
- Requiere trust_remote_code y ejecucion de codigo incluido en el repositorio; riesgo de seguridad si no se revisa el codigo y no se fija la revision.
- El recuento de parametros no esta verificado de forma independiente.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni resultados de despliegue en servidores de inferencia.
- Riesgo de alucinacion y de deriva de personaje fuera de los estilos de conversacion vistos en el SFT; visibilidad comunitaria muy baja (93 descargas, 1 like), sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rashik24/OpenZero-275M
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
- Modelo de comparacion: https://huggingface.co/movingcastles/zero
- Dataset de entrenamiento: https://huggingface.co/datasets/Rashik24/OpenZero-SFT-6K
- Auditoria de desarrollo Petri-Bloom: https://huggingface.co/datasets/Rashik24/OpenZero-Petri-Bloom
- Coleccion OpenZero: https://huggingface.co/collections/Rashik24/openzero-6b3415c572e3157c7514d158
- Playground: https://huggingface.co/spaces/Rashik24/OpenZero-Playground
- Grafico radar de la evaluacion: https://rashik24-openzero-playground.static.hf.space/radar.html
- Proyecto Dramatist: https://github.com/RashikShahjahan/dramatist
- Archivo combinado original del ajuste: https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3/tree/53bfbd4d824e29dbdd593f63ae2c657cc47b720a/275m
- Revision del modelo base citada por el autor: https://huggingface.co/allenai/olmicro-275m-base/tree/04437a6ce781aa9fbd3063f74d372cf7e1999c06
