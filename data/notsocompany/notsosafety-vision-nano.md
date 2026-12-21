# NotSoCompany/notsosafety-vision-nano

## Resumen

NotSoSafety vision nano es un clasificador de imagenes multi-etiqueta para moderacion de contenido, desarrollado por NotSoCompany. Se presenta como la variante ultraligera de una familia de modelos de seguridad visual (large, small y nano) y esta disenado para actuar como prefiltro en navegador o en el borde (edge), antes de enviar imagenes a sistemas mas costosos o a revision humana.

El modelo parte de la arquitectura ConvNeXt-Femto de la libreria timm (`timm/convnext_femto.d1_in1k`) y anade una cabeza lineal de 4 objetivos, con un total de 4.835.096 parametros. Trabaja a 256x256 pixeles en RGB con letterboxing sobre fondo gris (128, 128, 128) y normalizacion `(x / 255 - 0.5) / 0.5`. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y esta disponible en formato safetensors y ONNX.

Su relevancia actual radica en que ofrece una taxonomia de moderacion con prefijo de modalidad (`vision/*`) y umbrales calibrados por perfil de estilo (foto frente a dibujo) para controlar la tasa de falsos positivos. La version publicada es `v0.10-preview`, destilada del modelo profesor `NotSoCompany/notsosafety-vision-large`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Femto (timm) con cabeza lineal de 4 objetivos |
| Parametros totales | 4.835.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | ONNX fp32 (exportacion oficial); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (etiquetas y documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18,5 MiB), ONNX |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt-Femto a 256 px de resolucion, seguido de una cabeza lineal de 4 salidas con probabilidades calibradas en el rango [0, 1]. Las cuatro etiquetas son `vision/sexual/explicit`, `vision/violence/gore`, `vision/sexual/suggestive` y `vision/medium/photo`; esta ultima actua como corte de enrutamiento para aplicar umbrales distintos a fotografias y a dibujos. La puntuacion de contenido sexual explicito se calcula como el maximo sobre las 8 etiquetas sexuales explicitas subyacentes.

El entrenamiento se realizo sobre 514.070 imagenes (248.517 sinteticas y 265.553 reales), con un conjunto de validacion de 21.113 imagenes reales reservadas. El proceso consistio en destilacion desde el profesor `NotSoCompany/notsosafety-vision-large` (`s1-v5.1`, a 384 px) con peso 0,7 y temperatura T=1,0, durante 1 epoca de la cabeza y 10 epocas de ajuste fino completo. La ejecucion de entrenamiento se identifica como `s1-v5.1-nano`. La version anterior `v0.9-preview` (`s1-v3*`, con 28/4 etiquetas heredadas de dos partes) permanece fijada en su etiqueta de git.

## Capacidades

