# pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2

## Resumen
Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2 es una cuantizacion de un drafter de decodificacion especulativa DFlash-2, derivado del modelo base meta-models/Muse-Glimmer-1.5-30B-assistant y publicado por el usuario pora1245. No es un modelo generativo autonomo, sino un componente auxiliar que propone tokens candidatos que el modelo objetivo de 30B verifica en paralelo, reduciendo la latencia de inferencia en hardware con VRAM limitada.

El paquete emplea el formato FITQ 1.0 con cuantizacion trellis de precision t2 y calibracion LDLQ, lo que reduce el tamano en disco a 0,798 GiB, un 43 % menos que la variante t4. Esta pensado para co-alojarse junto a modelos objetivo cuantizados (t3 o t4) en GPUs de 12 GB y 16 GB, como RTX 3060 12 GB o RTX 5080 16 GB, donde el margen de memoria es critico.

Su relevancia inmediata reside en las cifras reportadas por el autor: sin perder tasa de aceptacion greedy respecto a t4, alcanza 166,7 tok/s en RTX 3060 y 403,8 tok/s en RTX 5080 con concurrencia 1, y mas de 1.200 tok/s agregados con C=8 en RTX 5080. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente (creada el 21 de diciembre de 2026) sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (DFlash-2) sobre el modelo base Muse-Glimmer-1.5-30B-assistant |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo; los benchmarks reportan KV compartido de hasta 547.328 tokens en t3 y 82.304 en t4) |
| Tipos de cuantizacion | FITQ 1.0 precision t2 (trellis) con calibracion LDLQ y tensores auxiliares 2D sin rotar en plain8 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (drafter); fichero drafter.fitq de 857.106.816 bytes (857 MB / 0,798 GiB) |

## Arquitectura y entrenamiento
El componente es un drafter de decodificacion especulativa DFlash-2, es decir, un modelo pequeno que predice varios tokens futuros que el modelo objetivo de 30B valida en una sola pasada. La cuantizacion FITQ 1.0 en precision t2 emplea una representacion trellis con calibracion LDLQ; segun la model card, todos los tensores 2D BF16 se sustituyen por tensores auxiliares plain8 sin rotar, de modo que la ejecucion no requiere matmuls BF16 2D ni llamadas a cuBLASLt. El artefacto es un unico fichero drafter.fitq con TP=1 y SHA-256 2982fab53b1cf5654969f8f6ff474b8f88523759240ae4cb128f56e51b0d4326.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) ni la arquitectura interna del drafter (capas, dimensiones, atencion). La model card documenta unicamente el proceso de cuantizacion y las mediciones de aceptacion y rendimiento con el runtime HDLab Lightning, con parametros de ejecucion como RhtInt8Kv, draft depth 15, host_codebooks=1 y zero-copy en host. Se recomienda emparejarlo con el modelo base mediante la configuracion muse_glimmer (config_sha256=31b40c168a3f00c9).

## Capacidades
- Decodificacion especulativa de hasta 15 tokens de profundidad por paso (draft depth 15) para acelerar la generacion del modelo objetivo.
- Verificacion greedy exacta: en los benchmarks reportados, los 64 tokens generados en C=1, 128 en C=2, 256 en C=4, 384 en C=6 y 512 en C=8 coinciden con la salida greedy de referencia.
- Operacion por lotes y multiusuario: soporta concurrencia de 1 a 10 sesiones simultaneas con KV cache compartida en los benchmarks.
- Funcionamiento sin cuBLAS ni cuBLASLt, lo que permite ejecutar en GPUs de consumo con drivers Windows nativos (WDDM) sin paginacion.
- No es un modelo de chat, razonamiento, codigo ni vision por si mismo: hereda las capacidades del modelo objetivo Muse-Glimmer-1.5-30B-assistant y solo acelera su inferencia.
- No se documenta soporte de tool calling, function calling ni agentes propio del drafter.

## Casos de uso
- Aceleracion de inferencia en RTX 3060 12 GB: co-alojando el drafter t2-ldlq (0,798 GiB) con el modelo objetivo t3 se obtienen 166,7 tok/s a C=1 y 267,6 tok/s a C=4 con 107.776 tokens de KV, frente a los 159,1 tok/s y solo 8.448 tokens de KV de t4 en C=4.
- Servidor HTTP de generacion multiusuario en RTX 5080 16 GB: con hdlab-serve y el drafter t2-ldlq se alcanzan 63,7 tok/s de p50 por usuario con C=2, un 43-51 % por encima de decodificacion pura por lotes.
- Despliegue en Windows 11 nativo: el diseno sin cuBLASLt y el bajo uso de memoria permiten ejecutar en GPUs sm_120 con driver WDDM sin paginacion, un escenario donde las pilas PyTorch/vLLM habituales no caben.
- Maximizacion de KV cache efectiva: al liberar 0,595 GiB respecto a t4, se puede ampliar la ventana de contexto activa en entornos con memoria ajustada, hasta 547.328 tokens compartidos en el caso de RTX 5080 con t3.
- Benchmarking y evaluacion de tasas de aceptacion: resulta util para investigadores que quieran medir el impacto de la cuantizacion LDLQ en la aceptacion greedy de un drafter DFlash-2, ya que la model card aporta comparativas directas con las variantes t2 sin LDLQ, t3 y t4.
- Ajuste de precision en pipelines de inferencia especulativa: equipos que ya usan DFlash-2 pueden sustituir el drafter de mayor tamano por esta variante t2-ldlq para mantener la aceptacion (6,875 en C=1) con menor huella en disco y VRAM.

## Benchmarks y rendimiento
Los datos disponibles miden aceptacion de tokens y rendimiento de inferencia con HDLab Lightning, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K, etc.).

