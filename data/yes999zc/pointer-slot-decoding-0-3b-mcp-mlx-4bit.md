# yes999zc/pointer-slot-decoding-0.3b-mcp-mlx-4bit

## Resumen

Pointer-Slot Decoding (PSD) 0.3B MCP MLX 4-bit es un paquete de ejecucion para Apple Silicon publicado por el usuario yes999zc, que empaqueta en formato MLX cuantizado a 4 bits el modelo base Bask2021/pointer-slot-decoding-0.3b-mcp, a su vez derivado de taobao-mnn/MNN-Pocket-0.3B. El modelo implementa una tecnica de decodificacion estructurada que combina sondeo de estados ocultos, puntuacion bilineal de punteros y decodificacion gramatical forzada por prefijo dentro de una unica cache KV, orientada a invocar herramientas del protocolo MCP (Model Context Protocol) sin generar texto libre.

El nucleo es un backbone transformer tipo Qwen3 de 302,831 millones de parametros ligados (0,303B) cuantizado a 4 bits con group_size=64 y modo affine, lo que reduce el peso a 162,60 MiB (4,502 bits efectivos por peso, 3,55 veces menor que los 578 MiB en BF16). Se anaden dos cabezas duales en FP32 sin cuantizar (509.984 parametros) y metadatos de calibracion. El repo ocupa 0,2 GB y la inferencia no requiere PyTorch.

Su relevancia radica en la ejecucion estructurada en el borde: al puntuar directamente indices del catalogo de herramientas en lugar de generar nombres y argumentos como texto, elimina por construccion la alucinacion fuera de catalogo. No obstante, el propio autor advierte que es un prototipo de ingenieria y no una reivindicacion de estado del arte academicamente; requiere ajuste fino especifico de dominio para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (base MNN-Pocket-0.3B) con cabezas duales externas para pointer-slot decoding |
| Parametros totales | 302,831 millones (0,303B) en el backbone, ligados; 509.984 parametros adicionales en las cabezas duales FP32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, group_size=64, modo affine (4,502 bits efectivos por peso); cabezas duales en FP32 sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (model.safetensors con 197 tensores uint32 empaquetados + 507 tensores BF16; dual_heads.safetensors en FP32) |

## Arquitectura y entrenamiento

El backbone es un transformerdenso tipo Qwen3 de 0,303B de parametros, cuantizado a 4 bits por post-entrenamiento (psd_w4a16, un piso de cuantizacion PTQ). Sobre el se montan dos cabezas duales externas en FP32 (509.984 parametros) junto con metadatos de calibracion y politica ajustados sobre validacion (heads_meta.json). El mecanismo PSD combina tres componentes ya existentes (sondeo de estados ocultos, puntuacion bilineal de punteros y decodificacion gramatical forzada por prefijo) dentro de una misma cache KV, lo que permite que el modelo seleccione herramientas y rellene argumentos por indexacion directa sobre el catalogo en lugar de emitir tokens libres.

El ajuste se realizo sobre 2.400 consultas sinteticas en ingles con plantilla, sin corpus conversacionales abiertos ni datos en chino, y con argumentos planos. No se han publicado detalles del numero de tokens de preentrenamiento ni de si se empleo RLHF o DPO. El autor menciona una comprobacion de paridad de cuantizacion en un benchmark sintetico de MCP (N=600), pero auditorias posteriores al lanzamiento confirmaron atajos de seleccion ciega en el catalogo, por lo que no debe citarse como resultado de estado del arte. Existe un analisis de modos de fallo en BFCL v4 (8 subconjuntos oficiales con particion propia disjunta por herramientas, no comparable con la tabla oficial) recogido en el informe tecnico v1.3.1.

## Capacidades

- Invocacion de herramientas MCP con salida estructurada mediante pointer-slot decoding sobre un catalogo dado (el ejemplo incluido maneja un catalogo K=32).
- Ejecucion de una herramienta individual y ejecucion paralela de dos herramientas.
- Abstencion contrafactual con 0 tokens cuando la consulta no corresponde a ninguna herramienta del catalogo.
- Function calling / tool calling con argumentos planos rellenados por slots.
- Generacion de texto conversacional basica sobre el modelo base Qwen3 subyacente.
- Capacidad multilingue limitada al ingles.
- Sin soporte de vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Enrutado de herramientas en agentes locales de escritorio: el modelo puntua indices del catalogo MCP directamente, de modo que un asistente en un Mac Apple Silicon puede seleccionar la herramienta adecuada dentro de un conjunto cerrado de K=32 sin emitir texto libre ni arriesgar nombres inventados.
- Automatizacion de operaciones con catalogo cerrado: la abstaucion contrafactual de 0 tokens permite descartar consultas fuera de catalogo antes de ejecutar acciones, reduciendo llamadas erroneas en flujos de infraestructura.
- Ejecucion paralela de dos herramientas: escenarios como consultar metadatos y generar una firma previamente al mismo tiempo se cubren con la ejecucion paralela de dos herramientas integrada en el demo.
- Prototipos de agentes en el borde sin conexion: la ausencia de PyTorch y el tamano de 162,60 MiB permiten inferencia completamente offline en Portatiles Apple Silicon, util en entornos aislados.
- Validacion de pipelines de decodificacion estructurada: investigadores que quieran comparar decodificacion autoregresiva con gramatica forzada frente a pointer-slot decoding disponen del entorno y las metricas de ancho de banda publicadas en M2 Ultra.
- Filtrado previo en sistemas RAG con herramientas: antes de un modelo grande, un router local pequeno puede decidir si la consulta requiere llamar a una API y cual, reduciendo coste y latencia.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tamano del backbone cuantizado | 162,60 MiB (170,50 MB) | 197 tensores uint32 empaquetados + 507 tensores BF16; 4,502 bits por peso |
| Tamano de cabezas duales | 1,95 MiB (2,04 MB) | 509.984 parametros FP32 |
| Reduccion frente a BF16 | 3,55x | 578 MiB en BF16 frente a 162,60 MiB en 4 bits |
| Punto de equilibrio de ancho de banda (4 bits) | 5-6 tokens ahorrados | Medicion en Apple M2 Ultra (800 GB/s), AR+GBNF frente a PSD |
| Cobertura de ejecucion en BFCL v3 live out-of-distribution | 0,6% | n=2.190 consultas sin entrenamiento previo |
| AUROC en BFCL v3 live | 0,32-0,54 | Mismo conjunto out-of-distribution |
| Alucinacion fuera de catalogo | 0,00% | Garantizada por construccion, al indexar solo el catalogo suministrado |

