# Xylolabs/KV1-1.2B-MLX-4bit

## Resumen

KV1-1.2B-MLX-4bit es una cuantización en 4 bits para MLX del modelo KV1-1.2B, un checkpoint de 1.200 millones de parámetros desarrollado por Xylolabs a partir del base model `klein-ml/KV1-1.2B`, que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct. La ficha corresponde al build MLX, pensado para ejecución local en Apple Silicon (y en Linux con CUDA 12 mediante `mlx-lm[cuda12]`), con un tamaño de repo de 0,7 GB y capacidad de contexto de 32K declarada por el autor.

El modelo resuelve el problema de desplegar un LLM conversacional de ~1,2B parámetros en hardware de consumo y portátil: con 4 bits de cuantización cabe en cualquier Mac con Apple Silicon o en una GPU con 2 GB o más de memoria a 32K de contexto. La cuantización es agresiva y tiene un coste medible de precisión frente a BF16: KL media de 0,1047 en WikiText-2 y acuerdo top-1 del 82,4 %, según los datos publicados por el autor, notablemente inferiores al build de 8 bits de la misma familia.

Es relevante ahora porque propone un formato de pesos ligero y desplegable localmente para un modelo recién publicado, con instrucciones de inicio rápido, comparativas de precisión por tamaño y compatibilidad con `mlx-lm >= 0.32.2`. No se han publicado resultados de benchmarks de razonamiento o código en la información disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag `lfm2`, lineage LiquidAI LFM2.5-1.2B-Instruct; etiqueta `custom_code`) |
| Parámetros totales | 1,2B (según el identificador del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K (declarado por el autor para el build MLX) |
| Tipos de cuantización | 4-bit MLX; también existe build 8-bit del mismo autor (`Xylolabs/KV1-1.2B-MLX-8bit`) y builds GGUF (`Xylolabs/KV1-1.2B-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | LFN Open License v1.0 (`lfm1.0`, Liquid AI, Inc.); uso comercial solo con ingresos anuales inferiores a 10 millones de dólares |
| Formato de pesos | safetensors (checkpoint MLX); librería `mlx` |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna. El tag de modelo `lfm2` y la ascendencia declarada (`LiquidAI/LFM2.5-1.2B-Instruct`) apuntan a la familia LFM2 de Liquid AI, pero no se detalla si se trata de transformer, híbrido o SSM, ni el número de capas, cabezas o dimensión de atención. El repositorio incluye pesos de 4 bits para MLX con etiqueta `custom_code`, lo que implica que la carga requiere la implementación correspondiente dentro de `mlx-lm`.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF, DPO o fine-tuning SFT por parte del autor de la derivación `klein-ml/KV1-1.2B`. Tampoco se confirma si el checkpoint sustituye su propia caché KV de 2 bits por la caché estándar de `mlx-lm`; la model card señala explícitamente que `mlx-lm` en versión stock utiliza su propia caché KV en lugar de la caché KV de 2 bits del checkpoint, lo que afecta al consumo de memoria en contexto largo.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y código: no hay evidencia documentada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad de contexto de 32K declarada por el autor, con la salvedad de que la caché KV de 2 bits del checkpoint no se usa con `mlx-lm` stock.
- Ejecución local en Apple Silicon mediante `mlx-lm >= 0.32.2`, con soporte alternativo en Linux sobre CUDA 12 (`mlx-lm[cuda12]`).

## Casos de uso

- Asistente conversacional local en macOS: ejecución directa con `mlx_lm.generate` para prototipado y demos sin dependencia de la nube, aprovechando que el peso cuantizado ocupa 0,659 GB y cabe en cualquier Mac Apple Silicon.
- Despliegue en portátiles o equipos de escritorio con GPU de 2 GB o más: el autor declara compatibilidad a 32K de contexto, lo que permite generar texto y mantener conversaciones con contexto largo en hardware de consumo.
- Evaluación de cuantización en pipelines de pipelines de CI: integración como comparador rápido de la degradación de calidad entre 4, 8 y BF16 usando los ficheros `accuracy-by-size.csv` y `BENCHMARKS.md`.
- Generación de texto offline en entornos con restricciones de privacidad: el modelo se ejecuta localmente, sin envío de datos a terceros, y es adecuado para prototipos de asistentes que no requieren la calidad de un modelo de mayor escala.
- Prototipado de agentes y aplicaciones conversacionales con presupuesto de memoria mínimo: se puede integrar en scripts Python que usan `mlx-lm` y, por 1,2B de parámetros, servir como base de pruebas antes de escalar a modelos mayores.
- Despliegue en entornos educativos o de investigación con presupuesto de hardware reducido: permite estudiar el efecto de la cuantización 4-bit sobre un modelo recién publicado y replicar las métricas KL y top-1 publicadas.
- Comparación de calidad entre distribuciones: el build 4-bit y el 8-bit permiten medir, por ejemplo, la diferencia de acuerdo top-1 (82,4 % frente a 98,0 %) en función del espacio en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a BF16 en fragmentos de 512 tokens de WikiText-2, chat y texto reservado:

| Build | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,659 GB | 0,104739 | 82,402 % | 0,067397 | 88,000 % | 0,099935 | 82,941 % |
| Xylolabs MLX 8-bit | 1,244 GB | 0,001219 | 98,020 % | 0,000999 | 98,618 % | 0,001056 | 98,137 % |

Conviene leer la tabla como medida de degradación relativa frente a BF16, no como rendimiento comparado con otros modelos. No hay datos de throughput, latencia ni benchmarks comparativos con alternativas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo cabe en una GPU con 2 GB o más de memoria a 32K de contexto, y en cualquier Mac con Apple Silicon.
- Tamaño en disco de los pesos: 0,659 GB para el build 4-bit (repo de 0,7 GB).
- GPU recomendadas: no se indican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible; se mencionan Apple Silicon y GPU con 2 GB o más.
- ¿Cabe en GPU de consumo? Sí, según el autor, con 2 GB o más, aunque probablemente no sea necesario un límite tan bajo en la práctica; no hay datos concretos de modelos de GPU compatibles.
- Opciones de despliegue: `mlx-lm` (versión >= 0.32.2) en macOS Apple Silicon; en Linux con CUDA 12 mediante `mlx-lm[cuda12]`. Existen builds GGUF del mismo autor para formatos alternativos, pero no se detalla su software de soporte en esta ficha.
- Nota importante: la caché KV de 2 bits declarada en el checkpoint no la usa `mlx-lm` stock, lo que puede alterar el consumo real de memoria en contexto largo respecto a lo sugerido por la documentación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos publicados en la información disponible. Como referencia de la propia familia de cuantizaciones del mismo autor:

| Modelo | Cuantización | Tamaño | WikiText-2 KL | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Xylolabs/KV1-1.2B-MLX-4bit | 4-bit MLX | 0,659 GB | 0,104739 | 82,402 % | lfm1.0 | Hugging Face |
| Xylolabs/KV1-1.2B-MLX-8bit | 8-bit MLX | 1,244 GB | 0,001219 | 98,020 % | lfm1.0 | Hugging Face |
| Xylolabs/KV1-1.2B-GGUF | GGUF (varias) | no disponible | no disponible | no disponible | lfm1.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- La cuantización 4-bit introduce una degradación notable frente a BF16: acuerdo top-1 del 82,4 % en WikiText-2 y del 82,9 % en texto reservado. Para tareas sensibles a la precisión, el build 8-bit reduce el error en más de dos órdenes de magnitud (KL 0,001219 frente a 0,104739).
- La licencia lfm1.0 (LFN Open License v1.0) restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares. Compruébese el cumplimiento antes de usar el modelo en producción.
- El checkpoint requiere `mlx-lm >= 0.32.2`; versiones anteriores pueden no cargar el código personalizado.
- La caché KV de 2 bits del checkpoint no se aprovecha con `mlx-lm` estándar, por lo que la memoria real en contexto largo puede diferir de lo indicado.
- No hay información sobre idiomas soportados, sesgos conocidos ni riesgo de alucinación documentado en la model card.
- No hay resultados de benchmarks de razonamiento, código o seguimiento de instrucciones que permitan valorar la calidad de base del modelo; las métricas publicadas solo miden fidelidad de cuantización.
- El recuento de parámetros del ala es «no verificado» según los metadatos de Hugging Face, y el tamaño del repo no debe usarse como sustituto para inferir memoria o capacidades.
- El base model (`klein-ml/KV1-1.2B`) y la cadena de derivación desde LiquidAI/LFM2.5-1.2B-Instruct no documentan los datos de entrenamiento ni ajustes posteriores, lo que limita la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Modelo base (dependencia declarada): https://huggingface.co/klein-ml/KV1-1.2B
- Derivación original de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Build 8-bit MLX del mismo autor: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Repository de `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/kv1-1.2b-mlx-4bit/
- Ficheros citados en la model card: `./BENCHMARKS.md`, `./accuracy-by-size.csv`, `./LICENSE`, `./NOTICE` dentro del repositorio.
