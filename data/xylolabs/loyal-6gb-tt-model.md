# Xylolabs/loyal-6gb-tt-model

## Resumen

`loyal-6gb-tt-model` es un bundle de despliegue publicado por Xylolabs que sirve el modelo base `LoyalAI/loyal-6gb` sobre un único chip Tenstorrent Blackhole `P150`. No es un modelo entrenado desde cero: es un paquete de inferencia que descarga los pesos ternarios desde el repositorio `Xylolabs/loyal-6gb-Tenstorrent-Tensix` (directorio `ternary-bfp2c/`, 8,92 GB) y los ejecuta mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, exponiendo una API HTTP compatible con OpenAI.

El interés del proyecto reside en la combinación de cuantización ternaria (formato `bfp2`, block floating point de 2 bits) con aceleración específica para la arquitectura Tensix de Tenstorrent, lo que permite ejecutar un modelo de aproximadamente 6 GB de pesos en hardware de inferencia no-GPU. El modelo base está etiquetado con la familia `qwen3_5` y licencia Apache-2.0.

La información pública disponible es escasa en cuanto a parámetros exactos, contexto de entrenamiento e idiomas: la model card se centra en el procedimiento de instalación y en las limitaciones del servidor, no en las capacidades del modelo subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen3_5`, según tags); no disponible el detalle exacto |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantización | Ternaria, formato `bfp2` / `ternary-bfp2c` (block floating point de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle y pesos del modelo base) |
| Formato de pesos | Pesos ternarios `bfp2c` en el repo `Xylolabs/loyal-6gb-Tenstorrent-Tensix` (8,92 GB); referencia de paridad con `loyal-6gb.gguf` |

## Arquitectura y entrenamiento

El bundle no documenta el entrenamiento del modelo base `LoyalAI/loyal-6gb`; la model card solo indica que deriva de él y que la familia es `qwen3_5`. La innovación técnica documentada está en la capa de ejecución: las matrices ternarias se ejecutan en los núcleos Tensix del chip Blackhole mediante `tensix-runner` y `tensix-kernels`, con commits fijados en `install.sh`, sobre `ttnn==0.83.0`. Las matmuls ternarias se ejecutan por defecto en precisión `HiFi2` y pueden subirse a `HiFi4` definiendo `TENSIX_TERNARY_FIDELITY=hifi4` en el entorno del servidor.

El flujo de despliegue requiere Linux x86_64, un chip Blackhole `P150`, TT-KMD >= 2.11 y la herramienta `tt-model` de Tenstorrent (`tt-model-manager`). `install.sh` aprovisiona SFPI `7.96.0` en el entorno virtual del bundle si es necesario. En el primer arranque se compilan kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, lo que añade latencia inicial.

## Capacidades

- Generación de texto mediante servidor HTTP compatible con OpenAI (`tt-model serve`, puerto 20000).
- Soporte de tool calling: la model card incluye la comprobación `tt-model check --tools`.
- Ejecución de un único request simultáneo (`max_num_seqs = 1`), sin batching concurrente.
- Ventana de contexto efectiva de 4224 tokens.
- Capacidades multilingües: no disponible.
- Modo de razonamiento, visión o audio: no disponible en la información proporcionada.
- Ajuste de fidelidad de cómputo ternario (`HiFi2` por defecto, `HiFi4` opcional).

## Casos de uso

- Inferencia local en hardware Tenstorrent: el bundle permite servir `loyal-6gb` en un único chip Blackhole `P150` sin GPU, útil en entornos donde se quiere evaluar o desplegar modelos en aceleradores Tensix con una API compatible con OpenAI.
- Prototipado de aplicaciones con cliente OpenAI: al exponer un endpoint compatible, cualquier cliente que hable el protocolo de OpenAI puede apuntar al puerto 20000 y consumir el modelo sin cambios de código en la capa de cliente.
- Pruebas de cuantización ternaria: el formato `bfp2` y el conmutador `TENSIX_TERNARY_FIDELITY` permiten comparar calidad y velocidad entre `HiFi2` y `HiFi4` sobre el mismo modelo, un escenario típico de investigación en cuantización extrema.
- Automatización con tool calling en flujos de un solo hilo: para tareas secuenciales donde no se necesita concurrencia (por ejemplo, un agente que encadena llamadas a funciones en serie), el soporte de `--tools` y el límite `max_num_seqs = 1` encajan con el patrón de uso.
- Validación de paridad frente a GGUF: el repositorio de pesos incluye una comprobación de paridad contra `loyal-6gb.gguf`, útil para verificar que la versión ternaria en Tensix reproduce el comportamiento del modelo de referencia.
- Evaluación de infraestructura de despliegue: el bundle sirve como caso de prueba para `tt-model-manager` (`pull`, `serve`, `check`, `stop`) y para medir prefill y decode en Blackhole `p300c`, según los datos publicados en el repositorio de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `Xylolabs/loyal-6gb-Tenstorrent-Tensix` para las cifras de prefill y decode medidas en un chip Blackhole `p300c` y para la comprobación de paridad contra `loyal-6gb.gguf`, pero esos valores no aparecen en la información proporcionada.

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole `P150` (las mediciones de rendimiento citadas se hicieron en un `p300c`).
- Sistema operativo: Linux x86_64.
- Software: TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager`, SFPI `7.96.0` (aprovisionado por `install.sh`).
- Huella de pesos: 8,92 GB en el directorio `ternary-bfp2c/` del repositorio de pesos.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU con este bundle: el runtime es específico de Tensix.
- Despliegue: `tt-model pull Xylolabs/loyal-6gb-tt-model --with-weights` y `tt-model serve Xylolabs/loyal-6gb-tt-model --port 20000`; el tag `vllm` aparece en los metadatos, pero la model card describe el servidor propio del bundle.
- Latencia y throughput: no disponibles en la información proporcionada; el primer arranque compila kernels por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/loyal-6gb-tt-model` | no disponible | 4224 | Apache-2.0 | Blackhole `P150` | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `LoyalAI/loyal-6gb` (base) | no disponible | no disponible | Apache-2.0 | no disponible | Hugging Face |
| `Xylolabs/loyal-6gb-Tenstorrent-Tensix` (pesos ternarios) | no disponible | no disponible | Apache-2.0 (según modelo base) | Blackhole | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Servidor de un solo request: `max_num_seqs = 1`, sin batching concurrente; no apto para cargas con múltiples usuarios simultáneos.
- Contexto limitado a 4224 tokens (`max_model_len = 4224`), muy por debajo de los modelos actuales de ventana larga.
- Las matmuls ternarias se ejecutan en `HiFi2` por defecto; la precisión puede afectar a la calidad y solo se eleva a `HiFi4` mediante variable de entorno.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia y consumo de disco iniciales.
- Dependencia fuerte de una versión concreta de la pila Tenstorrent (`ttnn==0.83.0`, TT-KMD >= 2.11, SFPI `7.96.0`) y de commits fijados de `tensix-runner` y `tensix-kernels`.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 en scripts, manifiesto y pesos del modelo base; conviene verificar los términos del modelo base `LoyalAI/loyal-6gb` antes de uso comercial.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/loyal-6gb-tt-model
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Pesos ternarios para Tenstorrent: https://huggingface.co/Xylolabs/loyal-6gb-Tenstorrent-Tensix
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos de Tenstorrent: https://github.com/tenstorrent/tt-model-manager
