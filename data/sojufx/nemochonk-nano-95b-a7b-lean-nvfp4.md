# sojufx/NemoChonk-Nano-95B-A7B-Lean-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Lean-NVFP4 es una variante cuantizada en NVFP4 del modelo Mistral 5 Nano (arquitectura NemoChonk Nano, MoE de 95B parámetros totales y 7B activos), publicada por el usuario sojufx el 25 de diciembre de 2026. No se trata de un entrenamiento nuevo: el autor combina linealmente los pesos del modelo base de Mistral con el fine-tune Mistral-5-Nano-Concise v2 de detectivevoke, ponderando al 75 % este último, para obtener un modelo que razona de forma más concisa y consume aproximadamente un 60 % menos de tokens en la fase de pensamiento.

El objetivo es reducir la latencia efectiva de tareas de razonamiento y codificación sin degradar la precisión, manteniendo una tasa de generación (tokens por segundo) equivalente a la del modelo original. El resultado está empaquetado específicamente para hardware NVIDIA Blackwell (DGX Spark, GB10, SM121), con expertos en formato NVFP4 y el resto de componentes (encoder de visión, cabeza de salida y drafter MTP) heredados del build NVFP4 previo del autor.

Es relevante ahora porque permite ejecutar en un único DGX Spark un modelo MoE de 95B con contexto de 1M, visión y tool calling, con un throughput medido de unos 100 tok/s para un usuario y 222 tok/s para cuatro usuarios, y porque la reducción de tokens de pensamiento acorta de forma directa el tiempo hasta la respuesta en cargas de trabajo de agentes y generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (NemoChonk Nano), con drafter MTP y encoder de vision |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados); resto de matrices en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Formato consolidado de Mistral (`params.json`, `tekken.json`); 66 GB en total |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura NemoChonk Nano de Mistral (MoE con 95B parámetros totales y 7B activos), según la información disponible. Sobre el build NVFP4 del autor, se han modificado 312 matrices del tronco mediante una interpolación lineal entre los pesos originales de Mistral y el fine-tune Mistral-5-Nano-Concise v2 de detectivevoke: `Lean = original + 0,75 × (Concise v2 − original)`, almacenadas en BF16. El resto de componentes —expertos enrutados en NVFP4, encoder de visión, cabeza de salida y drafter MTP— permanece idéntico al build NVFP4 de referencia.

No se ha realizado entrenamiento alguno por parte del autor de esta variante; el ajuste de concisión proviene íntegramente del fine-tune de detectivevoke, y el autor indica que el 75 % de interpolación se eligió porque el 100 % de la señal del fine-tune resultaba descuidado en tareas largas de codificación (16 de 18 tareas resueltas correctamente frente a 18 de 18 con el 75 %). El modelo se distribuye en formato consolidado de Mistral, con un layout de expertos NVFP4 que, según el autor, el motor oficial de Mistral todavía no carga.

## Capacidades

- Generación de texto y razonamiento en modo de pensamiento extenso, con parámetro `reasoning_effort: high` documentado en el modelo base.
- Generación de código (HumanEval evaluado) y resolución de problemas matemáticos (GSM8K evaluado).
- Tool calling / function calling (evaluado con 64 llamadas).
- Soporte de visión mediante encoder de visión incluido en el paquete.
- Contexto de hasta 1M tokens.
- Capacidad de reducción de tokens de razonamiento: aproximadamente un 60 % menos de tokens que el original en los tests del autor.
- Compatibilidad con decodificación especulativa mediante el drafter MTP incluido.

## Casos de uso

- **Atención al cliente con contexto largo:** el modelo admite 1M tokens de contexto, lo que permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar; la reducción de tokens de pensamiento acorta el tiempo de respuesta percibido.
- **Generación de código en producción:** soporta tool calling y, en las pruebas del autor, resolvió 160 de 164 tareas de HumanEval consumiendo 79.339 tokens frente a 218.771 del original, lo que reduce el coste de inferencia por tarea en pipelines de CI/CD.
- **Agentes de múltiples pasos:** la combinación de contexto de 1M, tool calling y menor verbosidad en el razonamiento es adecuada para agentes que encadenan llamadas a herramientas, donde el coste total depende del número de tokens generados.
- **Asistentes matemáticos y de análisis:** con 59 de 60 aciertos en GSM8K y una reducción del 58 % en tokens, el modelo es utilizable en aplicaciones de resolución de problemas cuantitativos donde la latencia importa.
- **Despliegue en un único DGX Spark:** el formato NVFP4 y el layout optimizado para SM121 permiten ejecutar el modelo completo (incluida visión y tool calling) en una sola unidad GB10, con unos 100 tok/s para un usuario y 222 tok/s para cuatro.
- **Procesamiento de documentos con imágenes:** al incluir encoder de visión, puede usarse para extracción y razonamiento sobre documentos escaneados o capturas combinados con texto extenso.
- **Evaluación interna de modelos MoE cuantizados:** el paquete sirve como referencia reproducible para medir el impacto de la cuantización NVFP4 y de la interpolación de pesos en modelos Mistral.

