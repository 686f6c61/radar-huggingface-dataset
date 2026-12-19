# tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC

## Resumen

QuiltNet-B-32-ZeroShot-NCT-CRC es un modelo de clasificación multiclase de imagenes histopatologicas publicado por tysirai, derivado de QuiltNet-B-32 (un CLIP ViT-B/32 entrenado sobre el dataset Quilt-1M de un millon de pares imagen-texto de histopatologia, presentado en NeurIPS 2023 Datasets and Benchmarks). El modelo implementa un clasificador zero-shot para el protocolo histo/crc@v1 sobre el dataset NCT-CRC-HE, evaluando cada parche de imagen contra embeddings de texto precalculados para nueve clases (adipose, background, debris, lymphocytes, mucus, smooth muscle, normal colon mucosa, cancer-associated stroma y colorectal adenocarcinoma epithelium).

La relevancia practica reside en que el modelo no fue entrenado con los datos del protocolo de evaluacion, por lo que sirve como referencia zero-shot reproducible para clasificacion de tejido colorrectal. Los pesos publicados contienen unicamente el codificador de imagen, los embeddings de texto de las clases y la escala de logits; el codificador de texto no es necesario para la inferencia, lo que reduce el coste de despliegue.

El repositorio ocupa 0,4 GB y declara 87.853.824 parametros. La licencia de los pesos es MIT y la del codigo Apache-2.0, si bien la model card original de los autores restringe el uso a investigacion y excluye explicitamente el diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (codificador de imagen ViT-B/32 + embeddings de texto precalculados) |
| Parametros totales | 87.853.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes; prompts en ingles) |
| Licencia | MIT (pesos); Apache-2.0 (codigo); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura CLIP ViT-B/32, con un codificador visual de tipo Vision Transformer con parches de 32x32 y un codificador de texto que, en la version publicada por tysirai, se sustituye por embeddings de texto precalculados por clase. La entrada se redimensiona con interpolacion bicubica y se recorta centralmente a 224x224, normalizandose con la media y la desviacion tipica de CLIP, tal como aplica el procesador original.

El entrenamiento se realizo sobre la particion de entrenamiento de Quilt-1M (Ikezogwo et al., NeurIPS 2023, arXiv:2306.11207), un corpus de un millon de pares imagen-texto de histopatologia. Para la clasificacion zero-shot se emplean las cuatro plantillas de prompt del articulo (Tabla 10): "a histopathology slide showing {c}", "histopathology image of {c}", "pathology tissue showing {c}" y "presence of {c} tissue on image", promediando los embeddings de las cuatro plantillas por clase, siguiendo el clasificador zero-shot de CLIP_benchmark usado por los autores. La fidelidad respecto al modelo original (transformers CLIPModel, wisdomik/QuiltNet-B-32 en el commit 8ce77289) es de 1,5e-06 en probabilidades sobre el conjunto de fidelidad.

## Capacidades

- Clasificacion multiclase zero-shot de parches histopatologicos en nueve clases de tejido colorrectal.
- Salida de logits (Tensor B x C), probabilidades opcionales (Tensor B x C) y etiqueta predicha opcional (Tensor B, int64).
- Inferencia sin codificador de texto: los embeddings de clase estan precalculados y almacenados en los pesos.
- Evaluacion reproducible del protocolo histo/crc@v1 sobre NCT-CRC-HE.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision generativa ni capacidades de audio.
- Soporte multilingue no disponible; las plantillas de prompt estan en ingles.

## Casos de uso

