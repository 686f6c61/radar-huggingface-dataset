# Xylolabs/Qwen3.5-27B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-27B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3.5-27B (base fijada en el commit `81a287ca`), preparada específicamente para ejecutarse sobre Apple Silicon mediante la librería `ml-explore/mlx-lm`. El modelo base es un modelo multimodal de tipo image-text-to-text con 27B de parámetros, orientado a generación de texto, razonamiento, visión y código.

La cuantizacion reduce el tamaño de los pesos a 29,1 GB con 8 bits por parámetro, lo que permite cargar el modelo en equipos con 48-64 GB de memoria unificada (MacBook Pro, Mac Studio), manteniendo una divergencia KL media de 0,002319 y una coincidencia top-1 del 98,41% frente a la referencia BF16 sobre WikiText-2. El repo incluye además variantes de 6, 4 y 3 bits del mismo empaquetado para entornos con menos memoria.

Su relevancia radica en que ofrece una opción de cuantizacion de alta fidelidad (8 bits, casi sin pérdida) empaquetada y documentada por Xylolabs como companion del 4-bit, junto con soporte para decodificación especulativa MTP en `oMLX >= 0.8.6rc1`, lo que agiliza la inferencia local en macOS sin recurrir a servidores en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`; modelo multimodal image-text-to-text) |
| Parametros totales | 27B (según identificador del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware del autor; para la cuantizacion en MLX) |
| Tipos de cuantizacion | 8-bit (MLX); variantes del autor en 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados en MLX (`mlx`, `quantized`) |

## Arquitectura y entrenamiento

La informacion publicada del repo no detalla la arquitectura interna del modelo base `Qwen/Qwen3.5-27B` ni los datos de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF/DPO o SFT). La model card de la cuantizacion solo identifica la arquitectura mediante la etiqueta `qwen3_5`, declare pipeline `image-text-to-text` y documenta que se trata de una cuantizacion de 8 bits sobre pesos base de Qwen3.5-27B fijados en el commit `81a287ca`.

La innovacion tecnica documentada en este repo no está en el entrenamiento sino en la propia cuantizacion y su validacion: se reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre tres conjuntos (WikiText-2, conversación y prosa reservada), lo que permite cuantificar la pérdida de calidad introducida por los 8 bits frente al modelo en BF16. Tambien se soporta decodificación especulativa MTP al activar `mtp_enabled = true` en `oMLX >= 0.8.6rc1`, una optimización de inferencia que aprovecha un modelo speculativo predictor para acelerar la generación en Apple Silicon.

## Capacidades

- Generacion de texto, razonamiento, matematicas y codigo (segun capacidades declaradas del modelo base Qwen3.5-27B).
- Capacidad multimodal image-text-to-text: procesamiento conjunto de imágenes y texto, segun el pipeline declarado.
- Conversacion multi-turno (tag `conversational`) con ventana de contexto de 32K en la cuantizacion MLX.
- Decodificacion especulativa MTP (multi-token prediction) mediante `oMLX >= 0.8.6rc1` con `mtp_enabled = true`.
- Compatibilidad con `mlx-lm` para generacion directa y con el Model Zoo de Xylolabs para despliegue servido.
- Soporte de idiomas específicos: no disponible en la informacion proporcionada.
- Tool calling / function calling y uso agéntico: no documentado explícitamente en la model card, aunque la propia card propone prompts para que "un agente de codigo" ejecute el modelo en `mlx-lm`.

## Casos de uso

- Asistente local en macOS: el modelo se carga en 48-64 GB de memoria unificada y atiende conversaciones multi-turno con 32K de contexto sin salir del portatil, útil para desarrolladores que priorizan privacidad y baja latencia al eliminar el round-trip a la nube.
- Generacion y revision de codigo en Apple Silicon: al ser Qwen3.5-27B con capacidad de codigo, se integra en editores locales (VSCode, Xcode con plugins MLX) para autocompletado, refactor y explicación de código sobre repositorios completos, aprovechando el contexto de 32K.
- Analisis de documentos con imágenes: el pipeline image-text-to-text permite subir capturas de pantalla, diagramas o páginas escaneadas y obtener descripciones, extracción de campos o traducción estructurada, ejecutando inferencia local.
- Prototipado de agentes en local: la model card incluye prompts listos para que un agente ejecute y valide el modelo en `mlx-lm`, algo útil para equipos que construyen pipelines multi-paso sin GPU en la nube.
- Servidor de inferencia personal con `oMLX serve`: el repo documenta `hf download` + `omlx serve --model-dir ./models`, permitiendo exponer el modelo via API local con decodificación especulativa MTP para reducir latencia percibida.
- Sustitución de QA/RAG sobre corpus medianos: con 32K de contexto, se pueden alimentar documentos largos (manuales, contratos, informes) para responder preguntas sin dividir en chunks, manteniendo los datos dentro del disco local del equipo.

## Benchmarks y rendimiento

La model card reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2, conversación y prosa reservada, junto a un "answer check" de 7/7 preguntas. No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% | 7/7 |
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% | 7/7 |
| Xylolabs MLX 4-bit (<4,5 bpw) | 15,995 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% | 7/7 |
| Xylolabs MLX 3-bit (<4,5 bpw) | 11,990 | 0,072723 | 88,45% | 0,059633 | 90,39% | 0,089828 | 88,05% | 7/7 |

La cuantizacion 8-bit mantiene un acuerdo top-1 superior al 98% en las tres distribuciones evaluadas, con una KL media de un orden de magnitud inferior a la variante 4-bit sobre WikiText-2.

## Requisitos de hardware

- Memoria unificada mínima recomendada para 8-bit: 48 GB en MacBook Pro / Mac mini, con 32K de contexto segun el autor.
- MacBook Pro / Mac Studio con 64 GB: ajuste holgado para 8-bit con 32K de contexto.
- Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: también validados para 8-bit con 32K.
- Por debajo de 48 GB: el autor recomienda las variantes 4-bit (16 GB) o 3-bit (12 GB) para setups con memoria limitada.
- No hay requisitos publicados para GPUs NVIDIA (A100, H100, RTX 4090): el repo esta orientado a `mlx`, que solo corre sobre Apple Silicon.
- Despliegue: `mlx-lm` (`mlx_lm.generate --model ...`), `oMLX >= 0.8.6rc1` mediante `omlx serve --model-dir`, y el Model Zoo de Xylolabs.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas de rendimiento |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B (base) | 32K | MLX 8-bit | Apache 2.0 | 98,41% top-1 vs BF16 en WikiText-2 |
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B (base) | 32K | MLX 6-bit | Apache 2.0 | 97,97% top-1 vs BF16 en WikiText-2 |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B (base) | 32K | MLX 4-bit (<4,5 bpw) | Apache 2.0 | 93,84% top-1 vs BF16 en WikiText-2 |
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B (base) | 32K | MLX 3-bit (<4,5 bpw) | Apache 2.0 | 88,45% top-1 vs BF16 en WikiText-2 |
| Qwen/Qwen3.5-27B (BF16) | 27B | no disponible | safetensors | Apache 2.0 | Referencia de comparacion (divergencia KL 0 por definicion) |

No se dispone de otros modelos comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion de 8 bits, aunque la fidelidad es alta (98,41% top-1 en WikiText-2), no es idéntica al modelo base BF16; conviene validar en tareas sensibles antes de sustituir la referencia.
- El rendimiento solo está garantizado sobre Apple Silicon; `mlx` no soporta GPUs NVIDIA ni ROCm, por lo que el despliegue queda limitado al ecosistema Mac.
- El tamaño del repo (29,1 GB) exige al menos 48 GB de memoria unificada para el 8-bit con 32K de contexto, como documenta el autor; en equipos con menos memoria hay que recurrir a 4-bit o 3-bit, que reducen el acuerdo top-1 al 93,84% y 88,45% respectivamente.
- No hay informacion publicada sobre idiomas soportados; no se puede confirmar calidad multilingüe específica más allá de lo que ofrezca el modelo base.
- No se han publicado benchmarks de tareas como MMLU, HumanEval o GSM8K; sólo se reporta KL y acuerdo top-1 frente a BF16.
- La cuantizacion no está verificada en cuanto al conteo de parámetros real (la propia metadata indica "Alcance del recuento de parámetros sin verificar").
- Riesgo de alucinacion y sesgos: heredados del modelo base y no caracterizados en esta model card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base `Qwen/Qwen3.5-27B` y sus términos adicionales.
- El soporte MTP requiere `oMLX >= 0.8.6rc1`, una versión release candidate; en producción podría implicar inestabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-8bit/
- Librería `ml-explore/mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos del repo: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit/blob/main/BENCHMARKS.md
