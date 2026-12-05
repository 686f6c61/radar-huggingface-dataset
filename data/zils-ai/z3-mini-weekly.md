# zils-ai/z3-mini-weekly

## Resumen

z3-mini-weekly es un modelo de extracción de características (feature-extraction) publicado por zils-ai, con 4.539.265.536 parámetros en formato safetensors y un repositorio de 9,1 GB. No se trata de un modelo entrenado desde cero, sino de un *model soup*: una media aritmética simple de los pesos de dos modelos "ingrediente" entrenados y publicados por mineros de la red zils. La versión documentada corresponde a la semana 2026-w49 (ronda d3-mini-2026-11-30) y se publica como etiqueta dentro del repositorio `zils-ai/z3-mini-weekly`, donde `main` apunta siempre a la última semana.

El modelo se enmarca en una arquitectura de tipo qwen3_5 (según los tags de la model card) y se distribuye como base de minería: los mineros entrenan a partir de él, pero no es una release de producto de z3-mini. La model card es explícita al respecto: el entrenamiento y el servicio a clientes permanecen sobre el modelo publicado oficialmente, no sobre este soup semanal. Su función es servir de punto de partida reproducible para la siguiente ronda de minería.

La relevancia de esta ficha es doble. Por un lado, documenta un patrón poco habitual en Hugging Face: modelos cuyo ciclo de vida está gobernado por un validador que selecciona el soup ganador sobre un conjunto sellado privado. Por otro, permite evaluar el modelo con criterios técnicos concretos (hash del soup, temperatura ajustada, hashes de los ingredientes) antes de integrarlo en cualquier flujo de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tags de la model card; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura mediante el tag `qwen3_5` y declara el pipeline como `feature-extraction`, con `custom_code` en la librería transformers, lo que implica que la carga requiere código remoto del repositorio. No se detalla el número de capas, dimensión oculta, cabezas de atención ni el tipo exacto de transformer. Tampoco se especifica si emplea atención lineal, decodificación especulativa u otra innovación de inferencia.

El entrenamiento no sigue el esquema habitual de preentrenamiento más ajuste: es un *merge* por media simple de pesos de dos cuerpos publicados por mineros, `malkolm777/zils-mini-m24-teacher-mlp` (commit `6d12f2c`) y `joamCriff123/zils-mini-m1124a` (commit `aae5f87`). El validador seleccionó esta combinación sobre un conjunto sellado privado y ajustó una temperatura de 1,1220184543019638, registrada en los metadatos. El soup resultante tiene hash `8b4228b7906f59afe851c607740f386f335f3f2ebd1a902fc387fafd21771335`, verificable mediante la herramienta `zils-miner weekly-base --pool d3-mini`. Cada ingrediente conserva su licencia permisiva (Apache-2.0, MIT o BSD), requisito del validador. No se documentan número de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Extracción de características (feature-extraction): es el pipeline declarado en la model card y el uso previsto del modelo.
- Base de minería: sirve como punto de partida para que los mineros entrenen la siguiente ronda del pool d3-mini.
- Reproducibilidad verificable: el hash del soup y la temperatura permiten comprobar que la descarga coincide con lo validado.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documenta soporte de function calling.

## Casos de uso

- Minería semanal reproducible: un minero descarga la base con `zils-miner weekly-base --pool d3-mini --week 2026-w49`, verifica el hash del soup y entrena su candidato para la siguiente ronda. Es el caso de uso central y el único documentado de forma explícita.
- Auditoría de merges: un investigador puede reconstruir la media de los dos ingredientes a partir de sus commits y comparar el resultado con el hash publicado, lo que permite auditar el proceso de selección del validador.
- Extracción de embeddings para pipelines internos: al declararse como feature-extraction, puede emplearse para obtener representaciones vectoriales, siempre que se valide empíricamente su calidad en la tarea concreta, ya que no hay benchmarks publicados.
- Punto de partida para ajuste fino supervisado: al ser un peso medio de dos modelos ya entrenados, puede servir como inicialización en experimentos de fine-tuning con datos propios.
- Estudio de dinámica de model soups: la temperatura ajustada (1,122) y la composición de solo dos ingredientes ofrecen un caso concreto para analizar cómo afecta el número de ingredientes y la temperatura a la calidad del merge.
- Verificación de integridad en CI: el hash del soup puede integrarse como comprobación automática en un pipeline que descargue el modelo, detectando repositorios manipulados o descargas corruptas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 9,1 GB solo para pesos (4.539 millones de parámetros × 2 bytes), más overhead de activaciones y del código personalizado.
- VRAM estimada en fp32: aproximadamente 18,2 GB para pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,5 GB para pesos; en 4 bits, aproximadamente 2,3 GB. Estas cifras son estimaciones a partir del número de parámetros, no valores publicados por el autor.
- GPU recomendadas: A100 40 GB u H100 para fp16 con margen amplio; RTX 4090 (24 GB) para fp16; RTX 3090 (24 GB) para fp16; GPUs de 8-12 GB solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 en fp16, y en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; no se confirman integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de variantes GGUF hace improbable el uso directo en llama.cpp u Ollama sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (soups semanales de pools de minería) ni de benchmarks que permitan una comparación cuantitativa con alternativas. Los dos ingredientes del merge son los únicos modelos relacionados identificables:

| Modelo | Relacion | Parametros | Contexto | Licencia |
|---|---|---|---|---|
| z3-mini-weekly (2026-w49) | Soup semanal | 4.539.265.536 | no disponible | Apache-2.0 |
| malkolm777/zils-mini-m24-teacher-mlp | Ingrediente | no disponible | no disponible | permisiva (Apache-2.0, MIT o BSD) |
| joamCriff123/zils-mini-m1124a | Ingrediente | no disponible | no disponible | permisiva (Apache-2.0, MIT o BSD) |

## Limitaciones y advertencias

- No es una release de producto: la model card indica explícitamente que el entrenamiento y el servicio a clientes permanecen sobre el modelo publicado oficialmente; usar este soup en producción de cara al cliente contradice la intención del autor.
- Ciclo de vida efímero: cada semana se publica una etiqueta nueva y `main` se mueve; fijar un commit o una etiqueta concreta es imprescindible para la reproducibilidad.
- Requiere `custom_code` y `trust_remote_code=True`: ejecutar código remoto del repositorio introduce un riesgo de seguridad que debe evaluarse antes de cargar el modelo.
- Sin benchmarks ni evaluación pública de calidad: no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, por lo que su rendimiento real es desconocido.
- Idiomas no documentados: no se puede asumir soporte multilingüe ni un idioma principal concreto.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar tareas de contexto largo.
- Riesgo de alucinación: no evaluado; al ser un modelo de feature-extraction, la generación de texto no es su uso previsto.
- Licencia Apache-2.0 en el soup, pero cada ingrediente mantiene su propia licencia permisiva; conviene revisar ambos repositorios antes de un uso comercial.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/zils-ai/z3-mini-weekly
- Ingrediente 1: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp/tree/6d12f2c7adfd868707000c650dca22b723613d91
- Ingrediente 2: https://huggingface.co/joamCriff123/zils-mini-m1124a/tree/aae5f87d7686546495f7fef09a8046bba2bab83f
- Herramienta de descarga semanal: comando `zils-miner weekly-base --pool d3-mini` (sin URL pública documentada)
