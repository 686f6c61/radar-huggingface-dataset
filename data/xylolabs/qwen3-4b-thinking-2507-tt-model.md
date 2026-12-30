# Xylolabs/Qwen3-4B-Thinking-2507-tt-model

## Resumen

Qwen3-4B-Thinking-2507-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-4B-Thinking-2507 de Alibaba Qwen sobre hardware Tenstorrent Blackhole, concretamente en un chip P150 o en configuraciones multi-chip p300 y p300x2. No es un modelo entrenado desde cero: es un artefacto de inferencia que combina scripts de instalación, servidor HTTP compatible con la API de OpenAI, kernels TT-NN y pesos cuantizados en formato bfp8-packed (5,43 GB) alojados en un repositorio separado.

El modelo base, Qwen3-4B-Thinking-2507, es un transformer denso de 4.000 millones de parámetros con modo de razonamiento explícito (etiquetas think), pensado para tareas de razonamiento multi-paso, matemáticas y generación de código. La relevancia de este bundle radica en que ofrece una vía de despliegue en aceleradores Tenstorrent (no GPU convencional) con métricas de rendimiento publicadas: 78,79 tokens/s de generación en un único chip P150 con 71 W de consumo, y hasta 132,62 tokens/s en cuatro chips con 218,2 W.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y se distribuye bajo licencia Apache-2.0 tanto para los scripts como para los pesos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B-Thinking-2507); empaquetado para Tenstorrent Blackhole con kernels TT-NN y cuantizacion bfp8-packed |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor de servicio (configuracion `max_num_seqs: 1`) |
| Tipos de cuantizacion | bfp8-packed (Block Floating Point 8 bits) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Qwen3) |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp8-packed (5,43 GB), cargados desde Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-Thinking-2507, es un transformer denso de 4.000 millones de parámetros desarrollado por Alibaba Qwen, con un modo de razonamiento que emplea etiquetas think para separar el proceso de pensamiento de la respuesta final. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La contribucion tecnica de este bundle es la adaptacion del modelo a la arquitectura Tenstorrent Blackhole: los pesos se cuantizan a bfp8-packed y se ejecutan mediante tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre `ttnn==0.83.0`. El servidor expone una API HTTP compatible con OpenAI y compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache` durante el primer arranque. El perfil de servicio es de un solo usuario (`max_num_seqs: 1`) con decodificacion simple sin MTP (multi-token prediction).

## Capacidades

- Generacion de texto con modo de razonamiento explicito (etiquetas think), heredado de Qwen3-4B-Thinking-2507.
- Razonamiento multi-paso, matematicas y generacion de codigo, propias del modelo base.
- Soporte de tool calling / function calling, verificado mediante `tt-model check --tools`; segun el changelog del 2026-12-30, las llamadas a herramientas conservan los tipos de los argumentos.
- Servicio compatible con la API de OpenAI a traves del servidor HTTP incluido en el bundle.
- Streaming de respuestas, con soporte de listas y ocultacion de cadenas de parada segun el changelog.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento asistido en local sobre hardware Tenstorrent: el modelo puede resolver problemas de matematicas y logica paso a paso gracias al modo thinking, sin depender de GPU NVIDIA ni de servicios en la nube.
- Generacion de codigo en entornos de desarrollo con requisitos de privacidad: al ejecutarse en un chip Blackhole local con servidor compatible con OpenAI, puede integrarse en asistentes de codigo que no pueden enviar datos a APIs externas.
- Agentes con tool calling: el bundle soporta function calling (`tt-model check --tools`) y conserva los tipos de argumentos, lo que permite construir flujos de agente de un solo usuario con llamadas a herramientas en local.
- Prototipado de aplicaciones de IA en hardware Tenstorrent: util para equipos que evaluan Blackhole (P150 o QuietBox 2) y necesitan un modelo de 4B con razonamiento y metricas de rendimiento publicadas (TTFT, tokens/s, W, J/tok).
- Servicio de chat de un solo usuario en entornos de laboratorio o educativos: con 4.224 tokens de contexto y `max_num_seqs: 1`, es adecuado para demos interactivas y validacion de pipelines TT-NN.
- Despliegue en configuraciones multi-chip: los perfiles p300 (2 chips) y p300x2 (4 chips) escalan el throughput hasta 132,62 tokens/s, utiles para cargas de inferencia secuencial con mayor demanda de velocidad.

## Benchmarks y rendimiento

El bundle publica metricas de rendimiento de inferencia (no benchmarks de calidad como MMLU o HumanEval):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 119,9 | 4.269,6 | 78,79 | 71,0 | 0,853 | 1 chip bfp8-packed (d4096: 69,69) |
| p300 | 512 | 128 | 1 | 77,9 | 6.576,3 | 123,18 | 134,1 | 0,998 | 2 chips bfp8-packed (d4096: 106,53) |
| p300x2 | 512 | 128 | 1 | 65,0 | 7.873,7 | 132,62 | 218,2 | 1,517 | 4 chips bfp8-packed (d4096: 114,67) |

Medido en Blackhole p300c (TT-QuietBox 2, TDP de 180 W, batch 1, decodificacion simple sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware minimo: un chip Tenstorrent Blackhole con 32 GB de GDDR6 (P150); configuraciones multi-chip p300 (2 chips) y p300x2 (4 chips) para mayor throughput.
- Sistema operativo: Linux x86_64.
- Software: TT-KMD >= 2.11, `ttnn==0.83.0`, y `tt-model` (tenstorrent/tt-model-manager). `install.sh` instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Tamanio de pesos: 5,43 GB en bfp8-packed.
- Consumo: 71,0 W en 1 chip; 134,1 W en 2 chips; 218,2 W en 4 chips.
- No cabe en GPU consumer convencional: el despliegue esta disenado exclusivamente para aceleradores Tenstorrent Blackhole.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` con servidor HTTP compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle (la etiqueta vllm aparece en los tags, pero la documentacion describe el servidor propio de tt-model).
- Latencia y throughput estimados: TTFT de 119,9 ms (p150), 77,9 ms (p300) y 65,0 ms (p300x2) con ISL 512 y OSL 128; generacion de 78,79, 123,18 y 132,62 tokens/s respectivamente.
- Eficiencia energetica: 0,853 J/tok (p150), 0,998 J/tok (p300) y 1,517 J/tok (p300x2).
- Arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-tt-model | 4B denso, bfp8-packed | 4.224 tokens en el servidor | 78,79 tok/s en 1 chip Blackhole P150; benchmarks de calidad no disponibles | Apache-2.0 | Hugging Face + tt-model; hardware Tenstorrent Blackhole |
| Qwen/Qwen3-4B-Thinking-2507 | 4B denso | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face; ejecutable en GPU convencionales |
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix | 4B denso, bfp8-packed, 5,43 GB | No disponible | No disponible | Apache-2.0 | Hugging Face; pesos que consume este bundle |

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`): no apto para concurrencia alta sin escalar a configuraciones multi-chip o a otro stack.
- Contexto limitado a 4.224 tokens por defecto en el servidor, muy inferior al contexto tipico de Qwen3.
- Requiere hardware especifico: Linux x86_64, chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no es desplegable en GPU NVIDIA o AMD.
- La primera ejecucion compila kernels por longitud de prompt, lo que anade latencia de arranque en `.tt-cache`.
- Decodificacion sin MTP: el throughput publicado no usa prediccion multi-token.
- Riesgo de alucinacion y sesgos del modelo base Qwen3-4B: no se documentan en la informacion proporcionada; el modo thinking puede generar cadenas de razonamiento largas que consumen contexto.
- Idiomas soportados no documentados en la informacion disponible.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- En produccion, conviene fijar los commits de tensix-runner y tensix-kernels (ya fijados en `install.sh`) y verificar la version de `ttnn==0.83.0`, ya que el bundle depende de versiones concretas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