## Benchmarks y rendimiento

Resultados publicados por el autor en el modelo card (temperatura 0, `reasoning_effort: high`, una ejecución por prueba en un DGX Spark):

| Prueba | Original | Lean | Tokens usados (Lean vs. original) |
|---|---|---|---|
| HumanEval (164 tareas de código) | 159 correctas, 218.771 tokens | 160 correctas, 79.339 tokens | −64 % |
| GSM8K (60 preguntas) | 59 correctas, 16.027 tokens | 59 correctas, 6.706 tokens | −58 % |
| Tool calls (64 llamadas) | no ejecutado | 64 correctas, 2.054 tokens | no disponible |

El autor calcula que, manteniendo la misma tasa de tokens por segundo, el tiempo de generación se reduce aproximadamente 2,4 veces en matemáticas y 2,8 veces en código. Indica también que, antes de la corrección del motor del 25 de diciembre, la variante Lean obtenía 156 tareas de código correctas con 90.268 tokens, y que no ha comparado ambos modelos en pruebas más difíciles. No hay otros benchmarks publicados en la información disponible.

Rendimiento en hardware (DGX Spark, receta del autor, temperatura 0, 512 tokens de salida): aproximadamente 100 tok/s para un usuario y 222 tok/s para cuatro usuarios (medias de 6 ejecuciones del 26 de diciembre de 2026); lectura de un prompt en frío de 19K tokens a unos 5.090 tok/s.

## Requisitos de hardware

- Tamaño del repositorio: 66,2 GB en formato consolidado de Mistral, por lo que la inferencia requiere al menos esa cantidad de memoria más overhead.
- Hardware objetivo declarado: NVIDIA DGX Spark con GB10, arquitectura Blackwell (SM121).
- No hay información disponible sobre ejecución en GPUs consumer (RTX 4090, etc.) ni sobre VRAM mínima estimada para otras configuraciones.
- Opciones de despliegue: la model card indica que los pesos usan un layout NVFP4 de expertos que el motor oficial de Mistral todavía no carga, y remite a la receta del autor en github.com/sojufx/Mistral5-Nano-Lean-NVFP4-DGX-Spark. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Parámetros de muestreo recomendados por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005` (las pruebas del autor se hicieron a temperatura 0).
- Throughput conocido: ~100 tok/s (1 usuario) y ~222 tok/s (4 usuarios); prefilling de ~5.090 tok/s para 19K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sojufx/NemoChonk-Nano-95B-A7B-Lean-NVFP4 | 95B totales / 7B activos | 1M | HumanEval 160/164 en 79.339 tokens; GSM8K 59/60 en 6.706 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (74 descargas, 0 likes) |
| sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95B / 7B activos (mismo modelo base) | 1M | Mismo modelo base en NVFP4 sin interpolación Lean; no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| detectivevoke/Mistral-5-Nano-Concise | 95B / 7B activos (fine-tune) | 1M | Fine-tune del que proviene la señal de concisión; no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | 1M | Original: HumanEval 159/164 en 218.771 tokens; GSM8K 59/60 en 16.027 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face |

## Limitaciones y advertencias

- Licencia con restricciones: la Mistral 5 Ecosystem Open-Weight License establece condiciones específicas para negocios de modelo como servicio y para empresas con más de 1.000 millones de dólares de ingresos.
- El modelo no ha sido entrenado por el autor de la variante; la calidad depende de la interpolación lineal de pesos, no de un ajuste supervisado sobre el resultado.
- Las evaluaciones publicadas son reducidas (164 tareas de HumanEval, 60 de GSM8K, 64 tool calls) y de una sola ejecución a temperatura 0; el autor reconoce que no ha comparado ambos modelos en pruebas más difíciles.
- El 75 % de interpolación se eligió de forma empírica; la model card no publica curvas de calidad frente a distintos porcentajes.
- El layout NVFP4 de expertos no es cargable por el motor oficial de Mistral, lo que limita las opciones de despliegue a la receta del autor y reduce su portabilidad.
- El repositorio tiene 74 descargas y 0 likes, y el modelo se publicó el 25 de diciembre de 2026, por lo que existe poca evidencia externa de uso en producción.
- No hay información disponible sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta variante; se remite a la model card original de Mistral para el uso pretenso y la seguridad.
- Existe un bug conocido corregido el 25 de diciembre de 2026 en la receta del autor: las instalaciones anteriores deben actualizar la receta y reconstruir, aunque los pesos no cambian.

## Enlaces

- [Hugging Face: sojufx/NemoChonk-Nano-95B-A7B-Lean-NVFP4](https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Lean-NVFP4)
- [Repositorio de la receta: github.com/sojufx/Mistral5-Nano-Lean-NVFP4-DGX-Spark](https://github.com/sojufx/Mistral5-Nano-Lean-NVFP4-DGX-Spark)
- [Build NVFP4 de referencia: sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4](https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4)
- [Fine-tune de concisión: detectivevoke/Mistral-5-Nano-Concise](https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
