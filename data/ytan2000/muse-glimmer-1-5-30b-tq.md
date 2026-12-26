# YTan2000/Muse-Glimmer-1.5-30B-TQ

## Resumen

Muse-Glimmer-1.5-30B-TQ es una colección de cuantizaciones GGUF en formato TurboQuant (`TQT` v2) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario YTan2000. El objetivo es ofrecer el modelo base de 30B de parámetros (etiqueta del autor; los metadatos del Hub informan de 2.772.159.744 parámetros de pesos) en archivos de entre 11,8 y 15,1 GB, aptos para tarjetas de 24 GB o menos. Incluye proyector de visión de 50 capas (`--mmproj`) en BF16 y drafters especulativos `DFlash2` (`block_size=16`) derivados de `Muse-Glimmer-1.5-30B-assistant`.

El paquete abarca entradas de imagen y texto (`image-text-to-text`), contexto largo certificado —hasta 1.048.576 tokens con KV global en 4 bits— y cuantizaciones de texto en cuatro variantes (`TQ_XS`, `TQ_S`, `TQ_M`, `TQ_L`). LAS cuatro variantes obtienen 196/200 en GSM8K-200 a temperatura 0, y `TQ_L` alcanza el 90,91 % (180/198) en GPQA Diamond. Es relevante para desarrolladores que quieran multimodalidad y contexto extremadamente largo en hardware consumer.

El ecosistema es propietario: tal como indica la model card, requiere tqLLM 3.5.0 o superior (la variante TQX, con atención dispersa para tarjetas de 16 GB, exige tqLLM 3.8 o posterior). La licencia declarada es Apache-2.0, sujeta a los términos del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (modelo multimodal image-text-to-text; el autor entrega un proyector de visión ViT de 50 capas) |
| Parámetros totales | 30B según el nombre del modelo y la model card; metadatos del Hub: 2.772.159.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens con KV en `q4_0` (verificado con `TQ_S` en 1x RTX 3090); 65.536 con `q8_0` y 32.768 con BF16 en 1x RTX 3090 |
| Tipos de cuantización | `TQ_XS` (3,39 bpw), `TQ_S` (3,44 bpw), `TQ_M` (3,60 bpw), `TQ_L` (4,34 bpw); proyector visión `mmproj-BF16`; drafter `assistant-Q8_0` y `assistant-Q4_0`; KV `bf16`, `q8_0`, `q4_0` |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0, sujeta a los términos y política de uso de `meta-models/Muse-Glimmer-1.5-30B` y `Muse-Glimmer-1.5-30B-assistant` |
| Formato de pesos | GGUF (librería `gguf`; ejecución con tqLLM 3.5.0+) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: únicamente clasifica la tarea como `image-text-to-text` y detalla el componente añadido por el cuantizador, un proyector de visión de 50 capas tipo ViT más proyector, exportado en BF16 (`Muse-Glimmer-1.5-30B-mmproj-BF16.gguf`) con similitud coseno de 0,999542 frente al original. El nombre del modelo apunta a 30B de parámetros; los metadatos del Hub registran 2.772.159.744 en los pesos publicados, dato inconsistente con ese tamaño declarado y probablemente referido a una parte de los tensores, sin que la información aclare la causa.

La innovación del paquete es la cuantización TurboQuant TQT v2, con métricas por archivo: `TQ_L` presenta KLD media de 0,03788 y 95,20 % de top-1 frente a BF16; `TQ_M`, 0,07286 y 92,18 %; `TQ_S`, 0,10399 y 89,94 %; `TQ_XS`, 0,10554 y 89,85 %. Se acompaña de decodificación especulativa `DFlash2` (`block_size=16`) con drafters de 2,95 GB (`Q8_0`) y 1,56 GB (`Q4_0`), que produce salida greedy idéntica byte a byte en código C++ corto y aceleraciones de decodificación de hasta 5,71x en RTX 3090 y 6,79x en DGX Spark GB10. No hay información sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: 196/200 en GSM8K-200 en las cuatro variantes TQT v2; 90,91 % en GPQA Diamond con `TQ_L` y `DFlash2 Q8_0`.
- Capacidad multimodal imagen-texto: proyector de visión de 50 capas en BF16, integrado vía `--mmproj`.
- Contexto largo: hasta 1.048.576 tokens con KV en 4 bits (verificado con una prueba de passkey de 248.347 tokens llenos).
- Decodificación especulativa con `DFlash2` (`-md`), con verificación greedy idéntica.
- Generación de código: la model card reporta pruebas de decodificación sobre código C++ (`short_256`) con 273,88 tok/s en RTX 3090.
- Modo thinking: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Audio: no disponible.
- Multilingüismo: solo inglés declarado.

## Casos de uso

