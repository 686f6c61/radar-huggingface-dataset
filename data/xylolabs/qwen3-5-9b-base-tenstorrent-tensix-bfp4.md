# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 es una redistribución cuantizada del modelo base Qwen3.5-9B-Base de Alibaba Qwen, empaquetada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El repositorio no contiene pesos estándar de PyTorch, sino formatos propietarios de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) organizados en carpetas `bfp4-packed/` y `bfp8-packed/`, junto con el resto de tensores en BF16/FP32. El objetivo es doble: reducir el peso del modelo a 9,377 GB (BFP4) o 12,833 GB (BFP8) y permitir la inferencia nativa mediante el runtime `tensix-runner` y kernels `tt-metal`/`ttnn`.

El modelo base pertenece a la familia Qwen3.5, que combina una arquitectura híbrida de Gated Delta Networks (atención lineal recurrente) con Mixture-of-Experts disperso y una fusión temprana multimodal visión-lenguaje. Está pensado para fine-tuning, experimentos de aprendizaje en contexto y desarrollo de investigación más que para interacción directa, aunque incluye tokens de control (`<|im_start|>`, `<|im_end|>`) para facilitar PEFT y LoRA con la plantilla de chat oficial.

Su relevancia actual radica en la combinación de tres factores: es una de las primeras cuantizaciones de bloque de 4 bits publicadas para hardware Tenstorrent, mantiene una pérdida KL de 0,02453 en BFP4 frente a 0,00064 en BFP8 (medida sobre 8.188 posiciones de texto en inglés y coreano), y ofrece benchmarks de decodificación por chip en Blackhole p300c con throughput de hasta 131,32 tokens/s en configuración de 4 chips y 1,789 J/token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated Delta Networks + Mixture-of-Experts disperso, fusión temprana visión-lenguaje |
| Parametros totales | 9B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (atención, MLP y DeltaNet salvo `a`/`b`), `bfloat8_b` (DeltaNet `a`/`b` en paquete BFP4), BF16/FP32 para el resto |
| Idiomas soportados | 201 idiomas y dialectos (según Qwen3.5); modelos evaluados en inglés y coreano |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors empaquetados en `bfp4-packed/` y `bfp8-packed/` para `tensix-runner`; descompactables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El paquete BFP4 aplica cuantización de bloque en coma flotante `bfloat4_b` a las capas de atención, MLP y DeltaNet (con excepción de las proyecciones `a`/`b` de DeltaNet, que mantienen `bfloat8_b`). El paquete BFP8 aplica `bfloat8_b` a atención, DeltaNet y MLP. En ambos casos el resto de tensores (normalizaciones, embeddings, cabezales) permanece en BF16 o FP32. Esta mezcla de precisión limita la degradación en los puntos sensibles y reduce el tamaño del repositorio a 16,7 GB.

El modelo base Qwen3.5 incorpora Gated Delta Networks, una variante de atención lineal recurrente que reduce el coste de atención para secuencias largas, combinada con un Mixture-of-Experts disperso que activa solo una parte de los expertos por token. El entrenamiento del modelo base incluye fusión temprana multimodal de tokens, aprendizaje por refuerzo a escala de millones de agentes, y una cobertura lingüística ampliada a 201 idiomas. No se han publicado en la información disponible detalles sobre volumen de tokens, composición del dataset, uso de RLHF o DPO, ni hiperparámetros de entrenamiento.

## Capacidades

- Generación de texto y razonamiento general sobre el modelo base Qwen3.5.
- Comprensión multimodal de imagen y texto, según el pipeline `image-text-to-text` y la ejecución con `--image` en `tensix-runner` v0.4.0 o superior.
- Capacidades de código, matemáticas y agentes heredadas de Qwen3.5 (según los benchmarks reportados por Qwen, no reproducidos en la model card).
- Soporte de tokens de control `<|im_start|>` y `<|im_end|>` que habilitan LoRA/PEFT sin reentrenar embeddings.
- Ejecución en aceleradores Tenstorrent Blackhole y Wormhole mediante `tt-metal`, `ttnn` y `tt-forge`.
- Inferencia con decodificación greedy verificada (coincidencia 32/32 tokens con Transformers) en Blackhole p300c.
- Soporte de precisión mixta por capa (BFP4/BFP8/BF16/FP32) seleccionable mediante carpeta.
- Cobertura multilingüe amplia (201 idiomas según Qwen3.5; evaluación KL reportada solo en inglés y coreano).

## Casos de uso