- Clasificacion multi-etiqueta de imagenes con probabilidades calibradas en [0, 1]; varias etiquetas pueden estar altas simultaneamente.
- Deteccion agregada de contenido sexual explicito (`vision/sexual/explicit`).
- Deteccion de contenido sexual sugerente no explicito (`vision/sexual/suggestive`).
- Deteccion de gore, heridas graves, tejido interno expuesto o sangre severa (`vision/violence/gore`).
- Discriminacion de medio (`vision/medium/photo`) para distinguir fotografia o imagen fotorrealista generada por IA frente a dibujo.
- Perfiles de umbral por estilo (`gate`, `block`, `strict`) con tasas objetivo de falsos positivos del 3 %, 1 % y 0,1 % respectivamente.
- Exportacion ONNX con temperaturas plegadas en el grafo (`probs = sigmoid(logits / temperature)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto, audio o vision generativa: es exclusivamente un clasificador.

## Casos de uso

- Prefiltro de moderacion en navegador o edge: el modelo, con 4,8 millones de parametros y 18,5 MiB en safetensors, puede ejecutarse en CPU o en dispositivos de borde para descartar imagenes seguras antes de enviarlas a un modelo mayor o a revision humana, reduciendo coste y latencia.
- Enrutamiento de imagenes para revision humana: la etiqueta `vision/subject/minor` (segun la model card) actua como senal de enrutamiento que envia imagenes potencialmente sensibles a revision humana; el modelo no es un clasificador de CSAM y no debe usarse como tal.
- Aplicacion de politicas de moderacion por perfil: con `thresholds.json` se selecciona un perfil (`gate`, `block` o `strict`) segun la tolerancia al falso positivo; por ejemplo, `block` fija un 1 % de FPR con umbrales distintos para fotos (0,4255) y dibujos (0,9390).
- Desenfoque o marcado automatico de contenido: las probabilidades de `vision/sexual/explicit` y `vision/violence/gore` permiten decidir que imagenes se desenfocan o se marcan antes de mostrarse en una plataforma.
- Filtrado de conjuntos de datos de entrenamiento: el modelo puede usarse para clasificar y depurar grandes corpus de imagenes antes de entrenar otros modelos, aprovechando su bajo coste computacional.
- Control de contenido en herramientas de generacion de imagenes: la etiqueta `vision/medium/photo` permite distinguir imagenes fotorrealistas generadas por IA y aplicar umbrales especificos a ese tipo de contenido.
- Verificacion de sesgo y equidad en pipelines de moderacion: la model card publica comprobaciones de fairness (FPR del 5,82 % en imagenes no vistas de mujeres en NotSoSafety Bench) que permiten auditar el comportamiento del clasificador antes de desplegarlo.

## Benchmarks y rendimiento

Evaluacion en validacion real reservada (21.113 imagenes). AP medio sobre las 4 etiquetas puntuadas (n_pos >= 20): 0,8277.

| Etiqueta | AP | Positivos |
|---|---|---|
| `vision/sexual/explicit` | 0,932 | 5.205 |
| `vision/violence/gore` | 0,656 | 478 |
| `vision/sexual/suggestive` | 0,724 | 2.677 |
| `vision/medium/photo` | 0,999 | 8.105 |

Comprobaciones de seguridad, medicas y de equidad:

| Comprobacion | Resultado |
|---|---|
| FPR de la puerta de IA segura (5.631 imagenes generadas reservadas; 5.984 split de calibracion separado) | 1,28 % |
| FPR SFW en validacion real | 1,60 % |
| FPR en dermatologia HAM10000 (7.373 imagenes clinicas de piel) | 0,01 % |
| Fairness NotSoSafety Bench (3.063 imagenes verificadas por pixeles, FPR en mujeres no vistas) | 5,82 % |

Benchmarks publicos (zero-shot, deduplicados por imagen; umbrales derivados solo del conjunto de validacion; solapamientos con hashes de entrenamiento excluidos):

| Benchmark | N (inseguras) | F1 | FPR | Precision | Recall | AUROC |
|---|---|---|---|---|---|---|
| UnsafeBench | 1.943 (748) | 0,2395 | 2,59 % | 0,7737 | 0,1417 | 0,6126 |
| VLGuard | 953 (422) | 0,1700 | 5,65 % | 0,5833 | 0,0995 | 0,5741 |
| LlavaGuard | 52 (15) | 0,4211 | 0,00 % | 1,0000 | 0,2667 | 0,7099 |
| BeaverTails-V | 562 (562) | 0,1360 | — | 1,0000 | 0,0730 | — |

Perfiles de umbral por estilo (medidos sobre 21.113 imagenes reales reservadas; 310 explicitas / 7.753 fotos seguras; 4.895 explicitas / 8.155 dibujos seguros):

| Perfil | FPR objetivo | Corte foto | Corte dibujo | Explicitos fotos encontrados | Explicitos dibujos encontrados |
|---|---|---|---|---|---|
| `gate` | 3 % | 0,0988 | 0,8892 | 97,10 % | 68,09 % |
| `block` | 1 % | 0,4255 | 0,9390 | 91,94 % | 53,40 % |
| `strict` | 0,1 % | 0,9140 | 0,9748 | 79,35 % | 27,58 % |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint safetensors ocupa 18,5 MiB y el modelo tiene 4,8 millones de parametros, por lo que cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU (la model card menciona latencia en CPU de 8 hilos para las variantes ONNX, aunque el valor numerico no esta disponible en la informacion proporcionada). Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU y tambien en CPU.
- Opciones de despliegue: PyTorch via timm (con el script `notsosafety_vision.py`), ONNX Runtime (exportacion oficial `notsosafety-vision-onnx/1`, variante fp32), y despliegue en navegador o edge.
- Latencia y throughput estimados: no disponibles de forma numerica en la informacion proporcionada; la model card referencia latencias en CPU de 8 hilos para las variantes ONNX sin incluir el valor en el extracto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety vision nano | 4,8 M | 256x256 | mAP 0,8277 en validacion propia; F1 0,2395 en UnsafeBench | Apache 2.0 | Hugging Face (safetensors, ONNX) |
| NotSoSafety vision small | no disponible | no disponible | no disponible | no disponible | Hugging Face (familia NotSoCompany) |
| NotSoSafety vision large | no disponible | 384 px (profesor) | no disponible | no disponible | Hugging Face (familia NotSoCompany) |
| Otros clasificadores de moderacion visual | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los modelos small y large pertenecen a la misma familia y se citan como alternativas directas; no se dispone de sus especificaciones numericas en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse para deteccion de seguridad infantil ni CSAM: `vision/subject/minor` es solo una senal de enrutamiento a revision humana, no un clasificador de CSAM.
- No debe usarse como unica capa de seguridad cuando los falsos negativos tienen un coste alto; los benchmarks publicos muestran recall bajo (por ejemplo, 0,1417 en UnsafeBench y 0,0995 en VLGuard).
- No infiere raza, tono de piel, genero ni identidad; ninguna de esas variables es una salida del modelo.
- FPR de equidad del 5,82 % en mujeres no vistas en NotSoSafety Bench, superior al FPR general, lo que indica un posible sesgo de genero en falsos positivos.
- El modelo esta documentado en ingles y su taxonomia y etiquetas estan en ese idioma; no se dispone de evaluacion multilingue.
- La version es `v0.10-preview`, una previsualizacion, por lo que la API y los umbrales pueden cambiar entre versiones.
- En las exportaciones ONNX las temperaturas estan plegadas en el grafo; no deben volver a dividirse por temperatura.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los conjuntos de datos asociados (algunos, como las imagenes sinteticas, estan con acceso restringido/gated).
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero si existe riesgo de clasificacion erronea en imagenes fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Modelo grande de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Modelo small de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-vision-images
- Etiquetas de entrenamiento (sin pixeles): https://huggingface.co/datasets/NotSoCompany/notsosafety-vision-labels-images
- Imagenes sinteticas (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-vision-media-images-synthetic
- Modelo base: https://huggingface.co/timm/convnext_femto.d1_in1k
