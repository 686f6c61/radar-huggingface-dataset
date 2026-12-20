# Xylolabs/Qwen3.5-4B-tt-model

## Resumen

Qwen3.5-4B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo base Qwen/Qwen3.5-4B sobre hardware Tenstorrent Blackhole, concretamente en un chip P150 (32 GB de GDDR6), mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo entrenado desde cero, sino de una adaptación de inferencia: los pesos se cargan desde el repositorio Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix en formato bfp8-packed (7,26 GB).

El interés de esta ficha radica en que documenta una alternativa de aceleración no-GPU para un LLM de 4.000 millones de parámetros, con métricas de rendimiento medidas en hardware real (TTFT, tokens por segundo, vatios y julios por token) y un flujo de despliegue reproducible mediante la herramienta tt-model. Es relevante ahora porque el ecosistema Tenstorrent está ganando tracción como plataforma de inferencia de bajo consumo y porque los bundles de este tipo permiten evaluar modelos abiertos sin depender de CUDA.

La información disponible se limita a la model card del bundle: no se publican detalles sobre el entrenamiento del modelo base, sobre la composición de sus datos ni sobre benchmarks de calidad (MMLU, HumanEval, GSM8K). Todo lo relativo a esas dimensiones se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B; el bundle no la detalla) |
| Parametros totales | no disponible (el identificador del modelo base indica 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp8-packed (formato propio de Tenstorrent, 7,26 GB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream Apache-2.0) |
| Formato de pesos | bfp8-packed, cargados desde Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix (revision 63deddbedbd6) |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna del modelo base Qwen/Qwen3.5-4B ni su proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas del modelo original. Lo que sí describe la model card es la capa de ejecución: el modelo se sirve con tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos almacenados en bfp8-packed, un formato de punto flotante de 8 bits con bloque de exponente compartido orientado a los núcleos Tensix de Blackhole.

El pipeline de despliegue se gestiona con tt-model-manager (comandos `tt-model pull`, `tt-model serve`, `tt-model check`), que levanta un servidor HTTP compatible con OpenAI en el puerto indicado. La primera ejecución compila kernels TT-NN por cada longitud de prompt en el directorio `.tt-cache`, lo que introduce una latencia inicial dependiente de la longitud de entrada. El script `install.sh` aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Capacidades

- Generación de texto en modo chat mediante endpoint HTTP compatible con OpenAI.
- Soporte de tool calling: la model card incluye una comprobación específica (`tt-model check --tools`), lo que indica que el bundle expone function calling.
- Razonamiento multi-turno limitado por la ventana de contexto efectiva de 4.224 tokens.
- Capacidades multilingües: no disponibles en la documentación del bundle (dependen del modelo base).
- Modo texto únicamente: las entradas de imagen y audio no se enrutan a través del endpoint HTTP en este bundle.
- Decodificación en un solo usuario (`max_num_seqs: 1`), sin procesamiento por lotes concurrente.
- Sin decodificación especulativa: las métricas se midieron con decodificación plana, sin MTP.

## Casos de uso

- Servicio de chat de un solo usuario en entornos de borde: el bundle está pensado para `max_num_seqs: 1`, por lo que encaja en asistentes personales o estaciones de trabajo individuales donde la concurrencia no es un requisito y el consumo energético importa (68,9 W en P150).
- Evaluación de hardware Tenstorrent en laboratorio: permite medir TTFT, throughput y julios por token de un LLM de 4B sobre Blackhole P150, P300 o configuraciones de 4 chips, con cifras comparables entre perfiles.
- Prototipado de agentes con tool calling: el bundle verifica explícitamente el soporte de herramientas (`tt-model check --tools`), lo que lo hace adecuado para probar flujos de agente de un solo paso en un entorno controlado.
- Integración en pipelines con API OpenAI: al exponer un servidor compatible, puede conectarse a clientes existentes que esperan ese contrato sin reescribir el código de aplicación.
- Inferencia de bajo consumo en despliegues con restricción térmica o eléctrica: con 68,9 W en P150 y 0,933 J/token, es una opción para instalaciones donde una GPU dedicada no es viable.
- Banco de pruebas de cuantización bfp8: útil para estudiar el impacto de la cuantización bfp8-packed frente a pesos en mayor precisión sobre la calidad de salida de un modelo de 4B.

## Benchmarks y rendimiento

La model card publica métricas de rendimiento de inferencia (no de calidad del modelo) medidas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz), con ISL 512 y OSL 128:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 212,6 | 2.408,8 | 62,07 | 68,9 | 0,933 | 1 chip bfp8-packed (d4096: 62,98) |
| p300 | 512 | 128 | 1 | 110,1 | 4.652,0 | 97,05 | 124,3 | 1,131 | 2 chips bfp8-packed (d4096: 96,27) |
| p300x2 | 512 | 128 | 1 | 145,4 | 3.520,3 | 132,74 | 227,6 | 1,490 | 4 chips bfp8-packed (d4096: 134,11) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: 7,26 GB de pesos en bfp8-packed; el chip Blackhole P150 dispone de 32 GB de GDDR6.
- GPU/acelerador recomendado: un chip Tenstorrent Blackhole P150 como mínimo; los perfiles p300 (2 chips) y p300x2 (4 chips) escalan el throughput.
- No cabe en GPU de consumo: el bundle requiere hardware Tenstorrent Blackhole y no está pensado para CUDA.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (aprovisionado por `install.sh`).
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) sobre ttnn 0.83.0, con servidor HTTP compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput estimados: TTFT de 212,6 ms en P150 y 110,1 ms en P300; generación de 62,07 tok/s en P150, 97,05 tok/s en P300 y 132,74 tok/s en p300x2, con ISL 512 y OSL 128.
- Consumo: 68,9 W (P150), 124,3 W (P300) y 227,6 W (p300x2); eficiencia de 0,933, 1,131 y 1,490 J/token respectivamente.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. El bundle no incluye referencias a otros modelos de 4B ni a implementaciones alternativas sobre el mismo hardware, y no se han encontrado cifras de calidad que permitan una comparación rigurosa con alternativas como Qwen/Qwen3.5-4B en GPU o en otros aceleradores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-tt-model | no disponible (base 4B) | 4.224 tokens (bundle) | Apache-2.0 | Hugging Face, requiere Blackhole |
| Qwen/Qwen3.5-4B | no disponible (base 4B) | no disponible | no disponible | Hugging Face |
| Alternativas de 4B en GPU | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP en este bundle.
- Concurrencia limitada: `max_num_seqs: 1`, es decir, un único usuario simultáneo; no es apto para servicios multiusuario sin cambios en la configuración.
- Contexto reducido: 4.224 tokens por defecto, inferior a la ventana que suelen ofrecer los modelos de su clase.
- Latencia de arranque: la compilación de kernels TT-NN por longitud de prompt en `.tt-cache` puede penalizar la primera petición de cada tamaño de entrada.
- Dependencias estrictas de plataforma: Linux x86_64, un chip Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no hay soporte documentado para CUDA ni para otros aceleradores.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni de tasas de alucinación para este bundle ni para el modelo base en la información disponible.
- Sesgos: no disponibles; al no haber documentación sobre el entrenamiento del modelo base, no es posible evaluar sesgos conocidos.
- Licencia: Apache-2.0 en scripts y servidor, y Apache-2.0 en los pesos según la model card; se recomienda verificar la licencia del modelo base Qwen/Qwen3.5-4B antes de uso comercial.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Qwen3.5-4B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (recursos gráficos): https://github.com/XylolabsInc/tensix-bfp-gptq
