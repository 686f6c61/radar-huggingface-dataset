# nilz3ro/hotto

## Resumen

`hotto` es un clasificador binario de imagenes creado por nilz3ro que responde a una pregunta concreta: si una foto contiene un perrito caliente real (una salchicha dentro de un pan). El repositorio no contiene un modelo de vision completo, sino una capa lineal de tan solo 2.306 parametros entrenada mediante linear probing sobre los embeddings congelados del encoder de vision SigLIP 2 So400m/patch14-384 de Google. La entrada al clasificador es un vector de 1.152 dimensiones (la salida de attention pooling del encoder) y la salida, dos etiquetas: `0` = `not_hot_dog` y `1` = `hot_dog`.

El modelo se entrena con el dataset Le-Labs/HotDogNotHotDog-Dataset, muy desbalanceado (331 positivos frente a 12.505 negativos en el split de entrenamiento), usando lotes balanceados por clase. El checkpoint publicado corresponde a la semilla 44, epoca 1, seleccionada como mediana de tres semillas por precision balanceada de validacion. El proyecto original esta escrito en Rust con el framework Burn 0.22.1, y se distribuyen los pesos en tres formatos equivalentes: Burn (`head.bpk`), SafeTensors y ONNX.

Su relevancia es acotada pero ilustrativa: es un ejemplo minimo y reproducible de como adaptar un encoder de vision grande y congelado a una tarea de clasificacion muy especifica con un coste de entrenamiento minimo, y de como exportar esa cabeza a ONNX para integrarla en cualquier runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (linear probe) sobre encoder de vision SigLIP 2 So400m/patch14-384 congelado |
| Parametros totales | 2.306 (solo la cabeza clasificadora); el encoder base no se incluye en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: imagen RGB de 384 x 384 px convertida a embedding de 1.152 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos en FP32; el tag `quantized` del modelo base hace referencia a la variante cuantizada de SigLIP 2, no a esta cabeza) |
| Idiomas soportados | No disponible (tarea de clasificacion de imagenes, sin componente textual) |
| Licencia | No disponible |
| Formato de pesos | Burn (`head.bpk`), SafeTensors (`head.safetensors`, layout `torch.nn.Linear(1152, 2)`), ONNX opset 17 (`head.onnx`) y metadatos en `head.json` |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. Primero, la imagen completa se convierte a RGB8, se redimensiona directamente a 384 x 384 con filtrado bilineal (sin recorte ni padding) y se normaliza como `pixel / 127.5 - 1`. Despues se pasa por el encoder de vision SigLIP 2 So400m/patch14-384 en modo evaluacion y se toma la salida cruda de attention pooling (`pooler_output`), no la media de los parches ni un embedding normalizado. Esa vector de 1.152 dimensiones alimenta una capa lineal de dos clases.

Solo se entrena la capa lineal final, con lotes balanceados por clase sobre el split de entrenamiento de Le-Labs/HotDogNotHotDog-Dataset (331 positivos y 12.505 negativos). El checkpoint publicado es la mediana de tres semillas segun precision balanceada de validacion (semilla 44, epoca 1). El proyecto original usa Rust con Burn 0.22.1; los tres formatos exportados representan los mismos 2.306 parametros y las exportaciones a SafeTensors y ONNX Runtime reprodujeron las 1.499 decisiones del modelo Burn original sobre los embeddings de validacion guardados.

## Capacidades

- Clasificacion binaria de imagen completa: decide si una foto contiene un perrito caliente real (salchicha en pan); no detecta multiples instancias ni devuelve bounding boxes.
- Distincion negativa: descarta salchichas solas, corn dogs, dibujos y juguetes segun la definicion de la model card.
- Integracion via ONNX opset 17: recibe embeddings FP32 `[batch, 1152]` y devuelve probabilidades `[batch, 2]` con softmax incluido.
- Integracion via SafeTensors: capa lineal en formato `torch.nn.Linear(1152, 2)` con `weight` `[2, 1152]` y `bias` `[2]`, requiriendo softmax externo.
- No soporta tool calling, agentes, generacion de texto, razonamiento multi-paso, vision multimodal conversacional ni audio.
- No tiene capacidades multilingues: no procesa texto.

## Casos de uso

