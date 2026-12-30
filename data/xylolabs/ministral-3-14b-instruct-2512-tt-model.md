# Xylolabs/Ministral-3-14B-Instruct-2512-tt-model

## Resumen

Ministral-3-14B-Instruct-2512-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo mistralai/Ministral-3-14B-Instruct-2512-BF16 sobre hardware Tenstorrent Blackhole. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación de pesos y scripts de servicio para la arquitectura Tensix de Tenstorrent, con pesos cuantizados en formato bfp8 (bloque de punto flotante de 8 bits) empaquetados en 15,63 GB.

El paquete resuelve un problema concreto de infraestructura: llevar un modelo de lenguaje de 14B parámetros con capacidad de generación de texto y tool calling a aceleradores Blackhole (chips P150 y P300) mediante el stack tt-model-manager, ttnn 0.83.0 y un servidor HTTP compatible con la API de OpenAI. Es relevante porque demuestra que modelos instructivos de tamaño medio pueden servirse en alternativas no-GPU con rendimiento medido y cuantificación específica para el acelerador.

La ficha cubre el bundle y las características heredadas del modelo base Mistral. Los datos de arquitectura profunda, entrenamiento y benchmarks del modelo base no están incluidos en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada del modelo base Ministral-3-14B-Instruct-2512-BF16; no disponible en detalle |
| Parametros totales | 14B (según el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens configurados en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (text-bfp8-packed, 15,63 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos bfp8 empaquetados para Tenstorrent Tensix; repositorio auxiliar Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), P300 (2 chips), P300x2 (4 chips) |
| Runtime | ttnn 0.83.0, tensix-runner (ruta TT-NN estándar), tt-model-manager |
| Interfaz de servicio | Servidor HTTP compatible con OpenAI, una sola petición concurrente (`max_num_seqs = 1`) |
| Requisitos del sistema | Linux x86_64, Blackhole P150, TT-KMD >= 2.11, SFPI 7.96.0 |

## Arquitectura y entrenamiento

El bundle no entrena un modelo nuevo: carga los pesos de mistralai/Ministral-3-14B-Instruct-2512-BF16 convertidos y empaquetados en bfp8 para los núcleos Tensix de Blackhole. La ejecución se realiza mediante tensix-runner y la ruta TT-NN estándar, con kernels que se compilan en el primer arranque. El servidor HTTP expone una API compatible con OpenAI y limita la concurrencia a una secuencia.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base en la documentación proporcionada. Tampoco se detallan innovaciones de arquitectura del modelo original. El valor técnico del bundle está en la cuantificación bfp8 y en la integración con tt-model-manager.

## Capacidades

- Generación de texto e instrucciones heredadas del modelo Ministral-3-14B-Instruct-2512.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`; en la versión del 2026-12-30 se conservan los tipos de los argumentos en las llamadas a herramientas.
- Streaming de respuestas, con listas preservadas y cadenas de parada ocultas según el changelog.
- Servicio mediante API compatible con OpenAI para integración con clientes existentes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento o visión: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de asistente de texto en hardware Tenstorrent Blackhole: desplegar el modelo con `tt-model serve` y atender peticiones de generación de texto en un entorno sin GPU.
- Integración con clientes compatibles con OpenAI: el servidor HTTP expone una API estándar que permite conectar herramientas existentes sin reescribir el cliente.
- Automatización con tool calling: usar `tt-model check --tools` para validar llamadas a funciones con argumentos tipados en flujos de agentes sencillos.
- Prototipado de pipelines de inferencia en aceleradores Tensix: evaluar rendimiento real en P150, P300 y P300x2 con los perfiles medidos y comparar TTFT y throughput.
- Investigación sobre cuantificación bfp8: estudiar el impacto de los pesos bfp8 empaquetados frente a BF16 en calidad y latencia, consultando los datos de divergencia KL del repositorio auxiliar.
- Pruebas de integración de tt-model-manager: validar pull, serve, check y stop en entornos de CI con Linux x86_64 y TT-KMD >= 2.11.
- Evaluaciones de baja concurrencia: el servidor con `max_num_seqs = 1` es adecuado para cargas interactivas de un solo usuario o pruebas de latencia individual.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card, medidos en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 161.3 | 3.173,3 | 20,77 | 70,6 | 3,420 | 1 chip, text-bfp8-packed (d4096: 19,78) |
| p300 | 512 | 128 | 1 | 130.3 | 3.929,3 | 25,03 | 120,2 | 4,826 | 2 chips, text-bfp8-packed (d4096: 23,65) |
| p300x2 | 512 | 128 | 1 | 121.6 | 4.211,8 | 28,72 | 203,3 | 7,123 | 4 chips, text-bfp8-packed (d4096: 26,89) |

No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite al repositorio Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix para datos de divergencia KL y precisión de respuesta.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o P300x2 (4 chips); QuietBox 2 usa 4x Blackhole p300c con 180 W TDP.
- Pesos: 15,63 GB en text-bfp8-packed.
- Sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0.
- Software: tt-model-manager, ttnn 0.83.0, tensix-runner.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`.
- Latencia y throughput: según tabla anterior; por ejemplo, 161,3 ms de TTFT y 20,77 tokens/s en p150 con ISL 512 y OSL 128.
- Primer arranque compila kernels TT-NN; el segundo arranque tardó 57 segundos en 4 núcleos de un Ryzen 9 9950X.
- No se indica compatibilidad con GPU convencionales ni con llama.cpp, Ollama, vLLM estándar o TGI; el tag "vllm" aparece en la model card pero el único backend descrito es tensix-runner.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-tt-model | 14B | 4.224 en servidor | Apache-2.0 | Blackhole P150/P300/P300x2 | Hugging Face bundle |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | No disponible | Apache-2.0 | GPU convencional | Hugging Face |
| Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix | 14B | No disponible | Apache-2.0 | Tenstorrent Tensix | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento o calidad con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Concurrencia limitada a una secuencia (`max_num_seqs = 1`), lo que restringe su uso en producción con múltiples usuarios simultáneos.
- Ventana efectiva de contexto limitada a 4.224 tokens en la configuración del servidor, muy inferior a la del modelo base.
- Dependencia de hardware Tenstorrent Blackhole y de versiones concretas de TT-KMD y SFPI; no es un paquete portable a GPU.
- El primer arranque compila kernels TT-NN y presenta una latencia inicial elevada.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinación y sesgos inherentes al modelo base, no evaluados en la documentación disponible.
- Idiomas y capacidades multilingües no documentados.
- La licencia Apache-2.0 cubre scripts y manifiesto del bundle y, según la model card, los pesos siguen la licencia del modelo base (también Apache-2.0).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-tt-model
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
