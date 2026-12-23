# OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M

## Resumen
OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M es una cuantización JANG de 6 bits del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por OsaurusAI para su ejecución en Apple Silicon mediante el runtime Osaurus (vmlx-swift). El paquete incluye los pesos cuantizados del modelo principal y un drafter de decodificación especulativa DFlash-2 pre-cuantizado en `q4/g64`, todo en formato MLX/safetensors y con licencia Apache 2.0.

El modelo base es un vision-language de 29,78B parámetros en BF16 con arquitectura híbrida de atención (39 capas de ventana deslizante de 2048 tokens con RoPE 500000 y 13 capas globales NoPE), contexto máximo de 1.048.576 posiciones, soporte nativo de tool calling ATEM, niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`) y entrada de texto, imagen y vídeo. La cuantización JANG_6M reduce el peso a 25,98 GB (6,98 bits por peso) con una fidelidad declarada de KL medio 0,0021 y 98,83 % de acuerdo top-1 frente al BF16 de referencia.

Es relevante porque permite ejecutar un modelo multimodal de ~30B en equipos Apple Silicon con memoria unificada, manteniendo una fidelidad muy alta respecto al original y con decodificación especulativa integrada para reducir latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) híbrido: 52 capas, 39 de ventana deslizante 2048 con RoPE 500000 y 13 globales NoPE (capas 3, 7, ..., 51) |
| Parametros totales | 29,78B en BF16 (modelo base); el paquete cuantizado ocupa 25,98 GB (6,98 bits/peso) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 posiciones (`max_position_embeddings`) |
| Tipos de cuantizacion | JANG_6M: atención, embeddings y `lm_head` en 8 bits affine `g64`; 52×3 proyecciones MLP y 303 lineales del vision tower en 6 bits affine `g64` con GPTQ full-Hessian; patch embedding, tabla de posiciones, normas y sesgos en BF16 sin pérdida. Drafter DFlash-2 en `q4/g64` |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards alineados a 4 KiB + directorio `dflash2/` |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura transformer multimodal con atención híbrida: la mayoría de capas usan ventana deslizante de 2048 tokens con RoPE de base 500000, mientras que 13 capas globales emplean atención sin codificación posicional (NoPE) para capturar dependencias de largo alcance. El modelo acepta texto, imágenes y vídeo (`use_ij_pos_encoding: true`, `video_compression_ratio: 4`) y dispone de un tower de visión con 303 proyecciones lineales más un `vision_projection`.

La cuantización JANG_6M aplica GPTQ con Hessian completa acumulada en FP64 sobre aproximadamente 1,08M tokens de calibración que cubren los cuatro niveles de `reasoning_effort`, 32 lenguajes de programación, tool calling ATEM, flujos de terminal, diseño UI/frontend, capturas reales de interfaz web, OCR de gráficos y código, clips de vídeo de 8 fotogramas y secuencias de contexto largo (>2048 tokens). Cada matriz cuantizada selecciona la mejor opción entre GPTQ y RTN. El paquete incluye además un drafter DFlash-2 (`block_size: 16`, tap layers `[1, 13, 25, 37, 49]`) para decodificación especulativa.

No se dispone de información sobre el número total de tokens de entrenamiento del modelo base, la composición del dataset original ni si se aplicó RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento con niveles configurables de esfuerzo (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`), con etiquetas think para el razonamiento interno y respuesta visible separada.
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`), incluyendo OCR, interpretación de UI y capturas de pantalla.
- Generación de código en múltiples lenguajes (la calibración cubre 32 lenguajes).
- Tool calling nativo mediante la gramática ATEM.
- Soporte de agentes y razonamiento multi-paso (dominio `agentic_atem` presente en la evaluación).
- Capacidades multilingües (etiqueta `multilingual`; la evaluación de fidelidad incluye un dominio `multilingual`).
- Decodificación especulativa integrada mediante DFlash-2.
- Contexto largo de hasta 1.048.576 tokens.

## Casos de uso
- Asistente de programación en local: el modelo puede generar y revisar código en 32 lenguajes con tool calling ATEM, integrándose en flujos de edición asistida sobre Apple Silicon sin depender de la nube.
- Agentes autónomos de terminal: el dominio `terminal` de la calibración y el soporte de tool calling permiten construir agentes que ejecutan comandos y razonan sobre su salida en varios pasos.
- Análisis de capturas de interfaz y OCR: el tower de visión en 6 bits permite extraer texto, gráficos y tablas de capturas web y documentos, útil en pipelines de accesibilidad o auditoría de UI.
- Atención al cliente multimodal: con 1M de tokens de contexto, el modelo puede mantener conversaciones largas con historial extenso e imágenes adjuntas de clientes.
- Procesamiento de vídeo corto: la entrada de vídeo con compresión 4 permite analizar clips de 8 fotogramas para tareas de descripción o verificación visual.
- Razonamiento de contexto largo: el modelo puede resumir o responder preguntas sobre documentos extensos (>2048 tokens) aprovechando las 13 capas globales NoPE.
- Despliegue en estación de trabajo Apple Silicon: al ocupar 25,98 GB más 1,71 GB de drafter, cabe en equipos con 32 GB o más de memoria unificada, habilitando inferencia privada sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente al BF16 de referencia sobre 28.408 tokens held-out:

| Metrica | Valor |
|---|---|
| KL medio | 0,0021 |
| KL mediana | 0,0000 |
| KL p95 | 0,0085 |
| Acuerdo top-1 | 98,83 % |
| ΔNLL medio | +0,0011 |
| Coseno mínimo en tap layers DFlash-2 | 0,9982 |

Desglose por dominio (KL medio / top-1):

| Dominio | Tokens | KL medio | Top-1 |
|---|---:|---:|---:|
| `agentic_atem` | 1381 | 0,0004 | 99,57 % |
| `coding` | 7454 | 0,0013 | 98,81 % |
| `design_ui` | 1792 | 0,0022 | 98,72 % |
| `longctx_gt2048` | 474 | 0,0014 | 98,95 % |
| `multilingual` | 1792 | 0,0032 | 97,49 % |
| `reasoning` | 8064 | 0,0007 | 99,42 % |
| `terminal` | 2151 | 0,0021 | 98,79 % |
| `vl_design_ocr` | 2304 | 0,0043 | 98,87 % |
| `vl_gui_design` | 2996 | 0,0058 | 97,86 % |

Comparativa entre bundles JANG del mismo modelo base:

| Bundle | Tamano shards | bpw | KL medio | Top-1 | ΔNLL |
|---|---:|---:|---:|---:|---:|
| JANG_6M | 25,98 GB | 6,98 | 0,0021 | 98,83 % | +0,0011 |
| JANG_4M | 20,80 GB | 5,59 | 0,0107 | 96,87 % | +0,0088 |
| JANGH2 | 14,32 GB | 3,85 | 0,1626 | 88,13 % | +0,1613 |

## Requisitos de hardware
- VRAM/memoria unificada estimada: 25,98 GB de pesos más 1,71 GB de drafter, con un total de descarga de 27,69 GB; se recomienda al menos 32 GB de memoria unificada para dejar margen a la caché KV y al contexto.
- GPU recomendadas: exclusivamente Apple Silicon (etiqueta `apple-silicon`, librería `mlx`); no está diseñado para CUDA ni GPU dedicadas.
- Cabe en equipos Apple Silicon con 32 GB o más de memoria unificada (M-series Pro/Max/Ultra); en configuraciones de 24 GB no cabe con holgura.
- Opciones de despliegue: runtime Osaurus 1.0.24 o superior (`model_version: 2`) sobre `vmlx-swift`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa DFlash-2 está incluida para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M | 29,78B (6,98 bpw) | 1.048.576 | Apache 2.0 | MLX / Apple Silicon (Osaurus) |
| OsaurusAI/Muse-Glimmer-1.5-30B-JANG_4M | 29,78B (5,59 bpw) | 1.048.576 | Apache 2.0 | MLX / Apple Silicon (Osaurus) |
| OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2 | 29,78B (3,85 bpw) | 1.048.576 | Apache 2.0 | MLX / Apple Silicon (Osaurus) |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 29,78B | 1.048.576 | Apache 2.0 | Pesos BF16 originales |

No se dispone de información sobre modelos de otros autores comparables en la información proporcionada.

## Limitaciones y advertencias
- Solo es ejecutable en Apple Silicon mediante MLX y el runtime Osaurus 1.0.24 o superior; no hay soporte declarado para CUDA, vLLM, llama.cpp ni Ollama.
- El tamaño de 27,69 GB de descarga impide su uso en equipos con menos de 32 GB de memoria unificada.
- La cuantización introduce una pérdida pequeña pero medible: KL medio 0,0021 y top-1 de 98,83 %; el dominio `vl_gui_design` presenta el mayor KL (0,0058) y el `multilingual` el menor top-1 (97,49 %).
- Los idiomas declarados son inglés y multilingüe sin lista explícita; el rendimiento fuera del inglés no está cuantificado por idioma.
- El modelo base no publica datos de entrenamiento, sesgos conocidos ni evaluación de alucinación en la información disponible.
- El drafter DFlash-2 debe cargarse desde `dflash2/` con las capas lineales en `q4/g64`; mezclar configuraciones puede degradar la decodificación especulativa.
- Las normas RMSNorm se guardan sin desplazar en BF16 y el runtime aplica `+1` al cargar; un cargador que no respete esta convención producirá resultados incorrectos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`.

## Enlaces
- Hugging Face: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Bundle JANG_4M: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANG_4M
- Bundle JANGH2: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2
- Runtime Osaurus: https://osaurus.ai
