# PineCookie/drama-3-int4-higgs

## Resumen

PineCookie/drama-3-int4-higgs es una reconstruccion cuantizada en precision mixta del modelo Fish Audio Drama 3, un sistema de sintesis de voz (text-to-speech) desarrollado por Fish Audio. El autor, PineCookie, publica esta variante especificamente para su aplicacion Polyvox Studio, con el objetivo de reducir el espacio en disco y el consumo de memoria del checkpoint oficial sin perder calidad de sintesis.

La build combina cuantizacion de 4 bits con el metodo HIGGS en los expertos enrutados (routed experts), atencion completa en INT8 simetrico y atencion lineal configurable en INT4 o INT8. El checkpoint completo ocupa alrededor de 24,2 GB en la variante INT4 (por defecto) y 24,6 GB en la variante INT8, frente a los 47,4 GB del repositorio completo con ambos shards de atencion lineal.

Su relevancia radica en que permite ejecutar un modelo TTS de gran tamano en hardware con memoria de GPU limitada, siempre que se use un runtime compatible con el formato `drama3-mixed` version 2 y consciente de HIGGS. No es un modelo de proposito general: es una pieza de infraestructura de despliegue para un pipeline TTS concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y atencion lineal, segun la model card del build |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Routed experts: HIGGS 4-bit en grupos de 128; atencion completa Q/K/V/O: INT8 simetrico en grupos de 128; atencion lineal: INT4 G32 (por defecto) o INT8 G128; expertos compartidos, gates, embeddings, language head, backbone y decoder de audio en precision original o BF16 |
| Idiomas soportados | no disponible |
| Licencia | fish-audio-community-license (etiquetada como `other`) |
| Formato de pesos | safetensors (16 shards en v2) mas `codec.pth` |

## Arquitectura y entrenamiento

