# Noufita/WIFAQ-Muse-Glimmer-30B-NF4-v01

## Resumen

WIFAQ-Muse-Glimmer-30B-NF4-v01 es un derivado cuantizado en 4 bits del modelo base meta-models/Muse-Glimmer-30B, publicado por el usuario Noufita en Hugging Face. Se trata de una cuantizacion NF4 con doble cuantizacion generada mediante bitsandbytes, sin entrenamiento adicional, pensada para reducir la huella de memoria del modelo original y facilitar su ejecucion en hardware con VRAM limitada. La nomenclatura "30B" indica que el modelo original tiene aproximadamente 30000 millones de parametros, aunque el recuento no esta verificado en la ficha.

El modelo se publica bajo licencia Apache 2.0 y con la etiqueta de modelo cuantizado, manteniendo una relacion directa con el checkpoint de origen identificado por la revision `1b461a261934254dc8f8a1cdce71687c72498b50`. Su interes practico reside en ofrecer una version 4 bits verificada (18,057 GiB segun el autor) de un modelo de 30B, lo que permite desplegarlo en configuraciones de una sola GPU de gama alta o en consumer GPUs de gran capacidad VRAM.

La ficha del autor la describe explicitamente como una derivacion de investigacion ("development research only"), lo que condiciona su uso en produccion. No se han documentado capacidades especificas, idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de meta-models/Muse-Glimmer-30B) |
| Parametros totales | aproximadamente 30B segun nomenclatura (recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (4 bits) con doble cuantizacion, mediante bitsandbytes |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado NF4, compute dtype BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente no se detalla en la informacion disponible y se hereda integramente del modelo base meta-models/Muse-Glimmer-30B. La unica transformacion aplicada en este repositorio es la cuantizacion NF4 con doble cuantizacion implementada con bitsandbytes, manteniendo BF16 como dtype de computo. No se realizo entrenamiento adicional ni ajuste fino tras la cuantizacion, por lo que el modelo debe considerarse un checkpoint cuantizado puro del original.

El autor declara una verificacion del checkpoint con un tamano de 18,057 GiB, y el repositorio ocupa 19,4 GB, lo que es coherente con pesos en 4 bits para un modelo de ~30B de parametros (en BF16 sin cuantizar ocuparia aproximadamente 60 GB). Se desconoce el numero de tokens de entrenamiento, la composicion del dataset y si el modelo base empleo tecnicas como RLHF o DPO.

## Capacidades

- Al no publicarse informacion especifica sobre las capacidades del derivado, estas son las inherentes al modelo base meta-models/Muse-Glimmer-30B, no documentadas en esta ficha.
- No disponible: generacion de texto, razonamiento, codigo, matematicas o vision.
- No disponible: soporte de tool calling o function calling.
- No disponible: soporte de agentes o razonamiento multi-paso.
- No disponible: capacidades multilingues.
- No disponible: modos especiales como thinking mode, vision o audio.

La cuantizacion NF4 introduce una degradacion potencial de la calidad numerica frente al modelo en BF16, que debe evaluarse en cada caso de uso.

## Casos de uso

- Despliegue en investigacion con recursos limitados: el checkpoint NF4 permite cargar un modelo de ~30B en una unica GPU con al menos 24-48 GB de VRAM, facilitando experimentos que en BF16 requeririan hardware de gama superior.
- Evaluacion comparativa de cuantizacion: util como referencia para medir la perdida de calidad entre BF16 y NF4 con doble cuantizacion en tareas de generacion del modelo base.
- Prototipado de aplicaciones de generacion de texto: al ser un derivado directo del base, puede emplearse como sustituto ligero en fase de desarrollo antes de pasar a una version mas pesada.
- Inferencia local en estaciones de trabajo: el formato bitsandbytes permite ejecutar el modelo con bibliotecas compatibles (transformers + bitsandbytes) en entornos de desarrollo con GPU consumer de gran capacidad.
- Ajuste fino con tecnicas de bajo rango (LoRA/QLoRA): los pesos NF4 suelen servir de base para adaptaciones eficientes en memoria, aunque esto no esta documentado por el autor en esta ficha.
- Reproducibilidad de investigacion: al publicarse la revision exacta del modelo base, el checkpoint permite reproducir resultados de estudios sobre cuantizacion 4 bits.

Nota: el uso en produccion esta restringido por la etiqueta "development research only" del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GiB solo para pesos (segun el autor, 18,057 GiB). Con cache KV y overhead de runtime, se recomienda al menos 24 GiB para secuencias moderadas; el margen depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: GPUs con 24 GB o mas, como RTX 3090/4090, A6000, L40S, A100 40GB/80GB o H100. Para el modelo sin cuantizar el requisito seria sensiblemente mayor.
- Compatibilidad con consumer GPU: posible en RTX 3090, RTX 4090 y graficas con 24 GB o mas, siempre que la longitud de contexto y el overhead del runtime lo permitan.
- Opciones de despliegue: al estar en formato bitsandbytes (NF4), el despliegue natural es transformers junto con bitsandbytes. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; llama.cpp y Ollama no consumen pesos bitsandbytes directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| WIFAQ-Muse-Glimmer-30B-NF4-v01 | ~30B (no verificado) | no disponible | NF4 (4 bits) | Apache 2.0 | Derivado cuantizado, research only |
| meta-models/Muse-Glimmer-30B | ~30B (no verificado) | no disponible | BF16 | no disponible | Modelo base original |
| Otros modelos de ~30B cuantizados en NF4 | no disponible | no disponible | NF4 | variable | Comparativa no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento con alternativas.

## Limitaciones y advertencias

- Uso restringido: la model card indica "development research only", por lo que no se recomienda su uso en produccion sin evaluacion adicional.
- Calidad numerica: la cuantizacion NF4 con doble cuantizacion puede degradar ligeramente la precision frente al modelo base en BF16.
- Recuento de parametros no verificado: el tamano de 30B procede de la nomenclatura y no ha sido confirmado en la ficha.
- Ausencia de documentacion: no se detallan idiomas, contexto, arquitectura ni capacidades del modelo base en este repositorio.
- Riesgo de alucinacion: al no haber evaluaciones publicadas, no hay datos sobre fiabilidad factual del derivado.
- Compatibilidad de despliegue: el formato bitsandbytes limita las opciones de runtime comparado con formatos GGUF.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Noufita/WIFAQ-Muse-Glimmer-30B-NF4-v01
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Revision de origen: `1b461a261934254dc8f8a1cdce71687c72498b50`