- Despliegue en centros de datos con Tenstorrent Blackhole: cargar `bfp4-packed/` en un TT-QuietBox 2 (1 a 4 chips) para servir generación multimodal con un throughput de 56-131 tokens/s y consumo de 70,6-234,9 W según configuración.
- Experimentación con cuantización en coma flotante de bloque: comparar BFP4 (KL 0,02453) frente a BFP8 (KL 0,00064) sobre particiones de evaluación en inglés y coreano para medir el coste de precisión por bit.
- Fine-tuning y PEFT con LoRA: partir del paquete descompactado a BF16 y aprovechar los tokens de control ya entrenados para reducir el coste de adaptación, especialmente dado el vocabulario ampliado de Qwen3.5.
- Investigación en arquitecturas híbridas atención lineal + MoE: usar el modelo empaquetado para medir latencia y consumo energético de las Gated Delta Networks en silicio Tensix sin reimplementar kernels.
- Evaluación de inferencia multimodal imagen-texto en hardware de borde: ejecutar `tensix-runner run ... --image` sobre Blackhole para validar pipelines de visión-lenguaje en entornos con TDP de 180 W.
- Integración en pipelines de CI de hardware alternativo: usar `tensix-runner` con trazado (`--trace`) para validar PCC por capa (≥ 0,999993 en capas 0, 16 y 31) como prueba de regresión tras recompilar kernels.
- Prototipado de asistentes internos multilingües: aprovechar la cobertura de 201 idiomas del modelo base, validando con conjuntos propios en los idiomas objetivo dado que la verificación publicada solo cubre inglés y coreano.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole `p300c` (180 W TDP, frecuencias de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 15 al 18 de diciembre de 2026, TP2/TP4 con `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 | 0,02453 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 | 0,02453 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 | 0,02453 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 | 0,00064 |
| `bfp8-packed/` | 2 | 3.036,41 | 66,31 | 61,09 | 72,48 | 142,7 | 1,969 | 0,00064 |
| `bfp8-packed/` | 4 | 4.458,74 | 95,14 | 99,72 | 107,84 | 250,8 | 2,326 | 0,00064 |

La métrica KL citada cubre 8.188 posiciones de texto plano en inglés y coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización en la información disponible.

## Requisitos de hardware

- VRAM no aplica: este paquete está destinado a aceleradores Tenstorrent Tensix, no a GPU NVIDIA/AMD convencionales.
- Tamaño de los pesos empaquetados: 9,377 GB para `bfp4-packed/` y 12,833 GB para `bfp8-packed/` (el repositorio completo ocupa 16,7 GB).
- Hardware objetivo: Tenstorrent Blackhole (`p300c`, 180 W TDP). La model card menciona también Wormhole como línea soportada.
- Configuraciones validadas: 1, 2 y 4 chips en Blackhole con paralelismo tensorial (TP2 y TP4 mediante `FABRIC_1D_RING`).
- Consumo medido: 70,6 W (1 chip, BFP4) hasta 250,8 W (4 chips, BFP8); eficiencia de 1,108 a 2,326 J/token.
- Software requerido: `tensix-runner` v0.4.0 o superior, kernels `tensix-kernels` en la etiqueta `v0.4.0`, `ttnn 0.83.0`, y `tensix-bfp-gptq` para descompactar a BF16.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual; el modelo base Qwen3.5-9B-Base sí es compatible con Transformers, vLLM y SGLang.
- La primera ejecución compila los kernels, por lo que el arranque inicial es sustancialmente más lento que las ejecuciones posteriores.
- Latencia y throughput: consultar la tabla de benchmarks; pp512 entre 1.602 y 5.064 tokens/s y decodificación sostenida entre 45,62 y 131,32 tokens/s según carpeta y número de chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs BFP4 (este) | 9B (base) | no disponible | BFP4/BFP8/BF16 mixta | Apache 2.0 | Tenstorrent Blackhole/Wormhole |
| Xylolabs BFP8 | 9B (base) | no disponible | BFP8/BF16 mixta | Apache 2.0 | Tenstorrent Blackhole/Wormhole |
| Qwen/Qwen3.5-9B-Base | 9B (sin verificar) | no disponible | BF16 | Apache 2.0 | GPU NVIDIA/AMD, Transformers, vLLM, SGLang |

No hay datos públicos suficientes en esta información para comparar con cuantizaciones GGUF/INT4 de terceros del mismo modelo base ni con otros modelos de 9B en hardware Tenstorrent.

## Limitaciones y advertencias

- El modelo base es de preentrenamiento puro: la propia model card de Qwen3.5 advierte de que no está pensado para interacción directa, sino para fine-tuning e investigación.
- La métrica KL de evaluación solo se ha medido en 8.188 posiciones de text plano en inglés y coreano; no hay garantías para otros idiomas de los 201 declarados.
- Al ser una cuantización de 4 bits en coma flotante de bloque, existe degradación medible (KL 0,02453 frente a 0,00064 en BFP8); tareas sensibles a precisión como matemáticas o código deberían validarse antes de producción.
- La decodificación greedy solo se ha verificado con coincidencia 32/32 tokens frente a Transformers en Blackhole p300c; no hay verificación publicada en Wormhole ni con muestreo.
- Requiere kernels y runtime específicos; no funciona con ecosistemas estándar como vLLM, llama.cpp, Ollama o TGI en el formato empaquetado actual.
- La primera ejecución compila kernels y puede tardar bastante más que las siguientes.
- Es un proyecto comunitario independiente de Xylolabs, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los parámetros totales figuran como "sin verificar" en el recuento de parámetros de Hugging Face; el tamaño de pesos no debe inferirse de ese dato.
- El repositorio tiene 11 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación comunitaria.
- Uso comercial permitido bajo Apache 2.0, con cambios documentados en `NOTICE` respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4
- Modelo base Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md (ruta relativa en el repositorio): ./BENCHMARKS.md
