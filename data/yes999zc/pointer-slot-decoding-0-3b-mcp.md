# yes999zc/pointer-slot-decoding-0.3b-mcp

## Resumen

`yes999zc/pointer-slot-decoding-0.3b-mcp` es un checkpoint funcional experimental de 0,3B parámetros publicado por el autor independiente yes999zc, que sirve como referencia de la técnica Pointer-Slot Decoding (PSD) orientada a enrutado de herramientas (tool calling) y decodificación restringida de argumentos en el contexto del protocolo MCP. No es un modelo entrenado desde cero: es un ajuste fino (fine-tune) del modelo base `taobao-mnn/MNN-Pocket-0.3B`, de la familia Qwen3 y concebido para inferencia en el borde (edge AI).

La propuesta de PSD consiste en combinar tres mecanismos ya existentes dentro de una única caché KV compartida: sondeo del estado oculto (hidden-state probing) para enrutar la herramienta, puntuación bilineal por punteros (pointer scoring) para seleccionar argumentos y decodificación guiada por gramática forzada por prefijo. El objetivo es reducir el coste de generación en llamadas a funciones estructuradas, evitando expandir el vocabulario y sin máscaras de atención personalizadas.

Es relevante ahora como artefacto reproducible y abierto (licencia Apache 2.0) que documenta con transparencia —incluido un postmortem de auditoría— tanto los aciertos como los fallos de una técnica de decodificación estructurada sobre un modelo muy pequeño. El propio autor advierte que no debe considerarse un resultado SOTA académico ni un router conversacional listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal 1D con self-attention estándar; sin máscaras 2D personalizadas y sin expansión de vocabulario; mecanismo PSD sobre caché KV compartida |
| Parametros totales | 302,831M únicos (0,303B) con pesos atados (embeddings compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El repo principal es cuantizado (tag `quantized`); existe un bundle Apple MLX 4-bit de 169 MiB publicado aparte |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); bundle MLX 4-bit en repositorio separado |
| Modelo base | taobao-mnn/MNN-Pocket-0.3B |
| Libreria / pipeline | transformers / text-generation |
| Tamano del repositorio | 0,6 GB |
| Compatibilidad de endpoints | `endpoints_compatible` |
| Fecha de creacion / actualizacion | 2026-12-20 / 2026-12-26 |

## Arquitectura y entrenamiento

El modelo hereda la columna vertebral de `MNN-Pocket-0.3B` (familia Qwen3, orientada a dispositivos de borde), con atención causal 1D estándar, sin máscaras de atención 2D personalizadas y sin ampliación del vocabulario. Sobre esa base se añade el esquema Pointer-Slot Decoding, que opera en una misma caché KV compartida con cuatro bloques funcionales y tres mecanismos: probing del estado oculto para el enrutado de herramientas, puntuación bilineal mediante punteros para la selección de argumentos y decodificación con gramática forzada por prefijo para imponer restricciones estructurales. El autor no reclama teoría matemática nueva ni un estado del arte académico.

El entrenamiento se realizó exclusivamente sobre **2.400 consultas sintéticas en inglés** con plantillas (argumentos planos, sin corpus conversacionales abiertos ni chino), repartidas en 2.400 de entrenamiento y 600 de test sobre 18 y 6 servidores. No se mencionan RLHF, DPO ni datos adicionales. El postmortem del autor documenta dos advertencias técnicas de entrenamiento conjunto: es obligatorio aplicar RMSNorm antes de la proyección y usar recorte de gradiente y tasas de aprendizaje desacoplados entre las cabezas de la etapa 1 y el LoRA del backbone; con estados ocultos sin normalizar y un `clip_grad_norm_(1.0)` compartido se observó un pico de `grad_norm=90,01` que dejaba sin gradiente útil al LoRA de la etapa 2.

## Capacidades

- Generación de texto en inglés con el pipeline estándar de transformers.
- Enrutado de herramientas (tool calling) mediante sondeo del estado oculto.
- Decodificación de argumentos restringida por catálogo (pointer-slot) y por gramática forzada por prefijo.
- Integración orientada a MCP (Model Context Protocol) y ejecución estructurada.
- Ausencia por diseño de alucinación fuera de catálogo: los punteros solo indexan el catálogo de herramientas suministrado (0,00% de alucinación out-of-catalog).
- Precisión binaria para tomar la decisión de enrutado: la métrica de cobertura de ejecución por defecto en datos fuera de distribución cae al 0,6% (AUROC 0,32–0,54) sobre BFCL v3 live (`n=2.190`), por lo que no generaliza a rutas no entrenadas.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutado de herramientas en asistentes de borde: el modelo selecciona la herramienta de un catálogo cerrado mediante punteros, lo que garantiza que la salida siempre referencia una entrada del catálogo y evita llamadas a funciones inexistentes. Adecuado en dispositivos con memoria limitada por su tamaño de 0,3B.
- Decodificación de argumentos con esquema fijo: al imponer gramática forzada por prefijo, sirve para rellenar parámetros planos (cadenas, identificadores, enumeraciones) en llamadas a funciones de un catálogo conocido, reduciendo errores de formato.
- Prototipado de agentes MCP: sirve como referencia reproducible para equipos que quieran estudiar el coste de tokens frente a técnicas de decodificación restringida en hardware de borde (los experimentos del autor en Apple M2 Ultra con 4-bit sitúan el punto de equilibrio en 5–6 tokens ahorrados).
- Validación de despliegue cuantizado: el checkpoint funciona como registro de regresión para comprobar que la cuantización mantiene la paridad de decisión frente al modelo en punto flotante.
- Investigación sobre tool calling en modelos sub-1B: al publicar el postmortem y el informe técnico, sirve para reproducir experimentos de entrenamiento conjunto LoRA + cabezas de enrutado en modelos pequeños.
- Verificación de políticas en cadenas de coincidencia de catálogos: su propiedad de nunca inventar herramientas permite integrarlo como capa de propuesta que un validador determinista compruebe antes de ejecutar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible que sean válidos como referencia académica. El autor incluye cifras `K=32` sobre el benchmark MCP sintético de 18 servidores/6 de test, pero advierte que una auditoría posterior detectó atajos ciegos de catálogo del 99,44%–100%; por tanto, esas cifras deben leerse exclusivamente como registro de consistencia del checkpoint y de paridad de cuantización, no como metodología comparable. Se indica además que las pruebas limpias sobre BFCL v4 usan datos oficiales de 8 subconjuntos con una partición propia disjunta de herramientas y no son comparables con el leaderboard oficial.

