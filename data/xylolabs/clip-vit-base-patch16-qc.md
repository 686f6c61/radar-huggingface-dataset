# Xylolabs/clip-vit-base-patch16-QC

## Resumen

`Xylolabs/clip-vit-base-patch16-QC` es una version cuantizada del modelo CLIP ViT-Base/16 de OpenAI, empaquetada como context binaries de QNN para ejecutarse sobre la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su proposito es llevar la clasificacion zero-shot de imagenes a hardware Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68) con precision W8A16.

El modelo conserva la arquitectura bimodal original de CLIP: un codificador de vision ViT-Base con parches de 16x16 a resolucion 224x224 y un codificador de texto para secuencias de hasta 77 tokens. Ambos se han convertido a ONNX Runtime con el backend QNN y cuantizado a pesos de 8 bits con activaciones de 16 bits, reduciendo el peso total a unos 179 MB (128,5 MB vision + 50,6 MB texto) dentro de un repositorio de 0,2 GB.

Es relevante para desarrolladores que despliegan modelos de vision-lenguaje en dispositivos edge con NPU Qualcomm, donde la inferencia en CPU es demasiado lenta o costosa energeticamente. La ficha tecnica disponible es escasa: la model card solo documenta benchmarks de latencia y paridad coseno en el hardware objetivo, sin resultados de evaluacion zero-shot estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-Base/16 (transformer de vision + transformer de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto; imagen de entrada 224x224 |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base `openai/clip-vit-base-patch16` (commit `57c216476eef`) es un CLIP bimodal: un ViT-Base con patch size 16 y resolucion 224x224 para imagenes, y un transformer de texto que procesa hasta 77 tokens. Ambos codificadores proyectan a un espacio latente compartido que permite comparar similitud coseno entre imagen y texto, lo que habilita la clasificacion zero-shot mediante prompts textuales.

La version publicada por Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento a W8A16 y exporta ambos codificadores como context binaries compilados para el backend QNN de ONNX Runtime, dirigidos al Hexagon Tensor Processor (HTP) de Qualcomm. La model card no detalla el metodo exacto de cuantizacion (calibracion, algoritmo) ni los datos de entrenamiento originales de CLIP; se remite al modelo base de OpenAI.

## Capacidades

- Clasificacion zero-shot de imagenes mediante prompts textuales en ingles.
- Generacion de embeddings de imagen (224x224) y de texto (hasta 77 tokens) en el mismo espacio latente.
- Busqueda o recuperacion imagen-texto por similitud coseno.
- Ejecucion en NPU Qualcomm Hexagon via `onnxruntime-qnn`.
- Solo soporta ingles en la rama de texto.
- No dispone de tool calling, modo de razonamiento, agentes ni capacidades de audio.
- No hay generacion de texto libre: es un modelo de representacion, no un LLM.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge con NPU Qualcomm: se ejecuta el codificador de vision (68,29 ms por imagen en QCS6490) y se compara el embedding con prompts textuales precalculados, sin necesidad de entrenar un clasificador especifico.
- Moderacion o etiquetado visual en camaras inteligentes: al caber en un presupuesto de 128,5 MB para la rama de vision, permite clasificar fotogramas en dispositivos con recursos limitados.
- Busqueda semantica de imagenes en local: se indexan embeddings de imagen y se consultan con descripciones en ingles, aprovechando la paridad coseno de 0,9943 frente al modelo original.
- Filtrado previo de datasets: etiquetado automatico zero-shot de grandes volumenes de imagenes antes de un pipeline de anotacion humana.
- Clasificacion de productos o escenas en retail e industria: categorizacion rapida con prompts adaptados al dominio, sin reentrenamiento.
- Prototipado de aplicaciones multimodal en placas con Hexagon HTP: validacion de pipelines ONNX Runtime QNN antes de portar a produccion.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Vision (224x224) | QCS6490 DragonWing | W8A16 | 128,5 MB | 68,29 ms (14,6 FPS) | cos 0,9943 |
| Texto (77 tokens) | QCS6490 DragonWing | W8A16 | 50,6 MB | 15,07 ms (66,3 QPS) | cos 0,9948 |

No se han publicado resultados de benchmarks de calidad (ImageNet zero-shot, retrieval, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP (probado en QCS6490 DragonWing, HTP v68).
- Tamano en disco: repositorio de 0,2 GB; binarios de 128,5 MB (vision) y 50,6 MB (texto).
- No se especifica VRAM ni RAM necesaria para ejecucion; depende del runtime QNN y del dispositivo.
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para ejecucion en CPU con llama.cpp u Ollama: el formato es ONNX Runtime QNN.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con script `run_clip_qc.py` incluido en el repositorio.
- Throughput medido: 14,6 FPS en vision y 66,3 QPS en texto sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clip-vit-base-patch16-QC | no disponible | 77 tokens texto / 224x224 imagen | ONNX QNN W8A16 | MIT | Optimizado para Hexagon NPU |
| openai/clip-vit-base-patch16 | no disponible | 77 tokens texto / 224x224 imagen | PyTorch safetensors | MIT | Modelo base original, sin cuantizar |
| openai/clip-vit-large-patch14 | no disponible | 77 tokens texto / 224x224 imagen | PyTorch safetensors | MIT | Variante mas grande, mayor calidad |

No se dispone de datos de rendimiento de calidad para comparar directamente; la unica metrica publicada es la paridad coseno frente al modelo base.

## Limitaciones y advertencias

- Solo soporta ingles en la rama de texto; los prompts deben redactarse en ingles.
- La cuantizacion W8A16 introduce una deriva de representacion (paridad coseno ~0,994), que puede afectar a tareas sensibles a similitudes finas.
- No hay evaluacion publicada de precision zero-shot ni de retrieval; el rendimiento real en tareas downstream no esta verificado.
- Dependencia fuerte de hardware Qualcomm: no es portable a GPU o CPU sin reconvertir el modelo.
- El proyecto es comunitario e independiente; no cuenta con soporte oficial de Qualcomm.
- Licencia MIT heredada del modelo base; se recomienda revisar el archivo NOTICE del repositorio.
- Riesgo de alucinacion en el sentido de etiquetas erroneas cuando los prompts no se ajustan al dominio; CLIP es sensible a la formulacion del prompt.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clip-vit-base-patch16-QC
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch16/tree/57c216476eef
- Repositorio de assets/scripts: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card)
- Aviso de licencia: NOTICE (referenciado en la model card)
