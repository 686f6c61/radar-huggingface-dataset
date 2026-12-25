# Xylolabs/Qwen3-1.7B-tt-model

## Resumen

Xylolabs/Qwen3-1.7B-tt-model es un bundle de despliegue que empaqueta los pesos cuantizados en formato bfp8-packed del modelo Qwen/Qwen3-1.7B de Alibaba junto con el código y la configuración necesarios para ejecutarlo como servidor de chat de texto sobre un único chip Tenstorrent Blackhole. Lo publica el usuario Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc.

El problema que resuelve es la puesta en marcha reproducible de un modelo de 1.700 millones de parámetros sobre aceleradores Tensix en Linux x86-64: el bundle fija las versiones de TT-NN (0.83.0) y SFPI (7.96.0), el tokenizer, la plantilla de chat y el launcher, de modo que basta un `tt-model pull` seguido de `tt-model serve` para exponer el modelo en el puerto 20000.

Su relevancia es acotada pero específica: es una de las escasas vías documentadas para servir Qwen3-1.7B sobre hardware Blackhole (P150/QuietBox 2) mediante los proyectos tensix-runner y tensix-kernels. El modelo subyacente es un transformer denso de 1.700 millones de parámetros con licencia Apache-2.0; el bundle hereda esa licencia para los pesos y publica su propio código también bajo Apache-2.0. No se han publicado especificaciones de contexto, idiomas ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-1.7B); corazón de cómputo mapeado a kernels Tensix |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfp8-packed (formato de bloque de punto flotante de 8 bits propio de Tensix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | bfp8-packed, empaquetado para tt-model-manager |

## Arquitectura y entrenamiento

El checkpoint es un reempaquetado de Qwen/Qwen3-1.7B: no hay un re-entrenamiento propio de Xylolabs documentado en la información disponible, sino una conversión de los pesos del modelo base Qwen3 a formato bfp8-packed compatible con el flujo de tt-model-manager. El modelo Qwen3-1.7B es un transformer decoder-only denso de 1.700 millones de parámetros; el bundle no aporta detalles adicionales sobre la composición del dataset de entrenamiento, el número de tokens vistos ni las etapas de post-entrenamiento (RLHF, DPO) del modelo original.

La innovación técnica del bundle es de despliegue, no de modelado: los pesos se empaquetan en bfp8 (bloques de punto flotante de 8 bits) para ejecutarse sobre los núcleos Tensix de un chip Blackhole, con kernels y runner propios (tensix-kernels y tensix-runner) fijados por commit en el script de instalación. El bundle incluye tokenizer y plantilla de chat, de modo que el cliente puede enviar mensajes en texto plano contra la API de chat expuesta por el servidor. La información disponible no documenta técnicas de decodificación especulativa, atención lineal ni modos de razonamiento explícitos, más allá de los que pueda conservar el modelo base.

## Capacidades

- Generación de texto y conversación de chat multi-turno a través de la API de chat del servidor.
- Razonamiento y matemáticas básicas; la propia tarjeta propone como comprobación de humo la pregunta «What is 17 * 24?».
- Capacity de tool calling: el bundle incluye una comprobación `tt-model check --no-tools`, lo que implica que el flujo de herramientas existe pero puede desactivarse; el detalle de soporte de function calling no está documentado.
- Compatibilidad con agentes de código: la tarjeta ofrece un prompt listo para que un agente de programación ejecute la instalación y el despegue del servidor.
- Multilingüismo: no disponible (el modelo base Qwen3 cubre múltiples idiomas, pero el bundle no declara la lista).
- Modo de pensamiento, visión o audio: no documentados en la tarjeta.

## Casos de uso

- Servidor de chat local sobre Blackhole: levantar `tt-model serve` en el puerto 20000 permite atender peticiones de chat en texto plano desde una segunda terminal o desde una aplicación cliente, con un único chip.
- Validación de hardware Tensix: la comprobación `tt-model check --no-tools "What is 17 * 24?"` sirve como test de humo reproducible para verificar que el chip, TT-NN y los kernels están correctamente desplegados.
- Orquestación con agentes de programación: el prompt de arranque para agentes permite delegar el `install.sh`, el `pull` y el `serve` a un asistente de código, útil en laboratorios que reconstruyen el entorno con frecuencia.
- Inferencia de bajo consumo en estaciones de trabajo x86-64 Linux: el despliegue sobre un solo chip Blackhole aleja la carga del stack CUDA y concentra el modelo en un acelerador dedicado.
- Prototipado de pipelines de IA con pesos cuantizados: el formato bfp8-packed permite evaluar el impacto de la cuantización de bloques de 8 bits en un modelo de 1.700 millones de parámetros antes de comprometerse con una arquitectura mayor.
- Reproducibilidad de experimentos: los commits de tensix-runner y tensix-kernels quedan fijados en el script de instalación, lo que facilita replicar un resultado concreto en un entorno de investigación.
- Integración como backend de texto en entornos de demostración: al exponerse como servidor HTTP con API de chat, puede conectarse a interfaces web o scripts que esperan un endpoint compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta solo propone una pregunta de comprobación (`What is 17 * 24?`) y no reporta MMLU, HumanEval, GSM8K ni métricas de latencia o throughput.

## Requisitos de hardware

- Acelerador: un único chip Tenstorrent Blackhole (etiquetas de la tarjeta: `blackhole`, `p150`, `quietbox2`).
- Sistema operativo y CPU: Linux x86-64 con el chip instalado.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por el script `install.sh`; el launcher usa tensix-runner y tensix-kernels con commits fijados.
- Puertos: el servidor de chat se expone en el puerto 20000 con `tt-model serve ... --port 20000`.
- VRAM o memoria HBM estimada: no disponible en la información proporcionada.
- GPUs CUDA recomendadas (A100, H100, RTX 4090): no aplica a este bundle, que está orientado a Blackhole; no se documenta una ruta CUDA.
- Despliegue: tt-model-manager (`tt-model pull` y `tt-model serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-tt-model | 1.700 M | No disponible | Apache-2.0 | Blackhole (Tensix) | Hugging Face, tt-model-manager |
| Qwen/Qwen3-1.7B | 1.700 M | No disponible en la información proporcionada | Apache-2.0 | GPU CUDA, CPU | Hugging Face (modelo base) |
| Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix | 1.700 M | No disponible | No disponible | Blackhole (Tensix) | Hugging Face (origen de los pesos bfp8-packed) |

## Limitaciones y advertencias

- El bundle está marcado como proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha compañía.
- Requiere hardware Blackhole y Linux x86-64; no es ejecutable en GPU CUDA ni en Mac, al menos según la documentación disponible.
- La cuantización bfp8-packed es específica de Tensix: los pesos no son directamente reutilizables en otros runtimes sin conversión.
- Riesgo de alucinación inherente a un modelo de 1.700 millones de parámetros; no hay benchmarks ni calibración publicada para este bundle.
- Longitud de contexto, idiomas y capacidad real de tool calling no están documentados en la tarjeta; no deben asumirse en producción.
- Las versiones de TT-NN y SFPI están fijadas, lo que puede retrasar la adopción de correcciones posteriores de la pila de software.
- Uso comercial: permitido bajo Apache-2.0 tanto para el código del bundle como para los pesos, sin restricciones adicionales indicadas.
- El proyecto presenta 0 descargas y 0 «likes» en el momento de redactar la ficha: la madurez y el soporte comunitario son mínimos.

## Enlaces

- [Xylolabs/Qwen3-1.7B-tt-model](https://huggingface.co/Xylolabs/Qwen3-1.7B-tt-model)
- [Qwen/Qwen3-1.7B (modelo base)](https://huggingface.co/Qwen/Qwen3-1.7B)
- [Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix (origen de bfp8-packed/weights)](https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix/tree/4d6f8cd2b813f8089ac8fafd140822ba0315c554/bfp8-packed)
- [tenstorrent/tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
- [XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [XylolabsInc/tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