RTX 3060 12 GB (Linux, sm_86), drafter t2-ldlq + objetivo t3 (cb1):

| Concurrencia | tok/s | Aceptacion media | KV |
|---|---:|---:|---:|
| C=1 | 166,70 | 6,875 | 107.776 |
| C=2 | 222,68 | 6,412 | 107.776 |
| C=3 | 228,90 | 6,269 | 107.776 |
| C=4 | 267,63 | 6,000 | 107.776 |

RTX 5080 16 GB (Windows 11 nativo, sm_120), drafter t2-ldlq + objetivo t4 (cb1):

| Concurrencia | KV compartido | tok/s total | tok/s por usuario | Aceptacion media | Coincidencia greedy |
|---|---:|---:|---:|---:|---:|
| C=1 | 82.304 | 403,75 | 403,75 | 9,500 | 64/64 |
| C=2 | 82.304 | 755,91 | 377,95 | 9,500 | 128/128 |
| C=4 | 82.304 | 880,39 | 220,10 | 8,692 | 256/256 |
| C=8 | 34.304 | 1.215,38 | 151,92 | 7,690 | 512/512 |
| C=10 | 7.168 | 1.089,16 | 108,92 | 7,630 | 640/640 |

RTX 5080 16 GB, drafter t2-ldlq + objetivo t3 (cb1): 373,28 tok/s (C=1), 615,02 (C=2), 601,51 (C=3) y 700,63 (C=4).

Comparativa de aceptacion frente a otras variantes del drafter (RTX 5080 + t3): t2-ldlq obtiene 6,875 en C=1 frente a 6,000 de t3 y 5,300 de t2 sin LDLQ.

En servidor HTTP (hdlab-serve) con prosa en coreano y temperature=0,75, la aceptacion cae por debajo de las cifras greedy sinteticas porque la verificacion exige coincidencia exacta de token ID.

## Requisitos de hardware
- VRAM del drafter: 0,798 GiB en disco; en ejecucion se co-aloja con el modelo objetivo.
- Pareja reportada en RTX 3060 12 GB: drafter t2-ldlq + objetivo t3, con 10.369 MiB de GPU total.
- Pareja reportada en RTX 5080 16 GB: drafter t2-ldlq + objetivo t4 (12.980 GiB) o t3 (9.424 GiB), con 0 B de paginacion WDDM.
- Cabe en GPUs de consumo de 12 GB (RTX 3060) y 16 GB (RTX 5080); no hay datos para 8 GB.
- El runtime HDLab Lightning ocupa 19 MiB de disco en Windows sm_120 y 54,8 MiB en Linux sm_80, frente a pilas PyTorch/vLLM de mayor huella.
- Throughput maximo reportado: 1.215,38 tok/s agregados con C=8 en RTX 5080; 267,63 tok/s con C=4 en RTX 3060.
- Servidor HTTP: p50 por usuario de 109,6 tok/s (C=1) en RTX 5080 y 42,4 tok/s en RTX 3060.
- Opciones de despliegue: HDLab Lightning (hdlab-serve); no hay informacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Variante | Tamano | Aceptacion C=1 (RTX 3060 + t3) | tok/s C=1 (RTX 3060) | tok/s C=1 (RTX 5080 + t3) | Licencia |
|---|---:|---:|---:|---:|---|
| t2-ldlq (este repo) | 0,798 GiB | 6,875 | 166,70 | 373,28 | Apache 2.0 |
| t2 (sin LDLQ) | no disponible | 5,300 | 122,30 | 283,18 | no disponible |
| t3 | no disponible | no disponible | no disponible | 326,71 | no disponible |
| t4 | 1,393 GiB (43 % mayor) | 6,875 | 159,13 | no disponible | no disponible |

Frente a t4, t2-ldlq iguala la aceptacion greedy (6,875 en C=1) con un 43 % menos en disco y una KV activa muy superior en RTX 3060 (107.776 tokens frente a 8.448 en C=4). Frente a t2 sin LDLQ, la calibracion LDLQ aporta aproximadamente +36 % de rendimiento en C=1. No hay informacion sobre otros drafters comparables ajenos a esta familia.

## Limitaciones y advertencias
- No es un modelo autonomo: requiere el modelo objetivo Muse-Glimmer-1.5-30B-assistant o una variante compatible con la configuracion muse_glimmer (config_sha256=31b40c168a3f00c9).
- Solo se documentan pruebas en RTX 3060 12 GB (Linux) y RTX 5080 16 GB (Windows 11); el resto de hardware no esta validado.
- La aceptacion cae en generacion estocastica real: con temperature=0,75 en prosa coreana la tasa es menor que en benchmarks greedy sinteticos.
- Repositorio recien creado con 0 descargas y 0 likes; sin revision externa ni validacion independiente de las cifras.
- No hay datos de sesgos, alucinacion ni idiomas del modelo base en la informacion proporcionada.
- El paquete es un drafter DFlash-2 con nombre similar a una familia de modelos de 30B, pero unicamente contiene el drafter cuantizado de 0,798 GiB.
- Licencia Apache 2.0 declarada; conviene verificar las condiciones del modelo base antes de uso comercial.
- Dependencia de un runtime especifico (HDLab Lightning) y de opciones de ejecucion concretas (RhtInt8Kv, host_codebooks, graph) para reproducir los rendimientos reportados.

## Enlaces
- Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante t4: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Variante t3: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-t3
- Runtime y benchmarks: https://github.com/pora1245/hdlab-Lightning
- Documento de benchmarks: https://github.com/pora1245/hdlab-Lightning/blob/main/docs/BENCHMARKS.md
