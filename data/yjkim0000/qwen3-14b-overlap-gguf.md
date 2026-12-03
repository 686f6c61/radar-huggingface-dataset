# yjkim0000/Qwen3-14B-Overlap-GGUF

## Resumen

Qwen3-14B-Overlap-GGUF es una cuantizacion experimental del modelo Qwen3-14B de Alibaba Qwen, publicada por el usuario yjkim0000 bajo licencia Apache 2.0. No se trata de una cuantizacion convencional de pesos, sino de un export en formato GGUF que incorpora matrices R/P/S (rotacion, permutacion y escalado) entrenadas especificamente para reorganizar las frecuencias de RoPE y comprimir la cache KV mediante seleccion de grupos de cabezas. El objetivo es reducir el coste de memoria de la cache KV en inferencia de contexto largo sin reentrenar el modelo base.

El modelo conserva los 14.778.813.440 parametros del Qwen3-14B original (aproximadamente 14,8 mil millones) y se distribuye como un unico fichero GGUF en BF16 con los pesos del transformer mas las matrices R/P/S embebidas y el orden de frecuencias. La innovacion principal es el uso de RoPE nativo con theta 1.000.000 y tipos de cache mixtos (K con `q2_0_q4_0_head` y V con `q3_0`, con longitudes residuales de 128), lo que permite comprimir la cache KV de forma agresiva manteniendo la fidelidad frente a un profesor FP16.

