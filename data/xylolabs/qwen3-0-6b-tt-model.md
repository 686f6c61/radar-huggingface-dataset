# Xylolabs/Qwen3-0.6B-tt-model

## Resumen

`Xylolabs/Qwen3-0.6B-tt-model` es un paquete de despliegue que permite ejecutar el modelo base `Qwen/Qwen3-0.6B` sobre hardware Tenstorrent Blackhole (chip P150, 32 GB GDDR6) mediante el stack `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es un artefacto de integracion y cuantizacion (formato `bfp4-packed`) que empaqueta scripts, configuracion y pesos optimizados para aceleradores Tensix.

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros de la familia Qwen3 de Alibaba, orientado a generacion de texto, razonamiento y codigo en un tamano muy reducido. La relevancia de este paquete es que demuestra la viabilidad de servir LLMs pequenos en silicio no-GPU (ASIC Tensix) con un consumo medido de 48,6 W en un solo chip P150 y 0,154 J/token, lo que interesa a quienes evaluan alternativas de inferencia de bajo consumo o despliegue en el borde.

El proyecto es independiente y no esta afiliado a Tenstorrent Inc. La licencia del bundle y del servidor es Apache-2.0, y los pesos conservan la licencia upstream Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este despliegue |
| Tipos de cuantizacion | bfp4-packed (formato propietario Tensix, 0,88 GB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | bfp4-packed (carpeta `bfp4-packed/`), cargados desde `Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix` (revision `4c5d5db4b87b`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer denso de 0,6B parametros. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card de `Qwen/Qwen3-0.6B`, no incluida en la informacion disponible.

La innovacion de este paquete es de despliegue, no de entrenamiento: los pesos se empaquetan en formato `bfp4-packed` (block floating point de 4 bits) y se ejecutan sobre kernels Tensix compilados para `ttnn==0.83.0`. El servidor expone una API compatible con OpenAI en el puerto configurable (ejemplo: 20000) y soporta tool calling (`tt-model check --tools`). El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia inicial.

## Capacidades

- Generacion de texto autoregresiva en un unico turno o multi-turno.
- Razonamiento y resolucion de problemas basicos, limitado por el tamano de 0,6B.
- Generacion de codigo y matematicas elementales (capacidades heredadas de Qwen3-0.6B).
- Soporte de tool calling / function calling verificado mediante `tt-model check --tools`.
- Servidor HTTP compatible con OpenAI, integrable en clientes existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en este paquete.

## Casos de uso

- Inferencia de bajo consumo en el borde: el paquete permite servir Qwen3-0.6B en un chip P150 con 48,6 W medidos y 0,154 J/token, adecuado para entornos con restricciones termicas o energeticas donde no se quiere una GPU.
- Prototipado de aplicaciones con API OpenAI: al exponer un endpoint compatible, se puede conectar un cliente existente (por ejemplo, un SDK de OpenAI) apuntando al puerto local sin reescribir integraciones.
- Asistentes de texto cortos y clasificacion: con 4.224 tokens de contexto y un modelo de 0,6B, encaja en tareas de resumen, extraccion de entidades, etiquetado y respuestas breves de baja latencia.
- Agentes simples con tool calling: el soporte verificado de herramientas permite encadenar llamadas a funciones en flujos de automatizacion ligeros, siempre que la tarea no exija razonamiento profundo.
- Evaluacion de hardware Tenstorrent: util como banco de pruebas para medir throughput (`tg` de 285,47 tok/s en P150) y comparar configuraciones de 1, 2 y 4 chips.
- Educacion e investigacion en cuantizacion: el formato `bfp4-packed` y los kernels abiertos permiten estudiar el impacto de la cuantizacion a 4 bits en calidad y rendimiento sobre silicio Tensix.
- Despliegue en entornos aislados: al ser un bundle autosuficiente con `tt-model pull` y `tt-model serve`, se puede instalar en maquinas Linux x86_64 con TT-KMD >= 2.11 sin dependencias de nube.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 37,4 | 13.696,2 | 285,47 | 48,6 | 0,154 | 1 chip bfp4-packed (d4096: 194,30) |
| p300 | 512 | 128 | 1 | 40,6 | 12.600,2 | 297,98 | 82,4 | 0,255 | 2 chips bfp4-packed (d4096: 228,08) |
| p300x2 | 512 | 128 | 1 | 40,0 | 12.788,9 | 297,73 | 157,2 | 0,479 | 4 chips bfp4-packed (d4096: 223,53) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 0,88 GB en formato `bfp4-packed`.
- Hardware obligatorio: un chip Tenstorrent Blackhole (P150, 32 GB GDDR6) como minimo; configuraciones de 2 y 4 chips (p300, p300x2) documentadas para mayor rendimiento.
- Sistema operativo: Linux x86_64.
- Controlador: TT-KMD >= 2.11.
- No cabe en GPU consumer: el paquete esta disenado exclusivamente para aceleradores Tensix, no para CUDA ni ROCm.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` (tt-model-manager), servidor HTTP compatible con OpenAI; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: TTFT de 37,4 ms (P150) a 40,6 ms (p300) con ISL 512; generacion de 285,47 tok/s en P150 y ~298 tok/s en p300/p300x2.
- Consumo: 48,6 W (P150), 82,4 W (p300), 157,2 W (p300x2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-tt-model | 0,6B | 4.224 tokens (despliegue) | Tenstorrent Blackhole P150 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en esta ficha | GPU/CPU genericos | Apache-2.0 | Hugging Face (modelo upstream) |
| Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix | 0,6B | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (pesos fuente del paquete) |

La comparativa con modelos de otros ecosistemas (por ejemplo, Llama 3.2 1B o Gemma 3 1B) no se incluye porque la informacion proporcionada no aporta datos de esos modelos ni permite comparar rendimiento en el mismo hardware.

## Limitaciones y advertencias

- Servicio mono-usuario: `max_num_seqs: 1`, no apto para cargas concurrentes.
- Contexto limitado a 4.224 tokens por defecto en este despliegue, inferior al contexto nativo del modelo base.
- Latencia de arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia estricta de hardware y sistema: Linux x86_64, chip Blackhole y TT-KMD >= 2.11; no funciona en GPU ni CPU convencionales.
- Modelo de 0,6B: riesgo alto de alucinacion y capacidad de razonamiento limitada en tareas complejas; no recomendado para aplicaciones criticas sin validacion humana.
- Idiomas soportados no documentados en este paquete; no asumir cobertura multilingue sin verificar el modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es independiente y no esta respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Xylolabs/Qwen3-0.6B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Pesos fuente: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
