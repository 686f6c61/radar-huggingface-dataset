# rawace/gemma-4-26b-a4b-forecaster-lora

## Resumen

El modelo `rawace/gemma-4-26b-a4b-forecaster-lora` es un adaptador LoRA de rango 64 sobre el modelo base `google/gemma-4-26B-A4B-it`, desarrollado por el usuario rawace para la competición White Circle Halo Competition (pista `ft-gemma`). Su propósito es convertir el modelo base en un agente de pronóstico que busca y lee un corpus de noticias acotado temporalmente durante un máximo de seis turnos, para después emitir una probabilidad en formato `<probability>0.xx</probability>` sobre preguntas binarias de mercados de predicción (Polymarket).

El adaptador se entrena en tres etapas: SFT sobre 433 episodios de profesor, GRPO multi-turno con recompensa basada en el Brier score (1 menos el Brier) y, finalmente, una calibración mediante un mapa logístico ajustado sobre 1.620 respuestas. El resultado es un modelo que reduce la tasa de respuestas no parseables del 12,1% al 0,2% en test y mejora ligeramente la calibración, aunque la ganancia queda dentro del ruido estadístico.

La relevancia de esta ficha es doble: documenta un caso de uso muy específico (forecasting agéntico con tool use) y sirve como referencia de cómo se aplica un pipeline completo de SFT + RL + calibración sobre un modelo MoE de 26B parámetros totales y 4B activos, con licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base Gemma 4 26B-A4B) |
| Parametros totales | No disponible (el adaptador LoRA es de rango 64; el base tiene 26B) |
| Parametros activos | No disponible (el base A4B sugiere ~4B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se sirve junto al base en vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador LoRA de rango 64 se aplica sobre las proyecciones de atención del modelo de lenguaje del base `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (MoE) de 26B parámetros totales y aproximadamente 4B activos según la nomenclatura A4B. El adaptador se carga sobre el modelo base sin modificarlo y se sirve con vLLM habilitando `--enable-lora --max-lora-rank 64`, junto con parsers de tool calling y razonamiento específicos de Gemma 4.

El entrenamiento se realizó con Halo 1.3.0 sobre GPUs H200 en tres etapas. Primero, SFT sobre 433 episodios de profesor (seleccionados sin sus puntuaciones), con LoRA de rango 64, alpha 128 y tres épocas. Segundo, GRPO multi-turno sobre ese modelo: 100 pasos de 32 episodios sobre 405 preguntas, con recompensa igual a uno menos el Brier score, thinking desactivado, 2.048 tokens y dos llamadas a herramienta por turno; el modelo resultante respondía siempre pero estaba sobreconfiado. Tercero, calibración: el modelo de la etapa 2 respondió cuatro veces cada pregunta de entrenamiento, se ajustó un mapa `sigmoid(0.02 + 0.31 * logit(p))` sobre las 1.620 respuestas frente a sus resultados, y se hizo fine-tuning del modelo base sobre 1.555 episodios pasando cada probabilidad final por ese mapa (LoRA rango 64, alpha 128, tres épocas). El adaptador publicado es el resultado de esta tercera etapa. En todas las etapas el corpus de lectura excluye documentos que nombren una fecha posterior a la fecha de pronóstico.

## Capacidades

- Generación de pronósticos binarios calibrados en formato `<probability>0.xx</probability>` para preguntas de mercados de predicción.
- Búsqueda y lectura de un corpus de noticias acotado temporalmente durante un máximo de seis turnos.
- Tool calling / function calling (soporte declarado en la configuración de vLLM con `--enable-auto-tool-choice` y `--tool-call-parser gemma4`).
- Razonamiento multi-paso agéntico dentro del bucle de búsqueda y lectura.
- Modo thinking desactivable (el entrenamiento GRPO se hizo con thinking off; el parser de razonamiento se declara en vLLM con `--reasoning-parser gemma4`).
- Capacidades heredadas del modelo base Gemma 4 26B-A4B (no medidas en esta ficha; el autor indica que no se midieron regresiones de capacidad general).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Pronóstico de mercados de predicción binarios: el adaptador está entrenado específicamente para responder preguntas de Polymarket con una probabilidad calibrada, leyendo noticias acotadas por fecha y emitiendo el resultado en el formato esperado por el pipeline de evaluación.
- Agente de búsqueda con presupuesto de turnos: útil en escenarios donde el agente debe consultar fuentes externas con un límite estricto de iteraciones (seis turnos, dos tool calls por turno en entrenamiento) y devolver una respuesta estructurada.
- Evaluación de calibración de modelos: sirve como referencia de un pipeline SFT + GRPO + calibración logística aplicado a un modelo MoE, reutilizable para experimentos de calibración de probabilidades.
- Investigación en forecasting agéntico: el código del agente y el scorer están en el fork de la competición (`rajatwasan/halo`, rama `work/forecaster`), lo que permite reproducir el bucle de búsqueda, lectura y respuesta.
- Integración con vLLM en producción: al ser un adaptador LoRA servido junto al base, permite desplegar el modelo base y el forecaster en el mismo servidor con `--lora-modules`, compartiendo pesos y reduciendo coste de memoria frente a servir dos modelos completos.
- Análisis de series de preguntas con fecha límite: el filtro de corpus (excluir documentos que nombren fechas posteriores al pronóstico) es aplicable a cualquier tarea de pronóstico donde haya que evitar filtración de información futura.
- Benchmarking de adaptadores LoRA sobre modelos MoE: el repositorio documenta el tamaño del adaptador (0,1 GB) y la configuración exacta de entrenamiento, lo que facilita comparaciones reproducibles.

## Benchmarks y rendimiento

Los resultados publicados por el autor usan el Brier score estricto (menor es mejor; una ejecución sin respuesta parseable puntúa como p=0,5). Ambos modelos se ejecutaron bajo los ajustes de RL, tres semillas por ejecución; test es la media de cuatro ejecuciones y validación la media de dos.

| Split | Base | Entrenado | Ejecuciones sin respuesta parseable (base / entrenado) |
|---|---|---|---|
| Test, 137 preguntas | 0,2333 | 0,2245 | 12,1% / 0,2% |
| Validación, 66 preguntas | 0,2724 | 0,2387 | 26,0% / 0,0% |

La diferencia pareada es -0,009 en test (intervalo del 95%: -0,035 a +0,016), -0,034 en validación (-0,071 a +0,001) y -0,017 en conjunto (-0,039 a +0,004). Las cuatro ejecuciones de test dieron 0,2394, 0,2302, 0,2307 y 0,2328 para el base, y 0,2227, 0,2244, 0,2279 y 0,2228 para el entrenado. El precio de mercado por sí solo puntúa 0,2226 en test y 0,2189 en validación. Promediado sobre sus semillas y mezclado 35/65 con el precio de mercado, el modelo entrenado puntúa 0,2094 en test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA ocupa 0,1 GB, pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it` (26B parámetros totales, ~4B activos) en memoria.
- GPU recomendadas: el entrenamiento se realizó en GPUs H200; para inferencia se recomienda hardware con memoria suficiente para el modelo base (no especificada).
- Compatibilidad con GPU de consumo: no disponible. El tamaño del modelo base (26B totales) hace improbable que quepa en GPUs de consumo sin cuantización agresiva, pero no se aportan datos.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules forecaster=rawace/gemma-4-26b-a4b-forecaster-lora --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Brier test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26b-a4b-forecaster-lora (este) | 26B totales / ~4B activos (base) | No disponible | 0,2245 | Gemma | Hugging Face (adaptador LoRA) |
| google/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | No disponible | 0,2333 | Gemma | Hugging Face |
| Precio de mercado (referencia) | No aplica | No aplica | 0,2226 | No aplica | No aplica |

No se dispone de datos de otros adaptadores de forecasting comparables en la información proporcionada.

## Limitaciones y advertencias

- Todas las preguntas provienen de Polymarket y cubren unos pocos meses de 2026; la generalización a otros mercados o periodos no está medida.
- La ganancia es en calibración, no en discriminación: la mayoría de respuestas se sitúan entre 0,3 y 0,5 y el modelo no es mejor que el base distinguiendo preguntas entre sí.
- La ventaja es dentro del ruido en cada split y en ambos conjuntos (intervalos del 95% cruzan cero en test y en conjunto).
- El filtro de corpus detecta una fecha posterior escrita en el texto de un documento, pero no un evento posterior descrito sin fecha; el dataset card da los números.
- No se midieron ejecuciones sin búsqueda ni regresiones de capacidad general del modelo base.
- Riesgo de alucinación: no evaluado específicamente; el modelo puede generar probabilidades sobre preguntas fuera de su distribución de entrenamiento.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: licencia Gemma, con los términos de uso de Google asociados al modelo base; revisar condiciones para uso comercial.
- El adaptador debe servirse junto al modelo base sin modificaciones; no es un modelo autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/rawace/gemma-4-26b-a4b-forecaster-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/rawace/forecaster-polymarket-news
- Writeup: https://huggingface.co/spaces/rawace/agentic-forecaster
- Código del agente y scorer: https://github.com/rajatwasan/halo/tree/work/forecaster
