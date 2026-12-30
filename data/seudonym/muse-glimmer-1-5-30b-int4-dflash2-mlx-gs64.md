# seudonym/Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64

## Resumen

Este repositorio no contiene un modelo generativo completo, sino un *draft model* de decodificación especulativa (DFlash-2) para la familia Muse-Glimmer 1.5 de Meta Models. Seudonym lo publica como modelo auxiliar de 1,9 GB en formato MLX, con cuantización int4 (group_size=64) derivada de una rehabilitación QAT del checkpoint `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`. Se usa emparejado a un modelo objetivo de 30B (QAD-INT4 de 4 bits o oQ6e de 6 bits) para acelerar la decodificación en Apple Silicon: convierte unos 74-97 tok/s en decodificación sostenida (con el objetivo de 4 bits) frente a 26-28 tok/s sin DFlash, un factor de 2,51-5,51× según carga.

La relevancia es práctica: la decodificación especulativa permite aumentar el throughput en hardware de consumo (Mac con memoria unificada de 32 GB en adelante) manteniendo paridad exacta con la generación codiciosa del modelo objetivo, gracias a tasas de aceptación del 91-98% en código, JSON y razonamiento matemático. Requiere `oMLX 0.8.7+` o `mlx-vlm >= 0.8.1`, y siempre con `dflash_draft_quant_enabled: false` porque el drafter ya viene cuantizado en QAT y conserva 45 tensores en `bfloat16`.

