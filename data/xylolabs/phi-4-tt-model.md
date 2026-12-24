# Xylolabs/phi-4-tt-model

## Resumen

phi-4-tt-model es un paquete de despliegue de Xylolabs que ejecuta microsoft/phi-4 sobre una única unidad Tenstorrent Blackhole P150 (y configuraciones multimotor P300 y P300x2) mediante tensix-runner, tensix-kernels y ttnn 0.83.0, exponiendo una API HTTP compatible con OpenAI. No es un modelo entrenado desde cero, sino un bundle de pesos cuantizados en bfp8-packed (16,54 GB) junto a scripts de instalación y servicio gestionados con tt-model-manager.

El interés práctico está en llevar un modelo de 14.000 millones de parámetros a aceleradores Tensix de bajo consumo sin depender de GPUs CUDA: el perfil P150 alcanza 30,12 tokens/s de generación con 267,1 ms de TTFT en peticiones de 512 tokens de entrada y 128 de salida, consumiendo 88,8 W. Es relevante ahora para equipos que evalúan alternativas de inferencia local sobre hardware no NVIDIA, con licencia MIT para los pesos y Apache-2.0 para los scripts.

El alcance es deliberadamente estrecho: servidor mono-petición (max_num_seqs = 1) con ventana máxima de 4224 tokens, lo que lo sitúa como herramienta de evaluación e implantación empaquetada más que como plataforma de servicio multiusuario de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/phi-4; no se detalla en la model card del bundle) |
| Parametros totales | No disponible en la model card del bundle (modelo base microsoft/phi-4) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4224 tokens como límite del servidor (max_model_len); contexto nativo del modelo base no especificado en esta ficha |
| Tipos de cuantizacion | bfp8-packed (formato bfp8 sobre Tensix); KL divergence y precisión reportadas en el repositorio de pesos Xylolabs/phi-4-Tenstorrent-Tensix |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos, según microsoft/phi-4); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | bfp8-packed (16,54 GB), servido desde Xylolabs/phi-4-Tenstorrent-Tensix (commit 5110f4be40b7) |

## Arquitectura y entrenamiento

El bundle no entrena ningún modelo: carga los pesos origen de microsoft/phi-4 y los ejecuta a través de tensix-runner y tensix-kernels, con commits fijados en install.sh sobre ttnn 0.83.0. La ejecución se realiza por kernels compilados a medida para TT-NN, de modo que la longitud del prompt provoca una compilación por longitud la primera vez y queda almacenada en el directorio .tt-cache, lo que explica el coste de arranque inicial.

Los pesos se distribuyen cuantizados en bloque en formato bfp8-packed (bfp8 empaquetado), con un tamaño total de 16,54 GB servido desde el repositorio Xylolabs/phi-4-Tenstorrent-Tensix. Las métricas de fidelidad de la cuantización (KL divergence y answer-check accuracy) se publican en ese repositorio de pesos, no en la model card del bundle. No hay información disponible sobre datos de entrenamiento, tokens vistos, mezcla del dataset ni si se aplicó RLHF o DPO, porque esa fase corresponde a microsoft/phi-4 y no se documenta aquí. Tampoco se describe ninguna innovación de decodificación especulativa ni atención lineal en esta ficha; el paquete emplea planificación multi-chip (p150, p300, p300x2) y reparto de captación con KV cache de 4096 por defecto en las métricas.

## Capacidades

- Generacion de texto a traves de una API HTTP compatible con OpenAI (pipeline text-generation).
- Servicio de comandos integrado: tt-model pull con extraccion de pesos, serve en el puerto 20000, check con prompt de prueba y stop.
- Despliegue en varias configuraciones de hardware Tensix: 1 chip (p150), 2 chips (p300) y 4 chips (p300x2).
- Ejecucion sobre Linux x86_64 con TT-KMD >= 2.11 y SFPI 7.96.0 provisionado en el entorno virtual del bundle.
- Razonamiento, matematicas y codigo: heredados del modelo base microsoft/phi-4, pero no cuantificados ni certificados en esta model card.
- Tool calling, function calling, modo de razonamiento explicito, vision y audio: no disponibles o no documentados en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de hardware Tenstorrent: el bundle permite comparar rendimiento real de phi-4 sobre Blackhole P150, P300 y P300x2 (TTFT, tokens/s, watts y J/token) sin escribir kernels, usando tt-model serve y tt-model check.
- Asistente interactivo monousuario en escritorio con diseno de bajo consumo: con 88,8 W y 30,12 tokens/s en P150 para peticiones de 512/128, encaja en una estacion de desarrollo x86_64 con Linux y una tarjeta Blackhole dedicada.
- Prototipos de agentes y automatizaciones en un unico hilo: la API compatible con OpenAI permite conectar clientes existentes durante pruebas de concepto, con la precaucion de que max_num_seqs = 1 impide concurrencia real.
- Generacion de codigo y tareas de razonamiento de una sola peticion: peticiones acotadas a 4224 tokens de contexto pueden reenviarse al servidor local, aunque la calidad depende de phi-4 base y no se publican benchmarks del bundle.
- Pipelines offline de extraccion o resumen de documentos cortos: un port 20000 local y licencia MIT de los pesos permiten integrarlo en scripts internos sin pasar por servicios en la nube.
- Banco de pruebas para la propia pila Tensix: los perfiles con d4096 (27,82; 47,16 y 56,17 tokens/s) sirven para medir mejoras de tensix-kernels antes de llevar modelos mayores a la misma infraestructura.
- Evaluacion de cuantizacion bfp8: comparar salidas y KL divergence respecto a phi-4 en precision original gracias a los repositorios separados del bundle y de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion proporcionada. La model card unicamente ofrece metricas de rendimiento de sistema medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 267,1 | 1.917,0 | 30,12 | 88,8 | 3,007 | 1 chip, bfp8-packed (d4096: 27,82) |
| p300 | 512 | 128 | 1 | 160,7 | 3.185,3 | 51,14 | 162,2 | 3,086 | 2 chips, bfp8-packed (d4096: 47,16) |
| p300x2 | 512 | 128 | 1 | 126,0 | 4.063,3 | 65,97 | 271,0 | 3,884 | 4 chips, bfp8-packed (d4096: 56,17) |

