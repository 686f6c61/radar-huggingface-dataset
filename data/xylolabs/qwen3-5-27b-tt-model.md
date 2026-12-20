# Xylolabs/Qwen3.5-27B-tt-model

## Resumen

Qwen3.5-27B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3.5-27B sobre hardware Tenstorrent Blackhole (un chip P150 con 32 GB de GDDR6). No se trata de un modelo nuevo entrenado desde cero, sino de una ficha de inferencia optimizada que combina scripts de servidor, kernels propios (tensix-runner y tensix-kernels) y pesos cuantizados en bfp4-packed alojados en el repositorio Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix (20,62 GB, revisión 7b9d4cdd90b2).

La relevancia de este paquete radica en que expone el modelo base a través de un servidor HTTP compatible con la API de OpenAI sobre la pila ttnn 0.83.0, lo que permite integrarlo en flujos existentes sin reescribir clientes. Está orientado a entornos con aceleradores Tenstorrent (P150, p300 y configuraciones multi-chip como p300x2) y no a GPU convencionales.

El modelo base es un transformer de 27 000 millones de parámetros con licencia Apache-2.0, aunque la model card de este paquete no detalla la arquitectura interna, la longitud de contexto nativa, los idiomas soportados ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-27B; detalles internos no disponibles) |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4 224 tokens por defecto en este bundle (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | bfp4-packed (formato Tenstorrent BFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos mantienen licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed (directorio bfp4-packed/, 20,62 GB) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: reutiliza Qwen/Qwen3.5-27B como base y lo compila para ejecutarse sobre la pila Tenstorrent. La inferencia se realiza con tensix-runner y tensix-kernels sobre ttnn 0.83.0, con kernels TT-NN que se compilan por longitud de prompt en la primera ejecución y se almacenan en la caché `.tt-cache`. Los pesos se cargan desde Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix en formato bfp4-packed (20,62 GB), lo que reduce el espacio en memoria frente a un almacenamiento en punto flotante de mayor precisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones de arquitectura del modelo base (atención lineal, decodificación especulativa, mezcla de expertos, etc.). La model card solo documenta el perfil de rendimiento medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple sin MTP).

## Capacidades

- Generación de texto en modo chat/servidor HTTP compatible con OpenAI.
- Soporte de tool calling verificado mediante el comando `tt-model check --tools`.
- Ejecución en un único usuario simultáneo (`max_num_seqs: 1`) con contexto por defecto de 4 224 tokens.
- Servicio local mediante `tt-model serve` en el puerto 20000.
- Capacidades multimodales del modelo base (imagen y audio) no están enrutadas a través del endpoint HTTP de este bundle.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de chat local en estación de trabajo con acelerador Tenstorrent: el paquete levanta un servidor compatible con OpenAI en el puerto 20000 y permite integrar el modelo en clientes existentes (por ejemplo, librerías que hablan el protocolo de OpenAI) sin cambiar el código de aplicación.
- Automatización con tool calling: el comando `tt-model check --tools` confirma el soporte de llamadas a funciones, lo que permite conectar el modelo a APIs internas o bases de datos mediante un bucle de agente de un solo paso por turno.
- Evaluación de hardware Tenstorrent en laboratorio: útil para comparar el rendimiento entre P150, p300 y p300x2 (por ejemplo, 21,28 tok/s en P150 frente a 51,32 tok/s en p300x2) antes de decidir el despliegue.
- Prototipado de aplicaciones de generación de texto en entornos air-gapped: al ejecutarse de forma local sobre Blackhole con pesos en bfp4-packed, el modelo no requiere conexión a servicios en la nube.
- Pruebas de integración continua de pipelines de IA: el servidor HTTP permite escribir tests de regresión sobre prompts fijos y comprobar latencia y calidad de salida en cada compilación.
- Servicio de un solo usuario para tareas de resumen o reescritura de documentos cortos: el límite de 4 224 tokens de contexto y `max_num_seqs: 1` encaja con flujos interactivos individuales, no con cargas concurrentes.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del bundle sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 506,9 | 1 010,0 | 21,28 | 82,9 | 3,784 | 1 chip, bfp4-packed (d4096: 20,72) |
| p300 | 512 | 128 | 1 | 347,7 | 1 472,4 | 30,60 | 142,2 | 4,299 | 2 chips, bfp4-packed (d4096: 30,05) |
| p300x2 | 512 | 128 | 1 | 237,3 | 2 158,0 | 51,32 | 234,4 | 4,563 | 4 chips, bfp4-packed (d4096: 50,77) |

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: un chip P150 con 32 GB de GDDR6 como mínimo; configuraciones p300 (2 chips) y p300x2 (4 chips) documentadas con mayor rendimiento.
- Sistema operativo Linux x86_64 y controlador TT-KMD >= 2.11.
- Pila de software: ttnn 0.83.0, tensix-runner, tensix-kernels y tt-model-manager; `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- Almacenamiento: pesos en bfp4-packed de 20,62 GB (repositorio Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix, revisión 7b9d4cdd90b2) más la caché `.tt-cache` generada en el primer arranque.
- No es compatible con GPU NVIDIA, AMD ni Apple Silicon; no hay soporte documentado para vLLM sobre CUDA, llama.cpp, Ollama ni TGI.
- Despliegue: `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop` como comandos principales.
- Latencia y throughput estimados (batch 1, ISL 512, OSL 128): TTFT de 506,9 ms en P150, 347,7 ms en p300 y 237,3 ms en p300x2; generación de 21,28, 30,60 y 51,32 tok/s respectivamente.
- Consumo energético medido: 82,9 W (P150), 142,2 W (p300) y 234,4 W (p300x2); eficiencia de 3,784, 4,299 y 4,563 J/tok.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La particularidad de este paquete es que no compite por calidad de modelo sino por plataforma de ejecución (Tenstorrent Blackhole frente a GPU NVIDIA/AMD), y la model card no incluye comparaciones con otros backends ni con otras cuantizaciones del mismo modelo base.

| Modelo | Parametros | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-tt-model | 27B | 4 224 tokens (bundle) | Apache-2.0 | Tenstorrent Blackhole | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | Apache-2.0 | GPU convencional | Hugging Face |
| Alternativas en GPU | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El endpoint HTTP sirve solo texto; las entradas de imagen y audio del modelo base no están enrutadas.
- Servicio de un único usuario (`max_num_seqs: 1`) y contexto por defecto de 4 224 tokens: no apto para cargas concurrentes ni documentos largos sin ajuste previo.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia adicional en el arranque.
- Requiere Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no funciona en GPU convencionales.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no hay información específica del modelo base en la documentación proporcionada; deben asumirse los riesgos habituales de un modelo de 27B en producción.
- Licencia Apache-2.0 en scripts y servidor, y apache-2.0 en los pesos upstream: permisiva para uso comercial, pero conviene revisar las obligaciones de atribución de los componentes de terceros (ttnn, SFPI, TT-KMD).
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe sin validación empírica.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) para este bundle.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Xylolabs/Qwen3.5-27B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de pesos: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
