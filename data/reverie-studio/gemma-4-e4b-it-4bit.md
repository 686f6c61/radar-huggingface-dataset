# reverie-studio/gemma-4-e4b-it-4bit

## Resumen
`reverie-studio/gemma-4-e4b-it-4bit` es un espejo (mirror) de los pesos MLX cuantizados a 4 bits del modelo instructivo Gemma 4 E4B de Google, preparados originalmente por mlx-community. Reverie Studio lo publica para que su aplicación (Focus helper) pueda descargar los pesos sin requerir una cuenta de Hugging Face. El repositorio no introduce cambios respecto al original de mlx-community: los ficheros mantienen los mismos tamaños y sumas SHA-256.

El modelo base es `google/gemma-4-E4B-it`, un modelo de la familia Gemma 4 de Google. Este repositorio no es un modelo entrenado ni ajustado de nuevo por Reverie Studio, sino una redistribución de la conversión a MLX y cuantización 4-bit realizada por mlx-community, orientada específicamente a Apple Silicon.

Es relevante para desarrolladores en macOS con chips Apple que necesiten ejecutar un modelo de la familia Gemma 4 en local con el framework MLX, con el ahorro de memoria que supone la cuantización 4-bit. La licencia Apache-2.0 facilita su integración en aplicaciones. El tamaño del repositorio es de 5,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/gemma-4-E4B-it) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX / safetensors |

## Arquitectura y entrenamiento
No se dispone de detalles sobre la arquitectura interna del modelo base `google/gemma-4-E4B-it` en la información proporcionada, más allá de su pertenencia a la familia Gemma 4 de Google y del hecho de que es un modelo instructivo (sufijo `-it`). Este repositorio concreto es una conversión a MLX con cuantización 4-bit realizada por mlx-community, sin cambios adicionales por parte de Reverie Studio.

No se ha publicado en la información disponible información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO). Se recomienda consultar la model card original en `google/gemma-4-E4B-it` para esos detalles, así como el `ORIGINAL_README.md` incluido en este repositorio.

## Capacidades
No se detallan capacidades específicas en la información disponible. Al tratarse de una variante instructiva del modelo base `google/gemma-4-E4B-it`, se espera que herede las capacidades de dicho modelo base, pero no se confirmcan en los datos proporcionados.

- Generacion de texto conversacional (por ser variante instructiva del modelo base)
- Soporte de tool calling: no disponible
- Soporte de agentes y multi-step reasoning: no disponible
- Capacidades multilingues: no disponible
- Capacidad especial (thinking mode, vision, audio): no disponible

## Casos de uso
- Asistente local en Apple Silicon: mediante el framework MLX, el modelo puede ejecutarse en equipos Mac con chips M-series, integrandose en aplicaciones nativas de macOS como el Focus helper de Reverie Studio, que descarga directamente estos pesos.
- Descarga sin cuenta de Hugging Face: aplicaciones que quieran evitar la autenticación con Hugging Face pueden apuntar a este repositorio como espejo para la distribución de los pesos.
- Prototipado de aplicaciones de IA en macOS: la cuantización 4-bit reduce el uso de memoria, facilitando pruebas en portátiles con memoria unificada.
- Integración en pipelines de distribución verificables: el repositorio incluye `SHA256SUMS`, lo que permite verificar la integridad de los ficheros descargados.
- Base para experimentos de inferencia en local: gracias a la licencia Apache-2.0, se puede modificar y redistribuir en proyectos comerciales y de investigación.
- Evaluación de la familia Gemma 4 en Apple Silicon: sirve para comparar rendimiento de la cuantización 4-bit frente a versiones de mayor precisión en hardware Apple.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/ memoria: no disponible (depende de la arquitectura y del modelo base; el tamaño del repositorio es de 5,2 GB, pero no se infiere requisito de memoria a partir de este dato).
- Hardware objetivo: Apple Silicon (etiqueta `apple-silicon`); el framework MLX está diseñado para chips M-series.
- GPU recomendadas: no disponible; no se indica compatibilidad con GPUs NVIDIA.
- Latencia y rendimiento: no disponible.
- Despliegue: framework MLX (`library_name: mlx`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta información.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|
| reverie-studio/gemma-4-e4b-it-4bit (este) | 4-bit | MLX | Apache-2.0 | Hugging Face (espejo) |
| mlx-community/gemma-4-e4b-it-4bit | 4-bit | MLX | Apache-2.0 | Hugging Face (original) |
| google/gemma-4-E4B-it | sin cuantizar (base) | No especificado | Apache-2.0 | Hugging Face |

La diferencia principal entre este repositorio y `mlx-community/gemma-4-e4b-it-4bit` es que aquel es el original y este es un espejo sin cambios. Frente a `google/gemma-4-E4B-it`, este repositorio está cuantizado a 4-bit y convertido a MLX, mientras que el original son los pesos sin cuantizar del modelo base.

## Limitaciones y advertencias
- Es un espejo sin modificaciones: cualquier cambio o problema de la conversión original de mlx-community se traslada a este repositorio.
- Reverie Studio no está afiliado ni respaldado por Google ni por mlx-community.
- La cuantización 4-bit puede introducir pérdidas de precisión y calidad respecto a los pesos originales, aunque no se ofrecen datos cuantitativos en la información disponible.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones idiomáticas ni de contexto del modelo base.
- Está orientado a Apple Silicon a través de MLX; no se garantiza su funcionamiento en otros backends.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos completos del archivo `LICENSE` incluido.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/reverie-studio/gemma-4-e4b-it-4bit
- Repositorio original de mlx-community: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Modelo base oficial: https://huggingface.co/google/gemma-4-E4B-it
- Model card original incluida en el repo: `ORIGINAL_README.md`
- Checksums: `SHA256SUMS`
- Licencia: `LICENSE`
