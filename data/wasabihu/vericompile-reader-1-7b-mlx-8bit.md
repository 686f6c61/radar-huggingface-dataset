# wasabihu/VeriCompile-Reader-1.7B-MLX-8bit

## Resumen

VeriCompile-Reader-1.7B-MLX-8bit es un modelo de lenguaje especializado desarrollado por wasabihu, un fine-tune de Qwen/Qwen3-1.7B orientado a la verificacion neuro-simbolica de respuestas sobre documentos financieros, legales y clinicos. En lugar de generar prosa libre o realizar aritmetica mental, el modelo compila cada pregunta en un plan JSON de una sola linea que contiene una operacion (`op`) y fragmentos de cita textuales (`quote`), que posteriormente ejecuta de forma determinista el motor VeriCompile, un interprete Python sin dependencias.

El modelo resuelve un problema concreto: la trazabilidad y la ausencia de alucinacion en dominios regulados. Cada respuesta queda respaldada por spans de caracteres verbatim con offsets `[start:end]` sobre el documento original, lo que permite auditar la evidencia y reproducir el calculo de forma determinista. Esta publicado en formato MLX de 8 bits (`bits = 8, group_size = 64`) y esta pensado para ejecutarse en local en Apple Silicon, con un peso de 1,83 GB y un tiempo de inferencia estimado de 2 a 3 segundos.

El modelo tiene 1.720.574.976 parametros (aproximadamente 1,7B), se distribuye bajo licencia Apache-2.0 y soporta ingles y chino. Su relevancia actual radica en la combinacion de un modelo pequeno, ejecutable en hardware de consumo, con un contrato de salida estructurado y verificable, lo que lo hace adecuado para pipelines de RAG con control de evidencia en entornos de auditoria, cumplimiento normativo y analisis financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3), fine-tune neuro-simbolico con salida JSON DSL |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8 bits (`bits = 8`, `group_size = 64`); el modelo base se distribuye en BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 1,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only, y se ha ajustado mediante un pipeline en dos fases: primero un LoRA SFT de 2 epocas con `final_loss = 0.0011` sobre 6.200 filas, y despues un GRPO verificado por ejecucion de 100 pasos con `G = 6`, que elevo la precision de rollout del 78,0% al 85,6%. Los pesos se fusionaron en BF16 y se cuantizaron una sola vez a MLX 8 bits, resultando en 1,83 GB.

El dataset de entrenamiento es 100% clean-room y esta documentado en `CLEAN_ROOM_AUDIT.json`: 2.707 filas SFT y 152 prompts GRPO de contratos comerciales CUAD (CC-BY-4.0) y EuropePMC Open Access; 2.212 filas y 101 prompts de filings publicos de la SEC (EDGAR y tablas XBRL, dominio publico); 840 filas y 21 prompts sinteticos generados programaticamente (multi-operacion, trampas de guiones y tablas con distractores); y 441 filas y 26 prompts de derecho estatutario chino de dominio publico. Se aplico un cortafuegos anti-fuga excluyendo 108 titulos de contratos CUAD y 11 tickers de la SEC de los splits de SFT y GRPO.

La innovacion principal es el contrato de salida: el modelo emite un unico objeto JSON con un campo `op` (operaciones `VALUE`, `ADD`, `SUB`, `ABS_DIFF`, `COMPARE`, `COUNT`, `TEXT`, `ABSENT`, `CONFLICT`) y citas verbatim, que el motor determinista VeriCompile ejecuta sin dependencias. Esto elimina la aritmetica generativa y permite replay identico con cero tokens de diferencia.

## Capacidades

- Compilacion de preguntas en planes JSON de verificacion de una sola linea con operaciones aritmeticas y logicas.
- Extraccion de evidencia verbatim con offsets de caracteres `[start:end]` sobre el documento fuente.
- Aritmetica determinista delegada al motor VeriCompile (`ADD`, `SUB`, `ABS_DIFF`, `COMPARE`, `COUNT`).
- Abtencion honesta ante metricas ausentes o valores `-`/`N/A` mediante la operacion `ABSENT`.
- Deteccion de conflictos entre datos del documento mediante la operacion `CONFLICT`.
- Manejo de tablas financieras (SEC/XBRL), contratos comerciales (CUAD), clausulas estatutarias y abstracts clinicos.
- Capacidades bilingues limitadas a ingles y chino.
- Ejecucion 100% offline en Apple Silicon.
- No soporta tool calling generico ni agentes multi-paso fuera del contrato DSL; no dispone de vision ni audio.

## Casos de uso

