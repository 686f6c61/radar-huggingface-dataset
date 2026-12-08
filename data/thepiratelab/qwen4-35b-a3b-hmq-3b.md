# thepiratelab/Qwen4-35B-A3B-HMQ-3b

## Resumen

Qwen4-35B-A3B-HMQ-3b es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B (Qwen, arquitectura MoE) empaquetado por thepiratelab para inferencia nativa en Apple Silicon con el runtime HeavyMetal sobre Metal 4.1. No se trata de un modelo nuevo, sino de una distribución de pesos optimizada para reducir el consumo de memoria en Macs con 24 GB o más, manteniendo la torre de visión BF16 completa y el comportamiento de tool calling y JSON del modelo base.

La cuantización combina varias técnicas: los expertos enrutados del MoE se comprimen con una transformada de Hadamard 1D de orden 64 más cuantización escalar Lloyd-Max gaussiana de 3 bits (3,25 bits por peso), mientras que las capas densas, atención, shared experts y cabeza de salida usan cuantización afina de 8 bits. La tabla PLE (n-gram) se guarda en 4 bits y los embeddings en BF16 sin pérdida, ambos mapeados en CPU vía `mmap`, de modo que no ocupan VRAM de GPU.

El resultado ocupa 26,7 GiB en disco (frente a los aproximadamente 67 GiB del modelo BF16) y deja un footprint activo de GPU de 16,26 GiB en un presupuesto de 24 GB con `slots=2` y `kv=256`. Es relevante para desarrolladores que quieran ejecutar un MoE de 35B con visión en hardware de consumo Apple sin renunciar al soporte multilingüe ni al formato estructurado de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con torre de visión ViT de 27 capas; runtime HeavyMetal |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MoE enrutado: RHT-64 + Lloyd-Max 3 bits (3,25 bpw); densas/atención/shared/head: afina 8 bits; PLE: afina 4 bits; normas/routers/embeddings/visión: BF16 |
| Idiomas soportados | no disponible (la model card menciona calidad multilingüe y dictado en polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hmq` (weights.hmq), `ple.bin`, `embed.bin`, `manifest.json` con checksums BLAKE3-256 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales con aproximadamente 3B activos por token, lo que permite un coste de cómputo por token mucho menor que un denso del mismo tamaño. Incluye una torre de visión ViT de 27 capas que se conserva íntegra en BF16 en este checkpoint, y una tabla PLE (probablemente embeddings posicionales o de n-gramas) que aquí se cuantiza a 4 bits.

Este checkpoint no entrena pesos nuevos: aplica un pipeline de cuantización post-entrenamiento. Los expertos enrutados pasan por una transformada de Hadamard de orden 64 (con semilla por capa registrada en el manifiesto) seguida de cuantización escalar Lloyd-Max gaussiana de 3 bits; las capas densas y la cabeza usan cuantización afina de 8 bits por grupos de 64. El autor reporta una divergencia KL de 0,0844 frente al profesor BF16 y un 90,88 % de coincidencia Top-1 en una evaluación de 6 dominios con 12×1684 muestras. Los pesos se verifican con checksums BLAKE3-256 al descargarlos.

## Capacidades

- Generación de texto y razonamiento multilingüe heredados del modelo base Qwen4-35B-A3B.
- Comprensión de imágenes y conversación multimodal (pipeline image-text-to-text) gracias a la torre ViT de 27 capas en BF16.
- Salida JSON exacta y tool calling / function calling, según la model card.
- Soporte de agentes y decisión multimodal mediante el endpoint `/v1/decide` del servidor `hm-serve`.
- Autocorrección de dictado en polaco sin fugas de caracteres CJK, según las pruebas del autor.
- Inferencia con decodificación de un solo token (sin MTP3, la variante multi-token prediction se omite en este empaquetado).

## Casos de uso

- Asistente local en Mac: ejecutar un MoE de 35B con visión en un Mac de 24 GB o más usando `hm pull qwen4-3b`, sin depender de la nube y con verificación de integridad de pesos.
- Automatización de dictado y transcripción con corrección: el modelo mantiene calidad en prosa polaca y autocorrecciones de dictado, útil para herramientas de voz a texto en escritorio.
- Integración en pipelines con salida estructurada: el soporte de JSON exacto y tool calling permite usarlo como planificador de llamadas a APIs en agentes locales.
- Procesamiento de documentos con imagen: la torre de visión completa permite extraer información de capturas, formularios o diagramas en flujos de oficina.
- Prototipado de agentes multimodales en Apple Silicon: el endpoint `/v1/decide` facilita decisiones basadas en imagen y texto con latencias de unos 277 ms.
- Evaluación de cuantizaciones: sirve como referencia para comparar la pérdida de calidad (KL 0,0844) de un esquema de 3 bits frente al profesor BF16 en tareas multilingües y de código.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KL vs profesor BF16 (6 dominios, 12×1684) | 0,0844 |
| Coincidencia Top-1 vs profesor | 90,88 % |
| Footprint GPU activo (24 GB, slots=2, kv=256) | 16,26 GiB GPU / 0,19 GiB RSS |
| Arranque en frío | 1,24 s |
| Decodificación (C=1, sin MTP3) | ~90–97 tok/s en Apple M5 Max |
| Prefill + generación (2.131 tokens int8×int8 + 140 generados) | 1,65 s extremo a extremo |
| Vision Chat | 280 ms |
| Vision Jev `/v1/decide` | 277 ms |
| Tamano en disco | 26,7 GiB (2,53× menor que HMQ v2) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,26 GiB de GPU activa con presupuesto de 24 GB, `slots=2` y `kv=256`; 0,19 GiB de RSS en CPU.
- Espacio en disco: 26,7 GiB para los ficheros de pesos, PLE y embeddings.
- GPU recomendadas: Apple Silicon con Metal 4.1 y 24 GB o más de memoria unificada (el autor reporta pruebas en Apple M5 Max).
- No está pensado para GPUs NVIDIA ni para hardware x86; el runtime HeavyMetal es específico de Apple Silicon.
- Cabe en Macs de consumo con 24 GB o más; no cabe en configuraciones de 16 GB según el footprint declarado.
- Despliegue: runtime HeavyMetal (`hm pull`, `hm-serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~90–97 tok/s en decodificación de un token y 1,65 s para 2.131 tokens de prefill más 140 generados en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HMQ-3b | 35B (3B activos) | no disponible | 3 bits MoE + 8/4 bits resto | Apache 2.0 | Hugging Face, runtime HeavyMetal |
| Qwen4-35B-A3B (BF16) | 35B (3B activos) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| HMQ v2 del mismo autor | 35B (3B activos) | no disponible | Esquema anterior, 2,53× mayor en disco | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con el runtime HeavyMetal sobre Metal 4.1 en Apple Silicon; no es portable a otras plataformas sin reconvertir los pesos.
- La cuantización de 3 bits introduce una divergencia medible (KL 0,0844, 90,88 % Top-1) frente al profesor BF16; tareas sensibles a precisión pueden degradarse.
- MTP3 (predicción multi-token) se omite en este empaquetado, lo que limita el throughput frente a variantes que lo incluyen.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla antes de usarlo en conversaciones largas.
- Los idiomas soportados no están listados; la model card solo menciona calidad multilingüe y dictado en polaco.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta sesgos conocidos ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thepiratelab/Qwen4-35B-A3B-HMQ-3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio HeavyMetal: https://github.com/kacper-daftcode/HeavyMetal