El modelo base es Fish Audio Drama 3, un sistema de sintesis de voz con pipeline `text-to-speech`. La model card de esta build indica que la arquitectura incluye expertos enrutados, expertos compartidos, gates, atencion completa con proyecciones Q/K/V/O, atencion lineal con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`, un decoder de audio y un codec separado en `codec.pth`. No se proporcionan datos sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta build es la cuantizacion HIGGS descrita por Malinovskii et al. en *Pushing the Limits of Large Language Model Quantization*. Cada bloque de 128 pesos de entrada se multiplica por un vector de signos fijo y una matriz de Hadamard ortonormal; el grupo rotado se mapea a una rejilla de 16 niveles con una escala FP16 ajustada, y la misma rotacion se aplica a la activacion de entrada antes de la multiplicacion. Los vectores de signos se almacenan como `quant.hadamard_signs.<K>` en el primer shard de expertos, y la configuracion de rejilla y rotacion reside en `config.json` bajo `quantization_config.experts`.

En la version 2, las 40 proyecciones de atencion completa Q/K/V/O se cuantizan a INT8 simetrico directamente desde el checkpoint BF16 original, mientras que las 90 proyecciones de atencion lineal se ofrecen en dos variantes: INT4 G32 (por defecto) o INT8 G128. El resto de modulos (expertos compartidos, gates, embeddings, language head, backbone y decoder de audio) permanecen en precision original o BF16. El codec se mantiene en `codec.pth`.

## Capacidades

- Sintesis de voz a partir de texto (pipeline `text-to-speech`), con decoder de audio y codec propios.
- Generacion de audio mediante expertos enrutados y atencion lineal, pensada para ejecucion en runtime Polyvox Studio.
- Seleccion de precision de atencion lineal en tiempo de instalacion (INT4 o INT8), con recarga del modelo al cambiar.
- Compatibilidad con el formato `drama3-mixed` version 2; requiere un runtime consciente de HIGGS.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Sintesis de voz en Polyvox Studio: el modelo esta construido especificamente para esta aplicacion, que selecciona la precision de atencion lineal (INT4 o INT8) desde la interfaz de modelos y muestra la precision instalada durante la sintesis. Es el caso de uso principal y el unico documentado por el autor.
- Despliegue en equipos con VRAM limitada: la build reduce el checkpoint de 47,4 GB a unos 24,2 GB en INT4, lo que permite cargar el modelo en GPUs donde el checkpoint oficial no cabria. La atencion lineal en INT4 G32 es la opcion por defecto para maximizar el ahorro.
- Escenarios donde prima la calidad sobre el ahorro de memoria: la variante INT8 G128 ocupa solo unos 419 MiB mas que la INT4 y cuantiza las 90 proyecciones de atencion lineal directamente desde BF16, por lo que es adecuada cuando el equipo dispone de margen de memoria y se quiere minimizar la perdida de fidelidad en esa parte del modelo.
- Instalaciones existentes que quieren anadir la variante INT8: basta con descargar `linear_attention_int8.safetensors` (1.032 MB) sobre una instalacion v2 ya existente, sin volver a bajar los 15 shards compartidos.
- Reproduccion y verificacion local de la cuantizacion: el script `convert_drama3_higgs.py` permite convertir el checkpoint oficial de Drama 3 en los 16 shards v2, con soporte de CUDA y de CPU (`--device cpu`), lo que facilita auditorias de integridad y reconstrucciones reproducibles.
- Integracion en pipelines TTS propios que ya usen Drama 3: el modelo mantiene el codec, el tokenizer y el decoder de audio del modelo base, por lo que un pipeline existente solo necesita un runtime que entienda el formato `drama3-mixed` v2 y la sustitucion en memoria del modulo de atencion lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. La model card indica que la variante INT8 deja menos memoria de dispositivo disponible para expertos en cache que la INT4, y que la conversion local requiere al menos 24 GB de espacio en disco para el directorio de salida v2.
- GPU recomendadas: no disponibles. El script de conversion usa CUDA cuando esta disponible y admite `--device cpu`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Polyvox Studio con soporte de formato `drama3-mixed` version 2 y runtime consciente de HIGGS. La model card advierte explicitamente de que un cargador INT4 generico interpretaria mal los indices de la rejilla de expertos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PineCookie/drama-3-int4-higgs (INT4) | TTS cuantizado | 24,19 GB | HIGGS 4-bit + INT8 + INT4 G32 | fish-audio-community-license | Hugging Face, revision `main` |
| PineCookie/drama-3-int4-higgs (INT8) | TTS cuantizado | 24,63 GB | HIGGS 4-bit + INT8 + INT8 G128 | fish-audio-community-license | Hugging Face, revision `main` |
| fishaudio/drama-3 | TTS original | no disponible | BF16 (checkpoint oficial) | no disponible en la informacion proporcionada | Hugging Face |
| PineCookie/drama-3-int4-higgs v1 | TTS cuantizado | no disponible | INT4 en atencion lineal | fish-audio-community-license | Hugging Face, revision `dedb85dba9318b2353cec15eda1142f8586a4e80` |

## Limitaciones y advertencias

- Requiere un runtime especifico: un cargador INT4 generico interpretaria incorrectamente los indices de la rejilla de expertos HIGGS.
- Compatibilidad de version: hay que usar una build de Polyvox Studio que soporte el formato `drama3-mixed` version 2; las versiones anteriores solo pueden descargar la v1.
- Las revisiones v1 y v2 deben mantenerse en directorios separados.
- La licencia `fish-audio-community-license` es una licencia comunitaria con condiciones propias; no se detallan en la informacion disponible las restricciones para uso comercial, por lo que hay que revisar el archivo `LICENSE` antes de desplegar en produccion.
- El modelo esta orientado exclusivamente a text-to-speech; no se documentan capacidades de razonamiento, codigo, vision ni agentes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, cobertura de idiomas ni latencias en produccion.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- El modelo tiene un uso muy limitado en la comunidad (61 descargas, 0 likes en el momento de la consulta), lo que reduce la probabilidad de encontrar soporte o incidencias resueltas.

## Enlaces

- Hugging Face: https://huggingface.co/PineCookie/drama-3-int4-higgs
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Checkpoint oficial (revision concreta): https://huggingface.co/fishaudio/drama-3/tree/78e5ab79e49aa9a25abe8799eff2c4d73a1c3216
- Polyvox Studio: https://github.com/PineCookie/Polyvox-Studio
- Revision v1: https://huggingface.co/PineCookie/drama-3-int4-higgs/tree/v1
- Revision v2: https://huggingface.co/PineCookie/drama-3-int4-higgs/tree/v2
- Script de conversion: https://huggingface.co/PineCookie/drama-3-int4-higgs/blob/main/convert_drama3_higgs.py
- Paper de HIGGS (Malinovskii et al., *Pushing the Limits of Large Language Model Quantization*): no se proporciona enlace en la informacion disponible
