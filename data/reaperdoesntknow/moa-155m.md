# reaperdoesntknow/MoA-155M

## Resumen

MoA-155M es un modelo de generacion de texto de pequeno tamano (155 millones de parametros) publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC: Research Division. Se distribuye a traves de Hugging Face con la libreria transformers, licencia Apache 2.0 y pipeline de text-generation, y esta etiquetado como compatible con endpoints. El modelo se presenta como parte de un marco teorico propio denominado Discrepancy Calculus (DISC), que el autor describe como un enfoque de teoria de la medida para analizar la brecha entre el comportamiento esperado y el observado durante el entrenamiento.

La model card es practicamente un esqueleto autogenerado: la mayoria de secciones (arquitectura, datos de entrenamiento, hiperparametros, evaluacion, impacto ambiental) contienen el marcador "[More Information Needed]". Los unicos datos sustantivos son los datasets declarados (TIGER-Lab/MathInstruct y yahma/alpaca-cleaned), el idioma (ingles) y el tamano del repositorio (0,4 GB). No se especifica el modelo base del que deriva ni la arquitectura concreta.

Por su escala y por los datasets de ajuste (instrucciones matematicas y alpaca limpio), el modelo encaja en la categoria de modelos pequenos ajustados para instrucciones, utilizable en entornos con recursos muy limitados o como componente experimental. Su relevancia practica es limitada fuera de ese contexto, dado que la documentacion tecnica es minima y no hay benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; no se detalla en la model card) |
| Parametros totales | 155M (segun el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,4 GB; presumiblemente safetensors o pytorch, no confirmado) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna mas alla de que es un modelo de transformers para generacion de texto. La model card no especifica si es un transformer decoder-only, ni el numero de capas, dimensiones ocultas o cabezas de atencion. Tampoco se indica el modelo base del que se parte ni si hubo preentrenamiento propio.

En cuanto al entrenamiento, los unicos datos son los datasets declarados: TIGER-Lab/MathInstruct (instrucciones matematicas) y yahma/alpaca-cleaned (instrucciones generales limpias). No se documentan el numero de tokens, la composicion exacta del dataset, la presencia de RLHF/DPO ni los hiperparametros. La model card menciona el marco Discrepancy Calculus (DISC) con conceptos como operador de discrepancia, conjuntos de salto y ghost imprinting, pero no aporta detalles verificables sobre como se aplican al entrenamiento de este modelo concreto.

## Capacidades

- Generacion de texto en ingles a partir de instrucciones (pipeline text-generation).
- Ajuste declarado sobre datos de instrucciones matematicas (MathInstruct) y generales (alpaca-cleaned), lo que sugiere cierta capacidad para resolver problemas matematicos sencillos y seguir instrucciones basicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: por su tamano (155M) y su licencia Apache 2.0, sirve para validar integraciones con transformers y endpoints sin coste de GPU dedicada.
- Ajuste fino experimental sobre dominios acotados: al ser un modelo pequeno, se puede reentrenar en una sola GPU consumer para tareas de clasificacion o generacion muy especificas.
- Generacion de respuestas a instrucciones simples en ingles: util para demos internas o entornos de prueba donde no se requiere alta calidad.
- Educacion e investigacion sobre modelos pequenos: sirve como caso de estudio de ajuste por instrucciones a escala reducida y para reproducir experimentos con los datasets declarados.
- Componente en sistemas de bajo consumo: puede desplegarse en CPU o en GPUs de gama baja para tareas de generacion de texto no criticas.
- Evaluacion de tecnicas de cuantizacion: su tamano permite comparar rapidamente el impacto de distintas cuantizaciones en calidad y latencia, aunque el autor no documente formatos soportados.
- Base para experimentos con el marco DISC: investigadores interesados en la propuesta teorica del autor pueden usar el modelo como punto de partida, aunque la documentacion es escasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,6 GB solo para pesos (155M x 4 bytes); en fp16/bf16, unos 0,3 GB; en cuantizacion de 8 bits, unos 0,15 GB. Estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers (libreria declarada), y presumiblemente vLLM, llama.cpp u Ollama si se dispone de pesos en formato compatible, aunque el autor no lo documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoA-155M | 155M | no disponible | Apache 2.0 | Hugging Face |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens (segun su model card) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens (segun su model card) | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 tokens (segun su model card) | Apache 2.0 | Hugging Face |

Los datos de los modelos comparativos provienen de sus respectivas model cards publicas; los de MoA-155M son los unicos documentados en la informacion disponible. No se dispone de comparaciones de rendimiento porque MoA-155M no publica benchmarks.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es un esqueleto autogenerado con marcadores "[More Information Needed]" en la mayoria de secciones.
- Sesgos conocidos: no documentados; al entrenarse sobre alpaca-cleaned y MathInstruct, puede heredar sesgos de esos datasets.
- Riesgo de alucinacion: alto en un modelo de 155M sin evaluacion publicada; no se recomienda su uso en produccion para tareas criticas.
- Limitaciones de idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre procedencia de datos y modelo base impide verificar el cumplimiento de otras licencias.
- Caveat para produccion: no hay benchmarks, ni informacion sobre contexto, ni sobre cuantizaciones soportadas; cualquier despliegue en produccion requiere evaluacion propia.
- El marco teorico DISC y las referencias asociadas no aportan evidencia empirica verificable sobre el rendimiento del modelo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento del marco DISC: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Referencia citada en la model card: https://huggingface.co/reaperdoesntknow/Structure-Over-Sc (enlace truncado en la informacion disponible)
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Calculadora de impacto ML citada: https://mlco2.github.io/impact#compute
- Paper citado (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
