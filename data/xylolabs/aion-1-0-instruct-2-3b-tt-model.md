# Xylolabs/Aion-1.0-Instruct-2.3B-tt-model

## Resumen

Aion-1.0-Instruct-2.3B-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo de instrucciones `microsoft/Aion-1.0-Instruct-2.3B` (2.3B parametros) sobre un único chip Tenstorrent Blackhole `P150`. No es un modelo entrenado desde cero: es un artefacto que agrupa scripts, manifiesto y pesos cuantizados en formato `bfp8` (block floating point de 8 bits) preparados para el stack `ttnn` y el runtime `tensix-runner`/`tensix-kernels` de Xylolabs, con un servidor HTTP compatible con la API de OpenAI.

Su relevancia es de infraestructura más que de modelado: permite servir un LLM de 2.3B en hardware acelerador no-GPU (Tenstorrent) con una interfaz estándar, lo que interesa a quienes evalúan alternativas a NVIDIA en inferencia de bajo consumo. El bundle incluye gestión de modelos mediante `tt-model-manager` (`tt-model pull/serve/check/stop`) y pesos de 4.59 GB cargados desde el repositorio `Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix`.

El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc., y se distribuye con licencia MIT para los pesos (heredada del modelo base) y Apache-2.0 para los scripts del bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `microsoft/Aion-1.0-Instruct-2.3B`; el bundle no detalla la arquitectura interna) |
| Parametros totales | 2.3B |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp8 (directorio `bfp8/`, 4.59 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `microsoft/Aion-1.0-Instruct-2.3B` (tipo de transformer, número de capas, cabezas de atención, datos de entrenamiento, tokens vistos, uso de RLHF/DPO o SFT). Lo que sí se documenta es la capa de ejecución: los pesos se convierten a `bfp8` y se ejecutan mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con commits fijados en `install.sh`. El servidor expone una API compatible con OpenAI y soporta comprobación de tool calling (`tt-model check --tools`).

El proceso de compilación de kernels TT-NN es costoso la primera vez: el autor reporta 5 minutos de primera ejecución tras la descarga en 4 núcleos de un Ryzen 9 9950X, y 24 segundos en lanzamientos posteriores. `install.sh` aprovisiona SFPI `7.96.0` en el entorno virtual del bundle si es necesario.

## Capacidades

- Generación de texto en modo instrucciones (pipeline `text-generation`, tag `aion_instruct`).
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Servidor HTTP compatible con OpenAI, lo que permite integrarlo con clientes y frameworks que hablan ese protocolo.
- Ejecución sobre hardware Tenstorrent Blackhole `P150` (1 chip) mediante `ttnn`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar un asistente de texto de 2.3B en un Blackhole `P150` sin GPU NVIDIA, usando `tt-model pull` y `tt-model serve` para exponer un endpoint OpenAI en el puerto 20000.
- Prototipado de agentes con tool calling: el bundle valida explícitamente el soporte de herramientas (`tt-model check --tools`), lo que permite probar flujos de llamada a funciones contra un backend no-GPU antes de escalar.
- Evaluación comparativa de aceleradores: medir latencia y throughput de un LLM pequeño en Tenstorrent frente a GPU consumer, con el mismo modelo base y una interfaz HTTP estándar.
- Integración en pipelines de CI/CD: usar el servidor compatible con OpenAI como dependencia de pruebas para validar prompts, plantillas y esquemas de herramientas sin depender de APIs externas.
- Investigación en cuantización bfp8: analizar el impacto de la cuantización block floating point de 8 bits en un modelo de 2.3B frente a los pesos originales del modelo base.
- Despliegue en entornos de borde o laboratorio con restricciones de espacio y consumo: los pesos ocupan 4.59 GB y el servidor atiende una sola petición simultánea, adecuado para demos y pruebas de concepto más que para producción multi-usuario.
- Generación de texto asistida en documentación técnica o resúmenes de fragmentos cortos, dentro del límite de 4224 tokens de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las mediciones de rendimiento y precisión publicadas en el repositorio `Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix`, pero no incluye cifras en este documento.

## Requisitos de hardware

- Hardware obligatorio: 1 chip Tenstorrent Blackhole `P150`.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, `tt-model-manager`, `ttnn==0.83.0`, SFPI `7.96.0` (aprovisionado por `install.sh`).
- Almacenamiento: 4.59 GB para los pesos en `bfp8/`.
- VRAM: no aplica; la inferencia se ejecuta en el chip Blackhole, no en GPU.
- GPU recomendadas: no aplica (no es un despliegue GPU).
- Opciones de despliegue: `tt-model serve` (servidor HTTP compatible con OpenAI), con `tensix-runner` y `tensix-kernels` como runtime. No se documentan vLLM, llama.cpp, Ollama ni TGI para este bundle, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput: no disponibles. El único dato temporal reportado es el arranque: 5 minutos la primera vez (compilación de kernels TT-NN) y 24 segundos en lanzamientos posteriores, medido en 4 núcleos de un Ryzen 9 9950X.
- Concurrencia: `max_num_seqs = 1`, es decir, una única petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Aion-1.0-Instruct-2.3B-tt-model | 2.3B | 4224 tokens | Tenstorrent Blackhole P150 | MIT (pesos) / Apache-2.0 (bundle) | Hugging Face, 0 descargas |
| microsoft/Aion-1.0-Instruct-2.3B | 2.3B | no disponible | GPU / CPU (formato original) | MIT | Hugging Face (modelo base) |
| Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix | 2.3B | no disponible | Tenstorrent Blackhole P150 | MIT (pesos) | Hugging Face (pesos bfp8) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base y de pesos como para establecer una comparativa de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no apto para cargas concurrentes en producción.
- Contexto limitado a 4224 tokens (`max_model_len = 4224`), inferior a los 8K-128K habituales en modelos actuales.
- Primera ejecución lenta (5 minutos) por compilación de kernels TT-NN; requiere planificación en despliegues automatizados.
- Dependencia estricta de hardware Tenstorrent Blackhole `P150` y de versiones concretas de software (TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI `7.96.0`); no es portable a GPU ni CPU sin conversión.
- Cuantización bfp8: no se documenta la pérdida de precisión frente a los pesos originales del modelo base.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el modelo base es de 2.3B, por lo que cabe esperar menor fiabilidad factual que en modelos de mayor tamaño.
- Licencia MIT en los pesos (permite uso comercial), Apache-2.0 en los scripts; el proyecto es comunitario y no cuenta con respaldo de Tenstorrent Inc.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema y soporte muy limitados.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-tt-model
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Pesos bfp8 para Tenstorrent: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos tt-model-manager: https://github.com/tenstorrent/tt-model-manager
