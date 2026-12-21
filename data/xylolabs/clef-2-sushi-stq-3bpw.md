# Xylolabs/clef-2-Sushi-STQ-3bpw

## Resumen

clef-2-Sushi-STQ-3bpw es una cuantización de tipo trellis STQ (Sushi STQ) a 3 bits por peso (3bpw) del modelo Cloudflare/clef-2, publicada por Xylolabs. Se distribuye como un checkpoint de inferencia image-text-to-text con arquitectura etiquetada como `qwen4_moe`, pensada para servir el modelo base con una huella de memoria sustancialmente menor: los pesos expertos ocupan 12,24 GB frente a los 56,98 GB del total de pesos del modelo, mientras que la torre de visión, el `joint_head.safetensors` y los shards n-gram PLE se mantienen en BF16 upstream.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de gran tamaño en GPUs con menos VRAM que la versión BF16, manteniendo una fidelidad medida alta: en la evaluación publicada por el autor, el acuerdo Top-1 medio es del 85,80 % y la divergencia KL media es de 0,120941 frente al BF16 upstream, con un 100 % de acuerdo (49/49) en las 49 preguntas de decisión evaluadas y una KL de decisión de 0,001135. El repositorio ocupa 18,8 GB e incluye el tokenizador y el procesador upstream.

