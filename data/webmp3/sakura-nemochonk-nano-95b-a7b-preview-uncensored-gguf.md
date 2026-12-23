# webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

Sakura NemoChonk-Nano-95B-A7B-Preview Uncensored (GGUF) es una redistribución comunitaria en formato GGUF del modelo Mistral 5 Nano Preview (NemoChonk), un modelo de mezcla de expertos (MoE) de 95.192.439.439 parámetros totales y 6.700 millones activos por token, al que se le ha reducido el comportamiento de rechazo (abliteration) mediante una edición de determinadas matrices de pesos. El repositorio, publicado por el usuario webmp3, no es una release oficial de Mistral y se distribuye en tres cuantizaciones de 30,3 a 41,4 GB pensadas para llama.cpp.

La relevancia de esta ficha radica en que combina dos transformaciones sucesivas sobre el checkpoint original: primero una edición de pesos que reduce las negativas a responder (trabajo de Nu0p) y después una cuantización DMix/imatriz (receta de Me-Daniel). El resultado es un modelo de texto únicamente, orientado a conversación y razonamiento, ejecutable en equipos de consumo con 32-48 GB de memoria o en GPUs de 40-48 GB, con soporte de niveles de esfuerzo de razonamiento (`low`, `high`, `max`) configurables por petición.

El interés práctico está en que permite ejecutar localmente un MoE de ~95B con solo ~6,7B de parámetros activos, a cambio de asumir un deterioro medible en razonamiento difícil y la ausencia de pruebas de calidad sobre los propios ficheros cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; modelo base Mistral 5 Nano Preview (NemoChonk) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6.700 millones (6,7B) por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | DMix-Q3_K_S (41,4 GB), DMix-IQ3_XXS (36,3 GB), DMix-Q2_K (30,3 GB); receta DMix con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta `other`, `license_name: mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | GGUF (llama.cpp, build b13445 o superior) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95,2B de parámetros totales y 6,7B activos por token, lo que permite un coste de inferencia por token propio de un modelo de ~7B manteniendo la capacidad de un modelo mucho mayor. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; tampoco describe innovaciones de atención o decodificación más allá de la propia arquitectura MoE.

Sobre el checkpoint original se aplicaron dos transformaciones. La primera es una edición de matrices de pesos (abliteration) realizada por Nu0p para reducir el comportamiento de rechazo; según sus mediciones con vLLM sobre los pesos completos, la tasa de rechazo en 104 prompts dañinos reservados pasa del 100 % (esfuerzo alto) y 99 % (esfuerzo bajo) en el original al 12 % y 4 % en el modelo editado. La segunda es la cuantización DMix con imatrix de Me-Daniel, cuyas matrices editadas se trasladaron a los ficheros GGUF y se redondearon al tipo de 6 bits que ya usaban esos tensores; el resto de tensores es byte a byte idéntico a la release original cuantizada. El modelo soporta niveles de esfuerzo de razonamiento (`low`, `high` por defecto, `max`) seleccionables por petición mediante `"reasoning_effort"`.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`) por petición.
- Razonamiento matemático y de dominio científico, con rendimiento medido por el autor de la edición en AIME 2025, GPQA Diamond y MATH-500 nivel 5.
- Modo "uncensored": reducción del comportamiento de rechazo mediante edición de pesos, aunque el modelo sigue declinando algunas peticiones, especialmente con esfuerzo alto.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el flag `--jinja` de llama.cpp para plantillas de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no verificado por el publicador ("untested by us").
- Entrada de visión: no verificada por el publicador; la model card indica que el modelo es "text only".
- Contextos largos: no verificados por el publicador.

## Casos de uso

- Asistente conversacional local con razonamiento ajustable: el modelo permite fijar `reasoning_effort` a `low` para respuestas rápidas de chat o a `high`/`max` para consultas complejas, lo que facilita equilibrar latencia y calidad en un mismo despliegue.
- Razonamiento matemático y científico en estación de trabajo: con los pesos completos, el autor de la edición reporta 73,3 % en AIME 2025, 82,3 % en GPQA Diamond y 96,3 % en MATH-500 nivel 5, cifras adecuadas para asistencia en problemas de competición y preguntas de posgrado en un entorno sin conexión.
- Despliegue en GPU de 40-48 GB: los ficheros IQ3_XXS (36,3 GB) y Q3_K_S (41,4 GB) están dimensionados para GPUs de 48 GB y superiores, lo que permite servir un MoE de 95B en una sola tarjeta con llama-server.
- Ejecución en Mac de 48-64 GB: la cuantización Q2_K (30,3 GB) está pensada para Macs de 48 GB con presupuesto por defecto y la Q3_K_S para Macs de 64 GB, habilitando inferencia local de un modelo de esta escala en hardware Apple Silicon.
- Investigación sobre abliteration y cuantización: el repositorio documenta el efecto de la edición de pesos sobre tasas de rechazo y benchmarks, y sirve como caso de estudio reproducible de cómo una edición de matrices sobrevive al proceso de cuantización DMix.
- Evaluación de robustez y seguridad de modelos abiertos: la comparación entre el original (100 % de rechazo en esfuerzo alto) y el editado (12 %) permite estudiar empíricamente el compromiso entre alineamiento y capacidad de razonamiento.
- Integración en aplicaciones de escritorio con llama.cpp, LM Studio, Ollama o KoboldCpp: los ficheros GGUF son cargables por cualquier programa que incluya llama.cpp build b13445 o superior, aunque el publicador no ha probado esas aplicaciones.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a mediciones de Nu0p sobre los pesos completos con vLLM (no sobre estos ficheros GGUF), en ejecuciones greedy únicas con un margen declarado de ±2 a 3 puntos:

