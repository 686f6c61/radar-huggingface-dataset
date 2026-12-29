# Outlier-Ai/Outlier-Quick-26B-MLX-4bit

## Resumen

Outlier Quick 26B (MLX 4-bit) es la conversion a 4 bits en formato MLX del modelo google/gemma-4-26b-a4b-it, realizada por Outlier-Ai sin fine-tuning ni fusion posterior. Se trata de un modelo de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que permite ejecutarlo en Apple Silicon con 24 GB de memoria unificada como minimo. El repositorio ocupa 15,61 GB y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

El modelo resuelve la ejecucion local de un LLM de razonamiento y soporte de herramientas en macOS, sin nube ni conectividad, sobre chips M1, M2, M3 y M4 con Metal. Es relevante porque la cuantizacion 4-bit reduce el peso de un MoE grande hasta un tamano manejable en portatiles y equipos de escritorio Apple, manteniendo (segun el autor) un 81,0% de precision en MMLU sobre una muestra de 200 preguntas.

Forma parte de la gama Outlier para la aplicacion de Mac: Nano 4B y Lite 9B (gratis), Quick 26B y Core 27B (Pro) y conversiones comunitarias Plus y Vision. Las cifras de rendimiento proceden de builds concretas de la aplicacion y no se han vuelto a medir en la version publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base gemma-4-26b-a4b-it |
| Parametros totales | Aproximadamente 26.000 millones (26B-A4B, segun el nombre del modelo base) |
| Parametros activos | Aproximadamente 4.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX 4-bit, pesos safetensors) |
| Idiomas soportados | 15: en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |
| Tamano del repositorio | 15,61 GB |
| Memoria unificada minima | 24 GB (Apple Silicon) |
| Biblioteca / runtime | mlx, mlx-lm |
| Pipeline | text-generation |
| Tipo de modelo | Instruct / chat, con modo de razonamiento y soporte de herramientas |

## Arquitectura y entrenamiento

Es la conversion de pesos (cuantizacion a 4 bits) a MLX del checkpoint google/gemma-4-26b-a4b-it, un modelo de mezcla de expertos con una arquitectura de tipo transformer. El autor indica explicitamente que no se aplico fine-tuning, fusion de pesos ni cambios de arquitectura: el producto final tiene el mismo comportamiento del modelo base y solo varian la precision de los pesos.

No hay informacion en la ficha disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion de los datos, ni sobre el proceso de postentrenamiento (RLHF, DPO o similar). Tampoco se han publicado detalles propios de la conversion MLX mas alla de la cuantizacion a 4 bits y del tamano de descarga de 15,61 GB.

## Capacidades

- Generacion de texto conversacional y instructiva en 15 idiomas.
- Modo de razonamiento (etiquetas think) habilitado en la variante instruida del modelo base.
- Soporte de tool calling / function calling.
- Uso como agente en flujos de varios pasos (multi-step), segun los tags de la ficha.
- Capacidades multilingues: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion 100% local y offline sobre Apple Silicon (Metal), sin enviar datos a la nube.
- Integracion en la aplicacion Outlier para Mac con descarga automatica de estos mismos archivos.

## Casos de uso

