# NotSoCompany/notsosafety-vision-small

## Resumen

NotSoSafety vision small es un clasificador de seguridad de imagenes multi-etiqueta desarrollado por NotSoCompany, publicado bajo licencia Apache 2.0. Se presenta como la version ligera y apta para navegador de la familia NotSoSafety vision, destilada del modelo grande `NotSoCompany/notsosafety-vision-large` (`v0.10-preview`, profesor a 384 px). El checkpoint actual es `v0.10-preview` (ejecucion de entrenamiento `s1-v5.1-small`).

El modelo parte de la arquitectura SigLIP 2 Base a 256 px (`google/siglip2-base-patch16-256`) y le anade una cabeza lineal de classificacion, sumando unos 93 millones de parametros. Produce 30 etiquetas con taxonomia prefijada por modalidad (`vision/*`), agrupadas en sexual explicito, borderline, violencia y otros danos, medio, contexto y sujeto. Cada etiqueta devuelve una probabilidad calibrada en `[0, 1]`.

Su relevancia practica es que ofrece un clasificador de moderacion de imagenes con umbrales por perfil (`gate`, `block`, `strict`) calibrados a tasa de falsos positivos objetivo, junto con cuatro guardas semanticas de produccion para reducir falsos positivos. El repositorio incluye pesos en safetensors y ONNX, lo que facilita el despliegue tanto en servidor como en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 Base patch16 a 256 px con cabeza lineal multi-etiqueta |
| Parametros totales | 92.954.940 (unos 93 millones); `model.safetensors` de 354,6 MiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 256 x 256 px) |
| Tipos de cuantizacion | ONNX (formato exportado incluido); no se detallan niveles de cuantizacion |
| Idiomas soportados | en (etiquetas y entrenamiento en ingles; la salida son etiquetas, no texto libre) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX |

Datos adicionales: resolucion de entrada 256 x 256 RGB con letterbox sobre `(128, 128, 128)` y normalizacion `(x / 255 - 0.5) / 0.5`. Tamano del repositorio: 2,1 GB. Pipeline: image-classification. La liberacion anterior `v0.9-preview` (`s1-v3*`, 28/4 etiquetas heredadas de dos partes) permanece fijada en su etiqueta git.

## Arquitectura y entrenamiento

El modelo se basa en el codificador de vision SigLIP 2 Base (patch 16, 256 px) al que se anade una cabeza lineal para clasificacion multi-etiqueta sobre 30 etiquetas. No es un modelo generativo: no produce texto, sino un vector de probabilidades calibradas por etiqueta, y varias etiquetas pueden estar simultaneamente altas en la misma imagen.

El entrenamiento se realizo por destilacion desde `notsosafety-vision-large` (`s1-v5.1`, profesor a 384 px) con peso de destilacion 0,7 y temperatura T=1,0, durante 1 epoca de la cabeza y 6 epocas completas de ajuste fino. El corpus de entrenamiento consta de 514.070 imagenes (248.517 sinteticas y 265.553 reales), con 21.113 imagenes reales reservadas para validacion. El conjunto de etiquetas de entrenamiento se publica sin pixeles (`notsosafety-dataset-vision-images-labels`) y las imagenes sinteticas estan bajo acceso restringido (`notsosafety-dataset-vision-images-synthetic`).

## Capacidades

- Clasificacion multi-etiqueta de imagenes con 30 etiquetas y probabilidades calibradas en `[0, 1]`.
- Taxonomia prefijada por modalidad (`vision/*`) en tres partes, agrupada en: sexual explicito (8 etiquetas NSFW por si solas), borderline o no bloqueante (6), violencia y otros danos (6), medio (4), contexto (4) y sujeto (2).
- Perfiles de umbral calibrados (`thresholds.json`): `gate` (3% FPR objetivo), `block` (1% FPR objetivo) y `strict` (0,1% FPR objetivo), con cut-off diferenciado para fotos y para dibujos.
- Guardas semanticas opcionales (`semantic_guards=True`): cuatro reglas de produccion para reducir falsos positivos (fetichismo extremo, acto sexual en foto, sexo animal en foto y pecho masculino desnudo).
- Excepcion opcional para contenido medico en 2D (`allow_medical=True`).
- Soporte de inferencia en PyTorch y exportacion ONNX para ejecucion en navegador o cliente.
- Idiomas: ingles (la salida es codificacion de etiquetas, no generacion de texto).
- No es un modelo de vision-lenguaje generativo; no realiza razonamiento textual, generacion de codigo ni tool calling.

## Casos de uso

