# Xylolabs/kanana-2-o-1.3b-MLX-3bit

## Resumen

kanana-2-o-1.3b-MLX-3bit es una cuantizacion en 3 bits para MLX (Apple Silicon) del modelo multimodal kanana-2-o-1.3b de Kakao, una serie omnimodal compacta que comprende texto, imagen y audio y responde en texto. El modelo original suma aproximadamente 1,53B de parametros (1,29B del LLM base kanana-2-1.3b-instruct mas 98,7M del codificador de vision, 6,8M del proyector de vision, 122M del codificador de audio y 11M del proyector de audio). Esta version, publicada por Xylolabs, conserva unicamente el decodificador de texto y omite los codificadores de vision y audio, reduciendo el repositorio a 0,84 GB.

La cuantizacion emplea 3 bits con grupos de 64 (`g64`) en las proyecciones del decodificador de texto, 8 bits `g64` en `embed_tokens` y `lm_head`, y mantiene las capas de normalizacion en BF16. Esta por debajo de 4,5 bits por peso (bpw), por lo que esta pensada para entornos con memoria muy limitada, como Macs Apple Silicon de 8 GB o mas, con contextos de 32K o superiores. Requiere `mlx-lm >= 0.31.3`.

El modelo base esta orientado a coreano e ingles, con capacidades de chat, comprension de imagen y documento, reconocimiento de voz con multiples hablantes, traduccion en streaming y tool calling. Esta cuantizacion, al eliminar los encoders, solo ofrece generacion de texto conversacional en esos dos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LLM kanana-2-1.3b-instruct) con cuantizacion MLX; el modelo base es omnimodal (vision + audio), pero esta version omite los encoders |
| Parametros totales | 1,29B en el decodificador de texto (1,53B en el modelo base completo con encoders) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K o superior (segun la model card, cabe en Macs de 8 GB o mas con 32K+ de contexto) |
| Tipos de cuantizacion | 3-bit `g64` en proyecciones del decodificador; 8-bit `g64` en `embed_tokens` y `lm_head`; normas en BF16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (licencia "other" del modelo base) |
| Formato de pesos | safetensors (MLX), tamano de repo 0,84 GB |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo omnimodal de Kakao que combina el LLM kanana-2-1.3b-instruct con dos encoders pequenos: kanana-2-vision-encoder-tiny (98,7M de parametros, con proyector MLP de fusion de parches 2x2 de 6,8M) y kanana-2-audio-encoder-tiny (122M de parametros, con proyector 1-D C-Abstractor de 11M). La arquitectura del LLM es un transformer decoder-only; los detalles de capas, atencion y datos de entrenamiento no estan disponibles en la informacion proporcionada.

Esta version concreta es una cuantizacion post-entrenamiento realizada por Xylolabs mediante MLX, que descarta los encoders de vision y audio y cuantiza las proyecciones del decodificador a 3 bits con grupos de 64. La model card indica que se midio la fidelidad frente a BF16 en `mlx-lm 0.31.3` sobre WikiText-2, chat y texto bilingue retenido, con una comprobacion de respuestas de 6/7 correctas. No se detalla si el modelo base recibio RLHF, DPO u otras fases de alineamiento, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a preguntas generales en texto.
- Tool calling / function calling en el modelo base (interfaz `tools` de OpenAI); no se confirma si se preserva intacto tras la cuantizacion, aunque la comprobacion de respuestas 6/7 sugiere que la funcionalidad conversacional se mantiene.
- Capacidades multilingues limitadas a coreano e ingles.
- En el modelo base (no en esta cuantizacion): comprension de imagen y documento, reconocimiento de voz, transcripcion multi-hablante (hasta 7 hablantes y 20 minutos), traduccion en streaming coreano-ingles y spoken question answering.
- No incluye vision ni audio en esta version; solo texto.

## Casos de uso

- Chat conversacional en coreano e ingles en Macs con poca memoria: el modelo cabe en 0,84 GB y puede ejecutarse en Apple Silicon de 8 GB con contextos de 32K o mas, adecuado para asistentes locales sin conexion.
- Prototipado rapido de aplicaciones de texto en portatiles Apple: gracias a `mlx-lm` se puede integrar en scripts y notebooks sin GPU dedicada, ideal para experimentar con modelos coreanos.
- Generacion de texto bilingue coreano-ingles en entornos de desarrollo: util para pruebas de traduccion, resumenes o redaccion asistida en ambos idiomas.
- Evaluacion de tecnicas de cuantizacion: la model card publica curvas de divergencia KL y acuerdo top-1 frente a tamano (8, 6, 4 y 3 bits), lo que sirve como referencia para estudiar el compromiso precision-memoria.
- Despliegue en dispositivos con restricciones de memoria: al estar por debajo de 4,5 bpw, es una opcion para demos o aplicaciones embebidas en macOS.
- Base para comparativas de modelos compactos: permite medir latencia y calidad frente a cuantizaciones de 4 y 6 bits del mismo modelo en tareas de chat y texto retenido.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16 (no benchmarks estandar como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 0,84 GB de pesos; con overhead de ejecucion cabe en Macs Apple Silicon de 8 GB o mas, segun la model card, con contexto de 32K o superior.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX; no es compatible con CUDA de forma nativa.
- Cabe en GPU consumer: si, en cualquier Mac Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs kanana-2-o-1.3b-MLX-3bit | 1,29B (texto) | 32K+ | MLX 3-bit | kanana-open-license | Solo texto, coreano/ingles |
| Xylolabs kanana-2-o-1.3b-MLX-4bit | 1,29B (texto) | 32K+ | MLX 4-bit | kanana-open-license | 0,98 GB, top-1 90,06% en WikiText-2 |
| Xylolabs kanana-2-o-1.3b-MLX-8bit | 1,29B (texto) | 32K+ | MLX 8-bit | kanana-open-license | 1,58 GB, top-1 97,51% en WikiText-2 |
| kakaocorp/kanana-2-o-1.3b (base) | 1,53B | no disponible | safetensors | kanana-open-license | Omnimodal (texto, imagen, audio) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: el acuerdo top-1 baja al 79,49% en WikiText-2 y la divergencia KL sube a 0,153, frente a 0,0011 en 8 bits. Aunque la comprobacion de respuestas es 6/7, la calidad en generacion libre puede resentirse.
- Se omiten los codificadores de vision y audio: el modelo no puede procesar imagenes ni audio, a diferencia del modelo base.
- Solo soporta coreano e ingles; no hay soporte multilingue adicional confirmado.
- Riesgo de alucinacion inherente a modelos de 1,3B; no hay datos de evaluacion de sesgos.
- La licencia kanana-open-license es "other" y puede imponer restricciones al uso comercial; es necesario revisar LICENSE y NOTICE del modelo base antes de desplegar en produccion.
- Requiere `mlx-lm >= 0.31.3` y hardware Apple Silicon; no es portable a CUDA sin conversion adicional.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: ./BENCHMARKS.md y ./accuracy-by-size.csv (en el repositorio del modelo)