- Atención al cliente automatizada sobre documentos y capturas: gracias a la ventana de hasta 65.536 tokens con KV en `q8_0` en una sola GPU de 24 GB y al soporte de imagen, el modelo puede procesar historiales largos junto con capturas de pantalla o facturas.
- Análisis de repositorios o contratos de contexto muy largo: la ventana de 1.048.576 tokens con KV en 4 bits permite cargar bases de código o corpus legales completos en una RTX 3090 de 24 GB, con 18,62 tok/s de decodificación tras 248.000 tokens llenos.
- Asistente de programación local: el paquete ofrece 273,88 tok/s de decodificación en código con `TQ_L` + `DFlash2 Q8_0` en RTX 3090 y prefill de 2.535,9 tok/s, suficiente para autocompletado e iteración interactiva en estación de trabajo.
- Razonamiento matemático y de dominio científico en local: 196/200 en GSM8K-200 y 90,91 % en GPQA Diamond sin salir de una máquina con 16–24 GB de VRAM, útil para prototipos de evaluación y tutores internos.
- Inspección de documentos escaneados o imágenes técnicas: el proyector ViT de 50 capas permite pasar imágenes junto con texto; con `--mmproj` se obtiene entre 112 y 156 tok/s de decodificación en RTX 3090 con contexto de 8.192.
- Despliegue en nodos DGX Spark GB10 con memoria unificada de 128 GB: permite servir el modelo con 1.048.576 tokens de contexto y KV en `q8_0` a 105,47 tok/s de decodificación, apto para escenarios de servidor ligero sin GPU de datacenter.
- Cuantización y evaluación comparativa de modelos: los cuatro niveles TQT v2 permiten trazar curvas de compromiso calidad/memoria (KLD de 0,03788 a 0,10554; top-1 de 95,20 % a 89,85 %) para elegir tamaño según la VRAM disponible.

## Benchmarks y rendimiento

| Métrica | TQ_L | TQ_M | TQ_S | TQ_XS |
|---|---:|---:|---:|---:|
| Tamaño del archivo (GB) | 15,12 | 12,52 | 11,97 | 11,80 |
| Bits por peso (bpw) | 4,34 | 3,60 | 3,44 | 3,39 |
| KLD media vs BF16 | 0,03788 | 0,07286 | 0,10399 | 0,10554 |
| Top-1 vs BF16 (%) | 95,20 | 92,18 | 89,94 | 89,85 |
| GSM8K-200 (temp 0) | 196/200 | 196/200 | 196/200 | 196/200 |
| GPQA Diamond | 180/198 (90,91 %) | no evaluado | no evaluado | no evaluado |

Nota: el GPQA Diamond de 180/198 corresponde a `TQ_L` + `DFlash2 Q8_0` con `max_tokens=32768` y 0 preguntas sin respuesta.

Matriz de rendimiento verificada (tqLLM 3.5.0, greedy, `--np 1`):

| Hardware | Configuración | Contexto y KV | Decodificación (tok/s) | Prefill (tok/s) | Memoria pico |
|---|---|---|---:|---:|---:|
| 1x RTX 3090 (24 GB) | `TQ_L` + `DFlash2 Q8_0` | 32.768 (bf16) | 273,88 (47,98 sin drafter) | 2.535,9 sin drafter (16,6K) | 19.865 MiB |
| 1x RTX 3090 (24 GB) | `TQ_L` + `DFlash2 Q8_0` | 65.536 (q8_0) | 271,15 | 2.494,3 sin drafter (16,6K) | 19.893 MiB |
| 1x RTX 3090 (24 GB) | `TQ_L` + `DFlash2 Q8_0` | 131.072 (q4_0) | 270,73 | 2.204,7 (16,6K) | 19.915 MiB |
| 1x RTX 3090 (24 GB) | `TQ_S`..`TQ_L` + `DFlash2 Q8_0` + `--mmproj` | 8.192 (bf16) | 112,22 - 155,85 | 2.436,9 - 2.482,9 sin drafter (5,2K) | 18.194 - 20.594 MiB |
| 1x RTX 3090 (24 GB) | `TQ_S` sin drafter, passkey de 248.347 tokens | 1.048.576 (q4_0) | 18,62 (tras 248K) | 980,97 (248K llenos) | 18.313 MiB |
| 2x RTX 3090 (48 GB) | `TQ_L` + `DFlash2 Q8_0` | 262.144 (q8_0) | 288,89 (pico 289,20) | 2.302,2 (16,6K) | 23.659 MiB totales |
| 2x RTX 3090 (48 GB) | `Q8_0` (29,61 GB) + `DFlash2 Q8_0` | 131.072 (q8_0) | 152,59 (159,78 a 32K) | 1.718,7 sin drafter (16,6K) | 36.609 MiB totales |
| DGX Spark GB10 (128 GB) | `TQ_L` + `DFlash2 Q8_0` | 1.048.576 (q8_0) | 105,47 (107,98 a 32K) | 1.056,8 sin drafter (5,1K) | 35.290 MiB unificados |
| Tesla V100 (16 GB) | `TQ_XS` + `DFlash2 Q4_0` (`drafts=5, tau=0.25`) | hasta 147.456 (294.912 sin drafter) | 28,04 (24,62 sin drafter) | 810,72 sin drafter (3,6K) | 16.097 MiB |
| Apple M5 Pro (48 GiB) | Muse-1.5 MLX `Q4-g64` + cabeza `Q8-g64` | 8.192 (bf16) | 15,28 (15,49 en prosa) | 349,3 - 458,4 sin drafter | 12,70 GiB RSS |

