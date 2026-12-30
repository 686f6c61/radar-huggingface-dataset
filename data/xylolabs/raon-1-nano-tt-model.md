# Xylolabs/Raon-1-nano-tt-model

## Resumen

Raon-1-nano-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo de lenguaje KRAFTON/Raon-1-nano sobre un chip Blackhole P150 de Tenstorrent, mediante un servidor HTTP compatible con la API de OpenAI y el stack tensix-runner sobre ttnn 0.83.0. No se trata de un modelo entrenado desde cero, sino de un envoltorio de inferencia con pesos cuantizados en bfp8 y scripts de gestión (tt-model-manager) que simplifican la puesta en marcha.

El interés principal radica en su uso como puerta de entrada a inferencia de LLM en aceleradores no convencionales (Tensix/Blackhole) fuera del ecosistema CUDA. El bundle publica pesos empaquetados de 5,66 GB en bfp8, una plantilla de chat con modo de razonamiento desactivable mediante etiquetas think, y soporte de tool calling, todo bajo licencia apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base KRAFTON/Raon-1-nano; detalle no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp8 (bfp8-packed); cuantizacion GPTQ parcial según el repositorio tensix-bfp-gptq |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp8-packed (5,66 GB); carga desde Xylolabs/Raon-1-nano-Tenstorrent-Tensix |
| Modelo base | KRAFTON/Raon-1-nano (fine-tune) |
| Motor de inferencia | tensix-runner sobre ttnn 0.83.0, servidor HTTP compatible OpenAI |
| Hardware objetivo | Blackhole P150 (1 chip), TT-KMD >= 2.11, Linux x86_64 |

## Arquitectura y entrenamiento

El modelo subyacente es KRAFTON/Raon-1-nano, del que no se dispone en la información proporcionada de detalles sobre arquitectura interna, número de capas, dimensión de embeddings, número de parámetros ni composición del corpus de entrenamiento. Los tags del paquete sugieren un objetivo de cuantización en bfp8 junto con GPTQ (repo `tensix-bfp-gptq`), lo que implica un proceso de compresión de pesos destinado a ejecutarse sobre matrices Tensix de Blackhole.

El paquete de despliegue compila kernels TT-NN por cada longitud de prompt en un directorio `.tt-cache` en el primer arranque, lo que introduce una fase de calentamiento inicial proporcional al número de longitudes distintas de prompt que se vayan a servir. La plantilla de chat incorpora un modo de razonamiento desactivado por defecto que puede activarse enviando `"chat_template_kwargs": {"enable_thinking": true}` en la petición. No se documenta aquí si hubo RLHF, DPO o preentrenamiento con datos sintéticos.

## Capacidades

- Generación de texto en formato chat, con plantilla conversacional multirronda.
- Modo de razonamiento opcional mediante etiquetas think (desactivado por defecto, activable por petición).
- Soporte de tool calling / function calling, con devolución de tipos de argumento según el changelog del 30 de diciembre de 2026.
- Streaming de respuestas con soporte de listas y ocultación de cadenas de parada.
- Servidor HTTP compatible con la API de OpenAI para integración directa en clientes existentes (vLLM-like).
- Número de secuencias simultáneas limitado a 1 (`max_num_seqs = 1`), lo que implica procesamiento estrictamente secuencial.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servidor de perfil bajo en hardware Tenstorrent: despliegue de un asistente conversacional interno en un único chip Blackhole P150 sin GPU CUDA, con `tt-model serve` exponiendo un endpoint OpenAI que encaja con clientes como LangChain, Continue o SDK de OpenAI.
- Prototipado de pipelines de agentes con tool calling: el paquete soporta verificación directa de funciones mediante `tt-model check --tools`, útil para testear integraciones de function calling antes de migrar a un servidor de producción.
- Investigación en cuantización bfp8 sobre Tensix: al ser un bundle reproducible con pesos bfp8 packed y kernels compilados por longitud de prompt, sirve como base experimental para medir precisión y overhead de compilación frente a cuantizaciones fp16/bf16.
- Evaluación de rendimiento en arquitecturas no CUDA: útil para equipos que comparan latencia y precisión de un LLM pequeño en Blackhole frente a A100/H100 o GPU de consumo, con el benchmark publicado en el repo Tenstorrent-Tensix.
- Asistente personal offline con ventana de 4224 tokens: adecuado para consultas cortas, resumen de documentos breves o clasificación puntual en un entorno de laboratorio sin conexión a Internet.
- Servicio de clasificación o extracción estructurada de baja concurrencia: con una sola secuencia activa y tool calling funcional, puede atender tareas de extracción de campos a partir de formularios cortos expedidos por lotes externos.
- Test de integración de tt-model-manager: el paquete incluye manifiesto y scripts pull/serve/check/stop, por lo que puede servir como caso de referencia para validar despliegues en Blackhole P150 en CI o en entornos de evaluación de hardware Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a Xylolabs/Raon-1-nano-Tenstorrent-Tensix para las mediciones de rendimiento y precisión, pero no las reproduce; no se han podido consultar desde esta ficha.

