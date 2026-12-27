# Xylolabs/Hy-MT3-1.8B-tt-model

## Resumen
Xylolabs/Hy-MT3-1.8B-tt-model es un paquete de despliegue (no un modelo nuevo de pesos) que permite ejecutar tencent/Hy-MT3-1.8B sobre hardware Tenstorrent Blackhole. Lo mantiene Xylolabs Inc. (autor del repositorio, con copyright compartido con Jiyong Youn, hletrd) y combina scripts, manifiesto y kernels para levantar un servidor HTTP compatible con OpenAI sobre la pila ttnn.

El modelo subyacente es tencent/Hy-MT3-1.8B, un modelo de generación de texto de 1.8B parámetros desarrollado por Tencent. Los pesos no se distribuyen en este repositorio: se cargan desde Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix en formato bfp8 (3.59 GB, revisión 25f3f2b0a1cb). La relevancia de este paquete es que demuestra inferencia funcional de un transformer de 1.8B sobre aceleradores Blackhole (P150, p300, p300x2) con un wrapper que expone API estilo OpenAI.

La versión actual se actualizó el 27 de diciembre de 2026 y añade mensajes de error claros ante peticiones inválidas y conserva las etiquetas de tool calling en las respuestas. La licencia del bundle es Apache-2.0 y los pesos heredan la licencia de tencent/Hy-MT3-1.8B (Apache-2.0).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy-MT3-1.8B); detalle interno no disponible |
| Parametros totales | 1.8B (según nombre del modelo base; desglose no disponible) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | max_model_len = 4224 tokens en el servidor incluido; contexto nativo máximo del base no disponible |
| Tipos de cuantizacion | bfp8 (block float point 8-bit) usado en los pesos; otros formatos no disponibles |
| Idiomas soportados | No disponibles en la información del repositorio |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | bfp8 (pesos cargados desde Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix, 3.59 GB) |

## Arquitectura y entrenamiento
El paquete no documenta la arquitectura interna de tencent/Hy-MT3-1.8B ni su proceso de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO). Lo que sí detalla es la infraestructura de ejecución: tensix-runner y tensix-kernels de Xylolabs, con commits anclados en install.sh, sobre ttnn==0.83.0. Los pesos bfp8 se cargan desde el repositorio Tenstorrent-Tensix asociado, que además publica evaluación de divergencia KL y exactitud de answer-check.

La innovación principal es de despliegue, no de modelado: un manifiesto y scripts que provisionan el entorno (SFPI 7.96.0 en el venv del bundle si hace falta), compilan kernels TT-NN en el primer arranque y exponen un servidor HTTP compatible con OpenAI mediante tt-model-manager. El primer arranque compila kernels; a partir del segundo arranque el tiempo medido baja a 9 segundos con 4 núcleos de un Ryzen 9 9950X.

## Capacidades
- Generación de texto autoregresiva (pipeline text-generation).
- Servidor HTTP compatible con la API OpenAI, por lo que puede conectarse a clientes que hablen ese protocolo.
- Conserva las etiquetas de tool calling emitidas por el modelo en las respuestas (cambios del 27-12-2026).
- Manejo de peticiones inválidas con errores claros tras el último changelog.
- Razonamiento y código no están descritos explícitamente en la información disponible; dependen de las capacidades del modelo base tencent/Hy-MT3-1.8B.
- Soporte multilingüe no disponible en el repositorio.
- Capacidades de visión, audio o modo thinking no disponibles en el repositorio.

