# Tlint101/MolBakery-76M-kinome

## Resumen

MolBakery-76M-kinome es un checkpoint afinado de Tlint101/MolBakery-76M-base, un transformer causal decoder-only de 76,82 millones de parametros especializado en quimioinformatica y descubrimiento de farmacos. Lo desarrolla el autor Tlint101 y esta orientado a la generacion de moleculas con actividad quinasa mediante tres operaciones: generacion de novo (`bake()`), decoracion de scaffolds (`decorate()`) y enlazado de fragmentos (`assemble()`).

El modelo se ha afinado durante 2 epocas sobre el dataset Kinome (aproximadamente 30,1 millones de tokens de entrenamiento) con un tokenizador BPE SAFE de 1.212 tokens. Frente al modelo base, mejora de forma marcada la similitud quimica con el espacio de inhibidores de quinasas: la similitud Tanimoto media al vecino mas cercano en el conjunto de test Kinome pasa de 0,255 a 0,467, y la proporcion de moleculas novedosas tipo quinasa (NN >= 0,40) sube del 0,06 % al 46,36 %.

Es relevante porque demuestra que un modelo de apenas 76 millones de parametros, con formato de pesos portable y compatible con MLX y PyTorch, puede alcanzar tasas de redescubrimiento exacto del 1,30 % sobre ChEMBL 37 en un espacio quimico restringido, lo que lo hace viable en equipos de investigacion pequenos sin infraestructura de GPU de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (6 capas / 1024 dimension / 16 cabezas / contexto 256) |
| Parametros totales | 76,82 M (75,58 M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | El checkpoint se distribuye en float32; el ejemplo de carga usa bfloat16; no se documentan cuantizaciones adicionales |
| Idiomas soportados | no disponibles (el modelo opera sobre secuencias SAFE, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en float32 (`MolBakery-76M-kinome.safetensors`), con metadatos de arquitectura embebidos de 5 claves; tokenizador en `tokens.json` |
| Tokenizador | BPE SAFE, `vocab_size = 1.212`, identico al modelo base |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 6 capas, dimension de modelo 1024 y 16 cabezas de atencion, con una ventana de contexto de 256 tokens. Opera sobre representaciones SAFE (Sequential Attachment-based Fragment Embedding) tokenizadas con BPE y un vocabulario de 1.212 tokens, compartido con el modelo base. Los pesos se almacenan como `3 + 12*L` tensores planos en float32, con una cabecera de metadatos de arquitectura de 5 claves que permite la compatibilidad cruzada total entre los backends MLX y PyTorch.

El afinado parte de Tlint101/MolBakery-76M-base y utiliza el dataset Kinome, con aproximadamente 30,1 millones de tokens de entrenamiento, durante 2 epocas. La configuracion indicada es `batch_size = 32`, `lr = 3e-5`, `weight_decay = 0.1` y `lr_warmup = 100`. La model card no documenta el uso de RLHF ni DPO, ni tecnicas de decodificacion especulativa o atencion lineal. Los resultados de evaluacion (conjunto hold-out Kinome y ChEMBL 37, con n = 5.000 muestras) indican una adaptacion clara al espacio quimico de inhibidores de quinasas respecto al checkpoint base.

## Capacidades

- Generacion de moleculas de novo en espacio quimico dirigido a quinasas mediante `bake()`.
- Decoracion de scaffolds mediante comodines (`decorate()`), por ejemplo sobre `c1ccc(C(=O)N*)cc1`.
- Enlazado de fragmentos con generacion de linker (`assemble()`) con control de atomos minimos y maximos del linker (3 a 8 en el ejemplo).
- Aplicacion posterior de reglas estructurales y de propiedades sin eliminar filas: filtros PAINS, Ro5, Veber, BRENK, Bredt y NIBR.
- Control de diversidad y novedad mediante parametros de temperatura (por ejemplo `temp = 0.7` o `temp = 1.0`).
- Compatible con el mismo tokenizador SAFE que el modelo base, lo que permite reutilizar infraestructura de tokenizacion existente.
- Formatos de pesos compatibles con backends MLX (Apple Silicon / CUDA en Linux) y PyTorch (CUDA, MPS, CPU).
- No dispone de capacidades de vision, audio, tool calling, agentes ni generacion de lenguaje natural documentadas.

## Casos de uso

- Generacion de librerias combinatorias de inhibidores de quinasas: `bake()` con `n_mols` elevado y `batch_size = 128` produce librerias masivas para hacer cribado virtual, ajustando la temperatura para equilibrar novedad y semejanza con el espacio de entrenamiento.
- Optimizacion de cabezas de serie mediante decoracion de scaffolds: `decorate()` con comodines en posiciones de interes permite explorar derivados sobre un nucleo conocido mientras se respetan los filtros Ro5 y Veber.
- Enlazado de fragmentos para expansion de hit a lead: `assemble()` con `min_linker_atoms` y `max_linker_atoms` acotados genera linkers quimicamente plausibles entre dos fragmentos identificados por cribado experimental.
- Generacion de compuestos novedosos para patentabilidad: con `temp = 1.0` y las metricas de novedad, el modelo produce moleculas con similitud NN media de 0,467 frente al test Kinome, utiles para explorar espacio quimico no cubierto.
- Filtrado automatizado de reglas estructurales y de propiedades: la funcion `alert()` con Ro5, Veber, BRENK, Bredt y NIBR permite puntuar lotes de 5.000 moleculas sin descartar filas, manteniendo trazabilidad en pipelines de seleccion.
- Infraestructura offline en entornos de investigacion: la carga local de `safetensors` y `tokens.json` permite ejecutar en servidores sin acceso a Internet o con politicas estrictas de reproducibilidad.
- Prototipado en Apple Silicon: gracias al backend MLX, los 76,82 M de parametros se ejecutan en portatiles para iterar rapidamente sobre parametros de muestreo.

## Benchmarks y rendimiento

Evaluacion sobre hold-out Kinome y ChEMBL 37 con n = 5.000 muestras:

| Metrica | MolBakery-76M-base | MolBakery-76M-kinome |
|---|---:|---:|
| Similitud NN Tanimoto media al test Kinome no visto (`temp = 1.0`, moleculas novedosas) | 0,255 | 0,467 |
| Moleculas novedosas tipo quinasa (NN >= 0,40, no en entrenamiento, `temp = 1.0`) | 0,06 % | 46,36 % |
| Diversidad interna (`IntDiv1`, `temp = 1.0`) | 0,8615 | 0,8686 |
| Similitud NN Tanimoto media con ChEMBL 37 (`bake`, `temp = 0.7`, filtro PAINS) | 0,353 | 0,662 (0,549 en novedosas) |
| Redescubrimiento exacto en ChEMBL 37 (novedosas, no en entrenamiento) | 0,00 % | 1,30 % (65 / 5.000) |
| Redescubrimiento por conectividad en ChEMBL 37 (novedosas, no en entrenamiento) | 0,00 % | 1,92 % (96 / 5.000) |
| Tasa de paso Ro5 / Veber / BRENK / Bredt / NIBR (`temp = 0.7`) | 99,9 % / 97,0 % / 63,0 % / 99,5 % / 98,7 % | 89,5 % / 93,8 % / 80,8 % / 100,0 % / 98,9 % |

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K, dado que el modelo no esta orientado a tareas de lenguaje natural.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,31 GB en float32 (76,82 M x 4 bytes) y unos 0,15 GB en bfloat16, sin contar activaciones ni buffers del tokenizador. El repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; por ejemplo RTX 3060, RTX 4090, A100 o H100. El cuello de botella real sera el tamano de lote, no la memoria.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: libreria `molbakery` con backend `mlx` (Apple Silicon o CUDA 12 en Linux) o `torch` (CUDA, MPS, CPU en Windows, Linux y macOS). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es de lenguaje natural.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card usa `batch_size = 128` para `bake()` y lotes de 20 para `decorate()` y `assemble()`, pero sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Redescubrimiento ChEMBL 37 (novel) |
|---|---|---|---|---|---|
| MolBakery-76M-kinome | 76,82 M | 256 | Generacion molecular dirigida a quinasas | Apache 2.0 | 1,30 % exacto / 1,92 % por conectividad |
| MolBakery-76M-base | 76,82 M | 256 | Modelo base quimico general y generacion de decoys | Apache 2.0 | 0,00 % / 0,00 % |
| MolBakery-152M-base | no disponible en la informacion suministrada | no disponible | Modelo base de mayor tamano | no disponible | no disponible |
| MolBakery-304M-base | no disponible en la informacion suministrada | no disponible | Modelo base de mayor tamano | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos externos en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- No usar para generacion de decoys con `char()`: al estar afinado hacia el espacio de inhibidores de quinasas, aumentaria el riesgo de falsos decoys en dianas quinasa. La model card indica explicitamente usar el modelo base Tlint101/MolBakery-76M-base para `char()`.
- Las moleculas generadas son hipotesis computacionales y requieren sintesis experimental y validacion biologica.
- El contexto esta limitado a 256 tokens SAFE, insuficiente para moleculas muy grandes o cadenas de razonamiento largas.
- La tasa de paso de la regla Ro5 cae del 99,9 % del modelo base al 89,5 % en el checkpoint afinado, y la de Veber del 97,0 % al 93,8 %; conviene aplicar los filtros post-hoc con `alert()` en pipelines de produccion.
- El modelo esta especializado en quinasas, por lo que su utilidad fuera de ese espacio quimico no esta documentada y previsiblemente sera inferior a la del modelo base.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; el sesgo derivado de los datos de entrenamiento (dataset Kinome) no se ha evaluado.
- Riesgo de alucinacion quimica: no se han publicado cifras de validez estructural especificas; se recomienda filtrar con PAINS y las demas reglas disponibles.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y sin garantias.
- No hay informacion sobre versiones posteriores, mantenimiento ni soporte del autor del modelo; las descargas y los "likes" del repositorio son 0 en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Tlint101/MolBakery-76M-kinome
- Modelo base: https://huggingface.co/Tlint101/MolBakery-76M-base
- MolBakery-152M-base: https://huggingface.co/Tlint101/MolBakery-152M-base
- MolBakery-304M-base: https://huggingface.co/Tlint101/MolBakery-304M-base
- Repositorio GitHub: https://github.com/tlint101/MolBakery
- Espejo en Codeberg: https://codeberg.org/tlint101/MolBakery
- Licencia: https://huggingface.co/Tlint101/MolBakery-76M-kinome/blob/main/LICENSE
