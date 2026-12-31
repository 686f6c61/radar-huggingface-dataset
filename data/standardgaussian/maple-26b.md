# standardgaussian/maple-26b

## Resumen

Maple (`maple-26b`) es un modelo multimodal de texto e imagen de 26B parámetros en arquitectura de mezcla de expertos (MoE), con unos 4B de parámetros activos por token, desarrollado por Standard Gaussian. Se obtiene mediante post-entrenamiento de `google/gemma-4-26B-A4B-it` (licencia Apache-2.0), conservando sin modificar el codificador de visión nativo de Gemma-4 (SigLIP) y plegando todos los pesos en un único pase a bfloat16, sin adaptadores separados.

El modelo aborda el problema de disponer de capacidad cercana a la de APIs en la nube ejecutándose en hardware personal. A diferencia de los enfoques basados en destilación de trazas sintéticas de chain-of-thought de APIs cerradas, Maple se post-entrena exclusivamente con aprendizaje por refuerzo on-policy con recompensas verificables (RLVR). El repositorio publica los pesos completos en bfloat16 (48,1 GiB), lo que permite servir en GPU, cuantizar a medida o evaluar localmente.

Con una ventana de contexto de 262.144 tokens, 30 capas, 128 expertos enrutados y top-8, el modelo es relevante para desarrolladores que necesitan visión nativa y razonamiento multi-paso en un despliegue local bajo licencia permisiva (Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, 30 capas, 128 expertos enrutados, top-8; codificador de vision SigLIP |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No se distribuyen cuantizaciones oficiales; el autor recomienda atencion, MLPs densos compartidos y embeddings en 8 bits, routers MoE en FP32 y solo los expertos enrutados en 4 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, plegado en un unico pase; 48,1 GiB) |

## Arquitectura y entrenamiento

Maple es un transformer MoE de 30 capas con 128 expertos enrutados y seleccion de top-8 por token, lo que resulta en aproximadamente 4B de parametros activos sobre un total de 25,8B. Mantiene intacto el codificador de vision SigLIP del modelo base, de modo que la entrada multimodal (texto e imagen) se procesa de forma nativa sin componente adicional. Todos los pesos se fusionan en un unico pase a bfloat16, por lo que no se requiere cargar un adaptador LoRA aparte para su despliegue.

