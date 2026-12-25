# rob-x-ai/Muse-Glimmer-1.5-30B-NVFP4-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Abliterated es una cuantizacion NVFP4 (formato de coma flotante de 4 bits de NVIDIA) del modelo multimodal Muse-Glimmer-1.5-30B en su variante "Uncensored", publicada por el usuario rob-x-ai sobre el repositorio base de AtomicChat. El pipeline declarado es image-text-to-text, por lo que el modelo acepta imagenes y texto como entrada y genera texto. La ficha del repositorio lo etiqueta como "abliterated" y "uncensored", lo que indica que se han eliminado o reducido los mecanismos de rechazo del modelo original.

El modelo esta pensado para ejecutarse en hardware Blackwell de NVIDIA, en particular DGX Spark, mediante cuantizacion NVFP4 generada con ModelOpt. La combinacion de etiquetas (vllm, dflash, endpoints_compatible) sugiere soporte para despliegue en vLLM y posible decodificacion especulativa dFlash. El repositorio ocupa 17,4 GB en disco en formato safetensors y se distribuye bajo licencia Apache 2.0, aunque el acceso esta restringido y requiere aceptar condiciones en Hugging Face.

Su relevancia actual es limitada pero concreta: es una de las pocas variantes disponibles de Muse-Glimmer-1.5-30B en 4 bits NVFP4 para Blackwell, lo que permite ejecutar un modelo de 30.000 millones de parametros con requisitos de memoria muy reducidos. No obstante, la ausencia de datos tecnicos publicados en la informacion disponible obliga a tratar las especificaciones como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (detalles de arquitectura interna no disponibles) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt); etiqueta "8-bit" tambien presente en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,4 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Los tags indican que se trata de un modelo multimodal image-text-to-text de la familia muse_glimmer, version 1.5, con soporte de transformers y vLLM. La denominacion "NVFP4" hace referencia a la cuantizacion en coma flotante de 4 bits de NVIDIA, aplicada mediante ModelOpt sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4.

El proceso de "abliteration" consiste en modificar los pesos del modelo para eliminar la direccion de rechazo aprendida durante el ajuste por alineamiento, de modo que el modelo deje de negarse a responder a determinadas peticiones. Se trata, por tanto, de un ajuste post-entrenamiento sobre la variante Uncensored de AtomicChat, cuyo formato de origen es GGUF (AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF) y que posteriormente se ha recoloreado a NVFP4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La etiqueta "dflash" sugiere soporte de decodificacion especulativa con ese metodo, aunque no hay documentacion disponible.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Conversacion multi-turno (etiqueta "conversational").
- Razonamiento con etiquetas think, segun la convencion habitual de los modelos muse-glimmer; no verificado en la documentacion disponible.
- Posible soporte de tool calling y function calling, no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo sin filtros de rechazo ("abliterated" / "uncensored"), lo que permite responder a peticiones que el modelo original rechazaria.
- Compatibilidad con vLLM y endpoints compatibles (etiqueta "endpoints_compatible").
- Cuantizacion NVFP4 orientada a hardware Blackwell y DGX Spark.

## Casos de uso

- Inferencia local en DGX Spark: el formato NVFP4 esta disenado especificamente para el hardware Blackwell de NVIDIA, de modo que el modelo puede desplegarse en una estacion DGX Spark con 128 GB de memoria unificada sin necesidad de GPU de datacenter.
- Despliegue en vLLM: la etiqueta "vllm" y "endpoints_compatible" indican que puede servirse como endpoint compatible con la API de OpenAI, lo que facilita integrarlo en aplicaciones existentes de chat multimodal.
- Analisis de imagenes en pipelines internos: al aceptar imagen y texto como entrada, sirve para tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados, siempre que se asuma el riesgo de contenido no filtrado.
- Investigacion sobre alineamiento y abliteration: el modelo es util como sujeto de estudio para comparar el comportamiento de un modelo con y sin mecanismos de rechazo, por ejemplo midiendo tasas de negativa o cambios en utilidad.
- Generacion de texto en entornos sin censura de contenido: para casos creativos o de ficcion donde los filtros de rechazo interfieren con el flujo de trabajo, aunque con las advertencias legales correspondientes.
- Pruebas de evaluacion de cuantizacion NVFP4: permite comparar la perdida de calidad de una cuantizacion de 4 bits frente al modelo en BF16 sobre tareas de vision-lenguaje.
- Prototipado de agentes multimodales: combinado con un servidor compatible con API, puede emplearse como cerebro de un agente que interprete capturas de pantalla o imagenes de entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,4 GB en safetensors. Con cuantizacion NVFP4, el modelo deberia caber holgadamente en una GPU con 24 GB de VRAM, aunque la cifra exacta de uso de memoria en ejecucion no esta publicada.
- GPU recomendadas: NVIDIA Blackwell (serie RTX 50, B200) y DGX Spark, segun las etiquetas del repositorio. No se indica compatibilidad con arquitecturas anteriores.
- GPU de consumo: por el tamano del repo (17,4 GB), deberia caber en RTX 4090 (24 GB) y en GPUs de 24 GB o superiores, siempre que el runtime soporte NVFP4; no confirmado.
- Opciones de despliegue: vLLM (etiqueta explicita), transformers (libreria declarada), y posiblemente llama.cpp/Ollama si se converte a GGUF, aunque no se indica en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| rob-x-ai/Muse-Glimmer-1.5-30B-NVFP4-Abliterated | 30B (no verificado) | no disponible | NVFP4 | Apache 2.0 | Restringido |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B (no verificado) | no disponible | GGUF | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (no verificado) | no disponible | NVFP4 | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se han reducido o eliminado los mecanismos de rechazo, por lo que puede generar contenido inapropiado, danino o ilegal. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion.
- Idiomas y contexto desconocidos: no se dispone de informacion sobre la longitud de contexto soportada ni sobre los idiomas cubiertos.
- Cuantizacion de 4 bits: la cuantizacion NVFP4 puede degradar la calidad respecto al modelo en BF16, especialmente en tareas de razonamiento o vision; no hay evaluaciones que lo cuantifiquen.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado en pipelines.
- Licencia Apache 2.0 declarada, pero la variante Uncensored de origen tiene licencia no disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Dependencia de hardware Blackwell: el formato NVFP4 puede no ser ejecutable en GPUs anteriores sin conversion previa.
- El recuento de parametros del nombre (30B) no ha sido verificado por el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/rob-x-ai/Muse-Glimmer-1.5-30B-NVFP4-Abliterated
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base Uncensored GGUF: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
