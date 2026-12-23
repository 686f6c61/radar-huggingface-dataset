# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-KVQSA-13Global

## Resumen

Muse-Glimmer-1.5-30B-B-Line-KVQSA-13Global es un adaptador de atención dispersa (sparse attention) publicado por nxtlvltech (Mark Abass) sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. El modelo base tiene 52 capas transformer: 39 capas de ventana deslizante (window = 2048) y 13 capas globales de atención completa sin RoPE (rope_theta = 0.0), que en contextos de 128K a 1M dominan el ancho de banda de memoria durante la decodificación.

El adaptador añade un selector KVQSA (Key-Value Query Sparse Attention) destilado, de 4 cabezas por 128 dimensiones y bloques de 4 tokens, exclusivamente a esas 13 capas globales, dejando intactas las 39 capas de ventana deslizante y el 100 % de los pesos base. El total del adaptador es de 55,38 M de parámetros (211,28 MiB en F32 en disco, unos 106 MiB empaquetados en BF16 en tiempo de ejecución). Su función es reducir el coste de decodificación en contextos largos mediante compresión de KV con top-k = 512, manteniendo la fidelidad del modelo base.

Es relevante porque demuestra una mejora de rendimiento medida en hardware Intel Arc (B70) con mejoras de hasta 2,57×–3,23× en tok/s a 256K–1M de contexto frente al modelo denso, con verificación NIAH (needle-in-a-haystack) superada, y porque el adaptador se distribuye bajo licencia Apache-2.0 en régimen clean-room, separado de los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 52 capas: 39 de ventana deslizante (window = 2048) y 13 globales NoPE (rope_theta = 0.0); adaptador de atención dispersa KVQSA sobre las 13 capas globales |
| Parametros totales | 55,38 M en el adaptador (modelo base de 30B no incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1M de tokens (evaluado a 8K, 16K, 256K, 512K y 1M) |
| Tipos de cuantizacion | Adaptador en F32 (disco) y BF16 empaquetado (runtime); KV en int4 e int8 en el motor B-Line |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (adaptador clean-room; los pesos base se rigen por su licencia upstream) |
| Formato de pesos | safetensors (adaptador); librería pytorch |

## Arquitectura y entrenamiento

El adaptador actúa como un selector de atención dispersa sobre las 13 capas globales del modelo base, identificadas como L ∈ {3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51}. Cada capa global recibe un mecanismo KVQSA de 4 cabezas × 128 dimensiones que opera sobre bloques de 4 tokens y selecciona los top-k = 512 tokens relevantes, lo que supone una compresión de KV de 8× en el punto de evaluación a 16K. Las 39 capas de ventana deslizante y el resto de los pesos base no se modifican.

El adaptador se describe como destilado y de régimen clean-room (sin código ni pesos propietarios), con atribución al motor B-Line v1.5.0 (construido sobre Xenithium de Niluthon, Apache-2.0). No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El motor B-Line incluye decodificación especulativa (drafter con parámetros como --drafter-wide 15, --drafter-tree 7) y soporte nativo de SYCL y XMX DPAS en Intel Xe2.

## Capacidades

- Generación de texto en inglés con contexto de hasta 1M de tokens.
- Atención dispersa de largo alcance mediante KVQSA sobre las 13 capas globales, con selección top-k configurable (por defecto 512).
- Recuperación de información en contexto largo verificada con NIAH (needle-in-a-haystack) en 12/12 pruebas en fase 1 (6/6 a 8K y 6/6 a 16K) y 11/11 en vivo en una B70.
- Compatibilidad con decodificación especulativa del motor B-Line (drafter tree, drafter int4).
- Interruptor de desactivación bit-exacto: omitir --qsa-model en bline-server preserva salidas densas bit-exactas (5/5, 100 %).
- Ejecución en GPU Intel Arc (B70, B60, Arc Pro B70) mediante SYCL/XMX y en configuraciones multi-GPU (TP2).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contextos de 256K a 1M de tokens con KV en RAM de host, manteniendo la recuperación de información verificada por NIAH, lo que lo hace adecuado para resúmenes y preguntas sobre corpus muy largos.
- Búsqueda y recuperación sobre repositorios de código o documentación: la compresión de KV 8× a través de KVQSA reduce el coste de memoria y ancho de banda en decodificación, permitiendo servir consultas sobre bases de conocimiento amplias en una sola GPU Arc Pro B70.
- Servicio de inferencia de bajo coste en hardware Intel: el motor B-Line v1.5.0 con SYCL/XMX permite desplegar el modelo en una B70 con 21,85 GiB de VRAM residente a 1M de contexto, encajando en el envelope de 24 GB de una Arc Pro B60.
- Evaluación de técnicas de atención dispersa: el adaptador sirve como referencia reproducible para comparar atención densa frente a KVQSA en condiciones controladas (mismo modelo base, mismo motor, interruptor bit-exacto).
- Despliegue multi-GPU con tensor parallelism: en configuración TP2 sobre 2× Arc Pro B70 se alcanzan 77,44 tok/s a 1M de contexto (T=1.0) y 158,20 tok/s a 256K con KV en RAM de host, útil para cargas de inferencia con requisitos de latencia moderados.
- Investigación en contextos de 1M con presupuesto de memoria limitado: la combinación de KV en int4/int8, KV en RAM de host y selección top-k permite experimentar con ventanas de un millón de tokens sin infraestructura de GPU de gran memoria.
- Integración en pipelines de generación de texto en inglés con requisitos de reproducibilidad: la opción de desactivar el adaptador garantiza salidas bit-exactas respecto al modelo base para validación y auditoría.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones en vivo con B-Line v1.5.0 (--slots 1, FAULT_DELTA = 0), decodificación pura medida por SSE streaming (sin TTFT de prefill), con QAT Full + Head y Copy Lookup desactivado.

Single-card 1× Intel Arc Pro B70 (--tp 1 --slots 1 --kv int4, DBlaze-P8):

| Contexto | Almacén KV | VRAM pico | Temp | Denso tok/s (step ms) | KVQSA-V3 XMX tok/s (step ms) | NIAH | Aceleración |
|---|---|---|---|---|---|---|---|
| 256K (260.000 tok) | Host-RAM (KV_HOST=1) | 17,37 GiB | 1.0 | 42,92 (122,56 ms) | 126,30 (54,78 ms) | True | 2,94× (+194,3 %) |
| 256K (260.000 tok) | Host-RAM (KV_HOST=1) | 17,37 GiB | 0.0 | 53,87 (122,56 ms) | 39,65 (54,78 ms) | True | 0,74× (step 2,24×) |
| 512K (520.000 tok) | Host-RAM (KV_HOST=1) | 17,64 GiB | 1.0 | — | 37,06 (59,83 ms) | True | — |
| 512K (520.000 tok) | Host-RAM (KV_HOST=1) | 17,64 GiB | 0.0 | 26,36 (207,02 ms) | 85,06 (59,79 ms) | True | 3,23× (+222,7 %) |
| 1M (1.000.000 tok) | GPU-VRAM (21,85 GiB) | 21,85 GiB | 1.0 | 21,28 (104,16 ms) | 54,70 (48,77 ms) | True | 2,57× (+157,0 %) |
| 1M (1.000.000 tok) | GPU-VRAM (21,85 GiB) | 21,85 GiB | 0.0 | 57,18 (103,87 ms) | 163,92 (48,77 ms) | True | 2,87× (+186,7 %) |

Notas del autor: a 256K con T=0.0 el modelo denso repitió el prompt textualmente (~6,6 tok/step) mientras KVQSA dio una respuesta concisa (~2,2 tok/step), pese a que el paso de verificación de KVQSA fue 2,24× más rápido. La replicación independiente en una segunda B70 alcanzó 89,99 tok/s (3,41×).

Dual-card 2× Intel Arc Pro B70 (TP2, FAULT_DELTA = 0):

| Configuración | Resultado |
|---|---|
| 1M tokens, T=1.0 | 77,44 tok/s (1,83×) |
| 1M tokens, T=0.0 Greedy | 151,50 tok/s (1,87×) |
| 256K Host-RAM KV, T=1.0 | 158,20 tok/s (3,54×) |
| 512K Host-RAM KV, Plain | 42,26 tok/s (4,30×) |
| 256K GPU-VRAM, Plain | 50,55 tok/s (+26,5 % sobre 39,96 tok/s denso; ~50–52 tok/s estables de 64K a 256K) |

Evaluación de fase 1 en PyTorch: 12/12 (100 %) NIAH en streaming (6/6 a 8K y 6/6 a 16K frente a 1/12 en aleatorio), 100,0 % de recall de bloques needle en las 13/13 capas globales y ΔNLL = -0,00048 a 16K con K = 512 (compresión de KV de 8×).

## Requisitos de hardware

- VRAM estimada: 17,37 GiB a 256K con KV en RAM de host; 17,64 GiB a 512K; 21,85 GiB a 1M con KV en GPU-VRAM (medido en 1× Arc Pro B70, dentro del envelope de 24 GB de una Arc Pro B60).
- GPU recomendadas: Intel Arc Pro B70 (verificado en vivo), Intel Arc B60 (envelope de VRAM de 24 GB, no benchmarkeado físicamente según el autor), Intel Arc Pro B60, Intel B70/B60 con soporte SYCL y XMX (Xe2).
- Configuración multi-GPU: 2× Intel Arc Pro B70 con tensor parallelism (TP2).
- Cabe en GPU de consumo: no hay datos para GPUs de consumo (NVIDIA RTX 4090, etc.) en la información disponible; el motor B-Line v1.5.0 está orientado a Intel Arc con SYCL/XMX.
- Opciones de despliegue: motor B-Line v1.5.0 (bline-server) con C++/SYCL nativo y XMX DPAS; carga del adaptador con --qsa-model muse_kvqsa_13global.safetensors --qsa-topk 512. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: paso de verificación de 48,77 ms a 1M de contexto (frente a 103,87–104,16 ms en denso); 54,70 tok/s (T=1.0) y 163,92 tok/s (T=0.0) a 1M en una B70; 126,30 tok/s a 256K con KV en host.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-B-Line-KVQSA-13Global (adaptador) | 55,38 M (adaptador) sobre base de 30B | Hasta 1M | 54,70–163,92 tok/s a 1M en 1× B70; 77,44–151,50 tok/s en TP2 | Apache-2.0 (adaptador); base sujeta a licencia upstream | Hugging Face (nxtlvltech) |
| Muse-Glimmer-1.5-30B (base, denso) | 30B | Hasta 1M | 21,28 tok/s (T=1.0) y 57,18 tok/s (T=0.0) a 1M en 1× B70 | Licencia upstream de meta-models (no especificada) | Hugging Face (meta-models) |
| Alternativas de atención dispersa sobre modelos de 30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación documentada es frente al modelo base denso Muse-Glimmer-1.5-30B.

## Limitaciones y advertencias

- El adaptador no incluye los pesos del modelo base; es necesario descargar meta-models/Muse-Glimmer-1.5-30B y cumplir su licencia upstream, que no se especifica en la información disponible.
- Solo se declara soporte de inglés (en); no hay datos sobre rendimiento multilingüe.
- El rendimiento medido depende del motor B-Line v1.5.0 y de hardware Intel Arc con SYCL/XMX; no hay datos de funcionamiento en GPUs NVIDIA u otros backends.
- En el caso de 256K con T=0.0 en una B70, KVQSA rindió 39,65 tok/s frente a 53,87 tok/s del denso (0,74×), por lo que la aceleración no es uniforme en todas las configuraciones de muestreo.
- El ahorro de VRAM a 1M de contexto en una B70 (21,85 GiB) se verificó dentro del envelope de 24 GB de una B60, pero no se ha benchmarkeado en una B60 física según el autor.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad del adaptador o del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,2 GB; se trata de un artefacto reciente (creado el 23 de diciembre de 2026) sin validación comunitaria.
- La licencia Apache-2.0 cubre únicamente los pesos del adaptador en régimen clean-room; la atribución del motor B-Line debe preservarse según su LICENSE/NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-KVQSA-13Global
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor B-Line v1.5.0: https://github.com/nxtlvlyt/b-line
- Licencia y atribución de B-Line: https://github.com/nxtlvlyt/b-line/blob/main/NOTICE
- Infografía antes/después (referenciada en la model card): muse-1m-before-after-infographic.png (en el repositorio de Hugging Face)
