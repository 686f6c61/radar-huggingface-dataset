# tysirai/TPS-ResNet-BiLSTM-Attn-CS-STR

## Resumen

TPS-ResNet-BiLSTM-Attn-CS-STR es un modelo de reconocimiento de texto en escena (Scene Text Recognition, STR) publicado por el usuario tysirai en Hugging Face. Resuelve el problema de transcribir texto presente en imagenes naturales (senalizacion, matricula, carteles, productos) a una secuencia de caracteres, mediante un pipeline de vision por computador y decodificacion secuencial. No es un modelo de lenguaje generativo: es un reconocedor de texto especializado.

Arquitectura: combina un modulo de transformacion de perspectiva (TPS, Thin Plate Spline) para normalizar texto curvado o inclinado, un extractor de caracteristicas ResNet, un encoder bidireccional LSTM (BiLSTM) y un mecanismo de atencion (Attn) para la decodificacion caracter a caracter. El sufijo CS indica que el modelo opera sobre casos sensibles a mayusculas/minusculas (case-sensitive). Cuenta con 49.730.297 parametros y un repositorio de 0,2 GB en formato safetensors.

Es relevante para pipelines de digitalizacion documental, lectura automatica de matricula y OCR en escenas no controladas, donde los OCR clasicos fallan por perspectiva, curvatura o ruido de fondo. Su licencia Apache-2.0 facilita el uso comercial, aunque el autor declara que la licencia de los datos de entrenamiento es desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS + ResNet + BiLSTM + atencion (STR) |
| Parametros totales | 49.730.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (reconocimiento por imagen, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, predominantemente latin/ingles) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |
| Pipeline | image-to-text |
| Tamano del repositorio | 0,2 GB |
| Libreria | tysirai (custom) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de reconocimiento de texto en escena en cuatro etapas. Primero, un modulo de transformacion TPS aprende a corregir deformaciones geometricas de la region de texto (curvatura, perspectiva, rotacion). Despues, una red ResNet extrae un mapa de caracteristicas de la imagen normalizada. Un encoder BiLSTM modela dependencias secuenciales en ambas direcciones sobre las columnas de caracteristicas. Finalmente, un decodificador con atencion genera la secuencia de caracteres de salida.

Segun los metadatos de la model card, el entrenamiento se realizo sobre los datasets sinteticos MJSynth y SynthText, tipicos en STR por su volumen y variedad de fuentes, fondos y transformaciones. No se especifica el numero de tokens ni de muestras, la composicion exacta del dataset, ni si hubo etapas de ajuste fino, RLHF o DPO (no aplicables en este tipo de modelo). El sufijo CS-STR sugiere entrenamiento con distincion de mayusculas y minusculas, aunque el autor no detalla el preprocesado.

## Capacidades

- Reconocimiento de texto en escena (STR): transcribe palabras presentes en imagenes naturales a texto plano.
- Normalizacion geometrica mediante TPS: maneja texto curvado, inclinado o con perspectiva.
- Distincion de mayusculas y minusculas (case-sensitive).
- Entrada de imagen a texto (pipeline image-to-text).
- Salida de secuencia de caracteres con decodificacion por atencion.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de vision.
- No dispone de modo thinking, vision general, audio ni capacidades conversacionales.
- Capacidades multilingues: no documentadas; el entrenamiento sintetico se centra en alfabeto latin.

## Casos de uso

- Digitalizacion de documentos escaneados con perspectiva: el modulo TPS corrige la deformacion antes de la transcripcion, lo que mejora la lectura de paginas fotografiadas con movil.
- Lectura automatica de matriculas (ALPR): integrado en un pipeline de deteccion de regiones mas reconocimiento, el modelo transcribe la matricula en condiciones de inclinacion y desenfoque.
- Extraccion de texto en senalizacion urbana: para sistemas de navegacion o accesibilidad que necesitan leer carteles, nombres de calles o rotulos.
- OCR de productos y packaging: lectura de etiquetas, codigos y nombres de marca en imagenes de catalogo o inventario.
- Procesamiento de tickets y facturas: reconocimiento de lineas de texto corto en fotografias de recibos con iluminacion irregular.
- Analisis de imagenes de redes sociales o contenido generado por usuarios: transcripcion de texto superpuesto en memes, capturas y carteles.
- Preprocesado en pipelines de vision documental: como etapa de reconocimiento tras un detector de texto (por ejemplo, EAST o DBNet) para construir un OCR completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Se reportan dos metricas: word accuracy y 1 - NED (1 menos la distancia de edicion normalizada).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 90,70 | 96,85 |
| SVT | test | 86,71 | 95,19 |
| IC03 | test | 92,61 | 96,16 |
| IC13 | test | 92,33 | 96,83 |
| IC15 | test | 72,80 | 87,62 |
| SVTP | test | 77,83 | 90,35 |
| CUTE80 | test | 73,96 | 87,85 |
| SVHN | test | 62,47 | 64,17 |
| COCO-Text-V2 | valid | 59,67 | 74,86 |
| TextZoom | test | 86,94 | 92,82 |
| Union14M-L (curve) | benchmark_curve | 11,05 | 42,96 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 1,17 | 10,75 |
| Union14M-L (artistic) | benchmark_artistic | 34,44 | no disponible en el extracto |