No es un modelo utilizable de forma autónoma: no genera por sí solo respuestas coherentes sin el target y su pipeline está orientado a Apple Silicon, no a CUDA ni a servidores tradicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (transformer con proyecciones cuantizadas QAT int4 y convoluciones causales dinámicas `attention_conv`/`mlp_conv`), sobre familia Qwen3 (tag `qwen3`) |
| Parámetros totales | No disponible (el repositorio declara 1,9 GB en disco y el alcance del recuento de parámetros no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el config de DFlash-2 define `sliding_window=2048` |
| Tipos de cuantización | `uint4` QAT con `group_size=64` y escalas/bias en `bfloat16`; 45 tensores sin cuantizar en `bfloat16`; existe build experimental FP16 para M1/M2 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0, sujeta a la `USAGE_POLICY.md` de Meta upstream |
| Formato de pesos | MLX `safetensors` (biblioteca `mlx`), 153 tensores en total |

## Arquitectura y entrenamiento

El modelo es un *draft model* de especulación de decodificación: recibe el prefijo y propone bloques de tokens (`block_size=16`) que el modelo objetivo verifica en paralelo. Su configuración DFlash-2 incluye `mask_token_id=201818`, `target_layer_ids=[1, 13, 25, 37, 49]` (capas del target de las que toma estados ocultos) y `sliding_window=2048`.

La cuantización proviene de Meta: 36 proyecciones (una capa `fc` más 5 capas × 7 proyecciones q/k/v/o y gate/up/down) conservan los códigos `uint4` bit a bit de un checkpoint `fractional_q4 (gs=256)` producido con *quantization-aware training*. El autor los reempaqueta con `group_size=64` y convierte `scales` y `biases` a `bfloat16` (desviación de redondeo relativa media del ~0,5%). Los 45 tensores restantes —`candidate_selector` (`hidden_projection`, `predecessor_codebook`, `successor_codebook`), 20 tensores de convolución causal dinámica y 22 normas de capa/QK— se mantienen sin cuantizar.

No hay información sobre datos de entrenamiento del drafter ni sobre etapas de RLHF/DPO; solo consta que hereda la cuantización QAT del checkpoint upstream de Meta.

## Capacidades

- Decodificación especulativa de bloques (DFlash-2) sobre modelos Muse-Glimmer 1.5 de 30B en Apple Silicon.
- Aceleración de generación de código: 5,51× con paridad codiciosa exacta (146,4 tok/s frente a 26,6 tok/s en `is_valid_bst`).
- Aceleración en extracción de JSON estructurado: 5,03× con 97,6% de aceptación (143,0 tok/s frente a 28,4 tok/s).
- Aceleración en razonamiento matemático multietapa: 3,83× con 91,2% de aceptación (107,4 tok/s frente a 28,1 tok/s).
- Verificación adaptativa (`dflash_verify_mode: adaptive`) y dependencia de `sliding_window=2048` para el contexto efectivo del drafter.
- Compatibilidad con `mlx-vlm` y con `oMLX 0.8.7+`.
- No dispone de capacidades propias de generación autónoma, razón, visión, tool calling ni agentes: actúa como proponente de tokens de otro modelo.
- Variante FP16 experimental para Macs M1/M2 sin ALUs BF16 nativas (`seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16`), no medida por el autor.

## Casos de uso

- Aceleración de asistentes de código locales en Mac: emparejado con `QAD-INT4-MLX-4bit` en Mac de 32-36 GB, sube la generación de código de 26,6 a 146,4 tok/s en prompts cortos, lo que permite completar autocompletado y ediciones de archivos sin esperas perceptibles.
- Extracción de JSON estructurado en pipelines de datos: con 97,6% de aceptación y salida bit a bit idéntica al decodificado codicioso, sirve para procesar lotes de documentos exigiendo formato estricto sin revisar cada salida.
- Razonamiento matemático local en notebooks: mejora de 3,83× en cadenas de razonamiento multietapa manteniendo paridad exacta en modo `temperature=0.0`, útil para prototipos offline.
- Integración en entornos MLX/VLM: el drafter se registra como `dflash_draft_model` de un target y se oculta al usuario con `is_hidden: true`, aprovechándolo como acelerador transparente en aplicaciones existentes construidas sobre `mlx-vlm`.
- Despliegue en Mac de 48-128 GB con el target de 6 bits (`oQ6e`): 1,55× adicional y mejora de precisión en pruebas A/B (36 frente a 19, p=0,030), adecuado cuando se prioriza calidad sobre tokens por segundo.
- Investigación sobre decodificación especulativa en Apple Silicon: la combinación DFlash-2 con tasas de aceptación del 83,8% registradas en M1 Max (64 GB, `oMLX 0.8.9`) permite reproducir resultados en distintas generaciones de chip.
- Etiquetado y clasificación por lotes en local: si el target es de 4 bits y la máquina es de 32-36 GB, el uso residente combinado de 18,1 GiB deja margen para manejar cargas de texto largas en un solo Mac.

## Benchmarks y rendimiento

Datos publicados por el autor en M5 Max con `oMLX 0.8.7`, target `QAD-INT4`, `temp=0.0`, prompts cortos:

| Carga | DFlash OFF | DFlash ON | Tokens/ciclo | Aceptación | Speedup | Paridad codiciosa |
|---|---:|---:|---:|---:|---:|:---:|
| Programación Python (`is_valid_bst`) | 26,6 tok/s | 146,4 tok/s | 9,55 | 93,4% (169/181) | 5,51× | 100% exacta |
| Extracción JSON estructurada | 28,4 tok/s | 143,0 tok/s | 9,86 | 97,6% (122/125) | 5,03× | 100% exacta |
| Razonamiento matemático multietapa | 28,1 tok/s | 107,4 tok/s | 6,68 | 91,2% (208/228) | 3,83× | 100% exacta |

Rendimiento sostenido en ejecuciones de miles de tokens en M5 Max: 73,8-97,2 tok/s con `QAD-INT4` y 53,6-72,2 tok/s con `oQ6e`. En M1 Max (64 GB, `oMLX 0.8.9`) los registros de OpenCode reportan 83,8% de aceptación y 3,82 tok/ciclo. No se han publicado resultados de benchmarks en MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Uno de los dos targets emparejables debería estar presente forzosamente: el drafter no se ejecuta de forma autónoma.
- Mac mínimo recomendado: 32-36 GB de memoria unificada con el target `QAD-INT4` (uso residente combinado 18,1 GiB); Mac de 48-128 GB con el target `oQ6e` (27,3 GiB combinados).
- Apple Silicon obligatorio; no hay versión para CUDA, ROCm ni CPU x86.
- Con M3, M4 o M5 (BF16 nativo) se usa esta versión BF16; con M1/M2 el autor propone la variante FP16 experimental, sin datos medidos propios.
- Software: `oMLX 0.8.7+` o `mlx-vlm >= 0.8.1`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuración obligatoria: `"dflash_draft_quant_enabled": false`, `"dflash_block_size": 8` con `temperature: 1.0` y `top_p: 0.95`; `block_size: 16` solo ganó en modo codicioso sobre `oQ6e`.
- Latencia y throughput de referencia: 53,6-97,2 tok/s sostenidos según target y chip; picos de 143-146 tok/s en tareas cortas de código y JSON.

## Comparativa con modelos similares

| Modelo | Rol | Cuantización | Contexto / ventana | Rendimiento | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Este repo (QAT-INT4 DFlash2) | Drafter especulativo | int4 gs=64, BT16 en 45 tensores | ventana deslizante 2048 | Hasta 5,51× sobre el target | Apache-2.0 + política de uso Meta | Apple Silicon |
| `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16` | Variante experimental del mismo drafter | int4 con pesos/actividades FP16 | igual, 2048 | No medida | Apache-2.0 | Apple Silicon M1/M2 |
| `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` | Target de 4 bits | 4 bits | no disponible | 26-28 tok/s sin drafter | Apache-2.0 | Mac 32-36 GB |
| `seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit` | Target de 6 bits | 6 bits | no disponible | 54-71 tok/s con drafter | Apache-2.0 | Mac 48-128 GB |

No se dispone de datos de otros drafters DFlash-2 de la familia para comparar.

## Limitaciones y advertencias

- No es autónomo: debe emparejarse con un target concreto; el autor indica explícitamente que un modelo complementario y no un modelo independiente.
- No hay datos de entrenamiento, idiomas ni parámetros verificados; el recuento de parámetros de la tarjeta no está confirmado.
- La cuantización heredada puede introducir errores por escala de 0,5% de redondeo relativo medio, tolerable para el drafter pero no auditable bit a bit.
- Licencia Apache-2.0 condicionada a la `USAGE_POLICY.md` de Meta Models; revisar restricciones de uso comercial del modelo base upstream antes de producción.
- Requiere un ajuste específico (`dflash_draft_quant_enabled: false`); si se deja activado el usuario obtiene fallos de compatibilidad no documentados.
- Riesgo de degradación de aceptación con contexto mayor que la ventana deslizante de 2048 tokens en el drafter.
- Régimen de hardware muy limitado: sin soporte CUDA ni despliegues estándar (vLLM, TGI, llama.cpp), lo que impide su uso en servidores convencionales.
- No hay benchmarks académicos ni comparaciones públicas independientes publicadas en la información disponible.
- No se han documentado sesgos; al depender del target hereda los del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64
- Target QAD-INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Target oQ6e 6 bits: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Variante FP16: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16
- Modelo base upstream de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Colección Muse Glimmer 1.5 30B MLX DFlash-2: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Benchmarks Apple Silicon del autor: https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Verificación de integridad: `shasum -a 256 -c SHA256SUMS` en el repositorio
