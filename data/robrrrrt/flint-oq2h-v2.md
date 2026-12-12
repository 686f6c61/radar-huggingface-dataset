# robrrrrt/flint-oQ2h-v2

## Resumen

flint-oQ2h-v2 es una cuantización mixta de precisión del modelo base RecursiveSI/flint, publicada por el usuario robrrrrt. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado con la herramienta oQ de oMLX (v0.8.6rc1) que reduce los pesos a una media efectiva de 2,785 bits por peso, manteniendo el checkpoint completo en unos 13,9 GB frente a los aproximadamente 80 GB que ocuparían los pesos en bfloat16. El objetivo es hacer viable la inferencia de un modelo de casi 40.000 millones de pesos lógicos en hardware con memoria limitada, en particular Apple silicon.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), a juzgar por la distribución de pesos por experto en enrutado y por la mención explícita a "routed experts". El checkpoint resultante contiene 39.785 millones de pesos lógicos pero solo 4.880.865.760 parámetros almacenados según el recuento de safetensors, lo que confirma la naturaleza dispersa del modelo. La longitud de contexto declarada por el modelo original es de 256K tokens.

La relevancia de esta ficha es doble: por un lado documenta un experimento de cuantización extrema (2 bits) sobre un MoE grande; por otro, advierte de que el formato oQh v2 requiere una build específica de oMLX y no es cargable con mlx-lm ni mlx-vlm estándar. El autor lo marca explícitamente como beta y sin benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); detalles completos del modelo base no disponibles |
| Parametros totales | 39.785 millones de pesos logicos (4.880.865.760 parametros almacenados en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (limite del modelo base) |
| Tipos de cuantizacion | oQh v2 trellis 2-bit, 2.5-bit y 3-bit; affine 8-bit (grupo 128 y 64); BF16 residual. Media efectiva 2,785 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout oQh v2 (requiere build de oMLX que lea oQh v2; incompatible con mlx-lm y mlx-vlm estándar) |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint es un transformer con mezcla de expertos. La cuantización se realizó con el escritor oQh v2 de oMLX sobre los pesos en bfloat16 del modelo original (revision 2a247be0c0aec895ccb0ac7ca92229ec6df37288). El proceso se ejecutó en Linux con CUDA sobre una NVIDIA H200 de 140 GiB: el backend CUDA de MLX calculó las matrices de Gram y la realimentación de error, un helper en CUDA ejecutó la búsqueda de trellis y las factorizaciones corrieron en CPU con NumPy. Se usaron 128 muestras de calibración de 512 tokens y matmuls en float32 completo (MLX_ENABLE_TF32=0), por lo que el resultado no es idéntico byte a byte a una conversión nativa en Mac.

La innovación técnica principal es la codificación trellis de los expertos enrutados: cada experto almacena códigos trellis v2 (tq_words, signos de rotación y escalas de fila por experto) en lugar del layout oQh v1. La distribución de bits es mixta: el 28,3% de los pesos lógicos a 2 bits, el 46,6% a 2,5 bits, el 20,2% a 3 bits, y un pequeño remanente (4,8%) en affine 8-bit y BF16. Esta asignación selectiva permite mantener precisión donde más importa sin disparar el tamaño total. No se incluyó la cabeza MTP ni torres no textuales.

## Capacidades

- Generación de texto conversacional y continuaciones largas en el pipeline text-generation.
- Razonamiento multi-paso y resolución de tareas de código: en la prueba del autor escribió un parser de duraciones ISO-8601 funcional y superó sus cinco tests.
- Decodificación con contexto largo: soporta hasta 256K tokens según el modelo base, con un coste de caché KV de aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- Muestreo configurable: funciona con la configuración de `generation_config.json` (temperatura 1.0) y también con decodificación greedy (temperatura 0).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales, de audio o de visión: no disponibles; el autor indica que las torres no textuales, si las había, se excluyeron.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales en Apple silicon: un Mac con 36 GB o más puede cargar el checkpoint completo (13,06 GB en memoria) y mantener la ventana de 256K tokens, lo que permite probar agentes de diálogo largo sin infraestructura GPU dedicada.
- Generación de código en local para desarrolladores individuales: el modelo produjo un parser ISO-8601 funcional con tests en la prueba del autor, lo que lo hace adecuado para tareas de scripting y utilidades acotadas en un portátil con M5 Max.
- Análisis de documentos extensos: con 256K tokens de contexto y una caché KV de 3,5 GiB por 128K, se pueden procesar contratos, informes o bases de código medianas en una sola pasada.
- Experimentación en investigación sobre cuantización extrema: sirve como caso de estudio reproducible de cuantización mixta trellis a 2 bits sobre un MoE, con distribución de bits documentada y commits de referencia.
- Evaluación comparativa de formatos de cuantización: permite contrastar oQh v2 frente a GGUF o affine estándar en la misma máquina, siempre que se use la build de oMLX adecuada.
- Despliegue en entornos con memoria restringida: con 24 GB de RAM el modelo cabe y ofrece hasta 23K tokens de contexto bajo el guard de memoria equilibrado, útil para tareas de generación corta.
- Educación y demos offline: al no requerir red ni GPU dedicada, se puede usar en talleres o entornos air-gapped sobre macOS con la toolchain de oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente "No quality benchmarks yet". Los únicos datos de rendimiento son de la prueba de carga y generación en un Apple M5 Max (48 GB, macOS 27.2.1) con oMLX, batch 1:

| Metrica | Valor |
|---|---|
| Tamano cargado en memoria | 13,06 GB |
| Velocidad de decodificacion | ~150 tokens/s |
| Prueba funcional | Parser ISO-8601 con 5 tests superados |
| Contexto maximo segun RAM | 23K (24 GB) / 256K (36 GB o mas) |

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint ocupa 13,9 GB en disco y 13,06 GB cargado; el guard de memoria de oMLX cuenta los pesos a 1,05× el tamaño de archivo.
- Caché KV: aproximadamente 3,5 GiB por cada 128K tokens en fp16, lo que condiciona el contexto máximo según la memoria disponible.
- GPU recomendadas: la build probada es para Apple silicon (M5 Max de 48 GB). El proceso de cuantización se ejecutó en una NVIDIA H200, pero no se documenta inferencia en CUDA.
- Compatibilidad con GPU de consumo: en Mac, 24 GB permiten cargar el modelo con contexto reducido; 36 GB o más habilitan los 256K completos. En GPUs NVIDIA de consumo no hay datos de compatibilidad.
- Opciones de despliegue: exclusivamente oMLX con la rama `feat/standalone-cuda-oqh` (commit f7239fd0 o posterior). No funciona con mlx-lm ni mlx-vlm estándar, ni con llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput: ~150 tokens/s en decodificación sobre M5 Max con batch 1; no hay datos de throughput agregado ni de latencia en otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint-oQ2h-v2 | 39,8B logicos (4,88B almacenados) | 256K | oQh v2 mixta, 2,785 bits/peso | Apache 2.0 | Solo oMLX rama especifica |
| RecursiveSI/flint (base) | no disponible | 256K | bfloat16 | no disponible | Hugging Face, mlx-lm/mlx-vlm |
| robrrrrt/flint-oQ2h-v2-tf32 | mismos pesos logicos | 256K | oQh v2 con TF32 | Apache 2.0 | Privado |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE cuantizado a 2 bits para MLX) en la documentación proporcionada.

