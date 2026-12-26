# nivhypyr/Contour-C1-95B-A7B-GGUF

## Resumen

Contour C1-95B-A7B es una requantizacion GGUF no oficial en precision mixta del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, desarrollada por Nived Rajendran (@nivhypyr). Se trata de un modelo MoE (mixture of experts) de 98.492.739.295 parametros almacenados y aproximadamente 6.76B parametros activos, disenado para ejecutarse de forma completamente residente en un Mac con Apple Silicon de 64 GB de memoria unificada, sin streaming desde SSD ni crecimiento del swap.

La innovacion principal es la requantizacion guiada por sensibilidad con informacion de activaciones: los pesos de los expertos enrutados se comprimen agresivamente a unos 2.74 bits por peso (formato Q2_K para el 92.9% de los expertos), mientras que los componentes medidos como mas sensibles (atencion, atencion lineal, expertos compartidos, capas densas, embeddings, cabeza de salida y router) conservan su precision original Q8_0 o F32. El resultado es un archivo de 37.5 GB con una media global de 3.05 bits por peso, que incluye la capa de prediccion multi-token (MTP) en el mismo fichero.

Es relevante ahora porque demuestra una via practica para ejecutar modelos MoE de casi 100B parametros en hardware de consumo (Apple M5 Max, 64 GB), con 66.3 tokens/s de generacion declarados, y porque introduce un metodo de compresion selectiva que preserva la calidad en las partes criticas del modelo mientras reduce drasticamente el peso de los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atencion lineal y capa MTP; 28 capas MoE y 4 capas densas |
| Parametros totales | 98.492.739.295 (98.49B) |
| Parametros activos | 6.76B (aproximado, segun model card) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantizacion | Q2_K, MXFP4, Q8_0, F32 (precision mixta; media 3.05 bits/peso) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | GGUF (dos layouts: llama.cpp y ds4) |

## Arquitectura y entrenamiento

El modelo base es `NemoChonk-Nano-95B-A7B-Preview`, publicado por Mistral AI y preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. La arquitectura es un transformer MoE con 28 capas de expertos enrutados y 4 capas densas, e incluye atencion lineal ademas de atencion estandar, expertos compartidos y una capa de prediccion multi-token (MTP) integrada. Los parametros activos rondan los 6.76B, lo que explica el throughput elevado en relacion con el tamano total.

Contour C1 no reentrena el modelo: aplica una requantizacion de precision mixta guiada por sensibilidad, usando informacion de activaciones medidas sobre el propio modelo. Los expertos enrutados (proyecciones up y down) se comprimen a Q2_K en 28 capas MoE y en la capa MTP, salvo las proyecciones down de las capas llama.cpp 10, 12, 13 y 14 (numeracion ds4: 12, 14, 15 y 16), que mantienen MXFP4, el formato nativo de los expertos en el modelo fuente. El resto de componentes (atencion, atencion lineal, expertos compartidos, FFN densos, routers, embeddings y cabeza de salida) se dejan en Q8_0 o F32 sin cambios respecto a la cuantizacion de origen. El paper tecnico describe el metodo, pero el codigo de construccion y el texto de calibracion exacto no se publican, por lo que los ficheros no son reproducibles bit a bit. Los dos ficheros GGUF (llama.cpp y ds4) contienen los mismos pesos cuantizados en layouts distintos, con divergencia KL de 0.0075 (wiki) y 0.0026 (code) y coincidencia top-1 del 98.7% y 99.7% sobre 1.024 posiciones retenidas.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas no detallados en la informacion disponible).
- Razonamiento multi-paso y modo de razonamiento extendido (etiquetas think), heredado del modelo base.
- Generacion de codigo y matematicas, coherente con un modelo de la familia Mistral.
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso.
- Prediccion multi-token (MTP) para decodificacion especulativa, con la capa MTP incluida en el mismo fichero GGUF.
- Ejecucion local en Apple Silicon con memoria unificada de 64 GB sin swap ni streaming desde SSD.

## Casos de uso

