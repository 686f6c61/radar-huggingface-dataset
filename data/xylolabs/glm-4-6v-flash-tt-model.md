# Xylolabs/GLM-4.6V-Flash-tt-model

## Resumen

GLM-4.6V-Flash-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo zai-org/GLM-4.6V-Flash sobre hardware Tenstorrent Blackhole P150, un acelerador de IA no convencional basado en la arquitectura Tensix. No se trata de un modelo entrenado desde cero, sino de una conversión y empaquetado de pesos en formato bfp4 (block floating point de 4 bits) optimizado para el stack ttnn 0.83.0 y el servidor HTTP compatible con OpenAI que proporciona tensix-runner.

El bundle ocupa 9,45 GB en disco con pesos empaquetados en bfp4-mix-packed y se distribuye mediante tt-model-manager, la herramienta de Tenstorrent para gestionar modelos en sus dispositivos. El interés de esta ficha radica en que documenta una alternativa de inferencia fuera del ecosistema GPU tradicional (NVIDIA/AMD), orientada a entornos de borde y a la familia QuietBox 2 de Tenstorrent, con un consumo de 50 W en el perfil medido.

La relevancia actual es limitada pero estratégica: demuestra que modelos de la familia GLM-4.6V pueden ejecutarse en silicio Tensix con cuantización agresiva a 4 bits, aunque con restricciones importantes (servidor de una sola petición simultánea, ventana máxima de 4224 tokens y solo texto en el endpoint HTTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GLM-4.6V-Flash; el bundle no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4224 tokens (max_model_len en el servidor HTTP) |
| Tipos de cuantizacion | bfp4-mix-packed (block floating point de 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp4-mix-packed (9,45 GB), cargados desde Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El bundle no entrena un modelo nuevo: reempaqueta los pesos de zai-org/GLM-4.6V-Flash en formato bfp4-mix-packed para su ejecución sobre Tensix (Blackhole P150). La cuantización bfp4 es una técnica de bloque de punto flotante de 4 bits que reduce el peso del modelo a 9,45 GB, permitiendo que quepa en la memoria de un único chip Blackhole. El runtime es ttnn 0.83.0 con tensix-runner y tensix-kernels de Xylolabs, que exponen un servidor HTTP compatible con la API de OpenAI.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo original más allá de lo que implica el sufijo "V" (variante multimodal en la familia GLM-4.6V), aunque el endpoint HTTP de este bundle solo enruta texto.

## Capacidades

- Generación de texto en un servidor HTTP compatible con OpenAI.
- Soporte de tool calling verificado mediante el comando `tt-model check --tools`.
- Capacidades multimodales del modelo base (visión y audio) presentes en los pesos, pero no enrutadas a través del endpoint HTTP de este bundle.
- Ejecución en un único chip Blackhole P150 con perfil de 50 W.
- Compilación de kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque.
- No se documentan capacidades de agentes multi-paso, razonamiento extendido ni modo thinking en la información disponible.

## Casos de uso

- Inferencia de borde en hardware Tenstorrent: despliegue de un LLM de la familia GLM en un chip Blackhole P150 con 50 W de consumo, adecuado para entornos donde no hay GPU NVIDIA/AMD disponibles.
- Evaluación de la cadena de herramientas Tensix: uso del bundle para validar tensix-runner, tensix-kernels y tt-model-manager en un modelo real antes de comprometerse con un despliegue mayor.
- Servicio de texto de baja concurrencia: el límite max_num_seqs = 1 lo hace apto para asistentes personales o demos interactivas donde no se requiere paralelismo.
- Pruebas de cuantización bfp4: comparación de la precisión de bfp4-mix-packed frente a los pesos originales de GLM-4.6V-Flash mediante las métricas de divergencia KL y answer-check referenciadas en el repositorio de pesos.
- Prototipado con tool calling: el comando `tt-model check --tools` permite validar integraciones de function calling en un entorno controlado antes de portarlas a producción.
- Investigación en aceleradores alternativos: base para estudios comparativos de rendimiento entre Blackhole P150 y GPUs convencionales en tareas de generación de texto con contexto medio (hasta 4224 tokens).

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 130,2 | 3.933,7 | 11,57 | 50,0 | 3,931 | 1 chip bfp4-mix-packed (d4096: 11,58, eager) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; el repositorio de pesos remite a métricas de divergencia KL y answer-check accuracy.

## Requisitos de hardware

- Hardware obligatorio: 1 chip Tenstorrent Blackhole P150.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager, SFPI 7.96.0 (provisto por install.sh en el venv del bundle).
- Almacenamiento: 9,45 GB para los pesos bfp4-mix-packed, más el espacio de `.tt-cache` para kernels compilados.
- Consumo: 50 W en el perfil p150 medido sobre QuietBox 2.
- No cabe en GPU de consumo (RTX 4090, etc.): está diseñado exclusivamente para silicio Tenstorrent.
- Opciones de despliegue: tt-model pull / serve / check / stop (servidor HTTP compatible con OpenAI en el puerto configurado, por defecto 20000).
- Latencia y throughput: TTFT de 130,2 ms con ISL 512 y OSL 128; 11,57 tok/s de generación y 3.933,7 tok/s de prefill en un único usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-tt-model (este) | No disponible | 4224 | MIT | Tenstorrent Blackhole P150 | Bundle tt-model |
| zai-org/GLM-4.6V-Flash | No disponible | No disponible | MIT | GPU convencional | Hugging Face |
| Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix | No disponible | No disponible | MIT | Tenstorrent Blackhole | Hugging Face (pesos) |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de parámetros ni de benchmarks frente a alternativas de otros fabricantes. El bundle se diferencia del modelo original por la cuantización bfp4 y el runtime Tensix; frente al repositorio de pesos, añade los scripts de servicio y el manifiesto de despliegue.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`), lo que impide servir a varios usuarios en paralelo.
- Ventana de contexto máxima de 4224 tokens, muy por debajo de lo habitual en modelos comparables.
- Solo texto en el endpoint HTTP: las capacidades de imagen y audio del modelo base no están enrutadas.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia inicial y consumo de disco.
- Requiere hardware Tenstorrent Blackhole P150 y TT-KMD >= 2.11; no es portable a GPU convencional.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de idiomas del modelo base en esta ficha.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia MIT de los pesos permite uso comercial, pero los scripts del bundle son Apache-2.0 y deben cumplirse ambas.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-tt-model
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
