# OhRats/Muse-Glimmer-1.5-30B-Water

## Resumen

OhRats/Muse-Glimmer-1.5-30B-Water es un conjunto de cuantizaciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicadas por OhRats el 21 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de packs de pesos comprimidos mediante la herramienta Water (aplicación propia del autor, disponible para GPUs NVIDIA y Apple silicon), que reducen el modelo original de 30.000 millones de parametros a ficheros de entre 8,1 y 15,5 GB segun el nivel de cuantizacion elegido.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 30B (pipeline image-text-to-text) en hardware de consumo: el pack `2.2b` cabe en GPUs de 10-12 GB o en Macs de 16 GB, el `3.0b` en GPUs y Macs de 16 GB, y los packs `4.0b` y `4.5b` en GPUs de 16-24 GB. El autor publica metricas de fidelidad frente al modelo original (Top-1 y KL) medidas sobre 2.046 tokens de WikiText-2, lo que permite elegir el compromiso tamano/calidad con datos concretos.

El modelo esta publicado bajo licencia Apache-2.0, con el repo en formato nativo de la libreria Water (no safetensors ni GGUF) y un tamano total de repositorio de 190,6 GB, que incluye los seis packs de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; no se detalla en la informacion proporcionada) |
| Parametros totales | 30.000 millones (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los ejemplos de ejecucion usan `--context 32768`) |
| Tipos de cuantizacion | Water: seis packs (`2.2b`, `2.5b`, `3.0b`, `3.6b`, `4.0b`, `4.5b`), con embeddings cuantizados a 4 bits en todos ellos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Water (libreria `water`); tamano del repo: 190,6 GB |

Tabla de cuantizaciones publicada por el autor (medidas sobre 2.046 tokens de WikiText-2):

| Quant | Tamano | Top-1 | KL |
|---|---:|---:|---:|
| `2.2b` | 8,1 GB | 74,2 % | 0,450 |
| `2.5b` | 9,0 GB | 83,5 % | 0,177 |
| `3.0b` | 10,7 GB | 89,0 % | 0,080 |
| `3.6b` | 12,4 GB | 92,6 % | 0,044 |
| `4.0b` | 14,1 GB | 93,7 % | 0,025 |
| `4.5b` | 15,5 GB | 94,7 % | 0,020 |

Top-1 indica la frecuencia con la que el pack y el modelo original predicen el mismo siguiente token; KL es la distancia entre sus distribuciones (menor es mejor).

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento. El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, de 30.000 millones de parametros y pipeline image-text-to-text, pero la informacion proporcionada no detalla su arquitectura interna (transformer, MoE, hibrida), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

En cuanto al proceso de cuantizacion, el autor indica que los seis packs usan realimentacion de error a nivel de pares (pair-level error feedback) a partir de activaciones sinteticas, y que los embeddings de tokens se empaquetan a 4 bits en todos los casos. Water carga automaticamente el `generation_config.json` de cada quant con valores por defecto de `temperature=1.0`, `top_p=0.95` y `top_k=64`; en el pack `2.2b` se anade `repetition_penalty=1.05` para evitar bucles de razonamiento, y se desaconseja la decodificacion voraz (`temperature=0`) en cualquier quant por debajo de `2.5b`.

## Capacidades

- Generacion de texto y procesamiento conjunto de imagen y texto (pipeline image-text-to-text heredado del modelo base).
- Razonamiento de varios pasos: el autor menciona explicitamente la existencia de "bucles de razonamiento" en los quants pequenos, lo que implica modo de razonamiento en el modelo base.
- Capacidades concretas del modelo base (codigo, matematicas, tool calling, agentes, multilingue) no estan documentadas en la informacion disponible.
- Seis niveles de cuantizacion que permiten ajustar el compromiso entre fidelidad (Top-1 de 74,2 % a 94,7 % frente al original) y huella de memoria (8,1 a 15,5 GB).

## Casos de uso

