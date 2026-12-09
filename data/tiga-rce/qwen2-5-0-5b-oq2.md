# TiGa-RCE/Qwen2.5-0.5B-oQ2

## Resumen

Qwen2.5-0.5B-oQ2 es una cuantizacion mixta del modelo Qwen2.5-0.5B, desarrollada por el usuario TiGa-RCE y publicada en Hugging Face. Se trata de una version comprimida del modelo base de Qwen (Alibaba) de 494 millones de parametros, orientada a la ejecucion en hardware Apple Silicon mediante la libreria MLX. El resultado es un checkpoint de apenas 0,173 GiB que mantiene el modelo completo pero con pesos almacenados en precisiones de 2 y 3 bits.

La relevancia de esta ficha es doble: por un lado, ilustra las tecnicas de cuantizacion mixta de oQ (oMLX) aplicadas a un modelo pequeno; por otro, sirve como ejemplo de un modelo derivado de muy bajo perfil (0 descargas, 0 likes) que conviene evaluar con cautela antes de usarlo en produccion. No es un modelo nuevo: es una reempaquetado del Qwen2.5-0.5B original.

El modelo base Qwen2.5-0.5B es un transformer decoder-only de la familia Qwen2.5, pensado para tareas ligeras de generacion de texto, clasificacion y prototipado. Esta version cuantizada hereda esas capacidades, pero con una perdida de calidad no determinada por el autor y sin datos de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion mixta oQ |
| Parametros totales | 494.032.768 (0,494B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta 32.768 tokens, dato no confirmado para esta version) |
| Tipos de cuantizacion | Mixta: affine 2-bit grupo 64 (42,529% de pesos), affine 3-bit grupo 128 (29,900%), affine 3-bit grupo 64 (27,556%), BF16 (0,014%); media efectiva 3,002 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 0,2 GB (0,173 GiB de pesos) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Qwen2.5-0.5B original, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer decoder-only con atencion causal, propio de la familia Qwen2.5. La cuantizacion se realizo con oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion de precision mixta que asigna distintos esquemas de bits por capa o tensor segun su sensibilidad.

La distribucion de bits es el dato tecnico mas relevante: aproximadamente el 42,5% de los pesos quedan en 2 bits (grupo 64), mientras que el 57,5% restante se mantiene en 3 bits (grupos 64 y 128), con una fraccion minima en BF16. Esto da una media efectiva de 3,002 bits por peso. El autor indica que el checkpoint fue re-cuantizado el 2026-12-09 y recomienda descargar de nuevo si se tenia una copia anterior. No se documentan datos de entrenamiento, dataset, ni procesos de RLHF/DPO para esta version, ya que no hubo entrenamiento adicional.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo (0,5B).
- Generacion de codigo simple y completado de fragmentos, con calidad limitada por la cuantizacion agresiva.
- Capacidades multilingues del modelo base (Qwen2.5 soporta varios idiomas), aunque no confirmadas para esta version cuantizada.
- Ejecucion en Apple Silicon mediante MLX, con posible integracion en flujos locales.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Prototipado rapido en Mac: permite probar pipelines de generacion de texto en un Mac con Apple Silicon sin depender de GPU dedicada, gracias a su tamano de 0,173 GiB y a la libreria MLX.
- Pruebas de cuantizacion extrema: util como banco de pruebas para investigar el impacto de la cuantizacion mixta a 2-3 bits en tareas de lenguaje, comparando contra el modelo base.
- Aplicaciones de bajo consumo en local: generacion de resumenes cortos o clasificacion de texto en entornos con recursos muy limitados.
- Educacion y demostraciones: ejemplo practico de como funciona oQ y MLX para explicar tecnicas de compresion de modelos.
- Filtrado o etiquetado ligero: tareas de preprocesamiento de texto donde la precision no es critica y prima la velocidad en local.
- Evaluacion de riesgos de cuantizacion: permite medir degradacion de calidad frente al Qwen2.5-0.5B original antes de adoptar tecnicas similares en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,2 GB para los pesos en el formato cuantizado; el consumo real en memoria unificada de Apple Silicon sera mayor por el estado de activaciones y KV cache.
- GPU recomendadas: no aplica GPU CUDA; el formato esta pensado para MLX en Apple Silicon (M1, M2, M3, M4 y variantes).
- Cabe en cualquier Mac con Apple Silicon; el tamano es inferior a 1 GB, por lo que no requiere GPU dedicada.
- Opciones de despliegue: MLX (libreria nativa), con posible conversion a otros formatos no documentada. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-oQ2 (este) | 0,494B | no disponible | 2-3 bits mixta (MLX) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-0.5B (base) | 0,494B | 32.768 (segun modelo base) | BF16 | Apache 2.0 (segun modelo base) | Hugging Face, amplia adopcion |
| Qwen2.5-1.5B | 1,5B | 32.768 (segun modelo base) | BF16 y cuantizaciones | Apache 2.0 (segun modelo base) | Hugging Face |

No se dispone de datos de rendimiento comparado para esta version cuantizada. La comparativa se limita a parametros y formato, ya que no hay benchmarks publicados.

## Limitaciones y advertencias

- La cuantizacion a 2-3 bits puede degradar de forma notable la calidad del modelo, especialmente en tareas de razonamiento y codigo; no hay evaluacion publicada que lo cuantifique.
- Modelo de 0,5B: capacidad limitada incluso en su version original; no es adecuado para tareas complejas.
- Sin licencia declarada en la informacion disponible: no se puede confirmar el uso comercial. Conviene verificar la licencia del modelo base Qwen2.5-0.5B antes de usarlo en produccion.
- Sin datos de idiomas soportados ni de sesgos; se heredan los del modelo base, no documentados aqui.
- Riesgo de alucinacion alto por el tamano reducido y la cuantizacion agresiva.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; el autor recomienda re-descargar por una re-cuantizacion reciente, lo que sugiere inestabilidad en las versiones.
- Formato MLX: no es portable a ecosistemas CUDA sin conversion previa.
- No se documenta soporte de tool calling ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/Qwen2.5-0.5B-oQ2
- Repositorio de oQ (oMLX): https://github.com/jundot/omlx