## Requisitos de hardware

- Acelerador requerido: Tenstorrent Blackhole. Perfiles soportados: P150 (1 chip), P300 (2 chips) y P300x2 (4 chips). No se soporta GPU NVIDIA/AMD segun la model card.
- Consumo medido: 88,8 W en p150, 162,2 W en p300 y 271,0 W en p300x2, con eficiencia de 3,007 a 3,884 J/token.
- Memoria: los pesos bfp8-packed ocupan 16,54 GB en disco; el requisito de memoria del dispositivo no se detalla en la informacion proporcionada.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (se instala automaticamente en el entorno virtual del bundle si falta).
- Software: tt-model-manager, ttnn 0.83.0, tensix-runner y tensix-kernels con commits fijados en install.sh.
- Despliegue: servidor HTTP compatible con OpenAI lanzado con tt-model serve --port 20000. No se soportan vLLM, llama.cpp, Ollama ni TGI sobre este hardware (la etiqueta vllm se refiere al formato de cliente compatible).
- Latencia y throughput estimados: los indicados en la tabla de rendimiento; el primer arranque compila kernels TT-NN por longitud de prompt en .tt-cache, por lo que la latencia inicial es mayor.
- No cabe en GPUs de consumo (RTX 4090, etc.) segun la informacion disponible: el backend es exclusivo de Tensix/ttnn.

## Comparativa con modelos similares

No hay en la model card datos comparativos con otros bundles. La referencia directa es el propio modelo base:

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phi-4-tt-model (Xylolabs) | No disponible (base phi-4) | 4224 tokens en servidor | 30,12-65,97 tok/s según perfil Tensix | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face, bundle para Tenstorrent Blackhole |
| microsoft/phi-4 | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | MIT | Hugging Face, pesos originales en precision estándar |
| Xylolabs/phi-4-Tenstorrent-Tensix | No disponible | No disponible | Fuente de KL divergence y answer-check accuracy | MIT (pesos) | Hugging Face, 16,54 GB bfp8-packed |

Comparativa con otros modelos de tamaño similar o tarea equiparable: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor mono-peticion: max_num_seqs = 1, por lo que no admite concurrencia; cualquier carga multiusuario requiere encolar en un frontend externo o lanzar varias instancias en hardware distinto.
- Contexto limitado a 4224 tokens (max_model_len), inferior al contexto nativo de phi-4.
- Arranque lento inicial: los kernels TT-NN se compilan por longitud de prompt en .tt-cache; peticiones con longitudes nuevas disparan recompilacion.
- Sin benchmarks de calidad ni KL divergence publicados en la model card del bundle: la fidelidad de la cuantizacion debe consultarse en el repositorio de pesos Xylolabs/phi-4-Tenstorrent-Tensix antes de asumir paridad con phi-4.
- Cuantizacion bfp8-packed: se espera degradacion respecto a los pesos originales, no cuantificada en esta ficha por falta de datos.
- Sesgos conocidos y riesgo de alucinacion: no se documentan en la model card; se heredan de phi-4 y requieren evaluacion propia en produccion.
- Idiomas soportados no declarados; no asumir soporte multilingue sin verificar con muestras.
- Dependencia de versiones concretas: TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 y commits fijados de tensix-runner/tensix-kernels. Cambios de version pueden romper la compatibilidad del bundle.
- Licencia: pesos bajo MIT (microsoft/phi-4), scripts y manifiesto bajo Apache-2.0. El proyecto es comunitario e independiente, no afiliado a Tenstorrent; Blackhole, Tensix y Wormhole son marcas registradas de Tenstorrent Inc.
- Uso de la etiqueta compatible con OpenAI: describe la interfaz HTTP, no implica soporte de las funcionalidades avanzadas del servidor vLLM (por ejemplo, batching continuo).

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/phi-4-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
