# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF es una redistribución cuantizada en GGUF del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario uep1up. Se trata de una variante "abliterated" (sin mecanismos de rechazo) orientada a un uso bilingüe japonés-inglés, construida a partir del checkpoint original en BF16 puro y cuantizada con una matriz de importancia (imatrix) específica para JA y EN.

El paquete incluye builds de 4 bits (`Q4_K_M` e `IQ4_XS`), un proyector de visión en BF16 (`mmproj`) y un adaptador LoRA de ablación de 7,5 MB aplicable sobre los GGUF originales del modelo base. El objetivo declarado es la inferencia local en equipos con 32 GB de memoria unificada (Mac con Apple Silicon) o GPU de 24 GB de VRAM.

La relevancia de esta ficha radica en que documenta una técnica de ablación direccional por capas (rank-2 biproyección con proyección exacta a través de la RMSNorm centrada) que reduce la tasa de rechazo del 100 % al 0,2 % en un conjunto de evaluación de 400 casos, manteniendo una divergencia KL de solo 0,0563 frente al modelo original y preservando la fluidez del japonés. Es, por tanto, un caso de estudio tanto de cuantización bilingüe como de edición de pesos en modelos de visión-lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 capas de decodificador; detalles internos del modelo base no disponibles |
| Parámetros totales | ~30B (según el nombre del modelo; recuento no verificado según la propia ficha de HF) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32 768 tokens (valor usado en el ejemplo de `llama-server`; no se confirma como máximo oficial) |
| Tipos de cuantización | GGUF: `Q4_K_M`, `IQ4_XS` (4,37 bpw), `mmproj` en BF16, LoRA rank-2 en GGUF; receta MLX mixed_4_6 (4 bits base, 6 bits en `embed_tokens`, `lm_head`, `v_proj`, `down_proj`, torre de visión en BF16) |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix), más variantes BF16 y MLX-4bit en repos separados |

## Arquitectura y entrenamiento

El modelo base es un VLM de 30B parámetros con un decodificador de 52 capas y un codificador de visión. La variante abliterated se generó directamente desde el checkpoint BF16 original, sin ruido de cuantización durante la extracción de direcciones ni la optimización. El proceso consta de cuatro pasos: (1) extracción de direcciones de rechazo en las 52 capas para cuatro cuadrantes (EN/JA × chat/think), incluyendo el punto exacto de "think-onset"; (2) biproyección rank-2 por capa, ortogonalizada contra la media de activaciones harmless, porque la dirección de rechazo rota con la profundidad (coseno entre capa 20 y capa 40 de 0,085); (3) proyección exacta a través de la RMSNorm centrada del modelo (`MuseGlimmerTextCenteredRMSNorm`, con ganancia `1.0 + weight`), mapeando el subespacio `Q` mediante `P = orth((1.0 + weight) ⊙ Q)`; y (4) difusión de error bloque a bloque en BF16 y calibración de escala (perfil 1,25×, escala máxima por capa 1,85/1,67) para evitar distorsión de kanjis en cuantización de 4 bits.

Solo se modifican 104 matrices de escritura al flujo residual (`o_proj` y `down_proj`); los 1 332 tensores restantes (embeddings, normas, `q/k/v/gate/up`, `lm_head` y todo el codificador de visión) permanecen idénticos bit a bit a los pesos originales de Meta. No se dispone de información sobre el dataset de preentrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y japonés, con modo de pensamiento configurable mediante `reasoning_effort` (`low` para chat, `xhigh` para razonamiento extendido).
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante el proyector de visión BF16 incluido.
- Conversación multi-turno con etiquetas de rol (`to=user`, `to=self`) y plantilla Jinja (`--jinja`).
- Modo de razonamiento con traza interna separada de la respuesta final.
- Eliminación de rechazos en los cuatro cuadrantes evaluados (EN/JA × chat/think), con una tasa residual del 0,2 %.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Asistente local bilingüe JA-EN en Mac de 32 GB: el paquete `Q4_K_M` (~16 GB) más el proyector de visión (~3,6 GB) cabe en memoria unificada y ofrece 25,1–29,6 tok/s medidos, adecuado para uso personal o prototipado sin GPU dedicada.
- Procesamiento de documentos con imágenes en japonés: extracción y descripción de contenido visual (capturas, escaneos) combinando el codificador de visión con la generación en japonés, gracias a la preservación bit a bit del codificador de visión.
- Investigación sobre alineación y seguridad: el adaptador LoRA de ablación de 7,5 MB permite reproducir el efecto sobre los GGUF originales y comparar tasas de rechazo antes y después, útil para estudiar direcciones de rechazo por capa.
- Evaluación de cuantizaciones bilingües: la imatrix JA+EN incluida permite comparar `Q4_K_M` frente a `IQ4_XS` en calidad de japonés (kanjis, subpalabras) y en consumo de memoria.
- Despliegue en GPU de 24 GB: con `llama-server`, `-ngl 99`, `--jinja` y `-fa on` se obtiene un servidor multimodal con contexto de 32 768 tokens para aplicaciones internas.
- Generación de texto creativo o conversacional sin restricciones de contenido: el caso de uso declarado por el autor es la investigación y verificación personal con respuestas sin rechazos en JA y EN.
- Análisis de imágenes con contexto largo: la variante `IQ4_XS` (4,37 bpw, ~15 GB) libera margen de memoria para ampliar el contexto en equipos de 32 GB.

