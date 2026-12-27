# wclin/denspark_opencode

## Resumen
Denspark_opencode es una variante "drop-in" de DenSpark2 publicada por el usuario wclin en Hugging Face. Se trata de un GGUF cuantizado en Q4_K_M (base unsloth/Qwen4-35B-A3B-GGUF) al que se han aplicado cuatro LoRA en un proceso de "bake" en un único archivo: corrección de chino tradicional (LPFchan v3.2), refuerzo de tool calling para agentes de código (Pi-Agent v4), corrección de fugas de idioma (Langleak v1.0) y un adaptador de salida estilo OpenCode (harness-hub) que sustituye al adaptador Pi de DenSpark2.

El modelo base, Qwen4-35B-A3B, es un transformer MoE con 35B parámetros totales y 3B activos, con contexto declarado de 1.048.576 tokens, arquitectura híbrida Gated-DeltaNet más atención completa cada 4 capas, 256 expertos (8 activos) más experto compartido y soporte multimodal nativo (texto e imagen) mediante el archivo auxiliar `mmproj-F16.gguf`.

Es relevante para desarrolladores que despliegan agentes de codificación en local con llama.cpp y necesitan buen rendimiento en chino tradicional, tool calling fiable y una ventana de contexto muy amplia en un solo fichero GGUF de aproximadamente 32,8 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (`qwen4exp`): 41 bloques, 256 expertos (8 activos) + experto compartido, Gated-DeltaNet + atención completa cada 4 capas, sparse indexer (top_k=2048), Hyper-Connection, MTP draft head de 1 capa |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | ~3 B (según el sufijo A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Q4_K (GGUF `file_type=15`), imatrix de Unsloth |
| Idiomas soportados | No disponible oficialmente; el model card menciona chino tradicional optimizado (LPFchan) y corrección de fugas de idioma (Langleak) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un único `Denspark_opencode.gguf` de 35.184.586.816 bytes) + `mmproj-F16.gguf` de 899.283.200 bytes |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Qwen4-35B-A3B: un MoE con 41 bloques y 256 expertos por bloque (8 activos por token) más un experto compartido. Combina capas Gated-DeltaNet (atención lineal/SSM) con capas de atención completa cada 4 capas, un sparse indexer con top_k=2048 y Hyper-Connection. Incluye una MTP (multi-token prediction) draft head de 1 capa, habitual para decodificación especulativa en este tipo de modelos. El chat template Jinja va incrustado en el GGUF (~11,6 KB) y se aplica automáticamente con `llama.cpp --jinja`.

El proceso de "bake" aplicado por wclin combina cuatro LoRA sobre el GGUF `UD-Q4_K_M` de Unsloth (912 tensores en el fichero final). Los tres primeros adaptadores (LPFchan v3.2, Pi-Agent v4 y Langleak v1.0) son idénticos a los de DenSpark2; el cuarto, `opencode-adapted` de harness-hub, actúa sobre 40 capas de atención (layers 3/7/11/15/19/23/27/31/35/39 × q/k/v/o) y es mutuamente excluyente con el adaptador Pi. No se aportan datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades
- Generación de texto en modo conversacional y razonamiento con etiquetas think (se reporta un 100 % de retención de comportamiento thinking, 10/10 casos).
- Tool calling / function calling reforzado mediante el adaptador Pi-Agent v4.
- Integración con harnesses de agentes de código: opencode-adapted (variante de este repo) y pi-adapted (DenSpark2).
- Soporte multimodal nativo texto + imagen (y video según el model card del base) cargando `mmproj-F16.gguf`; la validación automática de esta capacidad no está incluida en el repo.
- Chino tradicional optimizado y mitigación de mezcla chino simplificado/tradicional (LPFchan + Langleak).
- Ventana de contexto muy grande (1.048.576 tokens declarados) apta para repositorios y documentos extensos.
- Decodificación asistida por MTP draft head (1 capa) presente en la arquitectura.
- Sampling recomendado por Qwen4: temperature 1.0, top_k 20, top_p 0.95, presence_penalty 0.0; se advierte contra greedy y contra presence_penalty alto.