Los resultados en datasets clasicos (IIIT5K, IC03, IC13, SVT) son solidos para un modelo de ~50 M de parametros. El rendimiento cae drasticamente en los benchmarks de Union14M-L (curve, multi-oriented, artistic), lo que indica poca robustez ante texto muy deformado, multi-orientado o artistico, y en SVHN (digitos de farolas) y COCO-Text-V2 (texto en escenas naturales complejas).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 49,7 M de parametros (unos 200 MB de pesos); en FP16 aproximadamente 100 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema; el modelo no requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: al usar una libreria custom (`tysirai`), el despliegue depende del codigo del autor. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo). Se puede servir mediante un wrapper de PyTorch/TorchScript o un microservicio propio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TPS-ResNet-BiLSTM-Attn-CS-STR | 49,7 M | no aplica | 90,70 | Apache-2.0 | Hugging Face |
| CRNN (Shi et al., 2015) | ~8-10 M | no aplica | ~78-82 (referencia historica) | variable | multiple |
| ASTER (Shi et al., 2018) | ~20-30 M | no aplica | ~93-94 (referencia) | variable | multiple |
| PARSeq (Bautista y Atienza, 2022) | ~24 M | no aplica | ~96-97 (referencia) | MIT (segun repo) | GitHub |

Nota: los valores de los modelos comparativos son referencias historicas de la literatura y no se han verificado contra la misma configuracion de evaluacion que el modelo de tysirai. El modelo se situa en la estela de los STR clasicos basados en atencion; los modelos mas recientes (PARSeq, ABINet) superan ampliamente su precision en benchmarks dificiles como Union14M-L.

## Limitaciones y advertencias

- El rendimiento en Union14M-L es muy bajo (1,17 % en multi-oriented, 11,05 % en curve), lo que desaconseja su uso en texto muy deformado, rotado o artistico.
- Word accuracy de 62,47 % en SVHN y 59,67 % en COCO-Text-V2: no es fiable en escenas naturales complejas ni en digitos de farolas.
- Sesgos conocidos: el entrenamiento con datos sinteticos (MJSynth, SynthText) puede introducir sesgo hacia fuentes y estilos presentes en esos datasets; no se documenta evaluacion de sesgo.
- Riesgo de alucinacion: como modelo discriminativo de vision, puede generar transcripciones incorrectas o inventar caracteres en imagenes de baja calidad, pero no produce texto libre.
- Limitaciones de idioma: no se documentan idiomas soportados; el alfabeto de entrenamiento sintetico es predominantemente latin. No apto para alfabetos no latinos sin validacion.
- Licencia: pesos y codigo Apache-2.0, pero la licencia de los datos de entrenamiento figura como desconocida, lo que puede afectar al uso comercial en determinados contextos.
- La libreria `tysirai` es custom y no esta integrada en `transformers`; el despliegue requiere el codigo del autor.
- No se documentan cuantizaciones oficiales ni formatos GGUF/ONNX; la conversion a otros runtimes no esta garantizada.
- Resultados de benchmarks no verificados de forma independiente (`verified: false` en la model card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-Attn-CS-STR
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia (arxiv:1904.01906): https://arxiv.org/abs/1904.01906
- Dataset MJSynth: https://www.robots.ox.ac.uk/~vgg/data/text/
- Dataset SynthText: https://www.robots.ox.ac.uk/~vgg/data/scenetext/