- Clasificacion automatica en aplicaciones de comida: un pipeline de analisis de fotos de usuario puede filtrar imagenes y etiquetar cuales contienen un perrito caliente, usando como preprocesado el encoder SigLIP 2 congelado y la cabeza lineal en ONNX.
- Moderacion o curaduria de catalogos: en una base de datos de recetas o productos, clasificar imagenes subidas para etiquetar categorias concretas con un coste de inferencia adicional minimo (solo la capa lineal tras el encoder).
- Filtrado de datasets de imagenes: al procesar grandes volumenes, ejecutar el encoder una vez por imagen y aplicar la cabeza lineal en lotes sobre los embeddings almacenados, como demuestra el propio proceso de validacion del autor.
- Prototipado rapido de clasificadores personalizados: servir como plantilla de linear probing sobre SigLIP 2 para tareas de clasificacion binaria con muy pocos ejemplos positivos, reentrenando solo la cabeza.
- Pruebas de integracion en Rust/Burn: el proyecto original en Rust con Burn 0.22.1 y el formato `head.bpk` sirven para validar pipelines de inferencia en CPU dentro del ecosistema Rust.
- Verificacion de exportaciones ONNX: el repo incluye comprobaciones de que las exportaciones SafeTensors y ONNX reproducen las decisiones del modelo Burn sobre embeddings guardados, util como test de regresion de conversiones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision balanceada en validacion | 99,28 % (1.499 fotos: 106 de 107 perritos calientes detectados, 1.385 de 1.392 negativos rechazados correctamente) |
| Falsos negativos | 1 |
| Falsos positivos | 7 |
| Tamano de validacion | 1.499 imagenes |
| Test con etiquetas humanas | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ImageNet, etc.) en la informacion disponible. Las etiquetas de validacion fueron generadas por modelos y usadas para seleccionar el checkpoint y el umbral, por lo que la cifra de 99,28 % no constituye una medida independiente.

## Requisitos de hardware

- La cabeza clasificadora en si ocupa unos pocos kilobytes (2.306 parametros FP32) y puede ejecutarse en CPU sin GPU.
- El coste real esta en el encoder SigLIP 2 So400m/patch14-384 congelado, cuyo checkpoint pesa aproximadamente 4,54 GB en FP32; la VRAM necesaria para inferencia depende de ese encoder y de la implementacion elegida.
- No se proporcionan GPU recomendadas ni requisitos de VRAM especificos en la informacion disponible.
- Opciones de despliegue: el proyecto original ejecuta inferencia en CPU con Rust/Burn 0.22.1; la cabeza puede usarse con ONNX Runtime (opset 17) o con PyTorch via SafeTensors (`torch.nn.Linear(1152, 2)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores binarios por linear probing sobre encoders de vision congelados) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Las puntuaciones de salida no son probabilidades calibradas; el umbral de decision es un score de `hot_dog` de al menos 0,5.
- Las etiquetas de validacion fueron generadas por modelos y usadas para seleccionar checkpoint y umbral; no existe un test con etiquetas humanas para este checkpoint.
- La cifra de 99,28 % de precision balanceada procede de una validacion con solo 331 positivos en entrenamiento, lo que limita la generalizacion a dominios distintos.
- El repositorio no contiene el encoder de vision: requiere descargar `google/siglip2-so400m-patch14-384` en una revision concreta (aproximadamente 4,54 GB).
- El resultado puede variar si se altera el preprocesado (redimensionado bilineal directo a 384 x 384, sin recorte ni padding, normalizacion `pixel / 127.5 - 1`) o si se usa una representacion distinta del embedding (media de parches o embedding normalizado en lugar de `pooler_output`).
- La comparacion entre exportaciones solo valida la conversion de la cabeza sobre embeddings guardados, no diferencias entre decodificadores de imagen o implementaciones del encoder.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; conviene consultar al autor antes de un despliegue en produccion.
- Es una tarea de clasificacion de imagen completa: no detecta multiples perritos calientes ni localiza objetos.
- No hay informacion sobre sesgos, alucinacion en sentido generativo ni cobertura de idiomas, porque el modelo no genera texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nilz3ro/hotto
- Encoder base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Revision concreta del encoder: https://huggingface.co/google/siglip2-so400m-patch14-384/tree/e8e487298228002f3d8a82e0cd5c8ea9c567f57f
- Dataset de entrenamiento: https://huggingface.co/datasets/Le-Labs/HotDogNotHotDog-Dataset
- Revision concreta del dataset: https://huggingface.co/datasets/Le-Labs/HotDogNotHotDog-Dataset/tree/fda7a5b126b5d78d422a6d2303c458c8f259ef60
- Proyecto Rust `hotdogs` (codigo fuente no incluido en el repo): no disponible
