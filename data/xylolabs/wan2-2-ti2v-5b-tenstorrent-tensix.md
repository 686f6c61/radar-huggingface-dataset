# Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix

## Resumen

Wan2.2-TI2V-5B-Tenstorrent-Tensix es un paquete de pesos preparado por Xylolabs a partir del modelo Wan-AI/Wan2.2-TI2V-5B-Diffusers, orientado a la ejecucion del codificador de texto UMT5 sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: contiene unicamente los pesos del text encoder UMT5 del bundle Wan 2.2 TI2V-5B, convertidos a BF16/FP32 y empaquetados en safetensors con un cargador propio en PyTorch para su uso en NPUs de Tenstorrent.

El objetivo es habilitar el pipeline text-to-video de Wan 2.2 en hardware Tensix, donde el codificador de texto se ejecuta en la NPU y el resto del pipeline (difusion, VAE) se gestiona aparte. El repositorio ocupa 11,4 GB y se distribuye bajo licencia Apache 2.0, heredada tanto del bundle Wan como de la release original de Google UMT5.

Por su naturaleza (componente de un pipeline mayor, no modelo autonomo), su relevancia es acotada: interesa a quien despliegue generacion de video con Wan 2.2 sobre Wormhole o Blackhole y necesite los pesos del text encoder en un formato compatible con el stack tt-metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto UMT5 (transformer encoder) del pipeline Wan 2.2 TI2V-5B |
| Parametros totales | No disponible (pesos del text encoder UMT5 en BF16/FP32, 11,36 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y FP32 (pesos en bfloat16/float32) |
| Idiomas soportados | Multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta text-encoder-bf16/) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye los pesos del codificador de texto UMT5 extraidos de Wan-AI/Wan2.2-TI2V-5B-Diffusers, preparados para NPUs Tensix. UMT5 es un transformer encoder multilingue de la familia T5 (variante de Google, release google/umt5-xxl) que convierte el prompt de texto en embeddings que alimentan el modelo de difusion de Wan 2.2.

Los pesos se almacenan en BF16/FP32 y se cargan mediante PyTorch y safetensors con un script `load_components.py` incluido en la carpeta. El cargador expone un iterador `iter_component` que permite transmitir por trozos las filas de la matriz de embeddings (por ejemplo, las primeras 4096 filas con `embedding.000000`). Segun la model card, un adaptador debe concatenar los trozos de embedding en orden de filas, preservar la convencion de matrices NK con transposicion del operando derecho, y aportar la arquitectura y el tokenizador. No se documentan datos de entrenamiento, numero de tokens, ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Codificacion de prompts de texto a embeddings para el pipeline text-to-video de Wan 2.2 TI2V-5B.
- Soporte multilingue declarado en los metadatos del modelo.
- Carga por trozos (streaming) de la matriz de embeddings mediante el script incluido, pensada para adaptadores sobre Tensix.
- Compatibilidad con el stack tenstorrent/tt-metal para NPUs Wormhole y Blackhole.
- No incluye generacion de video por si mismo: el repositorio solo contiene el text encoder; el resto del pipeline (difusion, VAE) debe obtenerse del bundle Wan original.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue de Wan 2.2 TI2V-5B en NPUs Tenstorrent: el paquete permite cargar el codificador UMT5 en Wormhole o Blackhole dentro de un pipeline text-to-video, evitando convertir manualmente los pesos del bundle original.
- Integracion en tt-metal: desarrolladores que trabajen con el stack tenstorrent/tt-metal pueden usar estos pesos junto con el adaptador descrito en la model card para ejecutar la fase de codificacion de texto en la NPU.
- Prototipado de generacion de video en hardware Tensix: el script `load_components.py` facilita inspeccionar formas y dtypes de los tensores antes de montar el pipeline completo.
- Evaluacion de rendimiento de UMT5 en Tensix: al estar los pesos en BF16/FP32 con carga por trozos, sirve para medir latencia y throughput del text encoder en NPUs Wormhole/Blackhole.
- Investigacion sobre pipelines text-to-video en aceleradores no-GPU: util para comparar el comportamiento de Wan 2.2 en Tensix frente a ejecuciones en CUDA.
- Reutilizacion del text encoder UMT5 en otros flujos: los pesos pueden alimentar adaptadores propios que necesiten el codificador de texto de Wan 2.2 con la convencion de matrices NK documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 11,4 GB en disco; los pesos del text encoder ocupan 11,36 GB en BF16/FP32. No se indica el consumo en ejecucion.
- GPU recomendadas: no aplica directamente; el destino son NPUs Tenstorrent Tensix (Wormhole y Blackhole).
- Compatibilidad con GPU de consumo: no disponible; el paquete esta preparado para Tensix, no para CUDA.
- Opciones de despliegue: PyTorch + safetensors con el script `load_components.py` incluido; stack tenstorrent/tt-metal; guia de ejecucion en modelzoo.xylolabs.com.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix | No disponible (text encoder UMT5, 11,36 GB) | No disponible | Apache 2.0 | Hugging Face (24 descargas) |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | No disponible en la informacion | No disponible | Apache 2.0 (segun el paquete) | Hugging Face (modelo base) |
| google/umt5-xxl | No disponible en la informacion | No disponible | Apache 2.0 (segun la model card) | Hugging Face (release original de UMT5) |

La comparativa se limita a los tres modelos citados en la model card; no se dispone de datos de parametros, contexto ni benchmarks para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- No es un modelo autonomo: solo contiene el text encoder UMT5; sin el resto del pipeline Wan 2.2 (difusion y VAE) no genera video.
- Requiere un adaptador que concatene los trozos de embedding en orden de filas, respete la convencion NK con transposicion del operando derecho y aporte arquitectura y tokenizador.
- Destinado a NPUs Tenstorrent Tensix (Wormhole, Blackhole); no se documenta soporte para GPU CUDA.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma mas alla de la etiqueta "multilingual".
- Licencia Apache 2.0 heredada del bundle Wan y de UMT5; la model card incluye `UPSTREAM_LICENSE_NOTE.txt` y `NOTICE` con las fuentes y cambios, que conviene revisar antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Repositorio con muy poca traccion (24 descargas, 0 likes) y creado en noviembre de 2026; la madurez del soporte es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Release original de UMT5: https://huggingface.co/google/umt5-xxl
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/wan2.2-ti2v-5b-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio del cargador: https://github.com/XylolabsInc/tensix-bfp-gptq