Es relevante ahora porque aborda uno de los cuellos de botella practicos de los LLM de contexto largo: el crecimiento lineal de la cache KV con la longitud de secuencia. Sin embargo, requiere un fork de investigacion de llama.cpp con acceso autorizado, lo que limita su uso a entornos de investigacion y no a produccion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con RoPE nativo (theta 1.000.000) y matrices R/P/S embebidas |
| Parametros totales | 14.778.813.440 (~14,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion; pruebas offline de extrapolacion nativa a 64K y 128K |
| Tipos de cuantizacion | Pesos en BF16 (GGUF); cache KV mixta: K `q2_0_q4_0_head`, V `q3_0`, residuales de 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-14B, un transformer decoder-only denso de unos 14,8 mil millones de parametros. Sobre el se aplica un pipeline de agrupamiento y entrenamiento R/P/S que opera sobre las 40 capas del transformer. El agrupamiento se calibra con WikiText-2 usando ventanas separadas A4/B8/C4 sobre prefijos de 2K, 8K, 16K, 32K, 64K y 128K; A4 ordena los valores atipicos, B8 selecciona grupos y C4 queda reservado para validacion. La sensibilidad de pares de frecuencias RoPE se mide con pequenas perturbaciones y se filtran candidatos por debajo de un umbral de sensibilidad por cabeza. La busqueda de solapamiento integrada puede mover un par fuera de un grupo existente al evaluar el siguiente, y la pertenencia final a grupos es disjunta.

Las etapas R/P/S usan ventanas disjuntas de entrenamiento, validacion y test de PG-19 (32/8/8 ventanas por longitud). R aprende la rotacion durante 1.024 actualizaciones, P ordena canales por importancia de pares y S aprende escalas recriprocas Q/K durante 1.024 actualizaciones. R y S usan Adam con learning rate pico de 5e-4, 32 pasos de warmup, decaimiento coseno hasta 5e-5 y 16 consultas por actualizacion. La funcion de perdida compara la contribucion de cada cabeza KV tras la proyeccion de salida con un profesor FP16 nativo, normalizada por el error C0 sin agrupar. La cache de entrenamiento usa K mixta K2/4 y V en FP16 con longitud residual cero, y la reseleccion final evalua 17 candidatos S guardados sobre validacion con V3 y residual relativo a consulta de 128.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del Qwen3-14B base.
- Generacion de codigo y matematicas, segun las capacidades del modelo base (no verificadas de forma independiente en esta ficha).
- Soporte de contexto largo: el ejemplo de ejecucion usa 32.768 tokens y la model card reporta pruebas de extrapolacion nativa a 64K y 128K.
- Compresion de cache KV en tiempo de inferencia mediante tipos mixtos y residuales, orientada a reducir VRAM en decodificacion de secuencias largas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan tool calling, function calling, modo thinking ni vision en la informacion disponible.

## Casos de uso

- Investigacion sobre compresion de cache KV: el modelo sirve como banco de pruebas para evaluar el impacto de matrices R/P/S y tipos de cache mixtos en la fidelidad de atencion frente a un profesor FP16, usando los artefactos de auditoria incluidos (`EXPORT_SUMMARY.json`, `INFERENCE_SMOKE.json`).
- Inferencia de contexto largo en laboratorio: con 32.768 tokens de ventana y residuales de 128, permite ejecutar prompts largos en una sola GPU reduciendo la huella de la cache KV respecto a BF16 nativo.
- Reproduccion de experimentos de RoPE: las pruebas de sensibilidad de frecuencias y el orden de frecuencias embebido permiten replicar estudios sobre extrapolacion nativa a 64K y 128K.
- Evaluacion comparativa de cuantizaciones de cache: util para medir degradacion de perplejidad o calidad de generacion al pasar de cache BF16 a `q2_0_q4_0_head`/`q3_0`.
- Analisis de atencion por cabeza: las matrices R/P/S por cabeza y el agrupamiento disjunto facilitan estudiar que cabezas KV son redundantes o criticas.
- Prototipado de asistentes conversacionales con contexto extendido en entornos de investigacion con acceso al fork ROKI, siempre que se asuma la falta de soporte en llama.cpp estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe un smoke test de inferencia con un prompt de 901 tokens, residual 128 y ocho tokens generados, sin metricas de calidad (MMLU, HumanEval, GSM8K, perplejidad, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 29,6 GB en BF16; se necesita al menos esa cantidad para cargar los pesos, mas la cache KV comprimida (K `q2_0_q4_0_head` + V `q3_0` con residuales de 128) y overhead de runtime. No se dispone de cifras exactas de VRAM pico.
- GPU recomendadas: no disponibles de forma explicita; por tamano, se requiere una GPU con 40-80 GB (A100 40/80 GB, H100) para BF16 con contexto largo. No cabe en GPUs de consumo de 24 GB en BF16.
- Opciones de despliegue: exclusivamente el fork de investigacion ROKI de llama.cpp (revision `5834e82f1900a4c50cadbaa949d1d450d9fff6bf` de `yejin00/rope_specinfer_roki.cpp`, con acceso autorizado). Un build generico de llama.cpp puede carecer de las opciones y campos GGUF necesarios. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion de cache KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-Overlap-GGUF (este) | ~14,8 B | 32K en ejemplo; pruebas a 64K/128K | Mixta K `q2_0_q4_0_head` / V `q3_0` con residuales | Apache 2.0 | Fork ROKI con acceso autorizado |
| Qwen/Qwen3-14B (base) | ~14,8 B | 32K nativo (extensible) | Estandar (FP16/BF16, q8_0, etc.) | Apache 2.0 | llama.cpp, vLLM, TGI, Ollama |
| Cuantizaciones GGUF convencionales de Qwen3-14B (Q4_K_M, Q5_K_M, etc.) | ~14,8 B | Segun runtime | Estandar | Apache 2.0 | llama.cpp generico |

La diferencia clave frente al modelo base y a las cuantizaciones GGUF convencionales no esta en los pesos (todos parten de Qwen3-14B en BF16), sino en la compresion de la cache KV y en la dependencia de un runtime no estandar.

## Limitaciones y advertencias

- Requiere un fork de investigacion de llama.cpp con acceso autorizado; no funciona con builds genericos ni con los runtimes de despliegue habituales (vLLM, TGI, Ollama), lo que bloquea su uso en produccion convencional.
- El repositorio de codigo fuente del runtime esta restringido, lo que impide auditoria y reproducibilidad independientes por parte de terceros.
- La model card no reporta benchmarks de calidad; el unico smoke test documentado es de 901 tokens con 8 tokens generados, insuficiente para validar comportamiento en tareas reales.
- Riesgo de degradacion por la compresion agresiva de la cache KV (K en 2/4 bits): la fidelidad frente al profesor FP16 se mide en entrenamiento, pero no se cuantifica la perdida en tareas downstream.
- Idiomas soportados no documentados; se heredan los del Qwen3-14B base, sin verificacion en esta release.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; se heredan los del modelo base.
- Las pruebas de extrapolacion a 64K y 128K son offline y con RoPE nativo; los experimentos YaRN NIAH usan un asset de PyTorch distinto, por lo que no son directamente comparables.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero la dependencia de un runtime con acceso restringido limita la explotacion comercial practica.
- Fecha de creacion del repo (2026-12-03) y actualizacion el mismo dia; release muy reciente y con solo 148 descargas, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/yjkim0000/Qwen3-14B-Overlap-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Metadatos de export: `gguf/EXPORT_SUMMARY.json` (dentro del repo)
- Resultado del smoke test: `gguf/INFERENCE_SMOKE.json` (dentro del repo)
- Checksums: `gguf/SHA256SUMS` (dentro del repo)
- Artefactos y hashes: `ARTIFACTS.json` (dentro del repo)
- Repositorio del runtime ROKI: `yejin00/rope_specinfer_roki.cpp` (acceso autorizado, revision `5834e82f1900a4c50cadbaa949d1d450d9fff6bf`)