## Requisitos de hardware

- VRAM estimada: entre 11,8 GB (`TQ_XS`, 3,39 bpw) y 15,12 GB (`TQ_L`, 4,34 bpw) para los pesos de texto; añadir 3,85 GB si se usa `mmproj-BF16` y entre 1,56 y 2,95 GB para el drafter `DFlash2`.
- Una RTX 3090 de 24 GB ejecuta `TQ_L` + drafter `Q8_0` con contexto de 32.768 a 65.536 tokens, con pico medido de 19.865–19.893 MiB; con proyector de visión el pico sube a 20.594 MiB.
- Tesla V100 de 16 GB: viable solo con `TQ_XS` + `DFlash2 Q4_0`, con hasta 147.456 tokens de contexto y pico de 16.097 MiB.
- 1M de contexto en una sola RTX 3090 con `TQ_S` y KV en `q4_0` (18.313 MiB de pico); 262.144 tokens con dos RTX 3090 y `TQ_L` (23.659 MiB totales).
- DGX Spark GB10 con 128 GB de memoria unificada: 1M de contexto con KV en `q8_0` y 35.290 MiB unificados.
- Apple M5 Pro de 48 GiB: vía MLX `Q4-g64` + cabeza `Q8-g64`, 12,70 GiB de RSS.
- Herramientas de despliegue: exclusivamente tqLLM 3.5.0+ (`tqserve`), distribuido por script de instalación, `pip install -U tqllm` o imagen `ytan2000/tqllm:latest`. vLLM, llama.cpp, Ollama y TGI no aparecen soportados en la información proporcionada.
- Throughput: 273,88 tok/s de decodificación en RTX 3090 con drafter (47,98 sin él); 105,47 tok/s en GB10 con 1M de contexto; 15,28 tok/s en Apple M5 Pro.
- Variante para tarjetas de 16 GB: `Muse-Glimmer-1.5-30B-TQX`, con atención dispersa incorporada y requisito de tqLLM 3.8 o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento decl. | Licencia | Formato / runtime |
|---|---:|---:|---|---|---|
| Muse-Glimmer-1.5-30B-TQ_L | 30B (nombre) | hasta 1.048.576 | GPQA Diamond 90,91 %; GSM8K-200 196/200 | Apache-2.0 (sujeta a términos upstream) | GGUF / tqLLM 3.5+ |
| Muse-Glimmer-1.5-30B-TQ_XS | 30B (nombre) | hasta 1.048.576 | GSM8K-200 196/200; KLD 0,10554 | Apache-2.0 | GGUF / tqLLM 3.5+ |
| Muse-Glimmer-1.5-30B (base) | 30B (nombre) | no disponible | referencia BF16 | no disponible | pesos originales |
| Muse-Glimmer-1.5-30B-TQX | no disponible | no disponible | no disponible | Apache-2.0 | GGUF / tqLLM 3.8+ |

No se han facilitado comparativas frente a modelos de otros proveedores (mismo tamaño o misma tarea) en la información disponible; los únicos datos comparativos publicados son los de las cuatro cuantizaciones TQT v2 frente a la referencia BF16 del propio modelo base.

## Limitaciones y advertencias

- Modelo solo en inglés: el campo `language` declara únicamente `en`, por lo que el uso en castellano degraderá la calidad.
- La cuantización introduce pérdida medible: KLD media de 0,03788 en `TQ_L` y 0,10554 en `TQ_XS` frente a BF16, con top-1 de 95,20 % y 89,85 % respectivamente.
- Dependencia de un runtime propietario y con requisito de versión mínima (tqLLM 3.5.0; 3.8 para TQX): no es desplegable con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Contexto extremo a costa de latencia: con 1M de contexto en RTX 3090 la decodificación baja a 18,62 tok/s tras 248.000 tokens llenos.
- La licencia Apache-2.0 del cuantizado está subordinada a los términos y política de uso de `meta-models/Muse-Glimmer-1.5-30B` y `Muse-Glimmer-1.5-30B-assistant`: conviene revisarlos antes de uso comercial.
- Inconsistencia en el recuento de parámetros: los metadatos del Hub informan de 2.772.159.744, el nombre y la model card de 30B; no hay aclaración disponible.
- Riesgo de alucinación no cuantificado en la información proporcionada; el modelo no incluye en la model card advertencias sobre sesgos.
- Los benchmarks publicados se basan en evaluaciones pequeñas (GSM8K-200 con 200 ítems y GPQA Diamond con 198 ítems), por lo que la varianza puede ser apreciable.
- El autor solo ha publicado el GPQA Diamond de la variante `TQ_L`; las demás carecen de esa medida.
- La variante `1M` de contexto está verificada con una prueba de passkey de 248.347 tokens llenos, no con 1.048.576 tokens realmente ocupados.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQ
- Variante TQX para 16 GB: https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant (drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Instalador tqLLM: https://tqllm.com/install.sh
