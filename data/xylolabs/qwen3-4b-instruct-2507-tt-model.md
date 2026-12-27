# Xylolabs/Qwen3-4B-Instruct-2507-tt-model

## Resumen

Qwen3-4B-Instruct-2507-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje Qwen/Qwen3-4B-Instruct-2507 sobre hardware Tenstorrent Blackhole P150 mediante el runtime tensix-runner y los kernels tensix-kernels, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero: es una adaptacion de inferencia del checkpoint base de Qwen3-4B-Instruct-2507 (transformador denso de 4.000 millones de parametros aproximadamente, segun el propio identificador del modelo base) con pesos cuantizados en formato bfp8-packed (5,43 GB).

El problema que resuelve es la ejecucion de un LLM instructivo de 4B en aceleradores Tenstorrent, un nicho alternativo a las GPU NVIDIA/AMD, con un flujo de trabajo gestionado mediante tt-model-manager (pull, serve, check, stop) y degradacion controlada a un solo usuario por instancia. Es relevante ahora porque amplia el ecosistema de inferencia local y de bajo consumo (Blackhole p300c con 180 W de TDP segun las mediciones del autor) a modelos de la familia Qwen3, con cuantizacion nativa del chip (bfp8) y soporte de tool calling verificado en el propio quickstart.

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; cualquier caracteristica no documentada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Qwen3-4B-Instruct-2507; detalles internos no disponibles) |
| Parametros totales | ~4.000 millones (inferido del identificador Qwen3-4B; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens por defecto en la configuracion de servicio indicada |
| Tipos de cuantizacion | bfp8-packed (formato nativo Tenstorrent BFP8); no se documentan otras |
| Idiomas soportados | No disponibles en la model card ni en los metadatos |
| Licencia | Apache-2.0 (scripts y servidor: Apache-2.0, Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp8-packed/ (5,43 GB), revision 6f9fea42478d en Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B-Instruct-2507 es un transformer denso de la familia Qwen3 en su variante instructiva de julio de 2025. Esta ficha no documenta datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) porque la model card de la variante tt-model solo describe la adaptacion de inferencia, no el proceso de preentrenamiento del checkpoint original.

La innovacion de esta publicacion es de sistema y no de arquitectura: los pesos se empaquetan en bfp8-packed (bloques con formato BFP8 nativo de los nucleos Tensix) para ejecutarse en un chip Blackhole P150 o en configuraciones multiproceso (p300, p300x2) mediante tensix-runner y tensix-kernels sobre ttnn==0.83.0, con versiones de commit fijadas en install.sh. El servidor es compatible con OpenAI y se gestiona con tt-model-manager; no se documenta decodificacion especulativa ni uso de MTP (la medicion se realizo en "plain decode without MTP"). El primer arranque compila los kernels TT-NN por longitud de prompt en el directorio .tt-cache.

## Capacidades

- Generacion de texto conversacional e instrucciones, heredadas de Qwen3-4B-Instruct-2507.
- Tool calling y function calling verificado mediante la orden `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI en el puerto 20000 (sirve para integrarlo con clientes existentes).
- Gestion de ciclo de vida mediante tt-model-manager (pull con pesos, serve, check, stop).
- Escalado de chip unico a configuraciones de 2 y 4 chips (p150, p300, p300x2) con el mismo bundle.
- Soporte de agentes de codigo mediante un prompt de instalacion automatizada documentado en la model card.
- Capacidades multilingues: no documentadas en esta ficha.
- Modo de razonamiento extendido (thinking): no documentado especificamente para esta adaptacion.
- Vision y audio: no disponibles.

## Casos de uso

- Chat instructivo de un solo usuario en un equipo con Blackhole P150: el modelo sirve respuestas conversacionales con 4.224 tokens de contexto y un TTFT medido de 119 ms para un prompt de 512 tokens, adecuado para asistentes interactivos de baja concurrencia.
- Integracion en pipelines que ya hablan la API de OpenAI: al exponer un endpoint compatible, basta cambiar la URL base y la clave para sustituir un backend en la nube por un Blackhole local.
- Automatizacion con tool calling en flujos de agentes: la comprobacion `tt-model check --tools` confirma que el chat template y el parseo de herramientas funcionan de serie, lo que permite conectar llamadas a APIs externas sin capa adicional.
- Evaluacion de hardware Tenstorrent en entornos de investigacion: util para investigadores que miden rendimiento real (pp de 4.302 tok/s y 84 tok/s de generacion en P150) y consumo energetico (78,6 W, 0,903 J/token) en tareas de generacion.
- Prototipado de asistentes de codigo con agentes: la model card propone un prompt para que un agente de codigo ejecute la instalacion y el arranque, lo que encaja con flujos de desarrollo automatizados en maquinas Linux x86_64 con TT-KMD >= 2.11.
- Despliegue en borde o laboratorio con restricciones de potencia: 78,6 W medidos en un chip p150 y 138,6 W en p300 hacen viable ejecutar un 4B instructivo en entornos con presupuesto termico reducido.
- Pruebas de cuantizacion BFP8 frente a otras precisiones: el formato bfp8-packed de 5,43 GB permite comparar calidad y velocidad con implementaciones en FP16/BF16 sobre el mismo checkpoint base.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de inferencia (no de calidad de tarea tipo MMLU o HumanEval, que no aparecen en la informacion disponible):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 119,0 | 4.302,3 | 84,06 | 78,6 | 0,903 | 1 chip, bfp8-packed (d4096: 72,02) |
| p300 | 512 | 128 | 1 | 77,5 | 6.604,3 | 124,29 | 138,6 | 1,024 | 2 chips, bfp8-packed (d4096: 106,53) |
| p300x2 | 512 | 128 | 1 | 65,0 | 7.877,7 | 132,95 | 218,8 | 1,517 | 4 chips, bfp8-packed (d4096: 114,50) |

Condiciones de medida: Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole: una o mas chips Blackhole (32 GB GDDR6 por chip segun la model card); configuraciones soportadas p150 (1 chip), p300 (2 chips) y p300x2 (4 chips) sobre TT-QuietBox 2 o equivalente.
- Sistema operativo y drivers: Linux x86_64 obligatorio, TT-KMD >= 2.11, y el paquete tt-model-manager de Tenstorrent.
- Software: ttnn==0.83.0, tensix-runner y tensix-kernels (commits fijados en install.sh), SFPI 7.96.0 aprovisionado por el script en el venv del bundle.
- Memoria de pesos: 5,43 GB en bfp8-packed, con lo que el checkpoint cabe en un solo Blackhole de 32 GB con margen amplio.
- Despliegue: el bundle se sirve como servidor HTTP compatible con OpenAI en el puerto 20000; el autor documenta el flujo con `tt-model pull`, `serve`, `check` y `stop`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Cache de compilacion: el primer arranque compila kernels TT-NN por longitud de prompt y los guarda en .tt-cache; la primera peticion de cada longitud sufre ese coste.
- Latencia medida (ISL 512, OSL 128, 1 usuario): TTFT de 119,0 ms en p150; 84,06 tokens/s de generacion y 4.302,3 tokens/s de prefill.
- No cabe en GPU de consumo NVIDIA/AMD: depende especificamente del hardware Tenstorrent y de la pila ttnn.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-tt-model | ~4B (bfp8-packed, 5,43 GB) | 4.224 tokens por defecto | Apache-2.0 | Tenstorrent Blackhole (P150, p300, p300x2) | Bundle en HF + weights en Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | No especificada en esta ficha; el bundle limita a 4.224 por defecto | Apache-2.0 | GPU NVIDIA/AMD/CPU | Modelo original en HF |
| Otros modelos de ~4B instructivos (p. ej. Llama 3.x 3B o Gemma 2/3 2B) | ~2-4B | Variable | Licencias propias (no Apache-2.0 en general) | GPU convencional | Ecosistema estandar |
| Implementaciones vLLM/llama.cpp de Qwen3-4B-Instruct-2507 | ~4B | Configurable en servidor | Apache-2.0 | GPU NVIDIA/AMD/Apple Silicon/CPU | Comunidad y repos oficiales |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; las cifras publicadas del bundle Tenstorrent solo son comparables entre perfiles p150/p300/p300x2.

## Limitaciones y advertencias

- Servicio de un solo usuario: max_num_seqs fijado en 1; no sirve para carga concurrente sin multiples instancias o chips.
- Contexto limitado: 4.224 tokens por defecto, muy por debajo de los contextos habituales de servidores vLLM sobre GPU.
- Acoplamiento a hardware: requiere exactamente Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no funciona en GPU ni en CPU.
- Arranque lento inicial: la compilacion de kernels TT-NN por longitud de prompt en .tt-cache implica penalizacion en la primera peticion de cada longitud; conviene precalentar con longitudes representativas.
- Restricciones de licencia: el bundle y el servidor son Apache-2.0 y los pesos conservan la licencia upstream apache-2.0, por lo que no hay restriccion adicional para uso comercial, pero el proyecto es una iniciativa de comunidad y no esta afiliado, avalado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Sin datos de idiomas ni de calidad de tarea en la ficha: no es posible confirmar el comportamiento multilingue ni la fidelidad comparada con el checkpoint original.
- Riesgo de alucinacion: inherente al modelo base Qwen3-4B-Instruct-2507; esta adaptacion no documenta cambios de seguridad ni filtros de contenido.
- Versiones fijadas: commit de pesos 6f9fea42478d, ttnn 0.83.0, SFPI 7.96.0 y commits de tensix-runner/tensix-kernels; cambios fuera de esas versiones no estan soportados.
- Actualizacion reciente (2026-12-27): se corrigen errores para peticiones mal formadas y se conservan las etiquetas tool en las respuestas; hay que volver a descargar el bundle para aplicar el cambio.

## Enlaces

- Hugging Face (bundle tt-model): https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-tt-model
- Pesos Tenstorrent Tensix (bfp8-packed): https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