| Benchmark | Resultado | Nota |
|---|---|---|
| MCP sintético K=32 | 99,44%–100% (según el autor, con atajos de catálogo) | No válido como SOTA |
| BFCL v3 live (zero-shot, OOD, n=2.190) | Cobertura de ejecución 0,6%; AUROC 0,32–0,54 | Generalización prácticamente nula |
| BFCL v4 (clean-room, parcial propio) | Detallado en `tech_report_en.pdf` | No comparable con el leaderboard oficial |

## Requisitos de hardware

- VRAM estimada: el repositorio principal ocupa 0,6 GB; el bundle Apple MLX 4-bit pesa 169 MiB. Con pesos en FP16/BF16 el modelo de 302,8M parámetros rondaría 0,6 GB de pesos, más la caché KV (longitud no especificada).
- GPU recomendadas: inferencia en CPU o GPU de consumo es viable; para borde, Apple M2 Ultra con el bundle MLX 4-bit fue el hardware medido por el autor (equilibrio de banda en 5–6 tokens ahorrados). No se especifican recomendaciones para A100/H100 al no requerirlas un modelo de 0,3B.
- Cabe en GPU de consumidor: sí, en cualquier GPU con ≥1 GB de VRAM para pesos BF16, y en portátiles o móviles con 169 MiB en 4-bit.
- Opciones de despliegue: transformers (pipeline `text-generation`), soporte `endpoints_compatible`, bundle MLX para Apple Silicon y pesos cuantizados; llama.cpp, vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no publicados de forma general; el informe del autor incluye mediciones reales de bandwidth en Apple M2 Ultra para el balance de coste de PSD frente a decodificación estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| yes999zc/pointer-slot-decoding-0.3b-mcp | 302,8M | no disponible | Apache 2.0 | Prototipo de decodificación con punteros y gramática para MCP/tool calling |
| taobao-mnn/MNN-Pocket-0.3B | ~0,3B | no disponible | no disponible en la información | Modelo base Qwen3 de borde para dispositivos MNN |
| Qwen3 0,6B (familia) | 0,6B | no disponible en la información | no disponible en la información | Modelo generalista de borde |
| Modelos generalistas de 0,3B (p. ej., TinyLlama, Qwen2.5 0,5B) | 0,3–0,5B | no disponible en la información | mixta | Generación de texto general; sin enrutado estructurado |

La ventaja diferencial de este checkpoint frente a un modelo generalista del mismo tamaño es la garantía de que las salidas de argumentos se restringen al catálogo; la contrapartida es una especificidad muy alta: solo fue entrenado con 2.400 plantillas en inglés y falla en consultas fuera de distribución.

## Limitaciones y advertencias

- **No es un router conversacional zero-shot**: entrenado únicamente con 2.400 consultas sintéticas en inglés; cobertura de ejecución del 0,6% en BFCL v3 live OOD. Se requiere ajuste fino de dominio para cualquier aplicación real.
- **Riesgo de alucinación fuera de catálogo**: nulo por construcción (los punteros solo indexan el catálogo), pero esto no impide llamadas peligrosas dentro del catálogo; es obligatorio aplicar comprobaciones de acciones destructivas, rutas y permisos en una capa de política determinista externa.
- **Idiomas**: soporta solo inglés; no se ha entrenado en chino ni con datos conversacionales abiertos.
- **Argumentos**: cubre argumentos planos; no se documentan argumentos jerárquicos ni anidados.
- **Licencia**: Apache 2.0 permite uso comercial, pero la reputación técnica se limita al prototipo; el propio autor prohíbe expresamente citarlo como SOTA académico.
- **Advertencia de entrenamiento**: si se reproduce el ajuste conjunto, es obligatorio usar RMSNorm pre-proyección y recorte de gradiente y tasas de aprendizaje desacoplados; de lo contrario, el gradiente se dispara a 90,01 y el LoRA de la etapa 2 no aprende.
- **Estado**: prototipo de ingeniería v1.3.1; las cifras del benchmark sintético no son fiables tras la auditoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yes999zc/pointer-slot-decoding-0.3b-mcp
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Página del proyecto: https://psd.bakeyzhang.dev
- Repositorio GitHub (código y postmortem): https://github.com/yes999zc/pointer-slot-decoding
- Informe técnico en inglés (PDF v1.3.1): https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.3.1/tech_report_en.pdf
- Informe técnico en chino (PDF v1.3.1): https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.3.1/tech_report_zh.pdf
- Bunde Apple MLX 4-bit: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit
- Espejo en ModelScope: https://www.modelscope.ai/models/CONG_ZHANG/pointer-slot-decoding-0.3b-mcp
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25436807