El post-entrenamiento se realiza integramente mediante RLVR (reinforcement learning with verifiable rewards) on-policy, en lugar de destilar trazas sinteticas de chain-of-thought de APIs cerradas. El modelo dispone de dos modos de respuesta: modo directo por defecto (`enable_thinking=False`) y modo de razonamiento (`enable_thinking=True`), que emite el razonamiento paso a paso dentro de bloques delimitados por etiquetas think antes de la respuesta final. La guia de muestreo recomendada es temperatura 1.0, top_p 0.95 y top_k 64 para chat y vision, o temperatura 0.0 para codigo y llamadas a herramientas deterministas. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset de RLVR.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento paso a paso mediante modo thinking opcional (etiquetas think), desactivado por defecto.
- Comprension de imagenes nativa (pipeline image-text-to-text) con el codificador SigLIP del modelo base.
- Generacion de codigo y resolucion de problemas matematicos, con recomendacion de temperatura 0.0 para codigo.
- Llamadas a herramientas (tool calls), segun la guia de muestreo del autor para tool calls deterministas.
- Flujos de agente y razonamiento multi-paso, con contexto de 262.144 tokens.
- Despliegue local en GPU mediante vLLM y en Apple Silicon mediante la variante MLX.
- Multilingue listada en ingles unicamente; no se declara soporte de otros idiomas.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el modelo puede mantener conversaciones multi-turno largas con historial extenso en ingles, y el modo directo reduce la latencia en respuestas frecuentes.
- Analisis de capturas y documentos escaneados: al conservar el codificador SigLIP, procesa imagenes (capturas de pantalla, diagramas, fotos de documentos) junto con texto en una sola pasada, adecuado para extraccion y resumen local sin enviar datos a la nube.
- Generacion y revisión de codigo en local: con temperatura 0.0 y soporte de tool calls puede integrarse en flujos de desarrollo o pipelines de CI/CD para generar parches o responder consultas sobre un repositorio de hasta 262K tokens de contexto.
- Agentes de automatizacion con herramientas: el soporte de tool calls y el modo thinking permiten construir agentes multi-paso sobre shell o sistema de ficheros; el autor advierte de sandboxear cualquier ejecucion.
- Asistentes de escritorio privados en Apple Silicon: la variante `maple-26b-mlx` esta pensada para ejecutar el modelo en Macs, cubriendo casos donde no se puede depender de APIs en la nube por privacidad.
- Evaluacion e investigacion de RLVR: al publicar los pesos bfloat16 completos y la receta de cuantizacion, sirve como base para estudios sobre post-entrenamiento verificable y para ajustes posteriores con cuantizacion selectiva.
- Razonamiento visual sobre diagramas tecnicos: la combinacion de vision y contexto largo permite consultar manuales o esquemas extensos con preguntas que cruzan texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos completos en bfloat16: 48,1 GiB en disco y aproximadamente esa misma cantidad de memoria para servirlos sin cuantizar; el repositorio ocupa 51,6 GB.
- GPU recomendadas para bfloat16: A100 80GB, H100 80GB u H200; conviene al menos 80GB de VRAM con margen para la cache KV con contextos largos.
- Consumer GPU: no cabe en RTX 4090 (24GB) en bfloat16; con la cuantizacion selectiva recomendada (expertos enrutados en 4 bits, atencion y embeddings en 8 bits, routers en FP32) el peso efectivo se reduce sustancialmente y podria acercarse al rango de 14-18 GB, aunque el autor no publica cifras exactas de VRAM resultantes.
- Apple Silicon: usar la variante `standardgaussian/maple-26b-mlx` en Macs con memoria unificada amplia.
- Despliegue: `vllm serve standardgaussian/maple-26b --dtype bfloat16 --max-model-len 32768` (el autor muestra 32.768 tokens de contexto servidos, por debajo del maximo de 262.144), y `transformers >= 5.0` con PyTorch y soporte bfloat16 para ejecucion en Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Vision | Disponibilidad |
|---|---|---|---|---|---|---|
| Maple 26B (Standard Gaussian) | ~25,8B | ~4B | 262.144 | Apache-2.0 | Si (SigLIP) | HF (safetensors bfloat16) y MLX |
| google/gemma-4-26B-A4B-it (base) | ~26B | ~4B | No disponible | Apache-2.0 | Si | HF |
| standardgaussian/maple-26b-mlx | ~25,8B | ~4B | 262.144 | Apache-2.0 | Si | HF (formato MLX) |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, pero el modelo esta entrenado y orientado unicamente en ingles, por lo que el rendimiento fuera de ese idioma no esta garantizado.
- Riesgo de alucinacion: es un checkpoint open-weight sin capas de moderacion del lado del servidor; el autor recomienda verificar las salidas.
- Seguridad operativa: cualquier ejecucion de herramientas de shell o sistema de ficheros debe aislarse en un sandbox.
- Dificultades declaradas por el autor: matematicas de competicion de horizonte muy largo (mas de 16K tokens de razonamiento) y depuracion multi-contenedor por CLI siguen siendo mas dificiles que en modelos de razonamiento en la nube mas grandes.
- Contexto: aunque la ventana es de 262.144 tokens, el ejemplo de despliegue con vLLM limita a 32.768 tokens; ampliarla exige mas memoria para la cache KV.
- Cuantizacion: bajar capas densas a 4 bits degrada el razonamiento multi-paso segun el autor; hay que mantener atencion, MLPs densos compartidos y embeddings a 8 bits y routers en FP32.
- Licencia: Apache-2.0 permite uso comercial, pero se deriva de un modelo base tambien Apache-2.0 y debe mantenerse la atribucion correspondiente.
- Idiosincrasia de despliegue: requiere `transformers >= 5.0`, por lo que entornos con versiones anteriores no cargaran el modelo.
- Traccion muy temprana: el repositorio tenia 0 descargas y 1 like en el momento de la consulta, sin validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/standardgaussian/maple-26b
- Variante MLX: https://huggingface.co/standardgaussian/maple-26b-mlx
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
