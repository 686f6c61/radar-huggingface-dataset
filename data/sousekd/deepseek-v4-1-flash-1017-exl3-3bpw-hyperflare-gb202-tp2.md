# sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2

## Resumen

Este repositorio contiene un paquete de cuantización EXL3 a 3 bits por peso (3 bpw) del modelo DeepSeek-V4.1-Flash, empaquetado para su ejecución con el runtime NVIDIA HyperFlare sobre dos GPUs RTX PRO 6000 (arquitectura GB202) en configuración tensor-parallel 2 (TP2). El autor del empaquetado es sousekd, que parte del checkpoint EXL3 publicado por Diffbot y lo adapta al formato Flare con firmas de verificación de pesos y tablas Engram en memoria.

El modelo subyacente es DeepSeek-V4.1-Flash, un modelo multimodal (pipeline image-text-to-text) de la familia DeepSeek. El repositorio no documenta la arquitectura interna del modelo original ni el número real de parámetros; el dato de safetensors (13.309.977) corresponde al recuento de tensores del paquete cuantizado, no al número de parámetros del modelo. El tamaño del repo es de 337,2 GB y requiere unos 314 GiB de disco para su descarga sin enlaces simbólicos.

La relevancia de este paquete es práctica: permite servir un modelo de gran tamaño en hardware de estación de trabajo profesional (2x RTX PRO 6000 de 96 GB) mediante cuantización agresiva a 3 bpw, decodificación especulativa MTP y caché de prefijo en host, con verificación criptográfica de los pesos en el arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash; paquete de cuantización EXL3 para runtime HyperFlare) |
| Parametros totales | no disponible (el recuento de safetensors, 13.309.977, corresponde a tensores del paquete, no a parámetros del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el runtime configura caché de prefijo de 8G en host, no la ventana del modelo) |
| Tipos de cuantizacion | EXL3 a 3 bits por peso (3 bpw); el repo se etiqueta como 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato Flare (EXL3), con `publisher.json` para verificación de firmas |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura del modelo base DeepSeek-V4.1-Flash en la documentación disponible: ni tipo de transformer, ni composición del dataset, ni si hubo RLHF o DPO. Lo que sí está documentado es la capa de empaquetado: cuantización EXL3 a 3 bpw realizada por Diffbot sobre el checkpoint original, reempaquetada por sousekd en formato Flare para el runtime NVIDIA HyperFlare con soporte de FlashInfer/b12x de Local Inference Lab.

