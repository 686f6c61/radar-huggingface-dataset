# tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC

## Resumen

QuiltNet-B-32-ZeroShot-NCT-CRC es un modelo de clasificación multiclase de imagenes histopatologicas publicado por el usuario tysirai en formato del ecosistema TysirAI. Reproduce el comportamiento de QuiltNet-B-32, un CLIP ViT-B/32 preentrenado sobre el conjunto Quilt-1M (un millon de pares imagen-texto de patologia) segun el articulo de Ikezogwo et al. (NeurIPS 2023, arXiv:2306.11207), y lo aplica como clasificador zero-shot a los nueve tejidos de NCT-CRC-HE.

La relevancia practica esta en que empaqueta el codificador de imagen, las embeddings de texto de las clases y la escala de logits en un unico artefacto de inferencia: no hace falta cargar el codificador de texto para puntuar, y las probabilidades coinciden con el modelo original (CLIPModel de transformers, wisdomik/QuiltNet-B-32) dentro de 1.5e-06 sobre el conjunto de fidelidad. El modelo declara una interfaz de entrada `images` y salidas `cls:logits`, `cls:probs` y `cls:label`.

El artefacto ocupa 0.4 GB en el repositorio y se publico el 19 de diciembre de 2026 (version v2). La version v2 no contiene una copia de los pesos: en la primera carga descarga el fichero original de Hugging Face y genera el mismo `model.safetensors`, con `head.safetensors` para los tensores que no existen en el fichero original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (torchvision/CLIP benchmark), codificador de imagen con incrustaciones de texto precalculadas por clase |
| Parametros totales | no disponible (pesos almacenados: codificador de imagen, embeddings de texto y escala de logits; repo de 0.4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen redimensionada con bicubico y recorte central a 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los prompts son en ingles) |
| Licencia | MIT en pesos; Apache-2.0 en codigo; datos de entrenamiento: desconocido |
| Formato de pesos | safetensors (`model.safetensors` y `head.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP con voxel ViT-B/32: un codificador de imagen transformer de 32x32 parches y un codificador de texto. En este empaquetado, el codificador de texto no se incluye; en su lugar se guardan las embeddings de texto de cada una de las nueve clases, obtenidas promediando cuatro plantillas de prompt del articulo (Tabla 10): "a histopathology slide showing {c}", "histopathology image of {c}", "pathology tissue showing {c}" y "presence of {c} tissue on image". Las clases son adipose, background, debris, lymphocytes, mucus, smooth muscle, normal colon mucosa, cancer-associated stroma y colorectal adenocarcinoma epithelium, tomadas de `eval/en_classnames.json` de los autores salvo `background`, anadida por el publicador.

El preentrenamiento usa Quilt-1M (conjunto de entrenamiento), un millon de pares imagen-texto de histopatologia presentados por Ikezogwo et al. El modelo no se ha entrenado con los datos del protocolo histo/crc@v1: la evaluacion es zero-shot. La escala de logits se conserva del original. El preprocesado es el del procesador CLIP: redimensionado bicubico y recorte central a 224x224, normalizado con la media y desviacion tipica de CLIP. La fidelity table declara tolerancias de atol 0.001 sobre `cls:logits` y 0.0001 sobre `cls:probs`.

## Capacidades

- Clasificacion multiclase zero-shot de parches de histopatologia en las nueve clases de NCT-CRC-HE.
- Salida de logits brutos (`cls:logits`) y probabilidades (`cls:probs`) por muestra del lote; etiqueta opcional (`cls:label`).
- Inferencia sobre lotes de imagenes (`images`, tipo `image`) con la API `tysirai.load("hf://...@v2")`.
- No incluye codificador de texto en el artefacto: no genera texto ni procesa prompts en tiempo de inferencia.
- No dispone de tool calling, modo agente, capacidades multimodales adicionales ni modo de razonamiento.
- Clasificacion restringida al dominio de tejido colorectal (NCT-CRC-HE); no se documenta generalizacion a otras tareas histopatologicas.
- No se reportan capacidades multilingues; los prompts estan en ingles.

## Casos de uso

- Clasificacion automatica de parches en pipelines de investigacion sobre NCT-CRC-HE: el modelo asigna una de las nueve clases a cada parche con probabilidades calibradas frente al original, util para reproducir experimentos zero-shot sin cargar el visor de texto.
- Punto de referencia (baseline) en estudios de vision patologica: sirve como linaje CLIP ViT-B/32 entrenado en Quilt-1M para comparar contra modelos afinados en la tarea.
- Etiquetado asistido de nuevos parches con `cls:probs`: las probabilidades permiten filtrar por umbral y enviar solo los casos dudosos a revision humana.
- Integracion en notebooks y entornos TysirAI: la API a tres lineas (carga, llamada, lectura de `cls:logits`/`cls:probs`/`cls:label`) simplifica prototipado rapido de clasificadores zero-shot.
- Analisis de confusiones entre tejidos: los logits por clase permiten construir matrices de confusion y detectar clases sistematicamente confundidas (por ejemplo, stroma frente a mucosa).
- Validacion de fidelidad de reconstrucciones de modelos abiertos: la tabla de fidelidad (atol 0.001 en logits) hace el modelo Idoneo para verificar que un formato nuevo reproduce al original antes de desplegarlo.
- Demostraciones academicas de zero-shot con prompts promediados: permite estudiar el efecto de plantillas de texto sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos son las tolerancias de fidelidad frente al modelo original:

| Salida | atol | rtol |
|---|---|---|
| `cls:logits` | 0.001 | 0 |
| `cls:probs` | 0.0001 | 0 |

Sobre el conjunto de fidelidad se reporta una coincidencia de probabilidades dentro de 1.5e-06 respecto a wisdomik/QuiltNet-B-32 (transformers CLIPModel, commit 8ce77289) con su codificador de texto.

## Requisitos de hardware

- Los pesos almacenados ocupan 0.4 GB (0.4 GB de repositorio), compatible con GPU consumer basicas; no se indica VRAM exacta. No inferir VRAM a partir del recuento de parametros, que no esta verificado.
- Al ser un ViT-B/32 a 224x224, el coste de inferencia es bajo y por lotes; no se han publicado medidas de latencia ni throughput.
- Opciones de despliegue: libreria `tysirai` (requiere una release posterior a v0.1.6 para cargar v2; versiones anteriores cargan v1).
- No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI, ni conversion a GGUF.

## Comparativa con modelos similares

| Modelo | Arquitectura | Datos | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC v2 | CLIP ViT-B/32 empaquetado (imagen + embeddings de texto) | Quilt-1M; zero-shot en NCT-CRC-HE | Imagen 224x224 | MIT (pesos) | Hugging Face, via TysirAI |
| wisdomik/QuiltNet-B-32 | CLIP ViT-B/32 completo | Quilt-1M | Imagen 224x224 + texto | no disponible en la informacion | Hugging Face, request original |
| CLIP ViT-B/32 (torchvision/OpenAI) | CLIP ViT-B/32 | WIT (400M pares) | Imagen 224x224 + texto | MIT (codigo) | Ampliamente disponible |
| Modelos supervizados de clasificacion NCT-CRC-HE | CNN/transformer de vision | NCT-CRC-HE (tarea especifica) | Variable | no disponible | No disponible en esta informacion |

La diferencia clave con el QuiltNet original es que este empaquetado elimina el codificador de texto, reduce el artefacto a 0.4 GB y ofrece salidas de clasificacion directas (`cls:logits`, `cls:probs`, `cls:label`) manteniendo fidelidad numerica.

## Limitaciones y advertencias

- Uso solo para investigacion: la model card de los autores del original afirma que el modelo es para investigacion y que cualquier uso desplegado esta fuera de alcance. No apto para diagnostico.
- Riesgo de alucinacion/clasificacion errónea: al ser zero-shot sobre parches histopatologicos, puede asignar clases incorrectas con alta confianza; no hay calibracion reportada para uso clinico.
- Dominio restringido: la salida corresponde exclusivamente a las nueve clases de NCT-CRC-HE; entradas fuera de ese dominio no estan cubiertas.
- Sesgos: no se documenta analisis de sesgos por centro, tincion, escaner o poblacion.
- Idioma: los prompts de clase estan en ingles; no se documenta soporte multilingue.
- Licencia: pesos bajo MIT y codigo bajo Apache-2.0, pero la licencia del conjunto de entrenamiento (Quilt-1M) figura como "unknown", lo que puede afectar a usos comerciales.
- Dependencia del release: v2 requiere una version de TysirAI posterior a v0.1.6; la primera carga necesita descargar el fichero original desde Hugging Face, por lo que no es completamente offline en el primer uso.
- La clased `background` fue anadida por el publicador ausente en `en_classnames.json` de los autores, divergencia menor frente al protocolo original.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC
- Articulo: https://arxiv.org/abs/2306.11207 (Ikezogwo et al., Quilt-1M: One million image-text pairs for histopathology, NeurIPS 2023 Datasets and Benchmarks)
- Codigo original: https://github.com/wisdomikezogwo/quilt1m
- Pesos originales: https://huggingface.co/wisdomik/QuiltNet-B-32 (fichero pytorch_model.bin, commit 8ce77289ce35a90b2f1db1137dfa4bc2df175e33)
- Dataset: Quilt-1M (referenciado en la model card, sin URL directa en la informacion proporcionada)
