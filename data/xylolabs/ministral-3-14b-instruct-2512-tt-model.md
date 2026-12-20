# Xylolabs/Ministral-3-14B-Instruct-2512-tt-model

## Resumen

Ministral-3-14B-Instruct-2512-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje Ministral-3-14B-Instruct-2512-BF16 de Mistral AI sobre aceleradores Tenstorrent Blackhole (chip P150, 1 chip). El repositorio no redistribuye pesos nuevos: empaqueta scripts, manifiesto y configuración para servir el modelo mediante tensix-runner (ruta stock TT-NN sobre ttnn==0.83.0) con un servidor HTTP compatible con la API de OpenAI.

Los pesos se cargan desde el repositorio hermano Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix en formato text-bfp8-packed (15,63 GB). El interés actual del paquete es que ofrece una alternativa de inferencia sobre hardware no-GPU (Tenstorrent Blackhole) para un modelo de 14B con licencia Apache-2.0, con métricas de rendimiento publicadas para configuraciones de 1, 2 y 4 chips.

La información disponible proviene íntegramente de la model card del bundle; los datos sobre arquitectura interna, entrenamiento y capacidades del modelo base no están detallados en este repositorio y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en este repositorio (modelo base: mistralai/Ministral-3-14B-Instruct-2512-BF16) |
| Parametros totales | 14B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | max_model_len = 4224 en el servidor del bundle |
| Tipos de cuantizacion | text-bfp8-packed (BFP8 empaquetado para Tensix) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y manifiesto: Apache-2.0; pesos: apache-2.0 del modelo base) |
| Formato de pesos | text-bfp8-packed (15,63 GB), cargados desde Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip); configuraciones p300 (2 chips) y p300x2 (4 chips) |
| Runtime | tensix-runner (TT-NN stock), ttnn==0.83.0, servidor HTTP compatible OpenAI |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, tt-model-manager, SFPI 7.96.0 |

## Arquitectura y entrenamiento

Este repositorio es un bundle de despliegue, no un modelo entrenado desde cero. La arquitectura del modelo base (Ministral-3-14B-Instruct-2512-BF16 de Mistral AI) no se describe en la model card disponible; solo se indica que es un modelo de generación de texto de 14B parámetros con licencia Apache-2.0. No hay información sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) en la información proporcionada.

La innovación técnica del bundle reside en la ruta de ejecución: los pesos se empaquetan en formato text-bfp8-packed para su carga en los núcleos Tensix de Blackhole mediante tensix-runner sobre TT-NN (ttnn==0.83.0). El servidor expone una API compatible con OpenAI y compila kernels TT-NN por longitud de prompt en la primera ejecución, almacenándolos en la caché `.tt-cache`. El repositorio hermano Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix contiene datos de divergencia KL y precisión de answer-check, según la model card.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas no especificados en la información disponible).
- Servidor HTTP compatible con la API de OpenAI para chat/completions.
- Soporte de tool calling: el quickstart incluye el comando `tt-model check --tools` para verificar el funcionamiento de herramientas.
- Ejecución en modo instruct (modelo base con sufijo Instruct).
- Inferencia sobre aceleradores Tenstorrent Blackhole (P150, p300, p300x2).
- Modo de una sola petición simultánea (`max_num_seqs = 1`).
- Capacidades de visión, audio o razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un LLM de 14B en hardware Tenstorrent Blackhole: el bundle permite servir Ministral-3-14B-Instruct en un chip P150 con un único comando (`tt-model serve`), útil para entornos que quieren evaluar inferencia fuera de GPU.
- Sustitución de endpoints OpenAI en aplicaciones existentes: al exponer una API compatible con OpenAI en el puerto 20000, las aplicaciones cliente pueden apuntar al servidor sin cambios de código.
- Pruebas de tool calling en pipelines de agentes: el comando `tt-model check --tools` y el soporte de herramientas permiten validar flujos de function calling sobre el acelerador.
- Evaluación comparativa de rendimiento en configuraciones multi-chip: las métricas publicadas para p150, p300 y p300x2 permiten dimensionar el número de chips necesario según el throughput objetivo (20,77 a 28,72 tokens/s de generación).
- Prototipado en entornos de bajo consumo: la configuración p150 opera con 70,6 W medidos, adecuada para pruebas en equipos con límites térmicos o de potencia.
- Investigación en cuantización BFP8 sobre Tensix: el formato text-bfp8-packed y los datos de divergencia KL del repositorio hermano sirven para estudiar el impacto de la cuantización en la calidad de las respuestas.
- Inferencia de un solo usuario con contexto moderado: con `max_model_len = 4224` y una sola secuencia, encaja en casos de asistente personal o pruebas interactivas con prompts de hasta ~4K tokens.