El paquete incorpora innovaciones de despliegue destacables: decodificación especulativa MTP (multi-token prediction) con `--mtp-draft-tokens 5`, verificación adaptativa con presupuesto máximo de 32 tokens y alpha 0.8; tablas Engram mantenidas en RAM; caché de prefijo en host con presupuesto de 8G y límite de disco a 0; y planificador con políticas `interactive` y orden TTFT `shortest`, además de fusión de cola de prefill y prefill de encoder. La build 20261124 incluye correcciones de checkpointing de caché de prefijo (cachefix de WynnD) que permiten reutilizar historial de conversación en turnos posteriores con herramientas.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados (entrada image-text-to-text).
- Soporte de tool calling y turnos de herramientas, con reutilización de historial gracias a la caché de prefijo corregida en la build 20261124.
- Decodificación especulativa MTP para acelerar la generación.
- Verificación criptográfica de pesos en el arranque (`--verify-weights`, `publisher.json`).
- Despliegue como servidor compatible con API en el puerto 8000 (`--served-model-name DeepSeek-V4.1-Flash`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio más allá del pipeline image-text-to-text: no disponible.

## Casos de uso

- Servicio de inferencia multimodal en estación de trabajo: el paquete está pensado para ejecutarse en 2x RTX PRO 6000 de 96 GB con el runtime HyperFlare, sirviendo un endpoint HTTP en el puerto 8000 apto para prototipos y demos internas con entrada de imagen y texto.
- Asistentes con herramientas en producción de baja concurrencia: la corrección de caché de prefijo permite que los turnos posteriores de tool calling reutilicen el historial de conversación, lo que reduce el coste de prefill en flujos agénticos multi-paso.
- Evaluación de modelos grandes en hardware profesional: al caber en dos GPUs de 96 GB con cuantización a 3 bpw, permite a equipos de investigación probar un modelo de la familia DeepSeek-V4.1 sin acceso a clústeres de datacenter.
- Chat interactivo de baja latencia: el planificador `interactive` con orden TTFT `shortest` y la decodificación especulativa MTP están orientados a minimizar el tiempo hasta el primer token en cargas conversacionales.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas combinado con instrucciones textuales.
- Despliegue verificado y auditable: el arranque con `--verify-weights` y la huella de clave de firma permiten integrar el modelo en entornos donde se exige comprobar la integridad de los pesos antes de servir tráfico.

## Benchmarks y rendimiento

El repositorio incluye un archivo BENCHMARKS.md, pero sus cifras no forman parte de la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está diseñado para 2x RTX PRO 6000 de 96 GB (GB202) en TP2, es decir, 192 GB de VRAM totales.
- GPU recomendadas: exclusivamente RTX PRO 6000 (GB202) según el autor; no se documenta compatibilidad con A100, H100 ni otras GPUs.
- Consumer GPU: no cabe en GPUs de consumo; el tamaño del repo (337,2 GB) y los 314 GiB de disco requeridos lo excluyen.
- Almacenamiento: unos 314 GiB de disco; descarga sin enlaces simbólicos (`HF_HUB_DISABLE_SYMLINKS=1`).
- Memoria host: se recomienda mantener ambas tablas Engram en RAM y reservar 8G para caché de prefijo en host (`--prefix-cache-memory 8G`, `--prefix-cache-disk-limit 0`).
- Despliegue: runtime NVIDIA HyperFlare mediante la imagen Docker `ghcr.io/wynnd/hyperflare-ds41-exl3:20261124-5ffe4d54-cachefix` (con digest SHA256 fijado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Límite de pila CUDA configurado a 144 (`--cuda-stack-limit 144`) y `--ulimit memlock=-1:-1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2 | no disponible | no disponible | EXL3 3 bpw | MIT | 2x RTX PRO 6000 96 GB |
| diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible | no disponible | EXL3 3 bpw | no disponible en la información | 2x RTX PRO 6000 96 GB |
| Paquete anterior 20261117 (mismo repo, revisión previa) | no disponible | no disponible | EXL3 3 bpw | MIT | 2x RTX PRO 6000 96 GB |

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparación sustantiva con alternativas de la misma categoría.

## Limitaciones y advertencias

- Cuantización agresiva a 3 bpw: es esperable cierta degradación de calidad frente al checkpoint original, aunque el repositorio no cuantifica esa pérdida.
- El recuento de parámetros de safetensors (13.309.977) no refleja el tamaño del modelo; no debe interpretarse como un modelo pequeño.
- Hardware muy específico: el paquete está construido para GB202 TP2 y el runtime HyperFlare; no hay garantía de funcionamiento en otras GPUs o runtimes.
- Dependencia de una imagen Docker concreta con digest fijado; cambios de versión del runtime pueden romper la compatibilidad.
- Requiere aceptar manualmente la clave de publicación (`67a70cc0...`) o usar los flags `--dangerously-approve-key` y `--dangerously-accept-publisher` en ejecuciones desatendidas.
- El modo offline (`--offline`) exige descargar previamente el snapshot completo.
- Idiomas soportados y sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado en la información disponible.
- Licencia MIT declarada en el repo, pero el modelo base y el checkpoint de Diffbot pueden tener condiciones propias; conviene revisar LICENSE y NOTICE antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2
- Checkpoint EXL3 de Diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000
- Receta TP2 y guía de exportación de AzallazA: https://github.com/AzallazA/RTX-PRO-6000-TP3-Inference-Recipes/tree/bc4716dd66eff58151c2eccc60e77cb7c28fa327/DeepSeek-V4.1-Flash%20Hyperflare-tp2-exl3-20261124
- Cachefix de WynnD: https://github.com/WynnD/hyperflare-inference/compare/5ffe4d54...ds41-20261124-cachefix
- Runtime NVIDIA HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- FlashInfer/b12x de Local Inference Lab: https://github.com/local-inference-lab/flashinfer
- Fix de snapshot #534: https://github.com/WynnD/hyperflare-inference/commit/2ade67665ac3ca5df5ca90a7350c47847b41d875
- Backport de checkpoint-pricing: https://github.com/WynnD/hyperflare-inference/commit/63ea3fdaeebd922fb58af7f565b0997f9487f4a5
- Benchmarks: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/main/BENCHMARKS.md
- Notas de build: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/main/BUILD.md
- Licencia del modelo: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/20261124/LICENSE
- Avisos de terceros: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/20261124/NOTICE
- Paquete anterior 20261117: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/20261117/README.md
