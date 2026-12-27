# Xylolabs/Inkling-2-Mini-tt-model

## Resumen

Inkling-2-Mini-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs para ejecutar el modelo thinkingmachines/Inkling-2-Mini sobre un chip Tenstorrent Blackhole P150. No es un modelo entrenado desde cero: es una integración de inferencia que combina scripts, manifiesto y pesos cuantizados en formato bfp4 (52,16 GB) alojados en el repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix, servidos mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0 con un servidor HTTP compatible con la API de OpenAI.

El modelo base es un transformer de arquitectura MoE de 40 capas con 4 bucles (el README menciona un grafo de decodificación "40-layer x 4-loop MoE"). La relevancia de esta ficha radica en que documenta un caso de portabilidad de un MoE a hardware no convencional (aceleradores Tensix) y en que advierte explícitamente de un fallo conocido en el bundle actual: el runner fijado intercambia las matrices gate y up de cada experto, lo que provoca respuestas repetitivas. El autor recomienda no servir el paquete hasta que exista una versión corregida que pase una prueba de chip.

Licencia Apache-2.0 tanto para el bundle como para los pesos del modelo base. El proyecto es una iniciativa comunitaria independiente y no está afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 4 bucles en el grafo de decodificacion segun el README) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1280 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos bfp4 en el repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix (52,16 GB); bundle con scripts y manifiesto |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini emplea una arquitectura de mezcla de expertos (MoE). El paquete de Xylolabs organiza la decodificación como un grafo de 40 capas repetido en 4 bucles y utiliza un búfer de traza de dispositivo de 256 MiB para dicho grafo. Los pesos se distribuyen cuantizados en bfp4 (bloque flotante de 4 bits), una representación orientada a los bloques Tensix de Tenstorrent, lo que reduce el peso total del artefacto a 52,16 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones de entrenamiento específicas en la información proporcionada. La integración de Xylolabs se apoya en tensix-runner y tensix-kernels (con commits fijados en install.sh) sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con OpenAI.

## Capacidades

- Generación de texto en modo servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling: el changelog del 2026-12-27 indica que se reconocen las llamadas a herramientas, que los resultados de herramientas se devuelven en el formato propio del modelo y que las etiquetas de herramientas en las respuestas se conservan.
- Manejo de errores claros para peticiones mal formadas.
- Capacidad de procesamiento de prompts con longitud de entrada de hasta 512 tokens en el perfil medido y longitud de salida de hasta 128 tokens.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Evaluación de portabilidad de MoE a aceleradores Tensix: el bundle permite medir el comportamiento de Inkling-2-Mini en Blackhole P150 con un único chip, útil para equipos que estudian el rendimiento de hardware no convencional frente a GPUs.
- Pruebas de integración de API compatible con OpenAI: el servidor expone un endpoint estándar, de modo que se puede conectar un cliente existente y validar el soporte de tool calling en un entorno Tenstorrent.
- Investigación de cuantización bfp4: los pesos bfp4 de 52,16 GB sirven para estudiar la divergencia KL y la precisión de respuesta frente al modelo base en fp16/bf16 (los datos están referenciados en el repositorio Tenstorrent Tensix).
- Desarrollo de kernels Tensix: los repositorios tensix-runner y tensix-kernels permiten iterar sobre la decodificación MoE (40 capas x 4 bucles) con un búfer de traza de 256 MiB.
- Laboratorio de bajo consumo: el perfil medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP) reporta 38,4 W y 7,764 J/token, cifras relevantes para estudios de eficiencia energética en inferencia.
- Docencia y reproducción de entornos: el flujo de descarga con hf download y el quickstart para agentes facilitan la reproducción de un despliegue completo en un entorno controlado.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 177162,6 | 2,9 | 4,80 | 38,4 | 7,764 | 1-chip bfp4 |

La medición se realizó en un QuietBox 2 (4x Blackhole p300c, 180 W TDP) con ttnn 0.83.0. El README remite al repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix para datos de divergencia KL y precisión de comprobación de respuestas. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 1 chip Tenstorrent Blackhole P150 (perfil p150).
- Entorno de medición: QuietBox 2 con 4x Blackhole p300c, 180 W TDP.
- Los pesos bfp4 ocupan 52,16 GB en disco.
- Memoria de dispositivo: se usa un búfer de traza de 256 MiB para el grafo de decodificación MoE (40 capas x 4 bucles).
- VRAM estimada en GPU: no disponible (el bundle está orientado a Blackhole, no a CUDA).
- GPU recomendadas: no aplica al bundle; no se documenta despliegue en NVIDIA/AMD.
- Opciones de despliegue: tensix-runner y tensix-kernels sobre ttnn 0.83.0, sirviendo un endpoint HTTP compatible con OpenAI. El tag vllm aparece en los metadatos, pero no se documenta un flujo de despliegue con vLLM en el README.
- Latencia y throughput: TTFT de 177162,6 ms para ISL 512 y OSL 128 con 1 usuario; 2,9 tok/s de prompt processing y 4,80 tok/s de generación.
- Primer arranque: empaqueta cachés MoE locales y compila kernels TT-NN por cada longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Inkling-2-Mini-tt-model | no disponible (MoE) | 1280 tokens | TTFT 177162,6 ms, 4,80 tok/s (P150) | Apache-2.0 | Hugging Face, requiere hardware Tenstorrent Blackhole |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix | no disponible | no disponible | no disponible (alberga los pesos bfp4) | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría o tamaño en la documentación proporcionada.

## Limitaciones y advertencias

- Fallo conocido en el bundle actual: el tensix-runner fijado intercambia las matrices gate y up de cada experto, lo que hace que las respuestas repitan una misma frase. El README recomienda explícitamente no servir el paquete hasta que exista una versión corregida que haya pasado una prueba de chip.
- Servidor de una sola petición simultánea: max_num_seqs = 1, lo que impide atender múltiples usuarios en paralelo.
- Ventana de contexto muy reducida: max_model_len = 1280 tokens, insuficiente para conversaciones largas o documentos extensos.
- Coste de arranque alto: el primer lanzamiento empaqueta cachés MoE locales y compila kernels TT-NN por longitud de prompt, con TTFT superior a 170 segundos en el perfil medido.
- Rendimiento muy bajo en generación (4,80 tok/s con OSL 128) comparado con despliegues en GPU.
- Riesgo de alucinación: no se han publicado evaluaciones de precisión en la información disponible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: el bundle y los pesos son Apache-2.0, permisivos para uso comercial, pero el software de Tenstorrent y sus marcas registradas tienen sus propias condiciones; el proyecto no está afiliado ni respaldado por Tenstorrent Inc.
- Requiere hardware Tenstorrent Blackhole; no hay soporte documentado para GPU consumer.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Inkling-2-Mini-tt-model
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg (marca del proyecto)