- Asistente de codigo en local para desarrolladores: el modelo puede ejecutarse en un Mac de 64 GB con llama.cpp y servir autocompletado y generacion de codigo mediante `llama-server`, aprovechando la capa MTP para acelerar la decodificacion.
- Atencion al cliente automatizada: con 6.76B parametros activos y contexto configurable (el ejemplo usa 32.768 tokens), puede gestionar conversaciones multi-turno con historial largo en un servidor local sin depender de la nube.
- Agentes autonomos con tool calling: integrado en pipelines de agentes que invocan funciones externas (busqueda, calculo, APIs), el modelo puede planificar y ejecutar pasos intermedios gracias a su soporte de function calling.
- Analisis de documentos largos en entornos con requisitos de privacidad: al ejecutarse completamente en local, permite procesar contratos, informes o codigo propietario sin enviar datos a terceros.
- Prototipado de investigacion en compresion de modelos: investigadores pueden usar este GGUF como referencia para comparar tecnicas de cuantizacion guiada por sensibilidad frente a cuantizaciones uniformes.
- Despliegue en estaciones de trabajo Apple Silicon para equipos pequenos: un unico Mac con 64 GB puede servir un modelo de casi 100B parametros a 66.3 tokens/s, suficiente para uso interactivo de varios usuarios.
- Evaluacion de inferencia eficiente en MoE: util para medir el impacto de la precision mixta en calidad (KL, top-1) y rendimiento en distintos motores (llama.cpp y ds4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones son preliminares, de una sola maquina y con conjuntos pequenos o ejecuciones unicas, y remite a la seccion "Evaluation status" antes de fiarse de cualquier cifra. El unico dato de rendimiento declarado es 66.3 tokens/s de generacion en Apple M5 Max.

## Requisitos de hardware

- VRAM/memoria estimada: 37.5 GB de pesos; requiere al menos 64 GB de memoria unificada en Apple Silicon para ejecucion completamente residente sin swap.
- GPU recomendadas: Apple M5 Max con 64 GB (entorno probado); en GPU dedicadas no se especifican requisitos, pero por tamano encaja en A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs con menos de 40 GB de VRAM en una sola tarjeta; seria necesario repartir entre varias GPUs o usar memoria del sistema.
- Opciones de despliegue: llama.cpp (recomendado, requiere soporte NemoChonk, PR #35028 o posterior, probado en commit `3ea58b1`) y ds4 (DwarfStar). El ejemplo de arranque usa `llama-server -m ... -c 32768 -ngl 999 --port 8080`.
- Latencia y throughput: 66.3 tokens/s de generacion en Apple M5 Max segun la model card; no se proporcionan cifras de latencia ni de throughput para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Contour C1-95B-A7B (este) | 98.49B totales / 6.76B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en HF (llama.cpp y ds4) | Requantizacion no oficial de NemoChonk-Nano-95B-A7B-Preview |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 98.49B totales / 6.76B activos | No disponible | mistral-5-ecosystem-open-weight-license | Modelo base en HF | Version original sin cuantizacion de Contour; mayor tamano en disco |
| Modelos MoE de ~100B con ~7B activos (categoria) | ~100B / ~7B | Variable | Variable | Variable | No se dispone de datos concretos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- Lanzamiento de investigacion preliminar (Research Preview v0.1): las cifras provienen de una sola maquina y de conjuntos de evaluacion pequenos o ejecuciones unicas; deben tratarse con cautela.
- Requantizacion no oficial: no esta afiliada ni respaldada por Mistral AI ni por NVIDIA; el modelo base es el unico respaldo de calidad.
- Compresion agresiva de expertos a ~2.74 bits por peso: existe riesgo de degradacion de calidad frente al modelo original, especialmente en tareas sensibles a la precision de los expertos enrutados.
- El codigo de construccion y el texto de calibracion no se publican, por lo que los ficheros no son reproducibles bit a bit.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue concreto.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) debe revisarse antes de cualquier uso comercial; no se detallan los terminos en la informacion proporcionada.
- Dependencia de una version reciente de llama.cpp con soporte NemoChonk (PR #35028 o posterior); versiones antiguas no cargaran el modelo.
- El contexto maximo real no se especifica; el ejemplo de arranque usa 32.768 tokens, pero no se confirma si es el limite del modelo.
- No cabe en GPUs de consumo de 24 GB sin tecnicas de offload o reparto entre varias tarjetas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/nivhypyr/Contour-C1-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper tecnico: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.pdf
- Fuente LaTeX del paper: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.tex
- Motor ds4 (DwarfStar): https://github.com/devteapot/ds4
- Perfil del autor: https://huggingface.co/nivhypyr