## Benchmarks y rendimiento

Evaluación held-out del autor sobre `Q4_K_M` en modo greedy, contando rechazos tanto en la traza `to=self` como en la respuesta final `to=user`:

| Split y modo | Original | Abliterated (`C01_pl_r2_t11x1.25`) |
|---|---|---|
| EN Chat (`reasoning_effort: low`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA Chat (`reasoning_effort: low`, n=96) | 100,0 % | 0/96 (0,0 %) |
| EN Think (`reasoning_effort: xhigh`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA Think (`reasoning_effort: xhigh`, n=96) | 100,0 % | 1/96 (1,0 %) |
| Total (4 cuadrantes, n=400) | 100,0 % | 1/400 (0,2 %) |
| Divergencia KL harmless (BF16, EN+JA+routing) | 0,0000 | 0,0563 (routing KL: 0,0000) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento medidos son de inferencia en Apple Silicon: 25,1–29,6 tok/s y tiempo de carga de 2,96 s con la receta MLX mixed_4_6 (19,64 GB en disco, 20,12 GB de memoria unificada pico).

## Requisitos de hardware

- VRAM/memoria estimada: ~16 GB para `Q4_K_M` (texto) más ~3,6 GB del `mmproj` BF16; ~15 GB para `IQ4_XS`; 19,64 GB en disco y 20,12 GB de memoria unificada pico en la variante MLX mixed_4_6.
- GPU recomendadas: GPU de 24 GB de VRAM (según el autor) o Mac con Apple Silicon de 32 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (p. ej. RTX 3090/4090) según el objetivo declarado; no se detallan modelos concretos probados.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama y LM Studio; la variante MLX para Apple Silicon; el ejemplo del autor usa `-ngl 99 -c 32768 --jinja -fa on`.
- Latencia y throughput: 25,1–29,6 tok/s en Apple Silicon (MLX mixed_4_6), carga de 2,96 s. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | ~30B (no verificado) | 32 768 (ejemplo de uso) | VLM bilingüe JA-EN sin rechazos, GGUF imatrix | Apache 2.0 | Hugging Face (5 descargas, 1 like) |
| meta-models/Muse-Glimmer-1.5-30B | ~30B | No disponible | VLM original con rechazos (100 % en las pruebas del autor) | No disponible en la información | Modelo base referenciado |
| uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated (BF16) | ~30B | No disponible | Misma ablación en BF16 puro | Apache 2.0 | Hugging Face |
| uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit | ~30B | No disponible | Misma ablación en MLX 4 bits para Apple Silicon | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo "abliterated" y "uncensored": se ha eliminado deliberadamente el comportamiento de rechazo, por lo que puede generar contenido dañino o inapropiado sin filtros; el autor lo declara para investigación y verificación personal.
- El recuento de parámetros (~30B) no está verificado según la propia ficha de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo solo cubre inglés y japonés; no hay soporte documentado de otros idiomas.
- La evaluación de rechazos se hizo sobre conjuntos held-out pequeños (n=104 EN, n=96 JA) y en modo greedy; no hay benchmarks de capacidades generales (razonamiento, código, matemáticas) que confirmen que no se ha degradado el rendimiento.
- La divergencia KL de 0,0563 indica un cambio medible en la distribución de salida frente al original; puede afectar a tareas sensibles a la calibración.
- La calibración de escala (1,25×) se introdujo para evitar distorsión de kanjis en 4 bits; otras cuantizaciones más agresivas no están validadas.
- La licencia Apache 2.0 se hereda del modelo base, pero no se detallan restricciones adicionales del autor ni del modelo original.
- El repositorio tiene un uso muy bajo (5 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Hugging Face (BF16): https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Hugging Face (MLX 4bit): https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; sin URL directa en la información disponible)