No se han publicado resultados comparables en MMLU, HumanEval o GSM8K en la informacion disponible. El benchmark sintetico MCP de la seccion 4 (N=600) es una comprobacion de paridad de cuantizacion y, segun la propia model card, no debe citarse como estado del arte.

## Requisitos de hardware

- VRAM/unified memory estimada: en torno a 170 MB para los pesos cuantizados; con cabezas duales y cache KV el consumo real depende de la longitud de secuencia, que no esta documentada.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4) mediante Metal y MLX; no hay soporte para CUDA, A100, H100 ni RTX 4090.
- Cabe en GPU de consumo Apple Silicon; no es ejecutable en GPU de consumo x86 con CUDA con este paquete.
- Opciones de despliegue: script demo_mlx_4bit.py incluido o la clase MLXPSDPredictor del repositorio yes999zc/pointer-slot-decoding. Los runners genericos (mlx_lm.generate, Ollama, LM Studio) no montan dual_heads.safetensors y no sirven para el modo PSD.
- Requisitos de software: Python 3.11+ y los paquetes mlx, mlx-lm, safetensors y numpy; sin PyTorch.
- Latencia y throughput: no disponible de forma directa; si se conoce el cohorte comparativo AR+GBNF frente a PSD en M2 Ultra con punto de equilibrio de 5-6 tokens ahorrados a 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PSD 0.3B MCP MLX 4-bit (este) | 302,831 millones + 509.984 en cabezas duales | No disponible | Decodificacion estructurada con punteros para MCP | Apache-2.0 | Hugging Face y ModelScope (MLX) |
| MNN-Pocket-0.3B | 302,831 millones | No disponible | LLM pequeno general para el borde | Apache-2.0 (segun el autor) | Hugging Face |
| Bask2021/pointer-slot-decoding-0.3b-mcp | 0,3B | No disponible | Version original antes de cuantizar | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento con modelos del mismo taman que no sean las variantes citadas. La unica comparacion cuantitativa disponible es interna: 4 bits frente a BF16 del mismo backbone, con 3,55 veces menos tamano y un coste de decodificacion que se amortiza a partir de 5-6 tokens ahorrados.

## Limitaciones y advertencias

- No es un router conversacional de proposito general: se entreno con 2.400 consultas sinteticas en ingles con plantilla, argumentos planos y sin datos en chino ni corpus conversacionales abiertos.
- En BFCL v3 live (n=2.190, fuera de distribucion) la cobertura de ejecucion cae al 0,6% con AUROC de 0,32-0,54; el ajuste fino especifico de dominio es obligatorio para aplicaciones reales.
- La garantia de 0,00% de alucinacion fuera de catalogo se debe al diseno de indexacion; no protege frente a seleccion erratica dentro del catalogo.
- Requiere una capa externa determinista que valide acciones destructivas, rutas de ficheros y permisos.
- El benchmark sintetico MCP (N=600) no es valido como estado del arte por atajos de seleccion en el catalogo identificados en auditorias posteriores.
- La ejecucion paralela se limita a dos herramientas y el ejemplo incluido maneja K=32; no hay datos sobre escalabilidad a catalogos mayores.
- Los runners genericos de MLX no cargan las cabezas duales, lo que impide un despliegue directo con herramientas estandar.
- La longitud de contexto no esta documentada, lo que complica planificar aplicaciones con historial largo.
- Uso comercial permitido por Apache-2.0, pero el estado de prototipo de ingenieria recomienda no desplegar sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/yes999zc/pointer-slot-decoding-0.3b-mcp-mlx-4bit
- Modelo base declarado: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp
- Modelo fundacional citado por la model card: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Repositorio GitHub: https://github.com/yes999zc/pointer-slot-decoding
- Release v1.3.1: https://github.com/yes999zc/pointer-slot-decoding/releases/tag/v1.3.1
- Informe tecnico en ingles: https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.3.1/tech_report_en.pdf
- Informe tecnico en chino: https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.3.1/tech_report_zh.pdf
- Mirror en ModelScope: https://modelscope.cn/models/CONG_ZHANG/pointer-slot-decoding-0.3b-mcp-mlx-4bit
