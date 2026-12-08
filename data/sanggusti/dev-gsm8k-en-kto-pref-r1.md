# sanggusti/dev-gsm8k-en-kto-pref-r1

## Resumen

`sanggusti/dev-gsm8k-en-kto-pref-r1` es un modelo de generacion de texto publicado en Hugging Face por el usuario `sanggusti`. Por el identificador y las etiquetas del repositorio, se trata de un ajuste fino (fine-tuning) orientado a preferencias sobre un modelo base de la familia Qwen 3.5 (la etiqueta de arquitectura es `qwen3_5_text`), entrenado con la libreria TRL y el algoritmo KTO (Kahneman-Tversky Optimization), un metodo de optimizacion de preferencias alternativo a DPO que trabaja con senales binarias de "bueno/malo" en lugar de pares comparativos. El nombre sugiere que el ajuste se ha realizado sobre el dataset GSM8K en ingles, probablemente para reforzar el razonamiento matematico de nivel escolar.

El modelo tiene 1.881.825.088 parametros (aproximadamente 1,9 mil millones), lo que lo situa en la gama de modelos pequenos, aptos para inferencia en GPU de consumo. El repositorio ocupa 3,9 GB y los pesos estan en formato safetensors. No se ha publicado informacion sobre la longitud de contexto, los idiomas soportados, la licencia ni los datos exactos de entrenamiento; la model card es la plantilla automatica de Hugging Face sin rellenar.

La relevancia de esta ficha es limitada pero concreta: sirve para documentar un experimento de ajuste con KTO sobre un modelo pequeno y para advertir de que, al carecer de model card sustantiva, benchmarks y licencia explicita, su uso en produccion requiere validacion propia. Es un artefacto de investigacion mas que un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3_5_text`; detalles no disponibles) |
| Parametros totales | 1.881.825.088 (~1,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no confirmada) |
| Idiomas soportados | no disponible (el nombre sugiere entrenamiento en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (con etiquetas de TRL) |
| Metodo de ajuste | KTO (Kahneman-Tversky Optimization) |
| Dataset de ajuste (segun nombre) | GSM8K en ingles |
| Tamano del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

La etiqueta de arquitectura `qwen3_5_text` indica que el modelo parte de un checkpoint de la familia Qwen 3.5 en su variante solo texto. No se dispone de informacion publicada sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni el mecanismo de atencion exacto. Con ~1,9 B de parametros y pesos en safetensors de 3,9 GB, el checkpoint esta almacenado presumiblemente en bf16 o fp16 (1,9 B x 2 bytes ≈ 3,8 GB, coherente con el tamano del repo).

El entrenamiento se ha realizado con TRL aplicando KTO, un algoritmo de optimizacion de preferencias que, a diferencia de DPO, no requiere pares (respuesta preferida, respuesta rechazada) sino que aprende de etiquetas binarias de deseabilidad por muestra. El identificador incluye `gsm8k-en`, lo que apunta a un ajuste sobre el dataset GSM8K (problemas aritmeticos de nivel escolar en ingles) y el sufijo `pref-r1` sugiere un enfoque de preferencias inspirado en el estilo de razonamiento de la familia R1. No se han publicado hiperparametros, numero de pasos, composicion del dataset ni si hubo etapas previas de SFT. La model card no aporta ningun detalle tecnico adicional.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el repo).
- Razonamiento aritmetico de nivel escolar, presumiblemente reforzado mediante el ajuste sobre GSM8K.
- Ajuste orientado a preferencias con KTO, lo que en teoria alinea las respuestas hacia formatos considerados deseables por el dataset de entrenamiento.
- Soporte de tool calling / function calling: no disponible (no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingues: no disponible; el nombre del modelo indica entrenamiento en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion academica con KTO: el modelo sirve como referencia para estudiar como afecta KTO frente a DPO en un modelo de ~1,9 B sobre una tarea acotada como GSM8K; util para investigadores que replican pipelines de TRL.
- Evaluacion de tecnicas de alineacion en modelos pequenos: permite comparar curvas de rendimiento en aritmetica antes y despues del ajuste de preferencias, siempre que se disponga del checkpoint base para la comparacion.
- Prototipado de tutores de matematicas en ingles: para demos de resolucion paso a paso de problemas aritmeticos de primaria y secundaria, con la advertencia de que la calidad real no esta documentada.
- Base para fine-tuning posterior: al ser un modelo pequeno con pesos safetensors y compatibilidad con transformers/TRL, puede servir como punto de partida para ajustes adicionales en tareas de razonamiento.
- Pruebas de infraestructura de inferencia: su tamano (~1,9 B) permite validar pipelines con vLLM, TGI o llama.cpp en una sola GPU antes de escalar a modelos mayores.
- Generacion de datos sinteticos de razonamiento: en pipelines de destilacion o aumento de datos, puede generar cadenas de razonamiento aritmetico que luego se filtran y validan.
- Investigacion sobre sesgos en datasets de preferencias: al estar ajustado con KTO sobre un dataset concreto, es un caso de estudio para analizar como las preferencias del dataset moldean el estilo de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 6-8 GB con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: ~2 GB de pesos; en 4 bits: ~1-1,5 GB de pesos, aunque no se confirma que existan versiones GGUF publicadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 no son necesarias por tamano, pero pueden usarse para servir muchas peticiones en paralelo.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: transformers (confirmado por la libreria), y en principio vLLM, TGI o llama.cpp si se generan los artefactos correspondientes; no hay confirmacion de pesos GGUF en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-en-kto-pref-r1 | ~1,9 B | no disponible | no disponible | Hugging Face | Ajuste KTO sobre GSM8K; model card vacia |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo base de referencia de la familia Qwen, con licencia clara y benchmarks publicados |
| Qwen2.5-Math-1.5B | 1,5 B | 4.096 tokens | Apache 2.0 | Hugging Face | Especializado en matematicas, con evaluacion publicada en GSM8K y MATH |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequena con documentacion completa y benchmarks |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo de `sanggusti`, por lo que no puede afirmarse que sea mejor o peor que las alternativas. La diferencia principal es la ausencia de licencia explicita y de evaluacion publicada en el modelo analizado.

## Limitaciones y advertencias

- Model card automatica sin rellenar: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto.
- Licencia no disponible: no puede confirmarse que el uso comercial este permitido; hay que contactar con el autor o asumir el riesgo legal.
- Riesgo de alucinacion: sin evaluacion publicada, no puede descartarse que el ajuste KTO sobre GSM8K haya degradado capacidades generales (olvido catastrofico) o que genere razonamientos aritmeticos plausibles pero incorrectos.
- Sesgos conocidos: no documentados; al entrenarse sobre GSM8K en ingles, es probable que el rendimiento en otros idiomas sea muy inferior.
- Limitaciones de contexto e idioma: no disponibles; el nombre sugiere un enfoque casi exclusivo en ingles.
- Sin benchmarks: imposible comparar de forma rigurosa con alternativas; cualquier uso en produccion exige evaluacion propia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Fecha de creacion en el repositorio (2026-12-08): conviene verificar la integridad y procedencia del artefacto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-kto-pref-r1
- Paper de KTO (Kahneman-Tversky Optimization, referencia de TRL): https://arxiv.org/abs/2402.01306
- Documentacion de TRL sobre KTO: https://huggingface.co/docs/trl/kto_trainer
- Paper citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML CO2: https://mlco2.github.io/impact
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
