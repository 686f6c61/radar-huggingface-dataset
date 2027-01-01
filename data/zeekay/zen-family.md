# zeekay/zen-family

## Resumen

`zeekay/zen-family` es un fork de investigación personal de la familia canónica `zenlm/zen-family`, publicado por Zach Kelling (zeekay) bajo el sello "Zach Kelling Research Edition". El repositorio actúa como catálogo maestro que agrupa ocho generaciones de modelos open-weight de Hanzo AI y Zoo Labs Foundation, desde modelos densos pequeños (0,8B en Zen 6 Nano) hasta un modelo MoE híbrido de 56,82B parámetros totales y 3B activos (Zen 7 35B-A3B).

El modelo base declarado es `zenlm/zen-family` y la relación es de finetune, con licencia Apache 2.0. El interés técnico del catálogo está en la combinación de planes de servicio cuantizados específicos para cada plataforma: BF16 canónico, NVFP4 microscalado para NVIDIA Blackwell, MLX 4-bit/8-bit para Apple Silicon, GGUF universal y "True Ternary" `PTQ1_0` GGUF con formato `W_ij = d_g · t_ij` (`t_ij ∈ {-1, 0, +1}`, 1,75 bpw, tipo GGML 143).

La model card no proporciona datos concretos de arquitectura, contexto, idiomas ni benchmarks para el propio repositorio `zeekay/zen-family`; toda la información detallada corresponde a la línea `zenlm/*` de la que deriva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con codificador de visión en Zen 7 35B-A3B (256 expertos, 8 activos); el resto de la familia: no disponible |
| Parámetros totales | Zen 7 35B-A3B: 56,82B (20,50B de Per-Layer Embedding + 36,32B núcleo MoE y visión); otros miembros no disponibles |
| Parámetros activos | Zen 7 35B-A3B: 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, NVFP4 (`group_size=16`), MLX 4-bit/8-bit (`group_size=64`), GGUF `Q4_K_M`/`Q8_0`, GGUF True Ternary `PTQ1_0` (1,75 bpw, GGML type 143) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16/NVFP4), MLX (4-bit/8-bit/6-bit/3-bit), GGUF (`Q4_K_M`, `Q8_0`, `PTQ1_0`), LoRA (ternary loop, coder loop, cyber loop) |

## Arquitectura y entrenamiento

La line-up se organiza en cuatro niveles: Nano (modelos densos compactos para inferencia local en bajo consumo de memoria), Mini (tier de mínima memoria basado en True Ternary `PTQ1_0` GGUF), Zen (modelos fundacionales de propósito general) y especialistas (Coder, Cyber y modelos de modalidad). La generación Zen 7 (`zenlm/zen7-35b-a3b`) es la única con desglose de arquitectura publicado: MoE híbrida con 256 expertos de los que se activan 8 (3B activos), un módulo Per-Layer Embedding (PLE) con tabla n-gram de 20,48B parámetros y proyecciones/normas de 0,02B en `ple_layer_ids=[2]`, más un codificador de visión de aproximadamente 1,3B parámetros.

El formato de servicio True Ternary representa los pesos como `W_ij = d_g · t_ij` con `t_ij ∈ {-1, 0, +1}` a 1,75 bits por peso, con soporte nativo en el motor `hanzo-engine` sobre CUDA, Metal, ROCm, Vulkan y CPU. No se han publicado detalles sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de entrenamiento en la información disponible.

## Capacidades

- Generación de texto y razonamiento de propósito general en las generaciones Zen 1 a 8.
- Especialización en ingeniería de software en las variantes Coder (Zen 5 Coder GGUF, Zen 7 Coder NVFP4 y MLX 4-bit).
- Ciberseguridad defensiva en las variantes Cyber (Zen 7 Cyber NVFP4 y MLX 4-bit).
- Visión e imagen a través de la familia Zen Image, Zen Image Fast, Zen Image Edit y Zen Image SSD, además del codificador de visión de aproximadamente 1,3B parámetros en Zen 7.
- Diseño y generación de imagen con Zen Designer 235B-A22B en variantes Instruct y Thinking.
- Reconocimiento de voz con Zen ASR 0.6B y Zen ASR 1.7B.
- Adaptadores LoRA para "ternary loop" y "loop LoRA" en Zen 7, incluidas variantes Coder y Cyber.
- Evolución federada opcional sobre `zoo.network` en Zen 8 Genesis.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información publicada.
- Soporte multilingüe: no disponible en la información publicada.

## Casos de uso