- Evaluacion comparativa de metodos zero-shot en histopatologia: el modelo sirve como linea base reproducible para medir la calidad de clasificadores de tejido colorrectal sin reentrenamiento, gracias a la fidelidad documentada de 1,5e-06 frente al modelo original.
- Clasificacion rapida de parches en pipelines de investigacion: al requerir solo el codificador de imagen, se puede integrar en flujos de preprocesado de biopsias digitalizadas para etiquetar tejido en nueve categorias con un coste de inferencia reducido.
- Seleccion y curacion de datasets: etiquetar automaticamente parches de Whole Slide Images para construir conjuntos de entrenamiento o validar anotaciones existentes en estudios de patologia computacional.
- Prototipado de sistemas de triaje de tejido: generar probabilidades por clase que permitan priorizar revisiones en entornos de investigacion, siempre con supervision humana y sin uso diagnostico.
- Analisis de sensibilidad a plantillas de prompt: comparar el efecto de las cuatro plantillas del articulo sobre el rendimiento de clasificacion en un conjunto de validacion propio.
- Docencia y formacion en patologia computacional: ilustrar el funcionamiento de clasificadores zero-shot basados en CLIP sobre datos histopatologicos con un modelo ligero de 0,4 GB.
- Integracion en cuadernos de investigacion: la API `tysirai.load("hf://tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC@v1")` permite invocar el modelo con una lista de imagenes y obtener logits, probabilidades y etiquetas en una sola llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad numerica frente al modelo original (atol 0,001 para logits y 0,0001 para probabilidades sobre el conjunto de fidelidad), no metricas de exactitud o F1 sobre NCT-CRC-HE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,85 millones de parametros y pesos en safetensors de 0,4 GB, la huella en memoria es inferior a 1 GB en precision completa.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no se documentan requisitos especificos de A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la libreria `tysirai` con la llamada `tysirai.load("hf://tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC@v1")`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuiltNet-B-32-ZeroShot-NCT-CRC | 87.853.824 | no disponible | Clasificacion zero-shot histopatologia (9 clases) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (tysirai) |
| QuiltNet-B-32 (wisdomik) | no disponible | no disponible | CLIP imagen-texto histopatologia | no disponible | Hugging Face (wisdomik) |
| CLIP ViT-B/32 original (OpenAI) | no disponible | no disponible | CLIP imagen-texto generalista | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. QuiltNet-B-32-ZeroShot-NCT-CRC es una adaptacion de QuiltNet-B-32 con embeddings de clase precalculados y sin codificador de texto, orientada especificamente al protocolo histo/crc@v1.

## Limitaciones y advertencias

- La model card de los autores originales indica que el modelo es solo para investigacion y que cualquier uso desplegado queda fuera de alcance; no debe usarse para diagnostico.
- Riesgo de alucinacion y errores de clasificacion: al ser zero-shot y no haberse entrenado con los datos del protocolo, la precision en clases poco representadas (por ejemplo, background, anadida por tysirai y ausente en el conjunto original de nombres de clase) puede ser limitada.
- La clase background no forma parte de los nombres de clase de los autores (eval/en_classnames.json, commit 0ca843fb); su inclusion es una decision del publicador y puede introducir sesgo en las predicciones.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto o idioma: el modelo no procesa texto libre; las plantillas de prompt estan fijadas en ingles y cualquier cambio de idioma o formulacion requiere recalcular embeddings, lo que no es posible sin el codificador de texto.
- Restricciones de licencia: pesos MIT y codigo Apache-2.0, pero la licencia de los datos de entrenamiento figura como unknown, lo que puede afectar a usos comerciales derivados.
- Caveat para produccion: el modelo no incluye el codificador de texto, por lo que no admite clasificacion con prompts arbitrarios en tiempo de inferencia; solo las nueve clases precalculadas.
- La fecha de creacion del repositorio (2026-12-19) y el hecho de tener 0 descargas y 0 likes sugieren que se trata de una publicacion reciente sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC
- Paper Quilt-1M (arXiv:2306.11207): https://arxiv.org/abs/2306.11207
- Codigo original de Quilt-1M: https://github.com/wisdomikezogwo/quilt1m
- Pesos originales de QuiltNet-B-32: https://huggingface.co/wisdomik/QuiltNet-B-32/resolve/8ce77289ce35a90b2f1db1137dfa4bc2df175e33/pytorch_model.bin