## Limitaciones y advertencias

- Estado beta explícito: el autor advierte que la herramienta de conversión no es una release de oMLX y que no hay benchmarks de calidad.
- Compatibilidad rota con el ecosistema estándar: el layout oQh v2 no lo leen mlx-lm ni mlx-vlm; requiere una build concreta de oMLX, lo que limita su portabilidad y su uso en producción.
- Riesgo de alucinación: no evaluado; la cuantización a 2 bits puede degradar la fidelidad factual de forma no medida.
- Sesgos: no documentados en la información disponible.
- Idiomas: no se declaran idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base RecursiveSI/flint no declara licencia en los datos disponibles, lo que conviene verificar antes de un despliegue comercial.
- Cabeza MTP excluida: no se puede usar decodificación especulativa basada en MTP con este checkpoint.
- Torres no textuales excluidas: si el modelo base tenía capacidades multimodales, este checkpoint no las conserva.
- Reproducibilidad: la conversión se hizo en CUDA con matmuls fp32, distinta de una conversión nativa en Mac con TF32; los resultados pueden diferir ligeramente.
- Contexto efectivo dependiente de RAM: en Macs de 24 GB el contexto se reduce a 23K tokens bajo el guard equilibrado, muy por debajo de los 256K nominales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/flint-oQ2h-v2
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio oMLX: https://github.com/jundot/omlx
- Commit de la build oMLX usada: https://github.com/robrrrrt/omlx/commit/d2e1db5c6dd6b7b35ef8b4e8544eaafd11971aa1
- Build TF32 privada: https://huggingface.co/robrrrrt/flint-oQ2h-v2-tf32