- Auditoria de resultados financieros: el modelo compila preguntas sobre tablas GAAP a planes `ADD`/`SUB` con citas de las cifras exactas, y el motor devuelve el valor con evidencia auditable; adecuado para revision de informes trimestrales.
- Revision de contratos comerciales: sobre documentos CUAD, extrae clausulas y compara magnitudes con `COMPARE` (`max`/`min`), aportando spans verbatim para revision legal.
- Cumplimiento normativo estatutario: responde consultas sobre provisiones de derecho chino de dominio publico con citas literales, util para equipos de compliance que necesitan trazabilidad.
- Analisis de abstracts clinicos: calcula diferencias y ratios entre metricas de estudios (EuropePMC) con verificacion determinista, reduciendo el riesgo de cifras inventadas.
- RAG con control de evidencia: integrado en pipelines de recuperacion junto al reranker VeriCorpus-Reranker-0.6B y el embedding xerj-bilingual-fin-law-384, cierra el bucle documento-recuperacion-verificacion.
- Deteccion de datos faltantes: ante metricas ausentes o marcadas como `N/A`, el modelo emite `ABSENT` en lugar de inventar un valor, lo que permite construir sistemas de abtencion controlada.
- Despliegue local en portatiles Apple Silicon: con 16 GB o mas de RAM y aproximadamente 2,5 GB de memoria Metal activa, permite procesar documentos sensibles sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas del entrenamiento: `final_loss = 0.0011` en SFT y una precision de rollout en GRPO que paso del 78,0% al 85,6% en 100 pasos.

## Requisitos de hardware

- RAM recomendada: 16 GB o mas en Mac Apple Silicon; memoria Metal activa estimada en aproximadamente 2,5 GB.
- VRAM equivalente: el modelo pesa 1,83 GB en MLX 8 bits, por lo que cabe en GPUs de consumo con 4 GB o mas si se convierte a otros formatos.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) para el formato MLX nativo; en el ecosistema CUDA requeriria conversion a GGUF o safetensors BF16.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM tras conversion.
- Opciones de despliegue: libreria `mlx` mediante `vericompile.compiler_mlx.LocalMLXCompiler`; para otros entornos no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia estimada: 2-3 segundos por compilacion en Apple Silicon; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriCompile-Reader-1.7B-MLX-8bit | 1,7B | no disponible | Compilador de verificacion neuro-simbolico (JSON DSL) | Apache-2.0 | Hugging Face (MLX 8 bits) |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | LLM generalista | Apache-2.0 | Hugging Face |
| VeriCorpus-Reranker-0.6B | 0,6B | no disponible | Reranker bilingue de evidencia | Apache-2.0 | Hugging Face |

La comparacion con modelos generalistas de 1-2B no es directa: VeriCompile-Reader no compite en generacion abierta, sino en precision verificable sobre documentos. Frente a su base Qwen3-1.7B, sacrifica flexibilidad conversacional a cambio de un contrato de salida estructurado y reproducible.

## Limitaciones y advertencias

- Disenado estrictamente como compilador de verificacion: no deben usarse las salidas crudas sin ejecutar `vericompile.execute_program()`.
- Riesgo de alucinacion en la seleccion de citas si se omite el verificador determinista; el contrato DSL no elimina errores de extraccion.
- Rendimiento inferior en casos limite complejos de contabilidad cruzada china/HK (por ejemplo, transiciones IFRS 16 / CAS 21 en filings de cientos de paginas); el autor recomienda modelos de 4B o mas para esos escenarios.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- Longitud de contexto no especificada, lo que dificulta planificar el troceado de documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo depende del motor VeriCompile (tambien Apache-2.0) para ser funcional.
- Solo formato MLX: requiere conversion para desplegar en CUDA, ROCm o CPU.
- Modelo con muy baja adopcion (30 descargas, 1 like) y creado recientemente; sin validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasabihu/VeriCompile-Reader-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Motor y CLI VeriCompile: https://github.com/wasabihu/vericompile
- Embedding bilingue: https://huggingface.co/wasabihu/xerj-bilingual-fin-law-384
- Reranker bilingue: https://huggingface.co/wasabihu/VeriCorpus-Reranker-0.6B
- Ecosistema de evidencia (sessfork): https://github.com/wasabihu/sessfork
- Ecosistema de evidencia (kbwall): https://github.com/wasabihu/kbwall
- Ecosistema de evidencia (claimcite): https://github.com/wasabihu/claimcite
- Ecosistema de evidencia (vericorpus): https://github.com/wasabihu/vericorpus
