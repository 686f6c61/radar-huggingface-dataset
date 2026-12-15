# Xylolabs/clef-2-Sushi-STQ-4bpw

## Resumen

clef-2-Sushi-STQ-4bpw es una cuantización de precisión mixta (4 bits por peso, trellis cuantizado) del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs. El modelo base es un transformer MoE (etiquetado como `qwen4_moe`) orientado a tareas de imagen-texto y a la toma de decisiones estructuradas ("decision-model"), con un cabezal conjunto (`joint_head`) que emite respuestas tipadas como `choice`, `noul` y `score`.

Esta variante reduce el peso total del modelo a 61,01 GB, manteniendo en BF16 las partes sensibles: la torre de visión, el `joint_head.safetensors` (218,4 MB) y los fragmentos de n-gramas PLE. Según la model card, la cuantización preserva el 100 % de acuerdo en las decisiones evaluadas (49/49 preguntas) y un Top-1 medio del 89,22 % frente al BF16 original.

Su relevancia radica en hacer viable el despliegue de un modelo multimodal MoE de gran tamaño en infraestructura más modesta sin degradar significativamente la calidad de decisión, algo crítico en pipelines donde la salida estructurada debe ser fiable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), multimodal imagen-texto con cabezal de decisión `joint_head` |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Sushi STQ 4 bits por peso (trellis quantized); torre de visión, `joint_head` y n-gramas PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (`joint_head.safetensors`, `mtp-0.safetensors`, `ngram-00000..00010.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura MoE de tipo `qwen4_moe`, con una torre de visión para entrada imagen-texto y un componente PLE basado en n-gramas (fragmentos `ngram-00000` a `ngram-00010`). Incluye además un tensor `mtp-0.safetensors`, compatible con decodificación especulativa multi-token prediction. El cabezal `joint_head` actúa como clasificador estructurado para decisiones tipadas (`choice`, `noul`, `score`), con su propio esquema (`joint_schema_model.py`, `joint_head_config.json`).

Esta versión no reentrena el modelo: aplica cuantización Sushi STQ de 4 bits por peso mediante trellis quantized, manteniendo en BF16 las capas más sensibles (visión, cabezal de decisión y n-gramas). Las métricas de fidelidad se midieron en una NVIDIA H200 con decodificación trellis exacta en PyTorch, comparando contra el BF16 original sobre WikiText-2, chat y texto reservado, además de 20 registros de decisión deterministas de Clef-2 (49 preguntas). No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Toma de decisiones estructuradas mediante el cabezal `joint_head`, con salidas tipadas `choice`, `noul` y `score`.
- Generación de texto y razonamiento sobre entradas de texto e imagen.
- Decodificación especulativa mediante el tensor `mtp-0.safetensors` (multi-token prediction).
- Soporte de n-gramas PLE para modelado de lenguaje aumentado con memoria n-gram.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, agentes o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Clasificación y enrutamiento de decisiones estructuradas: el cabezal `joint_head` permite emitir decisiones tipadas (`choice`, `noul`, `score`) con un 100 % de acuerdo respecto al BF16 en la evaluación publicada, adecuado para pipelines donde la salida debe ser determinista y verificable.
- Análisis de documentos con imagen: al ser un modelo imagen-texto, puede procesar capturas, formularios o páginas escaneadas y responder con texto o decisiones estructuradas.
- Moderación y triaje automatizado: la combinación de visión y salida tipada permite clasificar contenido visual y textual en categorías predefinidas.
- Despliegue en infraestructura con VRAM limitada: la cuantización a 4 bits por peso reduce el peso total a 61,01 GB, permitiendo servir el modelo en GPUs de 80 GB (H100, H200, A100 80 GB) donde el BF16 completo no cabría.
- Evaluación comparativa de cuantizaciones: la model card publica métricas de KL y Top-1 frente al BF16, útil para validar pipelines de cuantización en producción.
- Sistemas de decisión con decodificación especulativa: el tensor `mtp-0` habilita decodificación multi-token para reducir latencia en generación de decisiones repetitivas.
- Investigación en cuantización trellis: la variante Sushi STQ sirve como referencia reproducible para estudiar el impacto de 4 bpw en modelos MoE multimodales.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en NVIDIA H200, PyTorch, decodificación trellis exacta, frente al BF16 original):

| Variante | Capas expertas | Peso total | Mean KL | Mean Top-1 | Decision agree (49 Q) | Decision KL |
|---|---:|---:|---:|---:|---:|---:|
| Sushi-STQ-4bpw | 16,26 GB | 61,01 GB | 0,068203 | 89,22 % | 49/49 (100,00 %) | 0,000704 |

Evaluado sobre WikiText-2, chat y texto reservado, y sobre 20 registros de decisión deterministas de Clef-2 (49 preguntas `choice`, `noul` y `score`) usando el `JointSchemaHead` BF16 sin modificar. Las métricas por split están en `BENCHMARKS.md` del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Peso total del repositorio: 61,2 GB; peso total de la variante cuantizada: 61,01 GB (capas expertas: 16,26 GB).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de pesos, se requiere al menos una GPU con 80 GB de VRAM para cargar los pesos completos en memoria.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones), H100 y A100 80 GB por capacidad de VRAM.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB) con los pesos completos; no se dispone de datos de variantes adicionales más agresivas.
- Opciones de despliegue: no se especifican en la model card; el formato safetensors es compatible con frameworks como vLLM o TGI, pero no hay confirmación oficial en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Peso total | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| clef-2-Sushi-STQ-4bpw | MoE multimodal imagen-texto + cabezal de decisión | 61,01 GB | 4 bpw trellis (visión y cabezal en BF16) | Apache-2.0 | Hugging Face (Xylolabs) |
| Cloudflare/clef-2 (base) | MoE multimodal imagen-texto + cabezal de decisión | no disponible | BF16 | Apache-2.0 | Hugging Face (Cloudflare) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: Mean KL de 0,068203 y Mean Top-1 del 89,22 % frente al BF16, aunque el acuerdo en decisiones fue del 100 % en la muestra evaluada (49 preguntas).
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La longitud de contexto no está documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.
- Licencia Apache-2.0 con `NOTICE` de modificaciones: es necesario conservar el aviso de cambios al redistribuir.
- El despliegue completo requiere hardware de gama alta (80 GB de VRAM); no hay variantes documentadas para GPUs de consumo.
- No se especifican frameworks de inferencia compatibles ni requisitos de software adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
