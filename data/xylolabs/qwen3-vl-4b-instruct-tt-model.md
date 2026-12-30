# Xylolabs/Qwen3-VL-4B-Instruct-tt-model

## Resumen

Qwen3-VL-4B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-VL-4B-Instruct sobre hardware Tenstorrent Blackhole (una sola chip P150 de 32 GB GDDR6). No es un modelo entrenado desde cero, sino un bundle con scripts de instalacion, servidor HTTP compatible con la API de OpenAI y pesos cuantizados en formato bfp4-packed (4,14 GB) alojados en el repositorio Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix.

El problema que resuelve es la portabilidad de un LLM de 4.000 millones de parametros a aceleradores Tenstorrent mediante ttnn 0.83.0, tensix-runner y tensix-kernels, evitando la dependencia de GPU NVIDIA. Aunque el modelo base es multimodal (VL), esta ficha sirve unicamente el camino de texto: entrada de texto y salida de texto, con un contexto por defecto de 4.224 tokens y atencion a un solo usuario (max_num_seqs igual a 1).

Su relevancia reside en que demuestra inferencia practica de un modelo Qwen3 en Blackhole con metricas publicadas: 97,3 ms de TTFT, 98 tokens por segundo de generacion y 75,3 W de consumo en una chip P150. La licencia Apache-2.0 del bundle y de los pesos facilita su uso comercial, si bien las cuantizaciones y el soporte de hardware son especificos de este ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3-VL-4B-Instruct (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor |
| Tipos de cuantizacion | bfp4-packed (formato Tenstorrent); otros no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos bfp4-packed servidos desde Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (4,14 GB); safetensors no indicado |

## Arquitectura y entrenamiento

La ficha no describe los detalles de entrenamiento del modelo base; los datos disponibles remiten a Qwen/Qwen3-VL-4B-Instruct como base_model, con licencia Apache-2.0. El paquete Xylolabs envuelve ese modelo con pesos cuantizados en bfp4-packed y un stack de ejecucion para Tenstorrent: ttnn 0.83.0, tensix-runner y tensix-kernels, con commits fijados en install.sh. No se menciona RLHF, DPO ni composicion del dataset de entrenamiento en la informacion proporcionada.

Las innovaciones tecnicas descritas son de despliegue, no de arquitectura del modelo: compilacion de kernels TT-NN por longitud de prompt en el directorio .tt-cache en el primer arranque, servidor HTTP compatible con OpenAI, soporte de tool calling y cache de modelos gestionada por tt-model-manager. Se indica que la decodificacion se ejecuta en modo plano sin MTP.

## Capacidades

- Generacion de texto en ingles y otros idiomas no especificados (idiomas no disponibles en la ficha).
- Soporte de tool calling / function calling, comprobable con tt-model check --tools; el changelog indica que las llamadas a herramientas conservan los tipos de argumento.
- Capacidad de streaming con listas y ocultacion de cadenas de parada, segun el changelog del 2026-12-30.
- Capacidades de vision del modelo base Qwen3-VL-4B-Instruct no expuestas: el bundle sirve unicamente el modelo de texto (texto a texto).
- Compatibilidad con la API HTTP de OpenAI para integracion con clientes existentes.
- Gestion del ciclo de vida del modelo mediante tt-model (pull, serve, check, stop).

## Casos de uso

- Servidor de inferencia local en Blackhole P150: el bundle arranca un servidor HTTP compatible con OpenAI con contexto de 4.224 tokens, adecuado para prototipos y aplicaciones de un solo usuario en entornos sin GPU NVIDIA.
- Automatizacion de agentes con tool calling: el modelo base soporta function calling y el changelog confirma que se preservan los tipos de argumento, por lo que puede usarse en flujos donde el LLM invoca APIs y devuelve JSON estructurado.
- Asistentes conversacionales de un solo usuario: con max_num_seqs igual a 1 y 98 tokens por segundo de generacion en P150, encaja en asistentes personales o entornos de demostracion sin concurrencia.
- Evaluacion y benchmarking de hardware Tenstorrent: las metricas publicadas (TTFT, pp, tg, W, J/tok) permiten comparar p150, p300 y p300x2 en escenarios de ISL 512 y OSL 128.
- Generacion de codigo en pipelines internos: al ser un modelo de 4B con tool calling y licencia Apache-2.0, puede integrarse como asistente de codigo en herramientas de desarrollo sin dependencia de servicios en la nube.
- Educacion e investigacion sobre acceleradores: el bundle documentado con quickstart para agentes y para humanos facilita reproducir inferencia LLM en silicio Tenstorrent con comandos concretos.
- Integracion en aplicaciones existentes mediante la API OpenAI-compatible: cualquier cliente que hable con OpenAI se puede redirigir al puerto 20000 del servidor local.
- Despliegue en entornos de bajo consumo energetico: el perfil P150 consume 75,3 W y 0,765 J/tok, util en despliegues donde la eficiencia energetica prima sobre el throughput maximo.

## Benchmarks y rendimiento

Los datos publicados por el autor son de rendimiento de inferencia, no de calidad del modelo (no hay resultados de MMLU, HumanEval u otros en la informacion disponible).

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 97,3 | 5.264,8 | 98,00 | 75,3 | 0,765 | 1 chip bfp4-packed (d4096: 81,92) |
| p300 | 512 | 128 | 1 | 102,8 | 4.980,5 | 109,39 | 118,7 | 0,960 | 2 chips bfp4-packed (d4096: 95,80) |
| p300x2 | 512 | 128 | 1 | 88,4 | 5.789,3 | 125,93 | 204,7 | 1,403 | 4 chips bfp4-packed (d4096: 113,82) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP), batch 1, decodificacion plana sin MTP, ttnn 0.83.0 y telemetria hwmon a 4 Hz.

