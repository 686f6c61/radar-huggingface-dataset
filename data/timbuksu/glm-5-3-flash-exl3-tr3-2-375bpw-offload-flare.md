# timbuksu/GLM-5.3-Flash-exl3-tr3-2.375bpw-Offload-FLARE

## Resumen

GLM-5.3-Flash-exl3-tr3-2.375bpw-Offload-FLARE es un núcleo de inferencia precompilado para el runtime Hyperflare (Flare) de NVIDIA, derivado del checkpoint cuantizado GLM-5.3-Flash-TrellisMX-2.375bpw-QEC. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: un empaquetado específico de los pesos de GLM-5.3-Flash (arquitectura MoE con capacidades de visión) optimizado para ejecutarse en una única GPU Blackwell SM120 de 96 GB con offloading selectivo de expertos a RAM del sistema. El autor es timbuksu, un publicador independiente, y el artefacto se publica bajo licencia MIT.

El problema que resuelve es concreto: permitir servir un modelo MoE de gran tamaño (con un payload de unos 104 GiB en pesos y escalas) en un solo acelerador de 96 GB sin lecturas de NVMe en régimen estacionario tras el precalentamiento. Para ello combina cuantización TrellisMX de tasa variable (bitstreams de expertos enrutados a 2,375 bits por peso, con tasas internas k2/p25/k3/k4), escalas CSF en línea, y un predictor de offloading "ShadowRecur" de doble horizonte que promociona expertos calientes a VRAM persistente y degrada víctimas LRU a RAM fijada.

