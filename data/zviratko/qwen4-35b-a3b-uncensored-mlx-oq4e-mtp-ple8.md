# zviratko/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP-ple8

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP-ple8 es una cuantizacion en formato MLX de 4 bits del modelo Qwen4-35B-A3B-Uncensored, publicado por el usuario zviratko. El modelo base es un ajuste sin censura (uncensored) de la familia Qwen4, con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros con aproximadamente 3.000 millones de parametros activos por token, segun indica el nombre del modelo. Esta version concreta ha sido convertida con el cuantizador en streaming oMLX, conservando la cabeza MTP (multi-token prediction) nativa.

El modelo esta pensado para ejecucion local en hardware Apple Silicon mediante la libreria MLX, y su pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen y texto. La variante "ple8" introduce un cambio local concreto: la tabla de embeddings N-gram de la capa 1 PLE (128 shards) se ha sustituido por la tabla de 8 bits con agrupacion de 32 del modelo mlx-community/Qwen4-35B-A3B-oQ8e-mtp, es decir, la tabla original sin ajustar de Qwen. El resto de tensores mantiene la cuantizacion oQ4e (4 bits con precision por tensor).

La relevancia de esta ficha es limitada pero concreta: se trata de una publicacion reciente (diciembre de 2026) sin descargas ni likes, sin model card detallada y sin datos de benchmarks. Resulta util como referencia para quienes quieran ejecutar un modelo MoE multimodal sin censura en Mac con MLX, pero la informacion disponible sobre su entrenamiento, idiomas y rendimiento es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun tag qwen4_moe; detalles no disponibles |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre); no confirmado en la informacion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4e, precision por tensor) con tabla PLE de 8 bits grupo 32; formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 45,5 GB |
| Modalidad | image-text-to-text (entrada imagen y texto) |
| Cabeza MTP | Si, conservada (multi-token prediction nativa) |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored (revision 5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), tal como indica el tag qwen4_moe y el sufijo A3B del nombre, que en la convencion de Qwen denota aproximadamente 3.000 millones de parametros activos sobre un total nominal de 35.000 millones. El pipeline image-text-to-text implica un codificador visual integrado, aunque la informacion disponible no detalla su estructura ni el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El modelo base es un ajuste "uncensored" de OpenUncensored, lo que implica que se ha eliminado o reducido el alineamiento de rechazo del modelo original; no se dispone de detalles sobre ese proceso.

La innovacion tecnica documentada es la cuantizacion oQ4e-MTP mediante el cuantizador en streaming oMLX, que asigna precision por tensor y conserva la cabeza MTP (multi-token prediction) nativa del modelo, lo que permite decodificacion especulativa integrada para acelerar la generacion. El cambio local "ple8" sustituye la tabla de embeddings N-gram de la capa 1 PLE (128 shards) por la tabla de 8 bits con agrupacion de 32 del modelo oQ8e de mlx-community, presumiblemente para mejorar la fidelidad de esa capa concreta a costa de un pequeno aumento de tamano. El autor indica que la configuracion, el inventario de tensores y las sumas de verificacion fueron comprobados.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de entrada multimodal imagen-texto, segun el pipeline declarado.
- Decodificacion con cabeza MTP nativa, que permite prediccion de multiples tokens por paso.
- Ajuste sin censura: menor probabilidad de rechazo ante peticiones que el modelo original rechazaria.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion; la model card no menciona etiquetas think.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion de 4 bits permiten cargar el modelo en equipos con memoria unificada alta, sin depender de CUDA ni de servicios en la nube.
- Investigacion sobre alineamiento y censura: al ser un modelo sin censura, sirve para estudiar como varia el comportamiento de rechazo respecto al modelo original en tareas de evaluacion de seguridad.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite experimentar con descripcion de imagenes y preguntas sobre contenido visual en local.
- Generacion de texto creativo sin filtros: util para escritura de ficcion o guiones donde los rechazos del modelo alineado resultan un obstaculo.
- Evaluacion de tecnicas de cuantizacion: la variante ple8 con tabla PLE de 8 bits permite comparar la fidelidad de la capa de embeddings frente a la version oQ4e estandar.
- Pruebas de decodificacion especulativa: la cabeza MTP conservada permite medir aceleraciones de throughput en MLX frente a decodificacion autoregresiva clasica.
- Desarrollo de pipelines de datos sinteticos: generacion masiva de texto en local sin coste por token de API, con la advertencia de que la falta de alineamiento exige filtrado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 45,5 GB, por lo que se recomienda un minimo de 48 GB de memoria unificada para cargar los pesos; con overhead de inferencia, 64 GB o mas es aconsejable.
- Hardware objetivo: Apple Silicon con MLX (series M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). No es compatible con CUDA de forma nativa en este formato.
- GPU consumer: cabe en Mac Studio con 64 GB o 128 GB de memoria unificada; en MacBook Pro de 48 GB es ajustado y puede requerir descarga de capas.
- Despliegue: libreria MLX con soporte de Qwen4 y de la cabeza MTP integrada (oMLX). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; la cabeza MTP deberia mejorar el throughput frente a decodificacion estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zviratko/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP-ple8 | 56,8B (segun safetensors); ~3B activos | no disponible | MLX safetensors 4 bits | Apache 2.0 | Tabla PLE de 8 bits, MTP conservada |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B nominales; ~3B activos | no disponible | safetensors sin cuantizar | Apache 2.0 | Modelo base sin cuantizar |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 35B nominales; ~3B activos | no disponible | MLX safetensors 8 bits | Apache 2.0 | Version de 8 bits con MTP; origen de la tabla PLE |

## Limitaciones y advertencias

- Ausencia total de model card detallada: no hay informacion sobre datos de entrenamiento, idiomas, contexto ni evaluaciones, lo que dificulta validar su calidad en produccion.
- Modelo sin censura: puede generar contenido ofensivo, ilegal o danino; requiere filtrado y moderacion propios antes de cualquier despliegue publico.
- Discrepancia de parametros: el nombre indica 35B pero safetensors reporta 56,8B; conviene verificar el inventario de tensores antes de asumir requisitos de memoria.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks no se puede acotar su magnitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base sin censura puede incumplir politicas de plataformas o normativas sectoriales.
- Compatibilidad limitada: solo MLX; no hay garantia de conversion a GGUF ni de funcionamiento en CUDA.
- Fiabilidad de la publicacion: cero descargas y cero likes en el momento de la consulta; es un artefacto reciente y no validado por la comunidad.
- El cambio ple8 mezcla una tabla de otro modelo (oQ8e), lo que puede introducir diferencias de comportamiento no documentadas respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP-ple8
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- Origen de la tabla PLE: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
