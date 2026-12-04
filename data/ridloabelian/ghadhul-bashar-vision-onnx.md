# ridloabelian/ghadhul-bashar-vision-onnx

## Resumen

Ghadhul Bashar Vision ONNX (identificador interno `gb-head-modesty-v1`) es un clasificador de imagen compacto desarrollado por el usuario ridloabelian para su proyecto `ghadhul-bashar`. No es un modelo generativo ni un LLM: es una red convolucional MobileNetV4 que resuelve en una sola pasada cinco tareas de vision relacionadas con cabezas y rostros: estimacion de edad continua, deteccion de menores de 10 anos, genero binario, clasificacion de modestia (hijab/niqab, pelo descubierto, cabeza masculina) y enrutamiento de dominio visual (foto real, anime, manga en blanco y negro, interfaz no humana).

El modelo existe para sustituir cascadas heredadas que combinaban varios modelos separados (por ejemplo, estimadores de edad/genero como Intel AGR0013) y heuristicas de color incapaces de distinguir cabezas cubiertas por hijab o niqab. Al unificar las cinco salidas en un unico forward pass de 160x160 RGB, reduce la latencia y simplifica el despliegue.

Con 2.851.441 parametros y un peso FP32 de 10,78 MB, esta disenado explicitamente para inferencia 100% on-device en navegador mediante ONNX Runtime Web con WebGPU y WASM SIMD. Su relevancia actual reside en el nicho de filtrado de privacidad y moderacion visual que corre enteramente en el cliente, sin enviar imagenes a servidores. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 (`mobilenetv4_conv_small.e2400_r224_in1k`), CNN |
| Parametros totales | 2.851.441 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 160x160 RGB) |
| Tipos de cuantizacion | FP32, FP16, INT8 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (10,91 MB), ONNX (FP32 10,78 MB, FP16 5,42 MB, INT8 2,84 MB) |

## Arquitectura y entrenamiento

La arquitectura es una MobileNetV4 conv small preentrenada en ImageNet-1k (`e2400_r224_in1k`) y adaptada a cinco cabezas de salida independientes: `age_years` (regresion continua 0-95), `child_logit` (clasificacion binaria de menores de 10 anos), `gender_logits` (2 clases), `head_modesty_logits` (3 clases) y `domain_logits` (4 clases). La entrada es un tensor `float32[batch, 3, 160, 160]` en rango [0,1]; la normalizacion ImageNet (media y desviacion tipica) esta fusionada dentro del grafo ONNX, de modo que el consumidor solo divide por 255.

El entrenamiento uso 28.195 filas de train y 4.397 de validacion provenientes de cuatro conjuntos publicos: FairFace (retratos balanceados por raza con buckets de edad, incluidos 0-2 y 3-9 para supervisar menores de 10 anos), `mlnomad/imnet1k_abaya` (fotos reales de abaya/hijab/niqab filtradas con SigLIP zero-shot para retener retratos humanos), `Thunderbeast/anime-faces` y `MichaelP84/manga-colorization-dataset` (paneles manga filtrados por blocklist SFW). Ademas se generaron fotogramas de interfaz procedurales para la clase `ui_non_human`. Las pseudo-etiquetas de modestia se verificaron con `google/siglip-base-patch16-224`; se conservaron 1.192 retratos con hijab verificados y se descartaron 158 imagenes ambiguas. No se menciona RLHF ni DPO (no aplica a un clasificador). La discrepancia maxima entre la salida PyTorch y el ONNX FP32 es de 4,58e-05.

## Capacidades

- Clasificacion de imagen multi-tarea en una sola pasada: edad, menor de 10 anos, genero, modestia y dominio.
- Estimacion de edad continua con MAE de 6,51 anos en FP32/FP16.
- Deteccion de cabeza cubierta por hijab o niqab frente a pelo descubierto o cabeza masculina.
- Enrutamiento de dominio visual: foto real, ilustracion anime, manga en blanco y negro, interfaz no humana.
- Inferencia 100% en dispositivo: WebGPU y WASM SIMD en navegador via ONNX Runtime Web, o CPU con `onnxruntime` en Python.
- Verificacion de integridad de pesos por SHA-256 en la demo publica.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Filtrado de privacidad en el navegador: procesar fotogramas de webcam localmente antes de cualquier captura o envio, usando la salida de modestia para desenfocar cabezas no cubiertas segun la politica configurada, sin salir del cliente.
- Moderacion visual on-device en aplicaciones web: clasificar imagenes subidas por el usuario en la propia pestana con el modelo INT8 (2,84 MB) para decidir si se permite el contenido antes de transmitirlo.
- Control parental de contenido: usar la cabeza `child_logit` y `age_years` para detectar menores de 10 anos en imagenes y aplicar exenciones o restricciones automaticas en flujos de galeria.
- Enrutamiento de pipelines de vision: la salida `domain_logits` (F1 0,9987) permite dirigir cada imagen al procesador adecuado (detector de caras para fotos reales, modelo de estilizado para anime, OCR para interfaces) sin cargar varios modelos.
- Extension de navegador o PWA sin backend: desplegar el modelo FP16 (5,42 MB) con WebGPU para clasificacion en tiempo real con latencia P50 de 3,77 ms por imagen en CPU de referencia.
- Prototipado de investigacion en vision embebida: servir como baseline reproducible de MobileNetV4 multi-cabeza para experimentos de modestia o demografia con licencia Apache-2.0 y pesos en safetensors.

