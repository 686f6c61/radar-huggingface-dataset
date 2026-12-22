# qwegnai/Qwen3.8-27B-QWP_4

## Resumen

`Qwen3.8-27B-QWP_4` es una cuantización de 4 bits del modelo denso `Qwen/Qwen3.8-27B` (27,78 B de parámetros) publicada por el usuario `qwegnai` para el runtime Qwegn, un motor de inferencia escrito en Swift sobre Metal 4 y sin dependencias de Python o C. El paquete emplea el contenedor propietario `QWP1` (`model.qwp`, `model.qlsa` y `manifest.json`) y está pensado exclusivamente para Apple Silicon (M1–M5), por lo que no es un archivo `safetensors`, `GGUF` ni `MLX`.

La relevancia del paquete es su combinación de cuantización `Tile16_W4A8_G64` con cuantización por redondeo al más cercano (RTN) y `clip_search = false`, que reduce la huella de pesos a 14,24 GiB (4,50 bits por peso) manteniendo el `lm_head` en `Tile16_W8A8_G64`, las capas de embedding, normalizaciones y el torre de visión en BF16. El modelo base es un híbrido denso de 64 capas con 48 capas Gated-DeltaNet y 16 capas de atención completa, ventana nativa de 262.144 tokens y extensión de contexto largo mediante YaRN y Latent Sparse Attention (LSA).