- Despliegue multimodal en portatil con GPU de consumo: con el pack `2.2b` (8,1 GB) o `2.5b` (9,0 GB) se puede ejecutar un modelo de 30B de image-text-to-text en una GPU de 10-12 GB o en un Mac de 16 GB, escenario inviable con los pesos originales.
- Inferencia local en Mac de 16 GB con contexto de 32K: los ejemplos del autor (`--context 32768` con los packs `2.2b` y `2.5b`) indican que estos niveles permiten ventanas largas en Apple silicon con 16 GB de memoria unificada.
- Servicio de vision-lenguaje en servidor con GPU de 16-24 GB: los packs `4.0b` (14,1 GB) y `4.5b` (15,5 GB) mantienen un Top-1 del 93,7 % y 94,7 % frente al modelo original y KL de 0,025 y 0,020, adecuados cuando la fidelidad es prioritaria y el presupuesto de VRAM permite hasta 24 GB.
- Evaluacion comparativa de cuantizaciones: los datos de Top-1 y KL sobre WikiText-2 permiten a un equipo de investigacion medir empiricamente el impacto de la cuantizacion en una tarea concreta antes de fijar un pack para produccion.
- Prototipado de pipelines imagen-texto en estaciones de trabajo sin GPUs de datacenter: al reducir el requisito minimo a 8-10 GB, se puede desarrollar y depurar el pipeline localmente y luego escalar al pack `4.5b` en hardware mayor.
- Generacion de texto con razonamiento en entornos con memoria restringida: el pack `2.2b`, con `repetition_penalty=1.05` y sampling no voraz, esta pensado por el autor para evitar bucles de razonamiento en entornos de poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos datos cuantitativos son las metricas de fidelidad de la cuantizacion frente al modelo original, ya recogidas en la tabla de especificaciones (Top-1 y KL sobre 2.046 tokens de WikiText-2).

## Requisitos de hardware

- VRAM segun pack (datos del autor):
  - `2.2b` (8,1 GB): GPUs de 10-12 GB, u 8 GB con `--cpu-embed`; Macs de 16 GB.
  - `2.5b` (9,0 GB): GPU de 12 GB o Mac de 16 GB con margen para contexto largo.
  - `3.0b` (10,7 GB): GPU de 16 GB o Mac de 16 GB.
  - `3.6b` (12,4 GB): no se indica requisito minimo explicito; por tamano encaja en GPUs de 16 GB.
  - `4.0b` (14,1 GB) y `4.5b` (15,5 GB): GPUs de 16-24 GB.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Compatibilidad con GPU de consumo: si, el pack `2.2b` cabe en GPUs de 10-12 GB (y de 8 GB con `--cpu-embed`); el `3.0b` en GPUs de 16 GB.
- Opciones de despliegue: Water, la herramienta del autor, con soporte para NVIDIA y Apple silicon; instalacion via `curl -fsSL https://water.ohrats.party/install.sh | sh`, arranque con `water start muse-glimmer-1.5-30b:4.0b`, y parametro `--context 32768` para contexto largo. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria ni datos para confrontarlos.

## Limitaciones y advertencias

- Los packs de cuantizacion degradan la fidelidad respecto al modelo original: el `2.2b` coincide solo en el 74,2 % de los siguientes tokens (KL 0,450), mientras que el `4.5b` alcanza el 94,7 % (KL 0,020). Los quants pequenos no son equivalentes al modelo base.
- En quants por debajo de `2.5b` (especialmente `2.2b`) se desaconseja la decodificacion voraz (`temperature=0`) y se configura `repetition_penalty=1.05` para evitar bucles de razonamiento.
- Las metricas de fidelidad se midieron solo sobre 2.046 tokens de WikiText-2, una muestra pequena y de un unico dominio; no hay garantia de que la degradacion sea la misma en tareas multimodales o de razonamiento.
- El formato Water no es safetensors ni GGUF: requiere la herramienta Water del autor, disponible solo para NVIDIA y Apple silicon. Si se instalo antes del 26 de diciembre de 2026, hay que ejecutar `water update`.
- El repositorio ocupa 190,6 GB, por lo que descargar todos los packs exige un almacenamiento considerable; conviene bajar solo el pack necesario.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni parametros activos o contexto maximo del modelo base; estos aspectos quedan sin evaluar en esta ficha.
- La licencia es Apache-2.0, por lo que no se indican restricciones de uso comercial, pero conviene verificar tambien la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, no detallada aqui.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor es un perfil individual (OhRats): no hay evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OhRats/Muse-Glimmer-1.5-30B-Water
- Herramienta Water (repositorio): https://github.com/OhRats-Technologies/water
- Instalador de Water: https://water.ohrats.party/install.sh
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (sin URL verificada en la informacion disponible)
