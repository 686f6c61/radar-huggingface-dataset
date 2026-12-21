# Xylolabs/Inkling-2-Mini-tt-model

## Resumen

Inkling-2-Mini-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo thinkingmachines/Inkling-2-Mini sobre hardware Tenstorrent Blackhole P150 mediante el stack tensix-runner, tensix-kernels y ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es una adaptación de inferencia del modelo base, con pesos cuantizados en formato bfp4 (52,16 GB) almacenados en el repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix.

El modelo base es un transformer de arquitectura MoE (mezcla de expertos) según las etiquetas del repositorio, y el grafo de decodificación descrito en la model card corresponde a 40 capas con 4 bucles MoE. La relevancia de esta ficha radica en que documenta una vía de ejecución alternativa a GPU (aceleradores Tenstorrent) para un modelo MoE de gran tamaño, con métricas de rendimiento medidas en QuietBox 2.

El modelo se distribuye bajo licencia Apache-2.0, tanto los scripts del bundle como los pesos heredados del modelo base. El soporte está limitado a Linux x86_64 con una Blackhole P150, TT-KMD >= 2.11 y tt-model-manager.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); grafo de decodificación de 40 capas x 4 bucles MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1280 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos bfp4 en el repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix (52,16 GB); bundle con manifiesto y scripts de despliegue |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini emplea una arquitectura MoE, según las etiquetas del repositorio. La adaptación de Xylolabs ejecuta el grafo de decodificación sobre un único chip Blackhole P150 usando tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos cuantizados a bfp4. El grafo de decodificación descrito abarca 40 capas con 4 bucles MoE y utiliza un búfer de traza en dispositivo de 256 MiB para max_model_len = 1280.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento; la contribución técnica del bundle es la integración de inferencia en hardware Tenstorrent con un servidor HTTP compatible con OpenAI y gestión de cachés MoE locales empaquetadas en el primer arranque.

## Capacidades

- Generación de texto en modo chat mediante servidor HTTP compatible con OpenAI.
- Soporte de tool calling, verificable con el comando `tt-model check --tools`.
- Ejecución de un modelo MoE cuantizado a bfp4 sobre acelerador Tenstorrent Blackhole P150.
- Servicio de inferencia de una sola petición simultánea (`max_num_seqs = 1`).
- Contexto máximo de 1280 tokens por petición.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.
- Visión y audio: no disponible.

## Casos de uso

- Evaluación de hardware Tenstorrent en laboratorio: el bundle permite medir latencia y throughput de un modelo MoE en una Blackhole P150 sin desarrollar kernels propios, usando `tt-model serve` y los comandos de comprobación incluidos.
- Pruebas de integración con clientes OpenAI: al exponer un endpoint compatible con OpenAI en el puerto 20000, se puede conectar cualquier cliente que hable ese protocolo para validar flujos de chat y tool calling.
- Prototipado de asistentes con tool calling: el soporte de herramientas (`tt-model check --tools`) permite validar llamadas a funciones en un entorno de desarrollo antes de migrar a producción.
- Benchmarking de cuantización bfp4: el bundle sirve para comparar la precisión de respuestas y la divergencia KL frente al modelo base, según los datos publicados en el repositorio de pesos.
- Investigación en inferencia de bajo consumo: con 38,4 W medidos en el perfil p150, es adecuado para estudiar eficiencia energética de modelos MoE en aceleradores dedicados.
- Demostraciones de despliegue en QuietBox 2: el perfil medido sobre 4x Blackhole p300c (180 W TDP) permite reproducir configuraciones de servidor local para demos técnicas.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 177162,6 | 2,9 | 4,80 | 38,4 | 7,764 | 1 chip, bfp4 |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). La model card remite al repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix para datos de divergencia KL y precisión de comprobación de respuestas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150 (el perfil medido usa 1 chip bfp4).
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager; el instalador aprovisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Memoria: los pesos bfp4 ocupan 52,16 GB en el repositorio; el dispositivo reserva un búfer de traza de 256 MiB para el grafo de decodificación.
- Consumo medido: 38,4 W en el perfil p150; 180 W TDP en la plataforma QuietBox 2 (4x Blackhole p300c).
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`; servidor HTTP compatible con OpenAI.
- Throughput medido: 2,9 tokens/s de prefill (pp) y 4,80 tokens/s de generación (tg) con ISL 512, OSL 128 y 1 usuario.
- TTFT medido: 177162,6 ms en el perfil p150 con ISL 512.
- Eficiencia: 7,764 J/token en el perfil p150.
- Compatibilidad con GPU consumer: no aplica; el bundle está orientado a hardware Tenstorrent, no a CUDA.
- Primer arranque: empaqueta cachés MoE locales y compila kernels TT-NN por longitud de prompt, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Inkling-2-Mini-tt-model | no disponible (MoE, 40 capas x 4 bucles) | 1280 tokens | Apache-2.0 | Bundle para Blackhole P150 | Cuantización bfp4, servidor OpenAI, 1 petición simultánea |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Apache-2.0 | Pesos originales en Hugging Face | Modelo base sin adaptación a Tenstorrent |
| Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix | no disponible | no disponible | Apache-2.0 | Pesos bfp4 (52,16 GB) | Repositorio de pesos con métricas de KL y precisión |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no apto para cargas concurrentes sin escalado horizontal.
- Contexto máximo de 1280 tokens, muy inferior al de modelos comparables; limita conversaciones largas y documentos extensos.
- Rendimiento medido bajo: 4,80 tokens/s de generación y TTFT de 177 s con ISL 512, lo que descarta uso interactivo en tiempo real.
- El primer arranque empaqueta cachés MoE y compila kernels TT-NN por longitud de prompt, añadiendo latencia y consumo de disco.
- Dependencia estricta de hardware y software: Blackhole P150, TT-KMD >= 2.11, ttnn 0.83.0 y Linux x86_64.
- La cuantización bfp4 puede degradar la calidad respecto al modelo base; la model card remite a métricas de divergencia KL no incluidas en esta ficha.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache-2.0 en scripts y pesos, pero el proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-tt-model
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/ec82aea4c15adb1bafce0ca986583ecf6501dc75
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/b77bc8545e3ad25f0e968d4dc9c00fe55fbcf2ff
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