La licencia es Apache-2.0, heredada del modelo base, lo que facilita su uso comercial y su integración en pipelines de producción siempre que se respeten las condiciones de redistribución y el fichero NOTICE de modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), multimodal image-text-to-text; cuantización trellis STQ |
| Parametros totales | no disponible (el autor advierte de que el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ trellis a 3 bits por peso (3bpw) en capas de expertos; torre de visión, `joint_head` y shards n-gram PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con ficheros auxiliares `joint_head_config.json`, `joint_schema_model.py`, `mtp-0.safetensors`, `ngram-00010.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 se describe en las etiquetas del repositorio como un modelo de decisión (`decision-model`) con arquitectura `qwen4_moe`, es decir, un transformer con mezcla de expertos y capacidad multimodal (pipeline `image-text-to-text`). La cuantización Sushi STQ aplica un esquema trellis de 3 bits por peso sobre las capas de expertos, que son las que concentran la mayor parte de los parámetros; el resto de componentes sensibles a la precisión (torre de visión, cabeza conjunta `joint_head` y shards n-gram PLE) se conservan en BF16 upstream para limitar la degradación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si hubo etapas de RLHF o DPO. La innovación técnica destacable de esta publicación es el propio esquema de cuantización STQ trellis con decodificación exacta, evaluado en NVIDIA H200 con PyTorch frente al BF16 upstream sobre WikiText-2, chat y texto reservado, además de 20 registros de decisión deterministas de Clef-2 (49 preguntas de tipo `choice`, `noul` y `score`) usando el `JointSchemaHead` BF16 sin modificar. El repositorio incluye `mtp-0.safetensors`, lo que sugiere soporte de predicción multi-token, aunque no se detallan sus características.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, según el pipeline declarado.
- Toma de decisiones estructuradas mediante `JointSchemaHead` y `joint_schema_model.py`, con preguntas de tipo `choice`, `noul` y `score`.
- Soporte de predicción multi-token mediante el fichero `mtp-0.safetensors`.
- Soporte de shards n-gram PLE (`ngram-00000` a `ngram-00010`) para el componente de embeddings posicionales léxicos del modelo base.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en GPUs de gama alta con VRAM limitada: al reducir los pesos expertos a 12,24 GB en STQ 3bpw, el modelo puede servirse en una única GPU donde la versión BF16 de 56,98 GB de pesos totales no cabría, manteniendo un 85,80 % de acuerdo Top-1 con el original.
- Sistemas de decisión estructurada: el `JointSchemaHead` en BF16 y el acuerdo del 100 % en las 49 preguntas de decisión evaluadas lo hacen adecuado para clasificación con opciones (`choice`), puntuación (`score`) y respuestas de abstención (`noul`) en pipelines de enrutamiento o moderación.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KL y Top-1 por split en `BENCHMARKS.md`, útil para investigadores que quieran reproducir el impacto de la cuantización trellis 3bpw frente a BF16.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, formularios o páginas escaneadas combinando la torre de visión en BF16 con el backbone MoE cuantizado.
- Despliegue en entornos con presupuesto de memoria ajustado: el repo de 18,8 GB (frente a los 56,98 GB de pesos totales del modelo) reduce los requisitos de almacenamiento y transferencia en clústeres de inferencia.
- Investigación sobre cuantización trellis: el código y los ficheros de configuración incluidos (`joint_schema_model.py`, `joint_head_config.json`) permiten estudiar la interacción entre cuantización de expertos y cabezas de decisión en BF16.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en NVIDIA H200 (PyTorch, decodificación STQ trellis exacta) frente al BF16 upstream:

| Variante | Capas de expertos | Pesos totales | KL media | Top-1 medio | Acuerdo de decisión (49 Q) | KL de decisión |
|---|---:|---:|---:|---:|---:|---:|
| Sushi-STQ-3bpw | 12,24 GB | 56,98 GB | 0,120941 | 85,80 % | 49/49 (100,00 %) | 0,001135 |

Las métricas se calcularon sobre WikiText-2, chat y texto reservado, y sobre 20 registros de decisión deterministas de Clef-2 con el `JointSchemaHead` BF16 sin modificar. Las métricas por split están en `BENCHMARKS.md` del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos expertos cuantizados ocupan 12,24 GB y el total de pesos del modelo es de 56,98 GB; el repo completo ocupa 18,8 GB. La VRAM real de inferencia no está disponible en la información proporcionada.
- GPU recomendadas: la evaluación del autor se realizó en NVIDIA H200; no se especifican otras GPU validadas.
- Cabe en GPU consumer: no disponible; no hay datos que confirmen compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) en la información disponible; la decodificación STQ trellis exacta se ejecutó con PyTorch.
- Latencia y throughput: no disponibles.
- Requisito adicional: los shards n-gram `ngram-00000` a `ngram-00009` no están incluidos en el repo y deben descargarse de Cloudflare/clef-2 (revisión `0fe0dd34811ce7402715d7f37ea48ae3147394df`), renombrarse y verificarse con `ngram-upstream.sha256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-Sushi-STQ-3bpw | no disponible (pesos expertos 12,24 GB; total 56,98 GB) | no disponible | Top-1 medio 85,80 % frente a BF16 upstream; KL media 0,120941 | Apache-2.0 | Hugging Face (Xylolabs) |
| Cloudflare/clef-2 (BF16 upstream) | no disponible (56,98 GB de pesos) | no disponible | Referencia de comparación | Apache-2.0 | Hugging Face (Cloudflare) |
| Otras cuantizaciones STQ de clef-2 | no disponible | no disponible | La model card incluye gráficas de KL y Top-1 por tamaño de cuantización | Apache-2.0 (heredada) | Hugging Face (Xylolabs) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3bpw introduce degradación medible: KL media de 0,120941 y acuerdo Top-1 del 85,80 % frente al BF16 upstream, por lo que no es equivalente al modelo original en tareas sensibles a la precisión.
- El recuento de parámetros no está verificado por el autor; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- Los shards n-gram `ngram-00000` a `ngram-00009` no están incluidos en el repositorio y deben descargarse por separado desde Cloudflare/clef-2, renombrarse y verificarse con el fichero `ngram-upstream.sha256`; sin ellos el modelo no es funcional.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- No se han publicado datos de despliegue en servidores de inferencia estándar ni de latencia o throughput.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse el fichero LICENSE y el NOTICE de modificaciones incluidos en el repositorio.
- La evaluación se realizó únicamente en NVIDIA H200 con PyTorch; el comportamiento en otras GPU o backends no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-sushi-stq-3bpw/
- Repositorio Sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
