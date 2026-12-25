# thenukegun10x/Zaya-1.5-8B-Loom

## Resumen

Zaya-1.5-8B-Loom es una conversión cuantizada no oficial del modelo Zyphra/ZAYA1.5-8B-Diffusion empaquetada en el formato propietario `.loom` para el motor de inferencia Loom (v0.0.2-alpha). Lo mantiene el desarrollador thenukegun10x y está orientado específicamente a GPUs AMD RDNA 4 (arquitectura `gfx1201`, familia RX 9000) sobre Windows x64.

El modelo base es un transformer de Zyphra de aproximadamente 8.000 millones de parámetros con arquitectura Mixture-of-Experts (MoE), decodificación difusiva y soporte de decodificación especulativa mediante cabezas draft integradas (multi-token prediction). La conversión aplica cuantización INT8 selectiva a la atención, expertos top-1 del router, LM head y cabezas draft, manteniendo en BF16 el router, convoluciones CCA, normalizaciones y embeddings.

Su relevancia práctica radica en que demuestra un flujo de inferencia local en GPUs de consumo RDNA 4 con throughput medido de hasta ~380 tok/s en decodificación especulativa y prefill de ~5.900-6.000 tok/s, cabiendo en 16 GB de VRAM sin hacer spilling. El repositorio ocupa 10,7 GB y contiene un único fichero de pesos `.loom` con tokenizer y plantilla de chat embebidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE) y decodificación difusiva del modelo base; empaquetado en formato Loom |
| Parámetros totales | No disponible (el nombre indica 8B; el modelo base es ZAYA1.5-8B) |
| Parámetros activos | No disponible (MoE; número de expertos activos no especificado) |
| Longitud de contexto | Hasta 8192 tokens en las pruebas del autor (`--max-seq 8192`); valor recomendado en el ejemplo de inicio rápido: 4096 |
| Tipos de cuantización | INT8 (atención, expertos top-1, LM head, cabezas draft) y BF16/FP16 (router, CCA convs, norms, embeddings, escalas); KV cache en BF16 o INT8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.loom` (contenedor binario empaquetado con `loom_pack`, con tokenizer y plantilla de chat embebidos; sección `TTOK`) |

## Arquitectura y entrenamiento

El modelo base Zyphra/ZAYA1.5-8B-Diffusion emplea una arquitectura transformer de tipo Mixture-of-Experts con atención convolucional (CCA convs) y decodificación basada en difusión, según se desprende de la topología de pesos descrita en la model card: router, expertos top-1, LM head separado de embeddings atados, y cabezas draft específicas (`diffusion_output_layer`, `diffusion_markov_head`). La conversión `.loom` integra además una cabeza de multi-token prediction (MTP) de un único forward que permite verificar varios borradores por paso en modo decodificación especulativa.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base se entrenó con RLHF o DPO; el autor de la conversión se limita a indicar que es una cuantización no afiliada a Zyphra. Lo único documentado sobre el entrenamiento o post-procesado es que Zyphra mantiene el modelo base como referencia Apache-2.0. La cuantización aplicada usa rotación RWHT-128 en las matrices de atención y expertos sin rotar, además de escalas FP16 por fila en `diffusion_markov_head.w2`.

## Capacidades

- Generación de texto en inglés.
- Modo "thinking" mediante etiquetas think en el prompt, con renderizado corregido en `v0.0.2-alpha` y soporte del flag `--no-thinking`.
- Soporte de tool calling y function calling mediante las etiquetas `<tools>` y `<zyphra_tool_call>`, con parseo implementado en el motor Loom.
- Decodificación especulativa con multi-token prediction integrada en un único forward.
- Decodificación difusiva de un solo paso (single-forward) para las cabezas draft.
- Servido HTTP compatible con OpenAI Responses API (`/v1/responses`).
- KV cache configurable en BF16 o INT8 (formato `g32_fp16` añadido en v0.0.2-alpha).
- Preset de muestreo oficial `zaya` (temperature=0.6, top_p=0.95).
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de código local en GPU AMD RDNA 4: con ~220-380 tok/s de throughput en una RX 9070 XT, el modelo puede ejecutarse de forma interactiva en un equipo de trabajo con Windows x64, ofreciendo completions rápidas sin depender de la nube.
- Servidor HTTP interno compatible con OpenAI: `loom_serve.exe` expone `/v1/responses`, lo que permite integrar el modelo como backend local en pipelines existentes que ya consumen la API de OpenAI sin cambios de cliente.
- Agentes con tool calling: las etiquetas `<tools>` y `<zyphra_tool_call>` permiten construir agentes que invocan funciones, con el parseo gestionado por el motor y la plantilla de chat incluida en el contenedor.
- Evaluación de inferencia especulativa en hardware AMD de gama consumer: el modelo sirve como caso de estudio para medir accept rates (hasta 89,3% observado), tok/round (5,56) y latencia por ronda en RDNA 4.
- Procesado de documentos largos en local: el contexto de 8192 tokens cabe en 16 GB de VRAM y permite resumir o analizar textos moderadamente extensos sin segmentación agresiva.
- Prototipado en entornos Linux/Windows con ROCm sobre GPUs AMD `gfx1201`: útil para investigadores que necesitan una alternativa funcional a los stacks CUDA en modelos MoE de ~8B.
- Benchmarking de cuantización INT8 frente a BF16: el contenedor incluye escalas y configuraciones que permiten comparar calidad y speedup en la misma carga.

## Benchmarks y rendimiento

Rendimiento medido por el autor en `v0.0.1-alpha` sobre RX 9070 XT (gfx1201) con KV en BF16:

| Escenario | Resultado |
|---|---|
| Prefill, chunk M=1024 (mediana ABBA) | 48,6 ms |
| Prefill 3.126 tokens (`--max-seq 8192`) | 519-528 ms (~5.920-6.023 tok/s) |
| Decode autoregresivo, contexto corto (`--no-draft`) | 221-226 tok/s (4,42-4,52 ms/tok) |
| Decode autoregresivo, contexto 3.126 | 239,3 tok/s (4,18 ms/tok) |
| MTP single-forward (`prime_py`, EOS natural, 58 tok, 89,3% accept) | 379,7 tok/s (2,63 ms/tok, 5,56 tok/round) |
| MTP single-forward (`list_primes`, 80 tok, 71,4% accept) | 337,5 tok/s (2,96 ms/tok, 4,67 tok/round) |
| MTP single-forward en verify phase, contexto 3.126 | 14,45 ms/round (plano frente a 14,72 ms en corto) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: el autor afirma que el contenedor cabe en 16 GB de VRAM (RX 9070 XT) sin spilling; el fichero de pesos ocupa 10,00 GiB (10.737.341.696 bytes).
- GPU principal probada: AMD RX 9070 XT (gfx1201, 16 GB). Se menciona compatibilidad binaria con Radeon AI PRO R9700 (gfx1201, 32 GB), aunque no está testeada.
- Plataforma: Windows x64 sobre ROCm/HIP para `gfx1201` (RDNA 4). No se menciona soporte para GPUs NVIDIA ni Apple Silicon.
- Opciones de despliegue: el propio motor Loom (`loom_run.exe` en CLI y `loom_serve.exe` como servidor HTTP compatible con OpenAI Responses API). No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, dado que el formato `.loom` es propietario.
- KV cache: BF16 o INT8 (`--kv-dtype`).
- Longitud de secuencia: hasta 8192 tokens en pruebas (`--max-seq 8192`), con `--chunk-size 1024` recomendado.
- Latencia y throughput: ver tabla de benchmarks arriba (~220-380 tok/s decode, ~6.000 tok/s prefill en RX 9070 XT).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zaya-1.5-8B-Loom | ~8B (MoE), segun nombre | Hasta 8192 | Apache-2.0 | 10,7 GB `.loom`, solo motor Loom + RDNA 4 | Conversión INT8 de ZAYA1.5-8B-Diffusion con cabezas draft MTP |
| Zyphra/ZAYA1.5-8B-Diffusion | ~8B (modelo base) | No disponible | Apache-2.0 | Formato original (safetensors u otro) en HF | Modelo original; la conversión `.loom` se deriva de este |
| Modelos MoE ~8B competitivos (p. ej. Mistral/Llama de similar tamaño) | 7-9B | 32K+ | Apache-2.0 o similar | GGUF, safetensors, ampliamente soportados | No incluidos en la información disponible; comparativa cualitativa |

No se dispone de datos de modelos comparables en la información proporcionada más allá del propio modelo base. La principal diferencia frente a las alternativas industriales es el formato propietario `.loom` y la dependencia exclusiva de GPUs AMD RDNA 4 y Windows x64.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Zyphra; los cambios de cuantización pueden degradar la calidad frente al modelo base.
- Formato propietario `.loom`: no interoperable con ecosistemas estándar (vLLM, llama.cpp, transformers, TGI). Solo funciona con el motor Loom v0.0.2-alpha.
- Plataforma muy restringida: probado únicamente en Windows x64 con RX 9070 XT (gfx1201). No hay tests públicos en NVIDIA, Apple Silicon ni Linux.
- Modelo base en modo difusión: en esta versión solo se soporta decodificación difusiva single-forward; no hay modo double-forward ni truncado por confianza.
- La verificación de borradores muestreados usa drafts greedy one-hot en host, lo que es correcto pero más lento que greedy puro.
- Cuantización INT8 en expertos MoE top-1 y atención con rotación RWHT-128: puede introducir aproximaciones medibles en algunos dominios; no se aportan evaluaciones de calidad.
- El repositorio se empaquetó con `--no-checksums` (sin CRC32C interno); conviene verificar con `SHA256SUMS.txt` tras la descarga.
- Estado alpha (0.0.2-alpha): puede contener bugs en parseo de etiquetas, sampler o KV cache.
- Idiomas: solo inglés. No hay soporte multilingüe documentado.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad; el modelo base es de tipo difusivo y sus características específicas de generación no están validadas en esta conversión.
- Licencia Apache-2.0 heredada del modelo base; incluye `NOTICE` de atribución. Se permite uso comercial según los términos de Apache-2.0, siempre que se respete el fichero NOTICE y las modificaciones declaradas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thenukegun10x/Zaya-1.5-8B-Loom
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Motor Loom (repositorio): https://github.com/Thenukegun10x/Loom
- Notas de versión Loom v0.0.2-alpha: https://github.com/Thenukegun10x/Loom/releases/tag/v0.0.2-alpha
- Limitaciones conocidas de Loom: https://github.com/Thenukegun10x/Loom#known-limitations