## Casos de uso
- Asistente de código en editor con integración OpenCode: el modelo está específicamente ajustado para el formato de salida de este harness, así que encaja directamente como backend local sin reentrenamiento.
- Agente autónomo de refactorización de repositorios: la ventana de ~1 M de tokens permite pasar ficheros completos y varios módulos en una sola llamada, reduciendo troceado y perdiendo menos contexto entre pasos.
- Pipeline de CI/CD con tool calling fiable: las LoRA Pi-Agent v4 refuerzan la generación de llamadas a herramientas, útil para orquestar linters, ejecución de tests y aplicación de parches desde el modelo.
- Atención al cliente en chino tradicional: las LoRA LPFchan y Langleak están pensadas para evitar mezcla simplificado/tradicional, lo que es directamente aplicable a mercados de Taiwán y Hong Kong.
- Análisis de capturas y diagramas técnicos: con `mmproj-F16.gguf` se puede alimentar el modelo con imágenes (por ejemplo, diagramas de arquitectura o trazas de error) y solicitar descripción o razonamiento encima.
- Generación de documentación técnica multi-idioma: el modelo puede producir explicaciones y comentarios de código en chino tradicional y otros idiomas, con el sampler recomendado para evitar deriva lingüística.
- Asistente legal o de soporte con documentos largos: la ventana de 1 M tokens permite consultar manuales o contratos completos en una sola sesión sin RAG obligatorio.
- Evaluación de endpoints compatibles: el tag `endpoints_compatible` indica que el fichero está preparado para servirse como endpoint de chat estándar (formato OpenAI-like vía llama-server).

## Benchmarks y rendimiento
El autor referencia el benchmark de DenSpark2, en el que se reporta:
- Retención de comportamiento thinking: 100 % (10/10 casos con etiquetas think disparadas).
- Corrección de chino tradicional (LPFchan): coincidencia byte-a-byte en las capas afectadas.
- Tool calling (opencode-adapted): comportamiento esperado similar a pi-adapted al operar sobre las mismas 40 capas de atención, con posibles diferencias de estilo.

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible para este modelo ni para su base en este repo.

## Requisitos de hardware
- VRAM estimada para inferencia en Q4_K: ~33 GiB solo para los pesos del modelo, más overhead de contexto KV y memoria del servidor; con 1 M de tokens de contexto realista el consumo de KV puede ser muy significativo, así que para contextos largos conviene prever bastante margen.
- VRAM con multimodal: añadir ~858 MiB del `mmproj-F16.gguf`.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en GPU de consumo, RTX 5090 (32 GB) queda muy justo y no es viable sin offload; dos RTX 4090 24 GB con `--split-mode row`/pipeline pueden servir con contexto moderado.
- No cabe en una consumer GPU típica de 24 GB con contexto razonable; opciones prácticas son CPU + RAM (esperar ~40 GB de RAM con mmap) o múltiples GPUs.
- Opciones de despliegue: `llama.cpp` (recomendado por el autor), `llama-server` con `--jinja` y `--mmproj`, `oMLX`/`Splash` en Apple Silicon (el autor indica que requiere descargar modelos residentes para liberar Metal), y servidores GGUF compatibles con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Denspark_opencode | MoE 56,4 B totales / ~3 B activos | 1.048.576 | Apache-2.0 | Variante con adaptador OpenCode |
| DenSpark2 | MoE 56,4 B totales / ~3 B activos | 1.048.576 | Apache-2.0 | Variante con adaptador Pi-Adapted; benchmark completo publicado |
| Qwen4-35B-A3B (unsloth GGUF base) | MoE 35 B / ~3 B activos | 1.048.576 | Apache-2.0 | Base sin LoRA; referencia de partida |
| harness-hub Qwen4-35B-A3B-opencode-adapted-GGUF | Mismo base | Igual que base | Apache-2.0 | Solo el adaptador OpenCode, sin las otras tres LoRA |

Diferencias clave: Denspark_opencode hereda las mejoras multilingües y de tool calling de DenSpark2, pero cambia el estilo de salida al de OpenCode. La ventana de contexto y la cuantización son idénticas entre DenSpark2 y esta variante.

## Limitaciones y advertencias
- El adaptador OpenCode y el Pi-Adapted operan sobre los mismos tensores (40 capas de atención), por lo que son mutuamente excluyentes; no se pueden apilar como mejora incremental.
- La validación de la capacidad multimodal no está cubierta por las pruebas automatizadas del autor; conviene verificarla en cada caso de uso.
- Los samplers recomendados son restrictivos: greedy y presence_penalty altos inducen mezcla de idiomas según el model card, lo que hay que tener en cuenta en pipelines deterministas.
- El tag `traditional-chinese` sugiere que el ajuste idiomático se centra en chino tradicional; no se especifica el nivel de rendimiento en otros idiomas ni se listan oficialmente.
- Existen riesgos de alucinación habituales en modelos MoE de ~3 B activos aplicados a tareas largas; conviene verificar hechos y ejecuciones de herramientas.
- Licencia Apache-2.0 en el modelo y en las cinco partes del componente según el autor, lo que permite uso comercial; aun así, la autoría última de cada LoRA conviene revisarla antes de redistribuir.
- El fichero GGUF pesa ~32,8 GiB y requiere hardware de gama alta o despliegue en CPU con RAM abundante; no es adecuado para un portátil de consumo sin condiciones.
- No se han publicado benchmarks estandarizados propios de esta variante; las métricas disponibles provienen de DenSpark2.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/wclin/denspark_opencode
- Modelo antecesor DenSpark2: https://huggingface.co/wclin/DenSpark2
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA Langleak: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA OpenCode: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-GGUF
