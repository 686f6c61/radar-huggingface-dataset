# ProteinSequenceAnnotation/esm2_t33_650M_PFS90_leaky10x

## Resumen

El modelo `esm2_t33_650M_PFS90_leaky10x` es un ajuste fino del modelo de lenguaje de proteinas ESM-2 (Evolutionary Scale Modeling 2) en su variante de 33 capas y aproximadamente 650 millones de parametros, publicado por el usuario `ProteinSequenceAnnotation` en Hugging Face. ESM-2 es una familia de transformers entrenados sobre secuencias de aminoacidos que Meta AI presento en 2022, y que se ha convertido en referencia para tareas de prediccion estructural y anotacion de proteinas. Este checkpoint concreto parte de esa base y anade un ajuste fino orientado a anotacion de secuencias proteicas.

El nombre del repositorio sugiere un entrenamiento sobre un conjunto de datos denominado `PFS90` con una estrategia de etiquetado o muestreo descrita como `leaky10x`. No obstante, la model card publica no detalla la composicion del dataset, el objetivo de entrenamiento ni los hiperparametros empleados, por lo que estos extremos deben considerarse no documentados. El modelo se distribuye en formato safetensors con un total de 652.357.590 parametros y un tamano de repositorio de 5,2 GB, lo que corresponde a pesos en precision de 32 bits (fp32) sin cuantizar.

Su relevancia es acotada pero practica: ofrece un punto de partida ya ajustado para pipelines de anotacion funcional y estructural de proteinas, aunque su adopcion es todavia muy baja (13 descargas) y carece de validacion publica mediante benchmarks. Resulta adecuado para experimentacion interna y para quienes necesiten un ESM-2 de tamano medio con un ajuste especifico, siempre asumiendo la ausencia de garantias documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ESM-2 (33 capas, atencion bidireccional) |
| Parametros totales | 652.357.590 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ESM-2 admite secuencias de hasta 1024 tokens de aminoacidos en su configuracion original) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; compatible con cuantizacion a fp16, bf16 e int8 mediante herramientas externas) |
| Idiomas soportados | no aplica (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de ESM-2, un transformer encoder con atencion bidireccional y embeddings posicionales relativos, disenado especificamente para secuencias de aminoacidos en lugar de texto. La variante `t33_650M` cuenta con 33 capas y en torno a 650 millones de parametros, lo que la situa en el tramo medio de la familia ESM-2 (que va desde 8M hasta 15B parametros). El modelo base original fue entrenado por Meta AI sobre UniRef50 con enmascaramiento de tokens al estilo BERT, y ha demostrado utilidad para prediccion de estructura, contacto entre residuos y efectos de mutaciones.

En cuanto al ajuste fino especifico de este checkpoint, la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset `PFS90`, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje supervisado clasico. El sufijo `leaky10x` sugiere alguna forma de entrenamiento con fuga controlada de informacion o repeticion de datos, pero no se documenta su significado exacto. Tampoco se especifica si se congelaron capas, se anadio una cabeza de clasificacion o se realizo un ajuste completo de los pesos. Todas estas cuestiones quedan como no disponibles.

## Capacidades

- Generacion de representaciones vectoriales (embeddings) de secuencias de proteinas, utiles como features para modelos downstream.
- Prediccion de propiedades por residuo o por secuencia, presumiblemente orientada a anotacion (segun el nombre del repositorio), aunque el tipo exacto de anotacion no esta documentado.
- Enmascaramiento y reconstruccion de aminoacidos (masked language modeling), heredado del preentrenamiento ESM-2.
- Extraccion de representaciones intermedias de las 33 capas para analisis estructural o funcional.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico, ya que no es un modelo conversacional.
- No se documentan capacidades multilingues en el sentido de lenguaje natural; opera sobre el alfabeto de aminoacidos.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Anotacion funcional de proteinas en pipelines bioinformaticos: el modelo puede generar embeddings por secuencia o por residuo que alimenten clasificadores downstream para predecir familia proteica, localizacion subcelular o dominios funcionales, aprovechando que el ajuste esta orientado a anotacion.
- Priorizacion de variantes en estudios geneticos: las representaciones del modelo permiten estimar el impacto de mutaciones aminoacidicas comparando embeddings de secuencia wild-type y mutante, una aplicacion clasica de ESM-2.
- Busqueda de homologia sensible: los embeddings medios de secuencia sirven para recuperar proteinas remotamente relacionadas mediante similitud coseno, complementando herramientas como BLAST en regimenes de baja identidad.
- Filtrado de secuencias en metagenomica: al procesar grandes volumenes de lecturas traducidas, el modelo puede puntuar la plausibilidad de marcos de lectura abiertos y descartar secuencias espurias antes de anotaciones costosas.
- Construccion de datasets etiquetados de forma semi-automatica: dado que el checkpoint esta ajustado para anotacion, puede emplearse para pre-etiquetar secuencias que luego se revisan manualmente, reduciendo el esfuerzo de curaduria.
- Investigacion en representaciones proteicas: como punto de partida para experimentos de probing o fine-tuning adicional sobre tareas especificas, con la ventaja de partir de un ESM-2 de 650M ya ajustado en lugar del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,6 GB solo para pesos, mas activaciones; en la practica conviene reservar entre 4 y 6 GB para secuencias de longitud moderada.
- VRAM estimada en fp16 o bf16: alrededor de 1,3 GB para pesos, con 3-4 GB totales recomendables incluyendo activaciones.
- GPU recomendadas: NVIDIA A100, H100 o L40S para procesamiento por lotes a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia interactiva y lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores), especialmente en fp16.
- Opciones de despliegue: Hugging Face Transformers con la clase `EsmModel` o `EsmForMaskedLM`; exportacion a ONNX Runtime para inferencia optimizada; conversion a GGUF para llama.cpp es tecnicamente posible pero poco habitual en modelos ESM.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente de la longitud de secuencia, el tamano de lote y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| esm2_t33_650M_PFS90_leaky10x (este) | 652M | no disponible | no disponible | Hugging Face, 13 descargas |
| facebook/esm2_t33_650M_UR50D | 650M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| facebook/esm2_t30_150M_UR50D | 150M | 1024 tokens | MIT | Hugging Face, muy extendido |
| facebook/esm2_t36_3B_UR50D | 3B | 1024 tokens | MIT | Hugging Face, requiere GPU de mayor capacidad |