- Moderacion de contenido en plataformas UGC: clasificar imagenes subidas por usuarios con los perfiles `block` o `strict` segun tolerancia de falsos positivos, y enrutar las positivas a revision humana o a cierre automatico.
- Filtrado en el cliente o navegador: gracias a la exportacion ONNX y al tamano de 93 millones de parametros, puede ejecutarse en dispositivos de usuario para prefiltrar imagenes antes de subirlas al servidor.
- Distincion entre fotos y dibujos para politicas diferenciadas: la etiqueta `vision/medium/photo` y los cut-off especificos por tipo de medio permiten aplicar politicas mas o menos estrictas a contenido artistico o dibujado.
- Automatizacion de bandejas de revision: usar las etiquetas de contexto (`vision/context/medical`, `vision/context/fine_art`, `vision/context/artistic_nude`, `vision/context/censored`) para priorizar o eximir casos en flujos de moderacion.
- Senalizacion de violencia, autolesion, armas y simbolos de odio: detectar imagenes potencialmente problemáticas en foros o sistemas de mensajeria y marcarlas para revision.
- Enrutamiento de imagenes sensibles sobre menores (`vision/subject/minor`): usar la etiqueta como senal de enrutamiento a revision humana, nunca como clasificador de CSAM.
- Generacion de etiquetas de bajo coste en pipelines de anotacion: preetiquetar lotes de imagenes con las 30 categorias para acelerar anotacion humana.
- Sistemas de recomendacion y publicidad segura: bloquear o degradar contenido NSFW en flujos de anuncios y feeds personalizados.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la evaluacion de los perfiles de umbral sobre 21.113 imagenes reales de validacion (308 explicitas / 7.791 fotos seguras; 4.897 explicitas / 8.117 dibujos seguros). La puntuacion explicita es el maximo sobre las etiquetas sexuales explicitas y `is_photo = scores["vision/medium/photo"] >= 0.5`.

| Perfil | FPR objetivo | Cut-off foto | Cut-off dibujo | Explicitas en foto detectadas | Explicitas en dibujo detectadas |
|---|---|---|---|---|---|
| `gate` | 3% | 0.0465 | 0.9101 | 99,68% | 82,52% |
| `block` | 1% | 0.4140 | 0.9598 | 97,73% | 69,31% |
| `strict` | 0,1% | 0.9615 | 0.9979 | 81,82% | 7,86% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u equivalentes) en la informacion disponible; el conjunto de evaluacion propio esta publicado como `NotSoCompany/notsosafety-bench-vision-images` (`v1.0`).

## Requisitos de hardware

- El modelo tiene unos 93 millones de parametros; en fp32 ocupa aproximadamente 354,6 MiB en safetensors, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se publican requisitos especificos; por tamano, cualquier GPU reciente (por ejemplo RTX 3060, RTX 4090, A100, H100) es suficiente, y el despliegue en CPU es viable.
- Cabe en GPU consumer y tambien en clientes con ONNX (navegador o movil), segun el tagueado del autor.
- Opciones de despliegue: inferencia PyTorch mediante el script `notsosafety_vision.py` del repositorio; exportacion ONNX; integracion en APIs propias como NotSoAPI. No se detalla compatibilidad con vLLM, llama.cpp ni TGI (no aplica a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| notsosafety-vision-small (`v0.10-preview`) | 93 M | Imagen 256 px | Clasificador multi-etiqueta de seguridad, destilado | apache-2.0 | Hugging Face, safetensors y ONNX |
| notsosafety-vision-large (`v0.10-preview`) | no disponible (profesor a 384 px) | Imagen 384 px | Modelo profesor de la misma familia | no disponible en esta informacion | Hugging Face |
| notsosafety-vision-nano | no disponible | no disponible | Variante aun mas pequena de la familia | no disponible en esta informacion | Hugging Face |
| SigLIP 2 Base (`google/siglip2-base-patch16-256`) | ~93 M (base) | Imagen 256 px | Modelo base de vision-lenguaje, no especifico de moderacion | no disponible en esta informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a clasificadores de moderacion de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse para deteccion de seguridad infantil / CSAM: la etiqueta `vision/subject/minor` es una senal de enrutamiento a revision humana, no un clasificador de CSAM.
- No debe usarse como unica capa de seguridad cuando los falsos negativos son costosos; los numeros de benchmark muestran tasas de deteccion inferiores al 100% segun el perfil.
- No infiere raza, tono de piel, genero ni identidad: ninguna de estas categorias es salida del modelo.
- Etiquetas con muy pocos positivos de validacion: `vision/violence/self_harm` solo tiene 3 imagenes positivas (mas 39 de `vision/abuse/drugs` y 67 de `vision/hate/symbols`); las tres llevan un suelo de umbral minimo de 0,25 en `thresholds.json`. Estas etiquetas son poco fiables.
- La deteccion de contenido explicito en dibujos es notablemente inferior a la de fotos (por ejemplo, 7,86% en perfil `strict` frente a 81,82% en fotos).
- Riesgo de falsos positivos en contenido medico, artistico o de pecho masculino desnudo; las guardas semanticas y `allow_medical=True` mitigan parte de este riesgo, pero no lo eliminan.
- Idioma: solo se declara soporte en ingles para las etiquetas; el modelo no procesa texto, pero la taxonomia y la calibracion estan orientadas al ingles.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Version `v0.10-preview`: es una version preliminar; la model card avisa de que la taxonomia y los umbrales pueden cambiar entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Modelo grande de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Variante nano: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Dataset de benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-vision-images
- Dataset de etiquetas de entrenamiento (sin pixeles): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-labels
- Dataset de imagenes sinteticas (acceso restringido): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-synthetic
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