## Requisitos de hardware

- VRAM/DRAM: no aplica en el sentido tradicional; el modelo se ejecuta sobre 1 chip Blackhole P150 con pesos bfp8 packed de 5,66 GB.
- GPU recomendadas: no usa GPU; requiere chip Tenstorrent Blackhole P150. No es compatible con CUDA (A100, H100, RTX 4090).
- Sistemas de consumo: no es desplegable en GPU de consumo; el hardware mínimo es un Blackhole P150 (producto QuietBox2 en los tags).
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisionado por `install.sh` en el venv del bundle), ttnn 0.83.0.
- Opciones de despliegue: `tt-model serve` con servidor HTTP compatible OpenAI, `max_num_seqs = 1`, `max_model_len = 4224`. No soporta vLLM, llama.cpp, Ollama ni TGI fuera del binario del bundle.
- Latencia y throughput: no disponibles. La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia de arranque proporcional al número de longitudes de prompt distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-tt-model | no disponible | 4224 tokens | Blackhole P150 (1 chip) | Apache-2.0 | Hugging Face, bundle tt-model |
| KRAFTON/Raon-1-nano (modelo base) | no disponible | no disponible | GPU estándar | Apache-2.0 | Hugging Face |
| Xylolabs/Raon-1-nano-Tenstorrent-Tensix (pesos) | no disponible | no disponible | Blackhole P150 | Apache-2.0 (herencia del base) | Hugging Face |

No se dispone de información sobre modelos de terceros comparables (mismo tamaño o misma tarea sobre hardware Tenstorrent) en los datos proporcionados.

## Limitaciones y advertencias

- Concurrencia limitada a 1 petición simultánea (`max_num_seqs = 1`), por lo que no es adecuado como backend multiusuario sin replicación.
- Ventana de contexto reducida a 4224 tokens; descarta casos de uso con documentos largos o conversaciones extendidas.
- El primer arranque compila kernels TT-NN específicos por longitud de prompt en `.tt-cache`, lo que produce latencia inicial y puede consumir espacio en disco de forma acumulativa.
- Requiere Linux x86_64, driver TT-KMD >= 2.11 y el paquete SFPI 7.96.0; no funciona en macOS, Windows ni en entornos sin chip Tenstorrent.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- No afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Riesgo de alucinación no evaluado en la información disponible; el modelo base y el proceso de cuantización bfp8 pueden degradar precisión frente al checkpoint original (no se publican cifras aquí).
- Licencia Apache-2.0 en scripts y manifiesto; los pesos heredan la licencia de KRAFTON/Raon-1-nano (apache-2.0). Es responsabilidad del usuario verificar la licencia del modelo base antes de uso comercial.
- No se han documentado sesgos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-tt-model
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/raon-1-nano-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/5d1b86997567325370c8ed38b3a2eea6120818a8
- Repositorio tensix-bfp-gptq (referenciado por las imágenes del banner): https://github.com/XylolabsInc/tensix-bfp-gptq