| Benchmark | Original | Editado (abliterated) |
|---|---|---|
| Rechazo en 104 prompts dañinos (esfuerzo alto) | 100 % | 12 % |
| Rechazo en 104 prompts dañinos (esfuerzo bajo) | 99 % | 4 % |
| AIME 2025 | 83,3 % | 73,3 % |
| GPQA Diamond | 85,4 % | 82,3 % |
| MATH-500 nivel 5 | 97,0 % | 96,3 % |
| Respuestas en bucle | 1 de 362 | 6 de 362 |

El publicador advierte de que no ha medido ni las tasas de rechazo ni la calidad de razonamiento sobre los ficheros cuantizados, y que las figuras de calidad de la cuantización (divergencia KL y benchmarks) describen la release original antes de la edición. No se han publicado resultados de benchmarks sobre los GGUF de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: 30,3 GB (Q2_K), 36,3 GB (IQ3_XXS) y 41,4 GB (Q3_K_S), más el margen para el contexto y la caché KV.
- GPU recomendadas: 32 GB para Q2_K, 40 GB o más para IQ3_XXS, 48 GB para Q3_K_S (por ejemplo A100 40/80 GB, H100, o GPUs de consumo de 48 GB como la RTX 4090 con presupuesto ajustado no alcanza para Q3_K_S).
- Equipos Apple: Q2_K para Macs de 48 GB con presupuesto por defecto; IQ3_XXS para Macs de 48 GB con un presupuesto de GPU de 36 GiB; Q3_K_S para Macs de 64 GB.
- Opciones de despliegue: llama.cpp (build b13445 o superior, primera con soporte para este modelo), mediante `llama-server` o `llama-cli`; LM Studio, Ollama y KoboldCpp solo si su versión empaquetada de llama.cpp incluye el soporte, y no han sido probados por el publicador.
- Parámetros de muestreo recomendados por Mistral: `--temp 1.0 --top-p 1.0 --min-p 0.005`, con `--jinja` y `-c 32768` en el ejemplo de la model card.
- Latencia y throughput: no disponibles. El único test de inferencia real fue en un runner de CPU sin GPU, cargando cada fichero y generando texto desde un prompt corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakura NemoChonk-Nano-95B-A7B-Preview Uncensored (GGUF) | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face (3 cuantizaciones) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales en Hugging Face |
| Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF abliterated en Hugging Face |
| webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF sin editar en Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No es el modelo original: los pesos han sido editados (abliteration) y cuantizados, por lo que la calidad difiere del checkpoint de Mistral; el publicador no ha medido la calidad de estos ficheros.
- El coste de la edición es medible: caída de 10 puntos en AIME 2025 (83,3 % a 73,3 %), 3,1 puntos en GPQA Diamond y 0,7 puntos en MATH-500 nivel 5, además de un aumento de respuestas en bucle (6 de 362 frente a 1 de 362).
- El modelo editado sigue rechazando algunas peticiones, en particular con esfuerzo de razonamiento alto.
- Las cifras de rechazo y razonamiento se midieron sobre los pesos completos con vLLM, no sobre los GGUF; el comportamiento de los ficheros cuantizados puede diferir.
- Pruebas insuficientes: el único test real fue cargar cada fichero en llama.cpp sobre CPU y generar texto desde un prompt corto; visión, tool calling y contextos largos no han sido verificados.
- Idiomas soportados no documentados; el modelo es solo de texto según la model card.
- Licencia: se aplica la Mistral 5 Ecosystem Open-Weight License del modelo original, incluida en el repositorio como `LICENSE.md`; es obligatorio conservar el aviso al redistribuir y leer sus condiciones antes de uso comercial.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en la información disponible; la edición de pesos para reducir rechazos puede aumentar la probabilidad de respuestas inapropiadas en dominios sensibles.
- Compatibilidad: requiere llama.cpp build b13445 o superior; las aplicaciones que empaquetan su propia versión de llama.cpp solo cargarán los ficheros cuando su build incluya el soporte de NemoChonk.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Release GGUF sin editar: https://huggingface.co/webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF
- Cuantizaciones de Me-Daniel: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo abliterated de Nu0p: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (incluida en el repositorio): LICENSE.md
