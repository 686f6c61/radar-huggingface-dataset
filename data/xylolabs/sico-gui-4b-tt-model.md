# Xylolabs/Sico-GUI-4B-tt-model

## Resumen

Sico-GUI-4B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-4B (4.000 millones de parametros) sobre hardware Tenstorrent Blackhole, concretamente en un chip P150. No es un modelo nuevo, sino un bundle de inferencia que combina los pesos cuantizados en bfp8 con los runners y kernels propios de Xylolabs (tensix-runner y tensix-kernels) sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

El modelo base, Sico-GUI-4B, es un modelo de la familia Qwen3 orientado a generacion de texto y tareas de interfaz grafica. El bundle esta pensado para entornos Linux x86_64 con aceleradores Blackhole y el gestor tt-model, y carga los pesos desde el repositorio Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix en formato bfp8 (9,10 GB).

Su relevancia actual es acotada pero especifica: permite evaluar y servir un modelo de 4B en hardware no-GPU (Tenstorrent), con metricas de rendimiento publicadas para configuraciones de 1, 2 y 4 chips, y con soporte de tool calling a traves del servidor compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3, segun tags) |
| Parametros totales | 4B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len del servidor HTTP) |
| Tipos de cuantizacion | bfp8 (formato nativo Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8 (carpeta bfp8/, 9,10 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base microsoft/Sico-GUI-4B ni sus datos de entrenamiento. Los tags del repositorio indican que pertenece a la familia Qwen3, lo que sugiere un transformer decoder-only, pero no se proporcionan detalles sobre numero de capas, dimension de atencion, composicion del dataset ni si hubo RLHF o DPO.

Lo que si esta documentado es la capa de despliegue: el bundle ejecuta los pesos en formato bfp8 sobre ttnn 0.83.0 mediante tensix-runner y tensix-kernels, con compilacion de kernels TT-NN por longitud de prompt en la primera ejecucion (cache .tt-cache). El servidor HTTP es compatible con OpenAI y soporta tool calling (verificable con tt-model check --tools).

## Capacidades

- Generacion de texto en un servidor HTTP compatible con OpenAI.
- Soporte de tool calling / function calling (verificado por el comando tt-model check --tools).
- Razonamiento y generacion de codigo: no documentado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Vision y audio: el modelo base podria soportarlos, pero este bundle es solo texto; las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Modo thinking: no documentado.
- Ejecucion en hardware Tenstorrent Blackhole (P150, p300, p300x2).

## Casos de uso

- Servicio de inferencia en hardware Tenstorrent: desplegar un modelo de 4B en un chip Blackhole P150 mediante tt-model serve, util para equipos que quieren evaluar aceleradores no-GPU con una API compatible con OpenAI.
- Integracion con clientes OpenAI: al exponer un endpoint compatible, se puede conectar cualquier cliente que hable el protocolo de OpenAI (SDKs, frameworks de agentes) sin cambios de codigo.
- Pruebas de tool calling en entornos de borde: el soporte de function calling permite validar flujos de agentes simples en hardware de bajo consumo (60,2 W en P150).
- Prototipado de asistentes de interfaz grafica: el modelo base Sico-GUI-4B esta orientado a tareas de GUI, por lo que el bundle sirve para experimentar con generacion de texto relacionada con interfaces en un entorno controlado.
- Benchmarking de infraestructura: las metricas publicadas (TTFT, tokens/s, J/tok) permiten comparar configuraciones de 1, 2 y 4 chips en un mismo modelo.
- Desarrollo de kernels y runners: al estar acompanado de tensix-runner y tensix-kernels, es util para ingenieros que trabajan en la pila de software de Tenstorrent.

## Benchmarks y rendimiento

Rendimiento de inferencia publicado en la model card (QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0, ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 172,4 | 2.969,2 | 49,71 | 60,2 | 1,169 | 1 chip bfp8 (d4096: 48,81) |
| p300 | 512 | 128 | 1 | 105,1 | 4.869,6 | 76,34 | 119,1 | 1,477 | 2 chips bfp8 (d4096: 72,25) |
| p300x2 | 512 | 128 | 1 | 102,5 | 4.996,9 | 111,17 | 220,0 | 1,782 | 4 chips bfp8 (d4096: 109,62) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite al repositorio Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix para datos de divergencia KL y precision de answer-check.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en memoria de chip Tenstorrent Blackhole, no en GPU. Los pesos bfp8 ocupan 9,10 GB.
- GPU recomendadas: no aplica. Hardware objetivo: Blackhole P150 (1 chip), p300 (2 chips), p300x2 (4 chips).
- Cabe en consumer GPU: no disponible; el bundle esta disenado para Tenstorrent, no para GPU de consumo.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager, SFPI 7.96.0 (instalado por install.sh).
- Despliegue: tt-model pull / tt-model serve (servidor HTTP compatible con OpenAI, puerto configurable, por defecto 20000).
- Latencia y throughput: TTFT de 172,4 ms (P150) a 102,5 ms (4 chips); generacion de 49,71 a 111,17 tok/s segun configuracion.
- Consumo: 60,2 W (P150), 119,1 W (p300), 220,0 W (p300x2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-tt-model | 4B | 4224 tokens (servidor) | Tenstorrent Blackhole | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face |
| microsoft/Sico-GUI-4B | 4B | no disponible | GPU convencional | MIT | Hugging Face |
| Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix | 4B | no disponible | Tenstorrent Blackhole | MIT (pesos) | Hugging Face |

La comparativa con modelos de la misma categoria en GPU (por ejemplo, otros modelos Qwen3 de 4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor HTTP de una sola peticion concurrente (max_num_seqs = 1): no apto para cargas con concurrencia real.
- Longitud de contexto limitada a 4224 tokens en el servidor, muy por debajo de lo habitual en modelos Qwen3.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, aunque el modelo base pueda soportarlas.
- Primera ejecucion lenta: compila kernels TT-NN por longitud de prompt en .tt-cache.
- Dependencia fuerte de hardware y software especificos (Blackhole, TT-KMD >= 2.11, ttnn 0.83.0, Linux x86_64); no es portable a GPU sin cambiar de bundle.
- Sin datos publicados de calidad (benchmarks), sesgos ni idiomas soportados en la informacion disponible.
- Riesgo de alucinacion no evaluado en la documentacion proporcionada.
- Licencia MIT en pesos y Apache-2.0 en scripts: permite uso comercial, pero conviene revisar las condiciones del modelo base microsoft/Sico-GUI-4B.
- Proyecto comunitario independiente: no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