## Benchmarks y rendimiento

Resultados de validacion held-out publicados en la model card (medidos con `onnxruntime`, `CPUExecutionProvider`):

| Artefacto | Precision | Tamano | Modesty F1 | Gender F1 | Child <10y F1 | Age MAE | Domain F1 | Latencia P50 | Latencia P95 |
|---|---|---|---|---|---|---|---|---|---|
| `gb-head-modesty-v1-fp32.onnx` | FP32 | 10,78 MB | 0,9204 | 0,9295 | 0,8086 | 6,51 y | 0,9987 | 2,55 ms | 3,14 ms |
| `gb-head-modesty-v1-fp16.onnx` | FP16 | 5,42 MB | 0,9207 | 0,9301 | 0,8094 | 6,51 y | 0,9987 | 3,77 ms | 4,55 ms |
| `gb-head-modesty-v1-int8.onnx` | INT8 | 2,84 MB | 0,7768 | 0,7393 | 0,6349 | 10,35 y | 0,7979 | 2,62 ms | 2,85 ms |

La cuantizacion INT8 degrada notablemente la calidad (Modesty F1 cae de 0,92 a 0,78; Age MAE sube de 6,51 a 10,35 anos), por lo que FP16 es el mejor compromiso tamano/precision. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos en MMLU, HumanEval o GSM8K (no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada: no requiere GPU dedicada; el modelo FP32 ocupa 10,78 MB y el INT8 2,84 MB en memoria.
- GPU recomendadas: cualquier GPU compatible con WebGPU para aceleracion en navegador; en servidor, CPU es suficiente dada la latencia de milisegundos.
- Cabe en cualquier GPU consumer e incluso en moviles y navegadores, al ser un modelo de menos de 11 MB.
- Opciones de despliegue: ONNX Runtime (CPU), ONNX Runtime Web con WebGPU o WASM SIMD, y `onnxruntime` en Python.
- Latencia: P50 de 2,55 ms (FP32) y P95 de 3,14 ms en CPU de referencia; FP16 P50 3,77 ms; INT8 P50 2,62 ms. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gb-head-modesty-v1 | 2,85 M | Clasificacion multi-tarea (edad, genero, modestia, dominio) | 160x160 RGB | Apache-2.0 | ONNX, safetensors |
| Intel AGR0013 (mencionado en la model card) | no disponible | Edad/genero | no disponible | no disponible | no disponible |
| MobileNetV4 base (`mobilenetv4_conv_small.e2400_r224_in1k`) | no disponible | Clasificacion ImageNet-1k | 224x224 RGB | no disponible | timm / Hugging Face |

La model card solo cita Intel AGR0013 (4,29 MB) como alternativa heredada para edad/genero, sin datos de rendimiento comparables. No se dispone de informacion suficiente para una comparativa cuantitativa con otros modelos de modestia o demografia.

## Limitaciones y advertencias

- La cuantizacion INT8 reduce la calidad de forma significativa (Modesty F1 0,7768, Age MAE 10,35 anos); no recomendada cuando la precision importa.
- La estimacion de edad tiene un MAE de 6,51 anos incluso en FP32, insuficiente para decisiones de alta precision; la deteccion de menores de 10 anos tiene F1 de 0,8086, con falsos negativos y positivos no cuantificados.
- Riesgo de sesgo demografico: aunque FairFace esta balanceado por raza, el resto de conjuntos (abaya, anime, manga) no garantiza representatividad; el genero se modela de forma binaria.
- Clasificacion de modestia sensible a contexto cultural y a la calidad del recorte de cabeza; el modelo espera un recorte de cara/cabeza, no la imagen completa.
- El modelo no procesa texto ni mantiene contexto conversacional; no es adecuado para tareas de lenguaje.
- Uso comercial permitido por Apache-2.0, pero los conjuntos upstream conservan sus licencias (CC-BY-4.0 en FairFace, CC0-1.0 en anime-faces); verificar obligaciones de atribucion.
- La fecha de creacion indicada (2026-12-02) y el reducido numero de descargas (29) sugieren un modelo muy reciente y poco validado por la comunidad; no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/ghadhul-bashar-vision-onnx
- Repositorio GitHub: https://github.com/ridloabelian/ghadhul-bashar
- Space de arquitectura: https://huggingface.co/spaces/ridloabelian/ghadhul-bashar-architecture
- Demo en navegador: https://huggingface.co/spaces/ridloabelian/ghadhul-bashar-vision-demo
- Dataset FairFace: https://huggingface.co/datasets/HuggingFaceM4/FairFace
- Dataset abaya: https://huggingface.co/datasets/mlnomad/imnet1k_abaya
- Dataset anime-faces: https://huggingface.co/datasets/Thunderbeast/anime-faces
- Dataset manga-colorization: https://huggingface.co/datasets/MichaelP84/manga-colorization-dataset