Frente al ESM-2 base de Meta AI, este checkpoint anade un ajuste fino no documentado y pierde la licencia MIT explicita, ademas de contar con una adopcion marginal. Para produccion, el modelo original `facebook/esm2_t33_650M_UR50D` ofrece garantias de licencia y validacion mucho mayores; este ajuste solo resultaria preferible si se verifica empiricamente que mejora en la tarea de anotacion concreta que se pretenda resolver.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no se documentan dataset, objetivo de entrenamiento, hiperparametros ni proceso de evaluacion, lo que impide reproducir o validar el ajuste.
- Licencia no especificada: no queda claro si se permite uso comercial; debe contactarse con el autor antes de integrarlo en productos.
- Riesgo de sobreajuste o fuga de datos: el sufijo `leaky10x` podria indicar contaminacion entre train y test, lo que invalidaria cualquier evaluacion optimista.
- Sesgos de dominio: al derivar de UniRef50, el modelo puede infrarrepresentar proteinas de familias poco secuenciadas, virus, proteinas artificiales o regiones intrinsecamente desordenadas.
- Riesgo de alucinacion biologica: como cualquier modelo de lenguaje de proteinas, puede producir predicciones plausibles pero incorrectas; nunca debe sustituir validacion experimental.
- Contexto limitado a nivel de secuencia: no captura informacion estructural 3D explicita ni interacciones entre cadenas.
- Adopcion minima (13 descargas, 0 likes) y sin mantenimiento documentado; el repositorio se actualizo en diciembre de 2026 pero sin notas de version.
- Pesos en fp32 con 5,2 GB de repositorio, lo que duplica el almacenamiento frente a una version fp16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProteinSequenceAnnotation/esm2_t33_650M_PFS90_leaky10x
- Modelo base ESM-2 650M de Meta AI: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Paper ESM-2 (Lin et al., 2022): https://www.biorxiv.org/content/10.1101/2022.07.20.500902v1
- Repositorio oficial ESM en GitHub: https://github.com/facebookresearch/esm
- Documentacion de Transformers para ESM: https://huggingface.co/docs/transformers/model_doc/esm