- Asistente conversacional privado en macOS: el modelo corre en local sobre la memoria unificada del equipo, sin trafico saliente; el contexto disponible de la API de chat del runtime mlx-lm permite sostener conversaciones de varios turnos, y el formato instructo del base model esta pensado para ese uso.
- Automatizacion de herramientas en escritorio: gracias al soporte de function calling, un script en Python con mlx-lm puede exponer acciones como leer un fichero, ejecutar una busqueda local o llamar a una API interna y dejar que el modelo encadene las llamadas.
- Trabajo de investigacion con datos sensibles: la ejecucion offline evita la necesidad de subir documentacion a servicios externos; util solo si el contexto cabido (longitud no publicada) cubre los documentos a analizar.
- Traduccion y redaccion multilingue en un equipo internacional: cubre los 15 idiomas listados, entre ellos espanol, portugues, frances, aleman, chino, japones, arabe y ruso, en una misma sesion local.
- Prototipado rapido de agentes en un Mac: el comando `python -m mlx_lm.generate` permite probar prompts y herramientas sin aprovisionar GPU ni infraestructura.
- Demos de IA privada en entornos sin conectividad (laboratorios, demostraciones en cliente, auditorias): el peso del modelo (15,61 GB) cabe en el disco de un portatil o Mac mini y no requiere configuracion de red.
- Generacion de codigo y revisión auxiliar en local: el modelo base es instruido y admite tool use, aunque las metricas publicadas (HumanEval no medido, SWE-bench Verified 0/50 con parches vacios) no respaldan desplegarlo como agente de edicion de codigo sin validacion previa.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Test | Resultado | Como se ejecuto |
|---|---|---|
| MMLU | 81,0% (162/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | No medido | — |
| SWE-bench Verified | 0% (0/50; los 50 parches estaban vacios) | Muestra aleatoria de 50 tareas (semilla 42), ciego, sin test patch ni indicacion de fichero, build 1.11.788 |

Advertencias del propio autor: con n=200 una cifra de MMLU puede desviarse hasta 7 puntos en cualquier direccion, y la aplicacion publicada es una build posterior que no ha vuelto a ejecutar estas pruebas. El 0% en SWE-bench Verified indica que, en las condiciones del test, el modelo no genero parches aplicables.

## Requisitos de hardware

- Memoria unificada minima: 24 GB en Apple Silicon, segun el autor.
- Tamano de descarga: 15,61 GB (cuantizacion 4-bit en formato MLX).
- GPU soportadas: chips Apple de la serie M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac mini, Mac Studio) mediante Metal.
- No ejecutable como tal en GPU NVIDIA o AMD: el formato es MLX y la biblioteca mlx-lm esta orientada a Apple Silicon. Para CUDA habria que usar el checkpoint base en safetensors y un runtime distinto, con otros pesos y otra cuantizacion.
- Opciones de despliegue: aplicacion Outlier para Mac (`brew install --cask outlier-host/tap/outlier`), o el runtime mlx-lm (`python -m mlx_lm.generate --model Outlier-Ai/Outlier-Quick-26B-MLX-4bit --prompt "..." --max-tokens 256`).
- Latencia y throughput: no disponible (el autor no publica tokens por segundo ni tiempos de respuesta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Quick 26B (MLX 4-bit) | ~26B totales, ~4B activos (MoE) | No disponible | MMLU 81,0% (n=200, no verificado); SWE-bench Verified 0/50 | Apache 2.0 | Hugging Face + app Outlier (plan Pro) |
| Outlier Core 27B (MLX 4-bit) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face, plan Pro |
| Outlier Lite 9B (MLX 4-bit) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face, gratis |
| Outlier Nano 4B (MLX 4-bit) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face, gratis |
| Outlier Plus 397B (Qwen3.5-397B-A17B, conversion comunitaria) | ~397B totales, ~17B activos | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (mlx-community), plan Pro |
| google/gemma-4-26b-a4b-it (base) | ~26B totales, ~4B activos | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros laboratorios (Llama, Qwen, Mistral en tamano equivalente) no esta disponible: la informacion proporcionada no incluye sus resultados.

## Limitaciones y advertencias

- La unica metrica publicada es MMLU sobre 200 preguntas, con un margen de hasta 7 puntos; no hay HumanEval y la cifra de SWE-bench Verified es 0/50 con los 50 parches vacios, lo que desaconseja su uso como agente de programacion sin pruebas adicionales.
- El autor avisa de que las mediciones corresponden a builds anteriores a la aplicacion publicada y no se han repetido.
- La precision 4-bit puede degradar tareas de codigo o matematicas respecto a los pesos base; la informacion disponible no cuantifica esa perdida.
- La longitud de contexto no se publica: no debe asumirse un valor concreto para casos de uso con documentos largos.
- El formato MLX limita la ejecucion a Apple Silicon; no hay version GGUF ni pesos CUDA en este repositorio.
- Sesgos conocidos: no hay informacion publicada en la ficha sobre sesgos del modelo base.
- Riesgo de alucinacion: no hay informacion publicada; aplica la precaucion habitual en modelos instructivos de 4-bit, especialmente en contexts de agentes y function calling.
- Licencia Apache 2.0: permite uso comercial, pero el autor recuerda que el modelo es obra del laboratorio responsable del checkpoint base y la conversion solo son los pesos.
- La aplicacion Outlier recomienda plan Pro (27% de descuento, 28,47 USD hasta el 31 de enero) para acceder al modelo dentro de la app; el uso directo desde Hugging Face no requiere ese plan.
- Repositorios de investigacion anteriores de la organizacion (Outlier-10B, -40B, -70B, -150B) no se distribuyen en la aplicacion y no deben tratarse como equivalentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks del autor: https://outlier.host/data/outlier-tier-benchmarks-2026-08/?utm_source=huggingface&utm_medium=modelcard
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Plus 397B (comunidad): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (comunidad): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Nota sobre la busqueda web: los resultados obtenidos (outlier.ai, app.outlier.ai, playoutlier.com, outlier.org) corresponden a entidades o productos distintos, sin relacion con Outlier-Ai; no se usan como fuente.
