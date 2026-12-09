# ThalisAI/solstice-prism-140m-t5gemma2b

## Resumen

Solstice Prism 140M es un codificador de texto destilado del encoder de T5Gemma-2b, desarrollado por ThalisAI como parte de la familia Solstice de modelos para generación de pixel art. Su funcion es convertir un prompt de sprite en una condicion de `[64, 2304]` que consume el modelo de imagen Solstice 80M, aproximando el comportamiento del encoder T5Gemma-2b original con aproximadamente el 5% de su tamano. Con 137.407.488 parametros reales, es la variante mayor de las dos disponibles (la otra es Prism 60M).

El modelo parte de `google/t5gemma-b-b-prefixlm` y se ha afinado mediante destilacion para replicar las salidas del encoder de `google/t5gemma-2b-2b-ul2`. No es un modelo generativo: su pipeline es `feature-extraction` y su unica salida es el tensor de condicionamiento, no texto. Esto lo hace relevante para despliegues ligeros de generacion de pixel art en navegador, CPU o entornos con recursos limitados, donde cargar el T5Gemma-2b completo no es viable.

La relevancia actual reside en su empaquetado: se distribuye en safetensors y ONNX (incluida una version fp16 de 277 MB), funciona con transformers.js y ONNX Runtime Web sobre WebGPU, y no requiere descarga con gating. Es, por tanto, una pieza de infraestructura para pipelines de difusion ligeros mas que un modelo de lenguaje de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (destilado de T5Gemma-2b, base T5Gemma-b-b-prefixlm) |
| Parametros totales | 137.407.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud fija de entrada y salida) |
| Tipos de cuantizacion | fp16 (ONNX); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de T5Gemma, la familia de Google que combina el tokenizador de Gemma con una arquitectura encoder-decoder tipo T5. En este caso se parte de `google/t5gemma-b-b-prefixlm` y se afina como codificador independiente que produce dos tensores: `tokens` de forma `[batch, 64, 2304]` y `pool` de forma `[batch, 2304]`. La entrada se trunca o rellena a 64 tokens y los prompts vacios devuelven ceros.

El entrenamiento es de destilacion: el estudiante aprende a aproximar las salidas del encoder de `google/t5gemma-2b-2b-ul2` (profesor) sobre prompts de sprites. La model card reporta una similitud coseno por token de 0,957 y coseno agrupado de 0,989 en 115 prompts libres no vistos durante el entrenamiento, y valores de 0,960 y 0,996 en 36 captions de showcase. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles. La innovacion principal es la compresion extrema del encoder manteniendo alta fidelidad de condicionamiento, junto con el empaquetado ONNX listo para WebGPU.

## Capacidades

- Extraccion de caracteristicas de texto: convierte captions de sprites en condicionamiento `[64, 2304]` para el modelo Solstice 80M.
- Codificacion de prompts libres y captions de showcase con alta fidelidad respecto al profesor T5Gemma-2b.
- Salida determinista de tokens y pooling, con relleno a 64 tokens y ceros para prompts vacios.
- Compatibilidad con transformers (Python), ONNX Runtime (Python) y transformers.js + ONNX Runtime Web (navegador).
- Tokenizador Gemma estandar; transformers.js 3.x reproduce los mismos token ids que el tokenizador de Python en 6.873 de 6.873 prompts de prueba.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un codificador.
- Capacidades multilingues: no disponibles; no se documenta el comportamiento fuera del ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de pixel art en navegador: el modelo codifica el prompt del usuario y alimenta a Solstice 80M dentro de una pagina web con WebGPU, sin instalar nada ni descargar el T5Gemma-2b completo.
- Despliegue en CPU y WASM: con la variante de 140M o la de 60M, el codificador cabe en entornos sin GPU, lo que permite integrar generacion de sprites en herramientas de escritorio o plugins ligeros.
- Prototipado rapido de pipelines de difusion: al compartir interfaz de entrada y salida con el profesor, se puede sustituir el encoder sin cambiar el resto del pipeline, facilitando experimentos de condicionamiento.
- Aplicaciones de creacion de assets para videojuegos: un editor de sprites puede usar el codificador para transformar descripciones textuales en condicionamiento y generar variantes de un personaje de forma interactiva.
- Educacion y demos: el Space publico permite probar la codificacion en vivo, util para talleres sobre destilacion y modelos ligeros.
- Investigacion en destilacion de encoders: sirve como caso de estudio de compresion de un encoder T5Gemma-2b a un 5% de su tamano con coseno agrupado superior a 0,98.
- Integracion en pipelines de CI/CD de generacion de assets: al ser un modelo pequeno y determinista, se puede ejecutar por lotes para producir condicionamientos de forma reproducible.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad frente al profesor T5Gemma-2b (bf16) sobre prompts no vistos:

| Conjunto de prompts | Prompts | Coseno por token | Coseno agrupado |
|---|---:|---:|---:|
| Prompts libres de test | 115 | 0,957 | 0,989 |
| Captions de showcase | 36 | 0,960 | 0,996 |

Ademas, la model card reporta solapamiento de sprites generados por Solstice 80M con el condicionamiento de Prism 140M frente al de T5Gemma-2b: 0,905 en los 391 prompts de test y 0,867 en prompts libres. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada: 277 MB en fp16 ONNX; el repo completo ocupa 1,4 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el despliegue en navegador; en servidor, GPU consumer como RTX 3060 o superiores son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU con WebGPU.
- Opciones de despliegue: transformers (Python), ONNX Runtime (Python), ONNX Runtime Web con WebGPU, transformers.js 3.x; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Repo |
|---|---:|---:|---|---|---|
| Solstice Prism 140M | 137,2M | 64 tokens | `[64, 2304]` | Gemma | este repo |
| Solstice Prism 60M | 57,3M | 64 tokens | `[64, 2304]` | Gemma | ThalisAI/solstice-prism-60m-t5gemma2b |
| T5Gemma-2b (profesor) | ~2B | no disponible | condicionamiento | Gemma | google/t5gemma-2b-2b-ul2 |

Prism 140M ofrece mayor fidelidad que Prism 60M (0,905 frente a 0,893 en solapamiento de sprites y 0,867 frente a 0,860 en prompts libres) a costa de 277 MB frente a 117 MB en fp16 ONNX. Frente al profesor T5Gemma-2b, supone aproximadamente un 5% de su tamano manteniendo coseno agrupado superior a 0,98, a cambio de una perdida de fidelidad por token de en torno al 4%.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; usarlo fuera de la extraccion de caracteristicas carece de sentido.
- Contexto fijo de 64 tokens: los prompts mas largos se truncan, lo que puede perder informacion relevante.
- Fidelidad imperfecta: el coseno por token de 0,957 implica divergencias respecto al profesor que pueden afectar a detalles finos del sprite generado.
- Sesgos conocidos: no documentados; al heredar del tokenizador y datos de T5Gemma, podria arrastrar sesgos del modelo base, pero no hay informacion al respecto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el condicionamiento puede producir sprites incoherentes si el prompt se aleja de la distribucion de entrenamiento.
- Idiomas: no se documenta el comportamiento multilingue; probablemente este optimizado para ingles.
- Licencia Gemma Terms of Use: impone restricciones para uso comercial y obligaciones de atribucion; es necesario revisarlas antes de producción.
- Dependencia de `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del autor.
- Sin datos de benchmarks estandar ni de latencia; la evaluacion de produccion debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Variante 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Modelo de imagen Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Space de demostracion WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Modelo base: https://huggingface.co/google/t5gemma-b-b-prefixlm
- Profesor (encoder T5Gemma-2b): https://huggingface.co/google/t5gemma-2b-2b-ul2
- Licencia Gemma: https://ai.google.dev/gemma/terms
