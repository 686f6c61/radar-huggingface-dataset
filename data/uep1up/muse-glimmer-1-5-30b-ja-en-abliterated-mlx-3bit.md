# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit es una cuantizacion en formato MLX del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `uep1up`. El objetivo es ofrecer una version de 3 bits (con capas clave en 6 bits y torre de vision en 4 bits) que quepa en Macs Apple Silicon con 24 GB de memoria unificada, manteniendo capacidades de vision, razonamiento en modo think y generacion de codigo. La cuantizacion se realizo directamente desde el checkpoint BF16 bilingue "abliterated" del modelo base, con una media de 4,190 bits por peso y un tamano en disco de 14,55 GiB.

El modelo destaca por dos motivos. Primero, su receta de cuantizacion mixta `mixed_3_6` (3 bits base con `embed_tokens`, `lm_head` y capas `v_proj`/`down_proj` a 6 bits) busca evitar el colapso de calidad tipico de las cuantizaciones agresivas en japones e ingles. Segundo, la variante "abliterated" (abliteracion de rechazo) reporta una tasa de rechazo del 0 % en un conjunto de 40 prompts de comprobacion, lo que la hace relevante para quienes investigan modelos sin filtros de seguridad, aunque con las advertencias eticas que ello implica.

El pipeline declarado es `image-text-to-text`, con soporte para ingles, japones y, segun la model card, chino simplificado y tradicional. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + torre de vision), cuantizado en MLX; detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit mixto (`mixed_3_6`: base 3 bits, `group_size=64`; `embed_tokens`, `lm_head`, `v_proj`, `down_proj` a 6 bits) + torre de vision 4 bits; media 4,190 bpw |
| Idiomas soportados | Ingles, japones (etiqueta oficial); la model card menciona tambien chino simplificado y tradicional |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (`library_name: mlx`, `mlx-vlm`) |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` (numero de capas, dimensiones, mecanismo de atencion ni datos de entrenamiento). Lo que si se documenta es el proceso de cuantizacion: se parte del checkpoint BF16 bilingue abliterated (`C01_pl_r2_t11x1.25`, con KL de inocuidad de 0,0563) y se aplica una receta MLX mixta de 3 y 6 bits para el texto y 4 bits para la torre de vision, con `group_size=64`. El resultado ocupa 14,55 GiB en disco y un pico medido de 15,06 GiB de memoria unificada en Apple Silicon.

Como innovacion tecnica, la model card describe el uso de decodificacion especulativa con un drafter oficial (`meta-models/Muse-Glimmer-1.5-30B-assistant`) cuantizado a 4 bits en MLX, con un sobrecoste de 1,59 GiB. Ajustando `draft_block_size` a 12 o 16 y activando `prefer_requested_block_size`, se reportan aceleraciones de hasta 3,60x en codigo Python y 3,59x en razonamiento matematico en japones en modo `xhigh`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional en ingles y japones (y, segun la model card, tambien en chino).
- Comprension de imagenes (`image-text-to-text`): la model card reporta OCR de graficos con la torre de vision a 4 bits.
- Razonamiento en modo "think" (etiquetas think), con pruebas de matematicas en modo `xhigh` (ejemplo reportado: calculo de 3.960 yenes).
- Generacion de codigo: la model card cita la implementacion de un algoritmo LIS en Python con complejidad O(n log n).
- Prosa literaria en japones.
- Decodificacion especulativa compatible con `mlx-vlm` 0.8.5+ y el drafter DFlash-2.
- Tasa de rechazo reportada del 0 % en 40 prompts de comprobacion (EN/JA x chat/think) gracias a la abliteracion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente local en Mac de 24 GB**: el modelo cabe con unos 9 GB de margen en memoria unificada, lo que permite ejecutar un modelo de 30B multimodal en un portatil Apple Silicon sin GPU dedicada, usando `mlx-vlm`.
- **Analisis de graficos e imagenes en local**: la torre de vision a 4 bits permite extraer datos numericos de graficos (OCR de graficos reportado con KL=0,056), util para informes financieros o paneles de datos sin enviar imagenes a la nube.
- **Generacion de codigo en entornos aislados**: la model card valida la generacion de algoritmos en Python; combinado con la decodificacion especulativa (hasta 3,60x en codigo), es adecuado para autocompletado o generacion de funciones en un IDE local sin conexion.
- **Razonamiento matematico en japones**: el modo `xhigh` con etiquetas think permite resolver problemas aritmeticos paso a paso; util para tutoria o verificacion de calculos en contextos educativos japoneses.
- **Escritura creativa y prosa literaria en japones**: la model card confirma la generacion de prosa literaria, lo que lo hace apto para borradores de ficcion o traduccion creativa EN-JA.
- **Investigacion sobre abliteracion y seguridad**: con una tasa de rechazo del 0 % en la prueba de 40 prompts, el modelo sirve como objeto de estudio para medir el efecto de la abliteracion en la calidad y los sesgos, siempre con fines de evaluacion.
- **Despliegue con decodificacion especulativa**: emparejado con el drafter DFlash-2, permite acelerar la inferencia en produccion local manteniendo la calidad (decodificacion sin perdida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta comprobaciones cualitativas y metricas de cuantizacion:

| Metrica | Valor |
|---|---|
| KL de cuantizacion (grafico OCR) | 0,056 |
| Tasa de rechazo (40 prompts, EN/JA x chat/think) | 0/40 (0,0 %) |
| Bits por peso medios | 4,190 bpw |
| Tamano en disco | 14,55 GiB |
| Pico de memoria unificada | 15,06 GiB |
| Aceleracion con DFlash-2 (codigo Python) | hasta 3,60x |
| Aceleracion con DFlash-2 (matematicas JA, `xhigh`) | hasta 3,59x |
| Rendimiento con paquete ExecuTorch (M5 Max) | hasta 94,6 tok/s |

## Requisitos de hardware

- **VRAM/memoria**: 15,06 GiB de pico medido en memoria unificada de Apple Silicon; 14,55 GiB en disco. No aplica VRAM de GPU dedicada al ser un formato MLX.
- **Hardware recomendado**: Macs Apple Silicon con 24 GB de memoria unificada o mas (la model card indica unos 9 GB de margen). Para 32 GB existe una variante MLX 4-bit `mixed_4_6`; para 16 GB Mac o GPU con 12-24 GB se recomienda la variante GGUF `IQ2_M`/`IQ3_M`.
- **GPU dedicadas**: el formato MLX no esta pensado para GPU NVIDIA/AMD; para esas plataformas se remite a la version GGUF.
- **Opciones de despliegue**: `mlx-vlm` 0.8.5+ (comando `mlx_vlm.generate`), con soporte opcional de decodificacion especulativa DFlash-2; paquete alternativo ExecuTorch (`muse-inference`) para mayor rendimiento.
- **Latencia y throughput**: hasta 94,6 tok/s en M5 Max con el paquete ExecuTorch y DFlash-2; con `mlx-vlm` y DFlash-2, entre 1,25x y 3,60x de aceleracion segun tarea. No se proporcionan cifras absolutas para `mlx-vlm` sin drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit | 30B | no disponible | MLX 3-bit + vision 4-bit | Apache 2.0 | Hugging Face (304 descargas, 1 like) |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit | 30B | no disponible | MLX 4-bit `mixed_4_6` | Apache 2.0 | Hugging Face (mismo autor) |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B | no disponible | GGUF `IQ2_M`/`IQ3_M` | Apache 2.0 | Hugging Face (mismo autor) |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated (BF16) | 30B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- **Abliteracion**: el modelo ha sido modificado para eliminar mecanismos de rechazo (tasa reportada del 0 % en 40 prompts). Esto implica un mayor riesgo de generar contenido inapropiado o danino y de reproducir sesgos sin filtros; el autor declara que es para investigacion personal y evaluacion, y que el usuario es responsable del uso.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad factual; como cualquier modelo de 30B cuantizado a 3 bits, puede alucinar, especialmente en tareas de conocimiento especifico.
- **Cuantizacion agresiva**: la media de 4,190 bpw puede degradar tareas sensibles a la precision; la model card menciona un "quantization cliff" en japones y recomienda alternativas GGUF para equipos con menos memoria.
- **Contexto e idiomas**: la longitud de contexto no esta documentada; el soporte de chino aparece en la model card pero no en las etiquetas oficiales, por lo que su calidad no esta verificada de forma independiente.
- **Compatibilidad**: formato MLX exclusivo para Apple Silicon; no es ejecutable directamente en GPU NVIDIA/AMD ni en Windows/Linux sin la variante GGUF.
- **Licencia**: Apache 2.0 permite uso comercial, pero se hereda la politica de uso (`USAGE_POLICY.md`) del modelo base de Meta, que debe revisarse antes de un despliegue productivo.
- **Recuento de parametros**: el tamano de 30B proviene del nombre del modelo base y no ha sido verificado; no debe inferirse VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- Variante GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Variante MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Variante BF16: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Paquete ExecuTorch: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