Es relevante ahora porque ejemplifica una tendencia práctica: la publicación de "cores" de inferencia listos para ejecutar, con parámetros de pool de memoria medidos y validados, en lugar de checkpoints genéricos. El modelo subyacente ofrece 1.048.576 tokens de contexto máximo, entrada de imágenes (hasta 8192 tokens de imagen) y concurrencia de 8, todo ello sobre una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base GLM-5.3-Flash); núcleo de inferencia Hyperflare/Flare con offloading por capas y tasas |
| Parametros totales | no disponible (el artefacto declara 42 capas MoE con 288 expertos enrutados por capa = 12.096 expertos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (máximo declarado) |
| Tipos de cuantizacion | TrellisMX de tasa variable a 2,375 bpw; tasas internas k2/p25/k3/k4 (6,0 / 7,5 / 9,0 / 12,0 MiB por bloque de expertos); portador no enrutado en BF16; escalas MoE CSF en línea (1,24 GiB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (núcleo empaquetado para Flare; incluye `model.safetensors` y `publisher.json`) |

## Arquitectura y entrenamiento

El artefacto es un núcleo de despliegue, no un modelo entrenado en esta publicación. La arquitectura subyacente es un transformer MoE con 42 capas MoE, cada una con 288 expertos enrutados, lo que suma 12.096 expertos. Los pesos no enrutados (portador) se mantienen en BF16, junto con el codificador de visión; los expertos enrutados se almacenan como bitstreams TrellisMX de tasa variable con tasas k2/p25/k3/k4 (6,0 / 7,5 / 9,0 / 12,0 MiB por bloque). Las escalas MoE se guardan en línea como CSF (1,24 GiB en total). El payload total del núcleo es de aproximadamente 104 GiB: 19,3 GiB de portador BF16 más visión, 1,24 GiB de escalas y 84,16 GiB (90.370.473.984 bytes) de bitstreams de expertos.

La innovación técnica principal es el sistema de offloading por niveles exclusivo (`disjoint_full`): con `DEVICE_POOL + HOST_POOL` cubriendo los 84,16 GiB más el margen de intercambio por `(capa, tasa)`, los 12.096 expertos se precalientan de forma exclusiva entre VRAM y RAM fijada al arrancar. Los expertos calientes predichos se promocionan directamente a VRAM persistente mientras las víctimas LRU de la misma tasa vuelven a RAM mediante DMA full-duplex `DEV_TO_HOST`, manteniendo las lecturas de NVMe en régimen estacionario a 0 B. El predictor de offloading es el "ShadowRecur" de doble horizonte, con prioridad de mochila ponderada por bytes, procedente de `local-inference-lab/hyperflare-offload-predictors`. El núcleo se compiló con `--no-mtp` (sin expertos enrutados MTP de capa 45 y sin especulación DFlash2) y sin `--online-mxfp8`.

## Capacidades

- Generación de texto con contexto máximo de 1.048.576 tokens.
- Entrada multimodal de imagen (codificador de visión habilitado), con hasta 8192 tokens de imagen por imagen.
- Razonamiento multi-turno y conversacional de contexto largo.
- Concurrencia de servicio de hasta 8 peticiones simultáneas (`max_concurrency = 8`).
- Prefill por fragmentos de 4096 tokens (`prefill_chunk_size = 4096`).
- Servicio mediante API compatible con OpenAI en streaming (`stream_options.include_usage`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Servicio de chat de contexto largo en una sola GPU: con 1.048.576 tokens de contexto y una caché KV de hasta 2,4 M tokens en la configuración de 56G/40G, el modelo puede mantener conversaciones o documentos extensos sin truncar, adecuado para asistentes sobre corpus grandes.
- Análisis de documentos con imágenes: al aceptar hasta 8192 tokens de imagen por entrada, sirve para extracción de información de capturas, diagramas o páginas escaneadas combinadas con texto largo en un mismo prompt.
- Inferencia en hardware de una sola estación: pensado para hosts con una RTX PRO 6000 Blackwell de 96 GB y 64 GB de RAM, permite desplegar un MoE grande sin clúster multi-GPU, útil en laboratorios y equipos de investigación con presupuesto de hardware limitado.
- Procesamiento por lotes de alta concurrencia moderada: con `C=8` y un agregado medido de 174,65 tok/s en la configuración 66G/24G, encaja en servicios internos de generación con varias peticiones simultáneas.
- Evaluación de técnicas de offloading: el artefacto sirve como banco de pruebas reproducible para medir políticas de promoción/degradación de expertos, gracias a sus métricas publicadas de tráfico H2D y lecturas NVMe.
- Despliegue tras precalentamiento en entornos con NVMe rápido: el arranque transmite 84,16 GiB una sola vez (15-25 s en PCIe Gen4/Gen5); después, el servicio funciona sin I/O de disco, lo que lo hace apto para entornos donde el disco no debe ser cuello de botella en producción.
- Prototipado de pipelines imagen-texto: al estar etiquetado como `image-text-to-text`, permite construir flujos de descripción, VQA o extracción multimodal sobre el runtime Flare.

## Benchmarks y rendimiento

Mediciones del autor en una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB SM120, CUDA 13.0, driver 580.82.07, PCIe Gen5, Linux 6.6) sirviendo este núcleo con `flare run`:

| Configuración (VRAM/RAM) | Expertos precalentados (VRAM/RAM) | Capacidad KV | Prefill 5K | Prefill 20K | Decode C=1 (mediana) | TTFT C=1 | C=2 agg (por req.) | C=4 agg (por req.) | C=8 agg (por req.) | Tráfico H2D C=1 | Lecturas NVMe estacionarias |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 66G / 24G | 63,81 GiB (75,8%) / 20,36 GiB (24,2%) | 4,9 GiB (663.296 tok) | 3.225 tok/s | — | 44,09 tok/s | 194 ms | 71,86 (37,42) | 118,71 (30,55) | 174,65 (22,81) | 112,1 MiB/tok | 0 B |
| 60G / 32G | 57,95 GiB (68,8%) / 26,22 GiB (31,2%) | 10,9 GiB (1.703.936 tok) | 2.844 tok/s | 3.684 tok/s | 43,42 tok/s | 241 ms | 70,32 (36,66) | 113,14 (29,22) | 159,89 (20,89) | 174,2 MiB/tok | 0 B |
| 56G / 40G | 53,92 GiB (64,1%) / 30,24 GiB (35,9%) | 14,9 GiB (2.398.976 tok) | 2.648 tok/s | — | 43,05 tok/s | 275 ms | 68,32 (36,00) | 108,25 (27,88) | 145,39 (18,94) | 233,5 MiB/tok | 0 B |

Metodología: petición de calentamiento, prefill de 5.048 tokens, 3 ejecuciones C=1 de 384 tokens, y peticiones concurrentes C=2 (2×384), C=4 (4×384) y C=8 (8×256) en streaming compatible con OpenAI. Las lecturas de NVMe en régimen estacionario se midieron como delta posterior al precalentamiento sobre 2,94 TiB de tráfico total H2D, con 0 comandos rechazados y 0 errores. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPU: una única NVIDIA Blackwell SM120 (`gb202`), por ejemplo RTX PRO 6000 Blackwell de 96 GB. El núcleo está compilado solo para SM120 y no es compatible con otras arquitecturas.
- RAM del sistema: 64 GB recomendados; las configuraciones probadas dejan entre 24 y 40 GB libres para el sistema operativo.
- Almacenamiento: NVMe PCIe Gen4/Gen5 para el precalentamiento inicial de 84,16 GiB (15-25 s). Con discos por debajo de 750 MB/s, el plazo de ajuste de arranque de 120 s de Helios puede expirar durante el precalentamiento.
- Huella residente en GPU: 22,55 GiB (portador, visión, escalas CSF, grafos y continuaciones), más el pool de VRAM configurado.
- Cabe en GPU de consumo: no disponible; el requisito declarado es una GPU profesional de 96 GB SM120.
- Despliegue: exclusivamente mediante el runtime Hyperflare/Flare (`flare run`), con parámetros `--pool-vram-memory`, `--pool-ram-memory` y `--prefix-cache-memory`.
- Latencia y throughput medidos: TTFT de 194-275 ms en C=1; decode de 43,05-44,09 tok/s en C=1; agregado de 145,39-174,65 tok/s en C=8 según configuración de pool.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-exl3-tr3-2.375bpw-Offload-FLARE (este) | 42 capas MoE, 288 expertos/capa; total no disponible | 1.048.576 tok | 44,09 tok/s C=1; 174,65 tok/s C=8 (medido por el autor) | MIT | Hugging Face, runtime Flare |
| brandonmusic/GLM-5.3-Flash-TrellisMX-2.375bpw-QEC (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| local-inference-lab/hyperflare-offload-predictors (componente) | no aplica (predictor) | no aplica | no disponible | no disponible | Hugging Face |
| Hiperflare/Flare (runtime) | no aplica | no aplica | no disponible | no disponible | GitHub (NVIDIA) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de calidad queda como no disponible.

## Limitaciones y advertencias

- El núcleo se compiló con `--no-mtp`: el checkpoint de origen no incluye los expertos enrutados MTP de capa 45 y no se incluye la especulación DFlash2, lo que puede reducir el throughput frente a variantes con decodificación especulativa.
- Los pesos no enrutados están en BF16 (sin `--online-mxfp8`), lo que incrementa la huella frente a variantes con cuantización en línea.
- Compatibilidad restringida a GPU `gb202` (SM120); no funciona en otras arquitecturas.
- El artefacto está firmado con un perfil de publicador de desarrollo (`publisher.json`, espacio de nombres `local-development`); la CLI de Flare pedirá revisar e importar el perfil en la primera adquisición.
- El precalentamiento inicial requiere leer 84,16 GiB de disco; en almacenamiento lento puede superar el plazo de ajuste de 120 s.
- El rendimiento depende fuertemente de la división VRAM/RAM elegida: configuraciones con más RAM reducen el throughput C=8 y aumentan el tráfico H2D por token.
- Riesgo de alucinación, sesgos conocidos y limitaciones idiomáticas: no disponibles en la información proporcionada; deben evaluarse empíricamente antes de producción.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe.
- Aunque la licencia es MIT, conviene verificar las obligaciones de la licencia del modelo base subyacente antes de uso comercial.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/GLM-5.3-Flash-exl3-tr3-2.375bpw-Offload-FLARE
- Modelo base: https://huggingface.co/brandonmusic/GLM-5.3-Flash-TrellisMX-2.375bpw-QEC
- Predictores de offloading: https://huggingface.co/local-inference-lab/hyperflare-offload-predictors
- Runtime Hyperflare (Flare): https://github.com/NVIDIA/hyperflare-inference