## Casos de uso
- Servicio de generación de texto sobre equipos Blackhole: el paquete permite exponer una API estilo OpenAI (puerto 20000 en el ejemplo) para clientes existentes sin reescribir integraciones; encaja porque el servidor ya implementa ese contrato.
- Verificación rápida de despliegue en un acelerador Tenstorrent: tt-model check envía una frase de prueba ("Say hello in one sentence.") y sirve como smoke test en pipelines de instalación de nodos Blackhole P150 o QuietBox 2.
- Prototipos de aplicaciones con contexto de hasta 4.224 tokens: suficiente para tareas en formato prompt+respuesta corto, como reescritura de texto, clasificación, extracción o preguntas puntuales con instrucciones de contexto.
- Flujos con tool calling: el changelog mantiene las etiquetas de herramientas en las respuestas, lo que facilita inspeccionar y depurar llamadas a funciones en integrantes de agentes que hablan OpenAI-compatible.
- Comparación de rendimiento por configuración de chip: la tabla de benchmarks integrada (p150, p300, p300x2) permite dimensionar si conviene un chip, dos o cuatro según la latencia y TTFT objetivo.
- Entorno de evaluación controlado en lab: al ejecutarse en un stack ttnn fijado (0.83.0) y�്ഷc commits anclados, sirve para reproducir experimentos y comparar la divergencia KL frente a la versión de referencia Tenstorrent.
- Desarrollo y pruebas sin GPU NVIDIA: la pila está pensada para Linux x86_64 con TT-KMD >= 2.11 y Blackhole, útil en equipos con esa arquitectura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay métricas de throughput y latencia del servidor sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL=512, OSL=128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT | pp (prefill) | tg (generación) | Potencia (W) | Décima de jul | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 131.7 | 3.888,0 | 79.18 | 52.4 | 0.630 | 1 chip, bfp8 (d4096: 70.46) |
| p300 | 512 | 128 | 1 | 40.7 | 12.592,6 | 74.51 | 89.2 | 1.186 | 2 chips, bfp8 (d4096: 67.61) |
| p300x2 | 512 | 128 | 1 | 42.2 | 12.132,8 | 75.08 | 170.4 | 2.205 | 4 chips, bfp8 (d4096: 67.06) |

La evaluaci&oacute;n de divergencia KL y exactitud de answer-check se publica en el repositorio Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix.

## Requisitos de hardware
- Acelerador: Tenstorrent Blackhole P150 (1 chip) o p300 / p300x2 (2 o 4 chips). No se contempla NVIDIA ni AMD en la documentación.
- Sistema operativo: Linux x86_64; se requiere TT-KMD >= 2.11.
- Memoria de pesos: 3.59 GB en bfp8.
- Plataforma de referencia: QuietBox 2 (4x Blackhole p300c, 180 W TDP).
- Consumo por perfil: 52,4 W en p150, 89,2 W en p300 y 170,4 W en p300x2 (medidos con 1 usuario).
- Software: ttnn==0.83.0, tt-model-manager y SFPI 7.96.0 (provisionado por install.sh).
- Tiempo de arranque: primera ejecución compila kernels TT-NN; la siguiente tardó 9 s con 4 núcleos de Ryzen 9 9950X.
- Servicio: servidor HTTP compatible con OpenAI, limitado a una petición simultánea (max_num_seqs = 1) y max_model_len = 4224.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados frente a otros modelos de tamaño comparable en la información proporcionada. Como referencia estructural, este paquete se diferencia de tener el modelo en formato GGUF o safetensors de PyTorch en que su objetivo es ejecución en Blackhole, no portabilidad general:

| Aspecto | Xylolabs/Hy-MT3-1.8B-tt-model | tencent/Hy-MT3-1.8B (original) | Alternativas genéricas 1.8B-2B |
|---|---|---|---|
| Hardware | Blackhole (P150/p300/p300x2) | No disponible | GPU NVIDIA/CPU |
| Formato | bfp8 en Tenstorrent-Tensix | No disponible | GGUF/safetensors |
| Servidor | OpenAI-compatible, 1 petición, 4.224 ctx | No disponible | vLLM/llama.cpp/Ollama |
| Licencia | Apache-2.0 | apache-2.0 | Variable |
| Rendimiento | Tabla propia (TTFT 40–132 ms) | No disponible | No disponible |

## Limitaciones y advertencias
- Servidor monoproceso: max_num_seqs = 1, por lo que no soporta batched serving ni concurrencia real.
- Ventana de contexto efectiva limitada a 4.224 tokens en este servidor, independientemente del contexto máximo del modelo base.
- No se documentan idiomas soportados ni calidad multilingüe.
- No hay datos publicados de sesgos, alucinación o robustez para este paquete.
- Dependencias frágiles: ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0 y commits fijados en install.sh; versiones distintas pueden romper el arranque.
- El primer arranque tiene coste de compilación de kernels TT-NN, no cuantificado en segundos en la documentación.
- Restricción de hardware: solo Blackhole; no hay soporte para NVIDIA, AMD ni CPU.
- Restricciones de licencia: bundle Apache-2.0; pesos bajo Apache-2.0 de Tencent. No hay restricciones comerciales adicionales declaradas en el repositorio.
- Marcas: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Estado temprano: 0 descargas y 0 likes en Hugging Face en el momento del registro; conviene validar la estabilidad antes de producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-tt-model
- Pesos en formato Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio Xylolabs tensix-bfp-gptq (recursos gráficos): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