El repositorio ocupa 38,6 GB y acumula 242 descargas en el momento de la consulta. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (`qwen3_5`): 64 capas, 48 Gated-DeltaNet + 16 capas de atención completa, 5120 de dimensión oculta, GQA con 24 cabezas Q y 4 KV, cabeza MTP y torre de visión |
| Parametros totales | 27,78 B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensión con YaRN + LSA |
| Tipos de cuantizacion | `Tile16_W4A8_G64` RTN (INT4 afín, grupo 64) en 504 proyecciones densas; `Tile16_W8A8_G64` en `lm_head`; BF16 en embeddings, normas y torre de visión (694 tensores) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `QWP1` (`model.qwp` + `model.qlsa` + `manifest.json`); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.8-27B` (commit `37561816e66b5b9153b1b64c10968c18c1e6f4a0`) es un transformer denso híbrido de 64 capas que combina 48 capas Gated-DeltaNet con 16 capas de atención completa, 5120 dimensiones ocultas y atención con consultas agrupadas (24 cabezas Q, 4 KV). Incluye una cabeza de predicción multi-token (MTP) y una torre de visión, lo que indica soporte multimodal en el modelo original.

Esta ficha describe una cuantización, no un entrenamiento nuevo. El paquete aplica `Tile16_W4A8_G64` con redondeo al más cercano puro (`clip_search = false`) sobre las 504 proyecciones densas y `Tile16_W8A8_G64` simétrico sobre `lm_head`; el resto de tensores (embeddings, normas, torre de visión) permanece en BF16. La decisión de eliminar la rotación Hadamard de activaciones permite ejecutar el prefill en las unidades matriciales INT8 de Metal 4 (NAX), con un aumento de prefill del 13–22 % frente al paquete `HQ4_G32` anterior y una reducción de 0,93 GiB en la huella de pesos. El archivo `model.qlsa` (3.077,5 KiB, 3.151.312 bytes) contiene proyecciones SVD calculadas offline sobre las 16 capas de atención completa (`index_dim = 64`, `lsa_input_dim = 768`) para Latent Sparse Attention.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens nativos y extensión a 1M mediante YaRN + LSA.
- Razonamiento y modo de razonamiento (`--reasoning off` aparece en las pruebas del autor; las etiquetas think del modelo base no están documentadas en esta ficha).
- Generación de código: 45/50 en HumanEval y 31/50 en MBPP según `llmprobe Code-100` del autor.
- Capacidades multimodales de visión, ya que la torre de visión se conserva en BF16.
- Decodificación especulativa bit-exacta emparejada con drafters `DFlash2` y `DSpine-b16` del mismo autor.
- Recuperación en contexto largo: 3/3 en la prueba de passkey de 3 agujas a 16K.
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Mac: el paquete logra 45/50 en HumanEval y 31/50 en MBPP con `T=0` y razonamiento desactivado, y con el drafter `DSpine-b16` alcanza 58,39 tok/s en contexto de 2K, suficiente para autocompletado interactivo en un M5 Max.
- Análisis de documentos largos: la ventana nativa de 262.144 tokens y el sidecar LSA permiten procesar libros, contratos o repositorios completos sin trocear, con recuperación verificada 3/3 en passkey de 16K.
- Agente conversacional multi-turno: el autor reporta 5/5 en la comprobación de coherencia multi-turno y multi-knob, lo que respalda su uso en diálogos con cambios de configuración en caliente.
- Prefill intensivo por lotes en Apple Silicon: el prefill de 1.000–1.263 tok/s a 2K lo hace apto para resumir o clasificar lotes de documentos en máquinas M5 Max.
- Inferencia multimodal con imágenes: la torre de visión en BF16 permite describir capturas o extraer texto de documentos escaneados, siempre con `--no-load-vision` desactivado.
- Despliegue con servidor compatible OpenAI: el runtime Qwegn expone una API compatible con OpenAI con LSA, útil para integrar el modelo en herramientas existentes sin reescribir clientes.
- Evaluación de cuantizaciones: la paridad bit-exacta entre `d=0`, `d=3`, `DFlash2` y `DSpine-b16` (sha `f02cfbdbfe153899`) lo convierte en banco de pruebas reproducible para comparar esquemas de cuantización.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M5 Max (18 núcleos CPU, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, 585 GB/s de DRAM), A/B intercalado con `ctx2k`, `T=0`, KV `q4` y `--no-load-vision`:

| Metrica | HQ4_G32 previo | Tile16_W4A8_G64 RTN (este paquete) | Variacion |
|---|---|---|---|
| Huella de pesos | 15,17 GiB | 14,24 GiB (4,50 bpw) | -0,93 GiB |
| Prefill (2K) | 666–1.030 tok/s | 1.000–1.263 tok/s | +13–22 % |
| Decode d=0 (serial) | 29,30 tok/s | 28,21 tok/s | -3,7 % (ruido) |
| Decode MTP d=3 | 69,79 tok/s | 58,88–62,50 tok/s (2K); 79–85,5 tok/s (Code-100) | Verificado |
| Decode DFlash2 | 54,82 tok/s | 67,28 tok/s | +22,7 % |
| Decode DSpine-b16 | 24,20 tok/s | 58,39 tok/s (62,2 % aceptación, pico 161,8 tok/s) | +141,3 % (2,41×) |
| llmprobe Code-100 | 74/100 | 76/100 (45/50 HumanEval, 31/50 MBPP) | +2 |
| Passkey 16K (3 agujas) | — | 3/3 | 100 % |
| Coherencia multi-turno | — | 5/5 PASS | PASS |
| Paridad especulativa | — | 4/4 bit-exact | Bit-exact |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible; las cifras anteriores provienen de pruebas propias del autor.

## Requisitos de hardware

- VRAM/memoria unificada: 14,24 GiB de pesos; 17,21 GiB de RSS con KV `q4` a 8K; el archivo `model.qwp` ocupa 17,47 GiB en disco.
- GPU compatibles: exclusivamente Apple Silicon M1–M6 con Metal 4 y macOS 26.2 o superior. No hay soporte para NVIDIA, AMD ni CPU x86.
- Cabe en Mac con 32 GB de memoria unificada o superior; recomendable 64 GB para contextos largos y 128 GB para el máximo de contexto con LSA.
- Despliegue: runtime Qwegn (`brew install --cask qwegnai/tap/qwegn`, `qwg pull qwegnai/Qwen3.8-27B-QWP_4`), servidor compatible OpenAI incluido. No compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: carga en frío de 1,80 s; prefill de 1.000–1.263 tok/s a 2K; decode de 28,21 tok/s en serie, 58,39 tok/s con `DSpine-b16` y pico de 161,8 tok/s; passkey de 16K en 18,48 s con 36 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.8-27B-QWP_4 (este) | 27,78 B denso | 262.144 (extensible con LSA) | Tile16 W4A8 G64 + W8A8 head + BF16 | Apache 2.0 | Apple Silicon (Metal 4) |
| Qwen3.8-27B HQ4_G32 (paquete previo) | 27,78 B denso | 262.144 | HQ4 G32 con rotación Hadamard | Apache 2.0 | Apple Silicon |
| Qwen3.8-27B (modelo base) | 27,78 B denso | 262.144 | BF16 sin cuantizar | Apache 2.0 | Cualquiera con safetensors |
| Qwen3.8-27B-DFlash2-QWP_4 (drafter) | No disponible | No disponible | Tile16 W4A8 G64 RTN | Apache 2.0 | Apple Silicon |
| Qwen3.8-27B-DSpine-b16-QWP_4 (drafter) | No disponible | No disponible | Tile16 W4A8 G64 RTN | Apache 2.0 | Apple Silicon |

Los dos últimos son borradores de decodificación especulativa emparejados, no alternativas completas. No se dispone de datos de benchmarks comparables frente a otros modelos de 27B de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario `QWP1`: no se puede cargar en vLLM, llama.cpp, Ollama, MLX ni TGI; requiere el runtime Qwegn v0.56.0 o superior y macOS 26.2 o posterior.
- Exclusivo para Apple Silicon con Metal 4; no hay soporte para CUDA ni CPU.
- Al ser una cuantización INT4 de grupo 64, la degradación frente al modelo base BF16 no está cuantificada en la información disponible.
- Los benchmarks publicados son mediciones del autor en un único M5 Max y no han sido verificados de forma independiente.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información proporcionada; deben asumirse los del modelo base Qwen3.8-27B.
- Idiomas soportados no documentados en esta ficha; el modelo base Qwen suele ser multilingüe, pero no se confirma aquí.
- El sidecar LSA se reconstruyó con SVD offline sobre los pesos cuantizados, por lo que su comportamiento en contextos superiores a 262.144 tokens depende del runtime y no del modelo original.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas, pero conviene revisar la licencia del modelo base por si impone condiciones adicionales.
- El repositorio tiene 38,6 GB frente a los 17,47 GiB del `model.qwp`, por lo que la descarga incluye archivos auxiliares y media.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime Qwegn: https://github.com/qwegnai/qwegn
- Sitio del runtime: https://qwegn.app
- Drafter DFlash2: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-QWP_4
- Drafter DSpine-b16: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4
