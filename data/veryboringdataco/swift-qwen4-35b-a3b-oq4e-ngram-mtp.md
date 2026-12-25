# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp

## Resumen
Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp es una cuantizacion en formato MLX del modelo multimodal ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva de Qwen/Qwen4-35B-A3B. Mantiene la arquitectura MoE del original, con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token segun la nomenclatura del modelo base, y anade una cabeza de prediccion multi-token (MTP) junto con una tabla n-gram conservada a precision original.

El problema que resuelve es el de servir un modelo de ese tamano en hardware Apple silicon mediante pesos cuantizados de 4 bits (nivel oQ4e), reduciendo el requisito de memoria respecto al checkpoint original. La tabla n-gram supone unos 26 GB del total de 63,4 GB en disco, por lo que se distribuye sin cuantizar para preservar su comportamiento y puede mapearse en memoria desde disco.

Es relevante porque demuestra el ecosistema de cuantizadores especializados (oMLX) aplicados a arquitecturas MoE grandes para Mac, con la vision tower incluida y la MTP intacta. El uso esta pensado para runtimes MLX; oMLX v0.8.6rc2 es el unico entorno probado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Qwen4, multimodal con vision tower, segun el modelo base; contexto y detalles arquitectonicos no disponibles en esta ficha |
| Parametros totales | Aproximadamente 35.000 millones (segun la nomenclatura del modelo base; no verificado en el recuento del repo) |
| Parametros activos | Aproximadamente 3.000 millones por token (segun la nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (oQ nivel 4, variante mejorada con matriz de importancia); los detalles de asignacion de bits por tensor estan en config.json |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (para Apple silicon) |

## Arquitectura y entrenamiento
El modelo es un derivado cuantizado del MoE multimodal ukisai/Swift-Qwen4-35B-A3B, que deriva de Qwen/Qwen4-35B-A3B. La cuantizacion es solo de pesos: no incluye fine-tuning ni cambios en la arquitectura. Se conserva la cabeza de prediccion multi-token (MTP) y la tabla n-gram a precision original.

El proceso de cuantizacion se realizo con oMLX v0.8.6rc2 en nivel oQ4e, que utiliza una matriz de importancia para decidir que tensores reciben mayor precision. La calibracion empleo el conjunto oqe_code_multilingual de 512 tokens por muestra, con 128 muestras iniciales extendidas en bloques de 128 hasta cubrir todos los expertos (maximo 1.024), con semilla 4002. El tamano de grupo es 64. La tabla n-gram representa aproximadamente 26 GB del total y puede mapearse a memoria desde disco en oMLX. Los datos de entrenamiento del modelo base no estan disponibles.

## Capacidades
- Generacion de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Comprension de imagenes y entrada texto-imagen (pipeline image-text-to-text), con vision tower incluida.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Tabla n-gram a precision original para el mecanismo de n-gram decoding.
- Soporte de codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso
- Inferencia local en Mac con chip Apple silicon: el peso total en disco es de 63,4 GB y la cuantizacion oQ4e reduce la memoria necesaria respecto al checkpoint original, lo que permite ejecutar un MoE de unos 35.000 millones de parametros en equipos de escritorio con memoria unificada alta.
- Preguntas y respuestas sobre imagenes: el pipeline image-text-to-text con vision tower incluida permite describir, clasificar o extraer informacion de imagenes dentro de una aplicacion local en macOS.
- Aceleracion de generacion mediante MTP: la cabeza de prediccion multi-token conservada permite al runtime proponer varios tokens por paso, reduciendo la latencia de generacion de texto.
- Recuperacion de n-gramas exactos con la tabla n-gram sin cuantizar: util para aplicaciones que necesitan reproducir secuencias de referencia o plantillas de forma fiel, con la opcion de mapear la tabla desde disco.
- Desarrollo y pruebas de la carga de modelos en oMLX: la configuracion por tensor en config.json sirve para inspeccionar la asignacion de bits oQ4e y validar la integracion de la arquitectura Qwen4 MoE.
- Prototipado de agentes multimodales en local: al ser un modelo MoE con unos 3.000 millones de parametros activos, el coste por token es menor que el de un modelo denso del mismo tamano, adecuado para iteraciones de desarrollo en Mac.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint ocupa 63,4 GB en disco; la tabla n-gram suma aproximadamente 26 GB que pueden mapearse desde disco en lugar de mantenerse en memoria.
- GPU recomendadas: no disponible. El formato es MLX para Apple silicon y el autor indica que solo ha probado oMLX v0.8.6rc2; no se mencionan GPU NVIDIA ni otros aceleradores.
- Compatibilidad con GPU de consumo: no disponible. La naturaleza MLX implica Apple silicon (memoria unificada); no consta en la ficha que funcione en GPUs de consumo NVIDIA.
- Opciones de despliegue: oMLX v0.8.6rc2 (unico runtime probado), con mas de 63,4 GB de disco y la opcion de offload SSD de la tabla n-gram. Otros runtimes MLX no han sido probados. No consta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp (esta ficha) | ~35B totales, ~3B activos (nomenclatura) | No disponible | Safetensors MLX (oQ4e) | Apache 2.0 | Repo publico, 0 descargas, 1 like |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | ~35B totales, ~3B activos (nomenclatura) | No disponible | No disponible | Apache 2.0 | Repo base en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo origen) | ~35B totales, ~3B activos (nomenclatura) | No disponible | No disponible | No disponible | Repo en Hugging Face |
| Otras cuantizaciones oQ del mismo base | ~35B totales, ~3B activos | No disponible | Safetensors MLX | Apache 2.0 | La model card indica que, en la fecha de consulta, esta es la unica variante oQ publicada |

## Limitaciones y advertencias
- La cuantizacion es solo de pesos: no hay fine-tuning ni cambios respecto al modelo base, por lo que las capacidades y limitaciones heredadas del base no se detallan en esta ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; no hay datos de evaluacion del checkpoint cuantizado.
- Idiomas soportados: no disponibles; la calibracion menciona un conjunto "multilingual" pero no se enumeran idiomas.
- Licencia Apache 2.0 permitida para uso comercial, siempre que se respete el texto de LICENSE incluido. Al ser un derivado, se aplican las condiciones del modelo base y de su origen segun sus propias fichas.
- Requiere `trust_remote_code` activado en oMLX, porque el repositorio incluye codigo personalizado de tokenizer y processor del modelo base.
- Solo probado con oMLX v0.8.6rc2; otros runtimes MLX no han sido testados.
- Tamano en disco de 63,4 GB, con aproximadamente 26 GB correspondientes a la tabla n-gram; en consecuencia, el ahorro de memoria depende de activar el offload SSD en oMLX.
- El recuento de parametros no esta verificado por el autor del repositorio; no debe usarse para inferir el tamano real de los pesos.
- No hay resultados de benchmarks ni datos de latencia publicados para este checkpoint.
- El repositorio tenia 0 descargas y 1 like en la fecha de consulta, por lo que el soporte de comunidad y la madurez de la integracion son limitados.

## Enlaces
- Repo principal: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
- Licencia (LICENSE): https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp/blob/main/LICENSE