## Requisitos de hardware

- Acelerador: una chip Tenstorrent Blackhole con 32 GB GDDR6; perfiles p300 y p300x2 requieren 2 y 4 chips respectivamente.
- Requisitos de sistema: Linux x86_64, TT-KMD 2.11 o superior; install.sh instala SFPI 7.96.0 en el entorno venv del bundle si es necesario.
- No se documenta ejecucion en GPU NVIDIA, AMD, CPU ni Apple Silicon; el bundle esta orientado exclusivamente a Blackhole.
- Pesos cuantizados bfp4-packed de 4,14 GB, por lo que el cuello de botella no es la memoria sino el driver y la chip.
- Latencia y throughput estimados (perfil p150): TTFT 97,3 ms, pp 5.264,8 tok/s, tg 98,00 tok/s, consumo 75,3 W.
- Opciones de despliegue: tt-model-manager (comandos tt-model pull/serve/check/stop) con servidor compatible con OpenAI en el puerto 20000; vLLM figura como tag del repositorio pero no se detalla soporte nativo en la ficha. No se menciona llama.cpp, Ollama ni TGI.
- Contexto por defecto de 4.224 tokens y un usuario concurrente (max_num_seqs igual a 1).
- El primer arranque compila kernels TT-NN por longitud de prompt en .tt-cache, lo que introduce un coste inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-tt-model | 4B | 4.224 tokens (por defecto en servidor) | Inferencia Blackhole p150: 98 tok/s, 0,765 J/tok; calidad no disponible | Apache-2.0 | Hugging Face + tt-model-manager |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | no disponible en la ficha | no disponible | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (pesos) | 4B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Modelos de 4B en GPU (p. ej. Qwen3-4B) | 4B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a los elementos citados en la informacion disponible; no se dispone de mediciones comparables frente a despliegues en GPU o en otros frameworks.

## Limitaciones y advertencias

- Solo soporta texto: aunque el modelo base es multimodal (VL), el bundle sirve el modelo de texto (texto a texto) y no expone la entrada de imagen.
- Contexto limitado a 4.224 tokens por defecto, inferior al contexto nativo del modelo Qwen3-VL-4B-Instruct (no disponible en esta ficha).
- Concurrencia restringida a un unico usuario (max_num_seqs igual a 1), no apto para servidores multitenedor.
- Requiere hardware expecifico Tenstorrent Blackhole y Linux x86_64 con TT-KMD 2.11 o superior; no se documenta portabilidad a otras plataformas.
- El primer arranque compila kernels TT-NN por longitud de prompt en .tt-cache, lo que puede penalizar el tiempo de inicio.
- El proyecto es independiente y no esta afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.
- Riesgo de alucinacion no evaluado: no se han publicado resultados de calidad ni sesgos del modelo en la informacion disponible.
- El bundle no tiene descargas ni likes registrados y su primera version es reciente (diciembre de 2026), por lo que el ecosistema de soporte y mantenimiento es incipiente.
- La licencia Apache-2.0 permite uso comercial del bundle y de los pesos, pero conviene verificar los terminos del modelo base en su pagina oficial.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3-VL-4B-Instruct-tt-model](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-tt-model)
- [Modelo base: Qwen/Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
- [Pesos cuantizados: Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-tt-model/)
- [tenstorrent/tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
- [XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [XylolabsInc/tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
