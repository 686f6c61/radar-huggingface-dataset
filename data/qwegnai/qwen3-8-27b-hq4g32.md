# qwegnai/Qwen3.8-27B-hq4g32

## Resumen

`qwegnai/Qwen3.8-27B-hq4g32` es un pack cuantizado en formato nativo `QWP1` del modelo denso `Qwen/Qwen3.8-27B` (27,78 mil millones de parámetros), publicado por el usuario `qwegnai` para su runtime Qwegn, escrito en Swift y Metal 4 y orientado exclusivamente a Apple Silicon (M1–M6). No se distribuye en `safetensors`, `GGUF` ni `MLX`: el repositorio contiene `model.qwp`, `model.qlsa` y `manifest.json`, con un total de 38,6 GB de repositorio y un `model.qwp` de 17,47 GiB (18.759.405.584 bytes, 1.199 tensores).

La cuantización aplicada es `Tile16_W4A8_G64` RTN (INT4 afín, grupo de 64, `clip_search = false`) en las 504 proyecciones densas, `Tile16_W8A8_G64` simétrico en `lm_head` y BF16 en embeddings, normas y torre de visión (694 tensores). El resultado declarado es una huella de pesos de 14,24 GiB (4,50 bits por peso), con una reducción de 0,93 GiB frente al pack anterior `HQ4_G32`.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de 27B con contexto nativo de 262.144 tokens y extensión de contexto largo mediante YaRN y Latent Sparse Attention (LSA) en Macs con memoria unificada, con decodificación especulativa bit-exacta mediante borradores emparejados (`DFlash2` y `DSpine-b16`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida densa de 64 capas: 48 capas Gated-DeltaNet + 16 capas de atención completa, 5120 de dimensión oculta, GQA con 24 cabezas Q y 4 KV, cabeza MTP y torre de visión (familia `qwen3_5`) |
| Parametros totales | 27,78 B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensión a contexto largo soportada con YaRN + LSA |
| Tipos de cuantizacion | `Tile16_W4A8_G64` RTN (INT4 afín, grupo 64) en 504 proyecciones densas; `Tile16_W8A8_G64` en `lm_head`; BF16 en embeddings, normas y torre de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `QWP1` (`model.qwp`, `model.qlsa`, `manifest.json`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.8-27B` (commit `37561816e66b5b9153b1b64c10968c18c1e6f4a0`) emplea una arquitectura híbrida de 64 capas que combina 48 capas Gated-DeltaNet (atención lineal con estado recurrente) y 16 capas de atención completa, con dimensión oculta de 5120 y atención agrupada por consultas (24 cabezas Q frente a 4 KV). Incluye una cabeza MTP (multi-token prediction) y una torre de visión, lo que habilita entrada multimodal. El pack añade un sidecar `model.qlsa` de 3.077,5 KiB (3.151.312 bytes) con proyecciones SVD calculadas offline sobre las 16 capas de atención completa (`full_attn_layers = 16`, `index_dim = 64`, `lsa_input_dim = 768`) para Latent Sparse Attention.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica del pack es de inferencia: la cuantización en base estándar (sin rotación Hadamard de activaciones) permite que el prefill denso se ejecute directamente sobre las unidades matriciales INT8 NAX de Metal 4 en Apple10, y el uso de RTN puro sin búsqueda de recorte preserva la fidelidad de los pesos de cola. La decodificación especulativa con borradores emparejados es bit-exacta en los cuatro modos verificados (`d=0`, `d=3`, `DFlash2`, `DSpine-b16`, hash `f02cfbdbfe153899`).

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo (hasta 262.144 tokens nativos, extensible con YaRN y LSA).
- Razonamiento y generación de código: el pack reporta 76/100 en `llmprobe` Code-100 (45/50 HumanEval, 31/50 MBPP) con razonamiento desactivado y temperatura 0.
- Capacidad multimodal por visión: el modelo base incorpora torre de visión, mantenida en BF16 en este pack; en las pruebas A/B se ejecutó con `--no-load-vision`.
- Decodificación especulativa nativa con cabeza MTP y con borradores externos (`DFlash2`, `DSpine-b16`), con paridad bit-exacta frente a decodificación serial.
- Recuperación en contexto largo: 3/3 en la prueba de passkey de 3 agujas a 16K.
- Coherencia multi-turno y multi-parámetro: 5/5 escenarios superados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: no disponible; la model card no declara idiomas.

## Casos de uso

- Asistente local de programación en Mac: el pack ofrece 45/50 en HumanEval y 31/50 en MBPP con 14,24 GiB de pesos, de modo que un Mac con 32 GB o más de memoria unificada puede ejecutar un modelo de 27B para autocompletado y revisión de código sin salida a la nube.
- Análisis de repositorios y documentos extensos: con 262.144 tokens de contexto nativo y extensión vía YaRN + LSA, el modelo puede ingerir bases de código o expedientes completos en una sola pasada y responder preguntas sobre ellos (recuperación verificada 3/3 a 16K).
- Servidor local compatible con la API de OpenAI: el runtime Qwegn expone un servidor OpenAI-compatible con LSA activable, lo que permite sustituir llamadas a APIs externas en prototipos y entornos con requisitos de privacidad.
- Procesamiento de documentos con imágenes: la torre de visión en BF16 permite extraer información de capturas, diagramas y páginas escaneadas, aunque el pack se validó con la visión desactivada.
- Generación acelerada en producción local: emparejado con `Qwen3.8-27B-DSpine-b16-QWP_4` alcanza 58,39 tok/s con 62,2 % de aceptación y picos de 161,8 tok/s, adecuado para asistentes interactivos con latencia percibida baja.
- Evaluación y benchmarking de cuantizaciones: el pack documenta métricas A/B intercaladas frente a `HQ4_G32`, lo que lo convierte en referencia reproducible para estudiar el impacto de INT4 W4A8 en calidad y velocidad.
- Despliegue en equipos sin GPU dedicada: al depender solo de Metal 4 y no requerir Python ni runtime C, simplifica la instalación en flotas de Macs corporativos mediante `brew install --cask qwegnai/tap/qwegn`.

## Benchmarks y rendimiento

Mediciones del autor en un Apple M5 Max (Mac17,6, CPU de 18 núcleos, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, 585 GB/s de DRAM, macOS 26.2+), A/B intercalado con `ctx2k`, `T=0`, KV en `q4` y visión desactivada:

| Metrica | HQ4_G32 previo | Tile16_W4A8_G64 RTN (este pack) | Variacion |
|---|---|---|---|
| Huella de pesos | 15,17 GiB | 14,24 GiB (4,50 bpw) | -0,93 GiB |
| Prefill (contexto 2K) | 666–1.030 tok/s | 1.000–1.263 tok/s | +13–22 % |
| Decode d=0 (serial) | 29,30 tok/s | 28,21 tok/s | -3,7 % (ruido) |
| Decode MTP d=3 | 69,79 tok/s (2K) | 58,88–62,50 tok/s (2K); 79–85,5 tok/s (Code-100) | Verificado |
| Decode con DFlash2 | 54,82 tok/s | 67,28 tok/s | +22,7 % |
| Decode con DSpine-b16 | 24,20 tok/s | 58,39 tok/s (62,2 % aceptación, 56 ms/paso) | +141,3 % (2,41x) |
| llmprobe Code-100 | 74/100 | 76/100 (45/50 HE, 31/50 MBPP) | +2 |
| Passkey 16K, 3 agujas | No disponible | 3/3 (100 % recall, 36 tok, 18,48 s) | — |
| Coherencia multi-turno (5 escenarios) | No disponible | 5/5 PASS | — |
| Paridad especulativa greedy | No disponible | 4/4 bit-exact | — |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: huella de pesos de 14,24 GiB; RSS de 17,21 GiB con KV en `q4` a 8K de contexto. El repositorio completo ocupa 38,6 GB en disco.
- Hardware soportado: exclusivamente Apple Silicon M1–M6 con Metal 4 y macOS 26.2 o superior. No hay soporte para GPU NVIDIA, AMD ni CPU x86.
- Carga en frío: 1,80 s según el autor.
- Encaje en equipos de consumo: sí, en Macs con memoria unificada de 32 GB o superior; con 16 GB el margen para KV y contexto largo es muy limitado.
- Despliegue: runtime Qwegn v0.56.0+ (`brew install --cask qwegnai/tap/qwegn`, `qwg pull qwegnai/Qwen3.8-27B-QWP_4`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan safetensors o GGUF.
- Rendimiento: prefill de 1.000–1.263 tok/s a 2K; decode serial de 28,21 tok/s; con borradores especulativos, 67,28 tok/s (DFlash2) y 58,39 tok/s con picos de 161,8 tok/s (DSpine-b16) en un M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwegnai/Qwen3.8-27B-hq4g32` (este pack) | 27,78 B denso | 262.144 tokens (extensible con YaRN + LSA) | QWP1 / Qwegn (solo Apple Silicon) | Apache 2.0 | 242 descargas, 0 likes |
| `Qwen/Qwen3.8-27B` (modelo base) | 27,78 B denso | 262.144 tokens | safetensors / transformers | Apache 2.0 | Público en Hugging Face |
| `qwegnai/Qwen3.8-27B-DFlash2-QWP_4` (borrador emparejado) | No disponible | No disponible | QWP1 / Qwegn | Apache 2.0 | Público en Hugging Face |
| `qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4` (borrador emparejado) | No disponible | No disponible | QWP1 / Qwegn | Apache 2.0 | Público en Hugging Face |

No se dispone de datos comparativos frente a cuantizaciones GGUF o MLX del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Qwegn y de Apple Silicon con Metal 4 y macOS 26.2+; el pack no es utilizable en Linux, Windows ni con GPUs NVIDIA.
- El formato `QWP1` no es estándar: no puede cargarse con transformers, llama.cpp, vLLM ni MLX, lo que limita la portabilidad y la reproducibilidad fuera del ecosistema del autor.
- Los benchmarks reportados (Code-100, passkey, coherencia) proceden de un único equipo (M5 Max) y de pruebas propias del autor; no hay evaluación independiente ni resultados de MMLU, GSM8K u otros conjuntos estándar.
- El decode serial (d=0) es ligeramente más lento que el pack anterior (28,21 frente a 29,30 tok/s); el beneficio depende de usar decodificación especulativa.
- La torre de visión se mantiene en BF16 pero las pruebas A/B se ejecutaron con `--no-load-vision`; el rendimiento multimodal real no está validado en este pack.
- No se declaran idiomas soportados ni datos sobre sesgos, y no hay información sobre el dataset de entrenamiento del modelo base.
- Riesgo de alucinación inherente a un modelo de 27B en cuantización de 4 bits, agravado por el uso de RTN sin búsqueda de recorte; conviene validar salidas en tareas críticas.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de información sobre el entrenamiento del modelo base impide verificar restricciones adicionales de datos.
- El repositorio tiene 0 likes y 242 descargas, con última actualización en diciembre de 2026; el soporte y mantenimiento del pack no están garantizados.

## Enlaces

- Hugging Face del pack: https://huggingface.co/qwegnai/Qwen3.8-27B-hq4g32
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador DFlash2: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-QWP_4
- Borrador DSpine-b16: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4
- Runtime Qwegn (repositorio): https://github.com/qwegnai/qwegn
- Sitio del runtime: https://qwegn.app
