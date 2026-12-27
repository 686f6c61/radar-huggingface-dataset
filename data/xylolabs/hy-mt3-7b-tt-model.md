# Xylolabs/Hy-MT3-7B-tt-model

## Resumen
Hy-MT3-7B-tt-model es un bundle de despliegue publicado por Xylolabs que ejecuta el modelo base tencent/Hy-MT3-7B (7.000 millones de parametros, licencia Apache-2.0) sobre hardware Tenstorrent Blackhole, en concreto sobre un chip P150, mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo nuevo, sino un paquete de inferencia con pesos pre-cuantizados que expone un servidor HTTP compatible con OpenAI.
El modelo base esta orientado a generacion de texto mediante la pipeline text-generation. Los pesos se sirven en formato bfp8 empaquetado con un tamano de 8,48 GB, lo que permite ejecutar el modelo en un único chip Blackhole (perfil p150) y escalar hasta cuatro chips en configuraciones p300 y p300x2.
Su relevancia ahora radica en que demuestra una via practica de servir un modelo de 7B en aceleradores Tenstorrent en lugar de GPU de NVIDIA, con throughput medido de hasta 41,55 tokens/s de generacion en cuatro chips. Es un proyecto comunitario de Xylolabs Inc., no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT3-7B; no se detalla en la informacion proporcionada) |
| Parametros totales | 7B (segun el propio identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp8 empaquetado (bfp8-packed, 8,48 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp8-packed (pesos alojados en Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix) |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna del modelo base tencent/Hy-MT3-7B ni sus datos de entrenamiento, tokens consumidos, composicion del dataset o si se aplicaron tecnicas como RLHF o DPO. Lo que si se documenta es la capa de ejecucion: el modelo se compila a granos de tensor para Tensix mediante tensix-kernels y se ejecuta con tensix-runner sobre ttnn 0.83.0, con pesos cuantizados a bfp8 empaquetado.
El bundle incluye un manifest y un script install.sh que aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario. La primera ejecucion compila los kernels de TT-NN; en una segunda ejecucion, sobre 4 nucleos de un Ryzen 9 9950X, el arranque tardó 54 segundos. El servidor HTTP es compatible con OpenAI pero de peticion unica (max_num_seqs = 1).

## Capacidades
- Generacion de texto en ingles y otros idiomas (idiomas concretos no disponibles en la informacion proporcionada).
- Servicio compatible con la API HTTP de OpenAI, con endpoint de generacion de texto.
- Soporte de etiquetas de tool calling en las respuestas: el changelog del 27 de diciembre de 2026 indica que las etiquetas de herramienta en las respuestas se conservan.
- Uso como base para agentes: el quickstart incluye un prompt pensado para que un agente de codigo ejecute el bundle mediante tt-model.
- Ejecucion en hardware Tenstorrent Blackhole (P150, p300, p300x2) en vez de GPU de NVIDIA.
- Cuantizacion bfp8 empaquetada que reduce el peso de los pesos a 8,48 GB.
- No se documentan capacidades de vision, audio, razonamiento multi-paso explicito ni modo de pensamiento.

## Casos de uso
- Inferencia de generacion de texto en pruebas de concepto sobre Blackhole: el modelo se sirve con tt-model serve en el puerto 20000 y se valida con tt-model check "Say hello in one sentence.", ideal para validar la cadena de compilacion de kernels antes de escalar.
- Evaluacion de alternativas de hardware a GPU en entornos de desarrollo: permite medir throughput y latencia en chips Tenstorrent (perfil p150 con 28,07 tokens/s de generacion) y comparar frente a despliegues en GPU.
- Generacion de texto por lotes en un unico chip P150: con 1.622,6 tokens/s de prefill y 28,07 de generacion, encaja en tareas de baja concurrencia como resumen o redaccion asistida de una sola peticion a la vez.
- Despliegue escalado en multi-chip p300 y p300x2: reduce el TTFT de 315,5 ms a 94,6 ms y 84,7 ms respectivamente, y sube la generacion hasta 41,55 tokens/s, util para servicios internos con latencia exigente.
- Pipeline con agente de codigo que ejecuta el bundle: el quickstart proporciona un prompt para que un agente lance tt-model pull, tt-model serve y las comprobaciones de forma automatica, util en entornos de CI experimentales.
- Uso experimental de tool calling: dado que las etiquetas de herramienta se conservan en las respuestas y el servidor es compatible con OpenAI, el modelo se puede integrar en aplicaciones que consuman un formato de llamadas a funciones, siempre que se respete el limite de una peticion concurrente.
- Pruebas de cuantizacion bfp8 en modelos de 7B: el bundle permite comparar KL divergence y precision de respuestas frente al modelo base tencent/Hy-MT3-7B, segun se indica en la ficha de pesos Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada. Si se incluyen metricas de inferencia del propio bundle en QuietBox 2 (4 x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 315,5 | 1.622,6 | 28,07 | 53,2 | 1,868 | 1 chip, bfp8-packed (d4096: 25,88) |
| p300 | 512 | 128 | 1 | 94,6 | 5.414,2 | 38,80 | 107,8 | 2,743 | 2 chips, bfp8-packed (d4096: 36,04) |
| p300x2 | 512 | 128 | 1 | 84,7 | 6.046,8 | 41,55 | 190,5 | 4,551 | 4 chips, bfp8-packed (d4096: 38,19) |

## Requisitos de hardware
- Hardware minimo: 1 chip Tenstorrent Blackhole P150, Linux x86_64, TT-KMD >= 2.11 y el gestor tt-model.
- Escalado: configuraciones p300 (2 chips) y p300x2 (4 chips) en QuietBox 2; 4 x Blackhole p300c a 180 W TDP.
- Memoria: los pesos bfp8 empaquetados ocupan 8,48 GB; no se trata de VRAM de GPU sino de memoria del dispositivo Blackhole.
- No cabe en GPU de consumo del tipo RTX 4090 porque no es un despliegue sobre CUDA.
- Despliegue: tt-model pull Xylolabs/Hy-MT3-7B-tt-model --with-weights, tt-model serve ... --port 20000, con servidor HTTP compatible con OpenAI sobre ttnn 0.83.0 y tensix-runner. No se documentan rutas de despliegue con vLLM estandar, llama.cpp, Ollama o TGI en GPU.
- Arranque en frio: la primera ejecucion compila los kernels de TT-NN; una segunda ejecucion tardo 54 segundos en 4 nucleos de un Ryzen 9 9950X.
- Concurrencia: max_num_seqs = 1 y max_model_len = 4.224.
- Consumo: 53,2 W en p150, 107,8 W en p300 y 190,5 W en p300x2, con 1,868, 2,743 y 4,551 J/token respectivamente.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. Dentro del propio bundle, la comparativa relevante es entre perfiles de hardware:

| Variante | Chips | TTFT (ms) | tg (tokens/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|
| p150 | 1 | 315,5 | 28,07 | 53,2 | 1,868 |
| p300 | 2 | 94,6 | 38,80 | 107,8 | 2,743 |
| p300x2 | 4 | 84,7 | 41,55 | 190,5 | 4,551 |

## Limitaciones y advertencias
- Servidor de peticion unica: max_num_seqs = 1, lo que limita la concurrencia a un usuario en la practica.
- Contexto maximo de 4.224 tokens en el servidor, bastante reducido para tareas de documento largo.
- No se documentan sesgos conocidos ni riesgo de alucinacion en la informacion proporcionada, pero no hay benchmarks de calidad que permitan valorarlo; conviene evaluar el modelo base tencent/Hy-MT3-7B antes de produccion.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificar el modelo base.
- Requisitos de plataforma estrictos: Linux x86_64, TT-KMD >= 2.11 y hardware Tenstorrent Blackhole; no es un despliegue portable a GPU.
- Compilacion de kernels en el primer arranque, con un coste de arranque en frio significativo.
- Licencia: los scripts y el manifest del bundle son Apache-2.0; los pesos siguen la licencia del modelo base tencent/Hy-MT3-7B (apache-2.0). Aunque la licencia es permisiva, conviene revisar las condiciones del modelo base para uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Cero descargas y cero likes en el momento de la consulta, lo que sugiere poca validacion externa del bundle.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-tt-model
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Pesos en formato Tenstorrent Tensix: https://huggingface.co/Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (recursos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