## Benchmarks y rendimiento

La model card publica métricas de rendimiento del servidor (no benchmarks de calidad tipo MMLU o HumanEval):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 161,3 | 3.173,3 | 20,77 | 70,6 | 3,420 | 1 chip, text-bfp8-packed (d4096: 19,78) |
| p300 | 512 | 128 | 1 | 130,3 | 3.929,3 | 25,03 | 120,2 | 4,826 | 2 chips, text-bfp8-packed (d4096: 23,65) |
| p300x2 | 512 | 128 | 1 | 121,6 | 4.211,8 | 28,72 | 203,3 | 7,123 | 4 chips, text-bfp8-packed (d4096: 26,89) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn==0.83.0). Los datos de divergencia KL y answer-check accuracy están en el repositorio Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole P150 (1 chip) mínimo; configuraciones p300 (2 chips) y p300x2 (4 chips) para mayor throughput.
- No se ejecuta sobre GPU convencional: el bundle está empaquetado para la ruta TT-NN de Tenstorrent, no para CUDA.
- Memoria de pesos: 15,63 GB en formato text-bfp8-packed.
- Sistema operativo: Linux x86_64.
- Software: TT-KMD >= 2.11, tt-model-manager, ttnn==0.83.0, SFPI 7.96.0 (instalado por install.sh si es necesario).
- Consumo medido: 70,6 W (p150), 120,2 W (p300), 203,3 W (p300x2) en el perfil de prueba.
- Throughput de generación: 20,77 tok/s (p150), 25,03 tok/s (p300), 28,72 tok/s (p300x2); TTFT de 161,3 ms a 121,6 ms según configuración.
- Despliegue: `tt-model pull ... --with-weights` y `tt-model serve ... --port 20000`; servidor compatible con OpenAI.
- Primera ejecución: compilación de kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-tt-model | 14B | 4224 (servidor del bundle) | Tenstorrent Blackhole P150/p300/p300x2 | apache-2.0 | Hugging Face (bundle) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | GPU (BF16) | apache-2.0 | Hugging Face |
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix | 14B | no disponible | Tenstorrent Blackhole | apache-2.0 | Hugging Face (pesos text-bfp8-packed) |

La comparativa con alternativas de otros fabricantes de aceleradores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no apto para cargas concurrentes sin escalado horizontal.
- Ventana de contexto limitada a 4224 tokens en la configuración del servidor del bundle.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que incrementa la latencia inicial y el tiempo de arranque.
- Requiere hardware Tenstorrent Blackhole específico (P150, p300, p300x2) y Linux x86_64; no es portable a GPU sin usar el modelo base.
- Calidad de respuestas sujeta a la cuantización BFP8 empaquetada; los datos de divergencia KL están en el repositorio hermano y no en esta model card.
- Idiomas soportados no especificados en la información disponible.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 para scripts y manifiesto; los pesos siguen la licencia del modelo base (apache-2.0), por lo que el uso comercial está permitido según esa licencia.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-tt-model
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Pesos empaquetados para Tensix: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