- Inferencia local en dispositivos de Apple Silicon: las variantes MLX 4-bit y 8-bit de Zen 1 a Zen 7 están pensadas para memoria unificada Metal, lo que permite desplegar modelos de 7B a 35B-A3B en Mac sin GPU dedicada.
- Servicio en hardware NVIDIA Blackwell: el formato NVFP4 microscalado con `group_size=16` reduce el ancho de banda de memoria en tarjetas Blackwell, adecuado para servir Zen 7 27B o 35B-A3B en producción con menor huella que BF16.
- Asistencia de código en pipelines: las variantes Coder (Zen 5 Coder GGUF, Zen 7 Coder NVFP4 y MLX 4-bit) están orientadas a generación y revisión de código, con adaptadores LoRA específicos para flujos iterativos.
- Automatización defensiva de seguridad: las variantes Cyber de Zen 7 pueden utilizarse para análisis de alertas, triaje y tareas de respuesta defensiva en entornos donde el coste de cómputo por petición debe ser bajo (3B activos).
- Despliegue en entorno con restricciones de memoria extrema: el tier Mini con True Ternary `PTQ1_0` a 1,75 bpw permite ejecutar modelos de 2B a 35B-A3B en hardware donde Q4_K_M no cabe, incluidas CPU sin acelerador.
- Atención al cliente y agentes conversacionales: los modelos fundacionales Zen 3 (8B) y Zen 6 Nano (0,8B a 9B) son candidatos para chat multi-turno en entornos de bajo presupuesto de hardware; la longitud de contexto real no está publicada.
- Procesamiento conjunto de texto e imagen: Zen 7 incorpora codificador de visión, y la familia Zen Image cubre generación y edición de imágenes para flujos de diseño.
- Transcripción de voz: Zen ASR 0.6B y 1.7B permiten transcribir audio en local con modelos de tamaño reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de `zeekay/zen-family` no incluye tablas de MMLU, HumanEval, GSM8K, MT-Bench ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM para Zen 7 35B-A3B: la versión BF16 ocupa 113,65 GB de pesos, lo que requiere al menos dos GPU de 80 GB en tensor paralelo o una GPU de mayor capacidad.
- VRAM para Zen 7 35B-A3B en NVFP4: no disponible el tamaño exacto publicado; el formato FP4 microscalado reduce aproximadamente a una cuarta parte del tamaño BF16, en torno a 28 GB de pesos, estimación orientativa no confirmada por el autor.
- VRAM para Zen 7 35B-A3B `PTQ1_0` True Ternary (1,75 bpw): aproximadamente 12,4 GB de pesos para el total de 56,82B parámetros, estimación derivada del bit-width publicado.
- Modelos Nano de Zen 6 (0,8B, 2B, 4B, 9B) en MLX 4-bit/8-bit: cabe en Apple Silicon con memoria unificada de 8-24 GB.
- Modelos densos de Zen 1-3 (7B y 8B) en MLX 4-bit/8-bit: cabe en Mac de 16 GB y en GPU de consumo como RTX 4080/4090.
- Zen 4 80B-A3B en MLX 4-bit: orientado a Apple Silicon de memoria unificada amplia (Mac Studio de 64 GB o más como referencia).
- GPU recomendadas según plataforma: NVIDIA Blackwell para NVFP4; A100/H100 para BF16 de modelos grandes; Apple Silicon para MLX; RTX 4090/4080 y CPU para GGUF.
- Motores de despliegue mencionados: cuantizaciones GGUF para llama.cpp y compatibles (CUDA, Metal, ROCm, Vulkan, CPU); `hanzo-engine` nativo para True Ternary `PTQ1_0`; MLX para Apple Silicon. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zeekay/zen-family` (este repo) | No disponible (catálogo maestro) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| `zenlm/zen7-35b-a3b` | 56,82B | 3B | No disponible | Apache 2.0 | BF16, NVFP4, MLX 4/6/8/3-bit, GGUF, `PTQ1_0` |
| `zenlm/zen6` | 27B | No disponible (denso) | No disponible | Apache 2.0 | NVFP4, MLX |
| `zenlm/zen4` | 80B-A3B | A3B | No disponible | Apache 2.0 | MLX 4-bit |
| Alternativas externas comparables | No disponible en la información proporcionada | - | - | - | - |

La información disponible no incluye modelos de terceros comparables ni datos de rendimiento que permitan comparar de forma objetiva.

## Limitaciones y advertencias

- Es un fork personal de investigación ("Zach Kelling Research Edition"): el mantenimiento, la documentación y el soporte pueden diferir respecto al repositorio canónico `zenlm/zen-family`.
- El repositorio declara 0 descargas y 0 likes en el momento de creación de la ficha: no hay evidencia pública de uso industrial.
- No se han publicado número de tokens de entrenamiento, composición del dataset ni metodología de alineación (RLHF/DPO): no es posible evaluar sesgos de entrenamiento ni procedencia de los datos.
- No hay datos publicados de benchmarks, por lo que las afirmaciones de capacidad no están verificadas cuantitativamente.
- No se especifica longitud de contexto ni idiomas soportados, lo que impide garantizar el comportamiento en tareas de contexto largo o en idiomas distintos del inglés.
- La model card está truncada en la información proporcionada (la familia de voz y audio se corta en Zen ASR 1.7B), por lo que puede existir contenido adicional no evaluado.
- El formato True Ternary `PTQ1_0` requiere el motor `hanzo-engine` para su ruta nativa; fuera de ese motor la compatibilidad con GGUF estándar no está confirmada por la documentación.
- Aunque la licencia es Apache 2.0, los pesos de los modelos especialistas individuales del catálogo pueden tener condiciones propias no verificadas en esta ficha.
- Riesgo de alucinación: no cuantificado; sin benchmarks ni evaluaciones de seguridad publicadas no se puede acotar el riesgo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen-family
- Repositorio canónico base: https://huggingface.co/zenlm/zen-family
- Colecciones ZenLM: https://huggingface.co/zenlm/collections
- Zen 7 35B-A3B (BF16): https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 35B-A3B NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen 7 35B-A3B MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 7 35B-A3B GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 Mini 35B-A3B `PTQ1_0` GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Zen 7 Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Zen 7 Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Zen 7 Ternary Loop LoRA: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora
- Zen 8 Genesis BF16: https://huggingface.co/zenlm/zen8
- Zen 8 Genesis MLX 4-bit: https://huggingface.co/zenlm/zen8-mlx-4bit
- Zen ASR 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Zen Image: https://huggingface.co/zenlm/zen-image
- Zen Designer 235B-A22B Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Zen Designer 235B-A22B Thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Web ZenLM: https://zenlm.io
- Catálogo ZenLM: https://zenlm.io/models
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Papers Hanzo AI: https://papers.hanzo.ai
- Blog de Zach Kelling: https://blog.zeekay.io
- Web de Zach Kelling: https://zeekay.io
