# WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF

## Resumen

Liquid.Claude5.Thinking.1B-GGUF es la cuantizacion Q8_0 en formato GGUF de WithinUsAI/Liquid.Claude5.Thinking.1B, un modelo de 1.170.340.608 parametros (~1,17 B) derivado de LiquidAI/LFM2.5-1.2B-Thinking mediante fine-tuning en dos fases realizado por WithinUsAI. Emplea la arquitectura lfm2 (Lfm2ForCausalLM), un diseno hibrido con 16 capas: 10 de convolucion corta y 6 de atencion completa, con dimension oculta de 2048 y vocabulario de 65536 tokens.

El modelo esta especializado en razonamiento con modo de pensamiento permanente activado, con cuatro niveles de esfuerzo seleccionables (med, high, xhigh, xhyper). Se entreno sobre un conjunto de datasets de trazas de razonamiento destiladas de modelos Claude (Sonnet 4.5/4.6, Opus 4.6/4.7/4.8, Fable 5 y trazas de codigo de Claude Code), lo que lo orienta a tareas de codigo, matematicas y razonamiento multi-paso en un tamano muy reducido.

Su relevancia practica radica en que ofrece capacidades de razonamiento "thinking" en un modelo de ~1,2 B de parametros que puede ejecutarse en CPU o en GPU de consumo con llama.cpp, con una licencia LFM Open License v1.0 que permite uso comercial condicionado a un umbral de ingresos anuales de 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (Lfm2ForCausalLM): 16 capas (10 short-conv + 6 full-attention), hidden 2048, vocab 65536, tied embedding |
| Parametros totales | 1.170.340.608 (~1,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (tensores 2D); norms y tensores pequenos en F32. Existen cuantizaciones comunitarias Q2_K-f16 de la version pre-fix |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (attribution retenida; uso comercial condicionado a umbral de 10 M USD de ingresos anuales) |
| Formato de pesos | GGUF (`Liquid.Claude5.Thinking.1B-Q8_0.gguf`, 1.246.262.720 bytes); bf16 safetensors como fuente |

Otros datos tecnicos: tokenizer length 64402, BOS 1 / EOS 7 / PAD 0; 148 tensores (55 F32, 93 Q8_0); conversion con `convert_hf_to_gguf.py --outtype q8_0`. SHA-256 del GGUF: `3d8d4a3ee585bc0243da697b7cb5d8e7d8bf551d377777f1837afd4697e74a1e`.

## Arquitectura y entrenamiento

La arquitectura lfm2 combina capas de convolucion corta (short-conv) con capas de atencion completa en una proporcion de 10:6 sobre 16 capas totales, con dimension oculta de 2048 y embeddings atados. Es una arquitectura hibrida disenada por Liquid AI para modelos pequenos eficientes, no un transformer puro.

El fine-tuning se realizo en dos fases mas una fase de correccion (fix1). La Fase 2 finaliza en el commit `b54280f3327b2d84eb4e3847824ef6d0681a0e99`, con 670 pasos de optimizador, 2.742.808 tokens de perdida acumulada y 10.708 ejemplos entrenados. La fase fix1 (307/307 pasos, 4900 ejemplos, 934.300 tokens de perdida) se centro en arreglar el formato de respuesta `#### number` en razonamiento, la escalabilidad de profundidad de modo, el bloque think vacio en codigo, el modo med escaso y un bug de doble BOS en la plantilla. Los datos de entrenamiento provienen de datasets de trazas de razonamiento destiladas de modelos Claude (TeichAI, armand0e, lordx64, greghavens, AlinCiocan, drkylj, atmike) y de datos de fix (GSM8K deduplicado, tareas procedurales de profundidad de modo y codigo, trazas medicas). No se especifica si hubo RLHF o DPO.

Innovaciones destacables: modo de pensamiento permanente activado (no existe modo "off"; la plantilla de chat siempre inyecta la instruccion de pensamiento y abre la etiqueta think), con cuatro niveles de esfuerzo (`med`, `high` por defecto, `xhigh`, `xhyper`) seleccionables mediante el kwarg `reasoning_effort` de la plantilla. La plantilla no emite `bos_token`; el runtime anade BOS una sola vez (`tokenizer.ggml.add_bos_token=true`) para evitar el doble BOS.

## Capacidades

- Generacion de texto conversacional con razonamiento paso a paso activado de forma permanente.
- Razonamiento matematico con formato de respuesta exacto `#### number` (reparado en fix1).
- Generacion de codigo y depuracion, entrenado sobre trazas de codigo y debugging de Claude Code.
- Modo de pensamiento configurable en cuatro niveles de profundidad (med, high, xhigh, xhyper) que escalan el numero de palabras de razonamiento.
- Razonamiento multi-paso y agentico, con datos de entrenamiento de trazas agenticas (lordx64/agentic-distill-fable-5-sft).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidad de vision o audio: no disponible; el modelo es solo de texto.

## Casos de uso

- Razonamiento matematico en entornos con recursos limitados: el modelo resuelve problemas aritmeticos con formato de respuesta exacto `#### number` y puede desplegarse en CPU o GPU de consumo, adecuado para tutoria automatica o generacion de problemas resueltos.
- Generacion y depuracion de codigo en local: entrenado sobre trazas de codigo y debugging, puede integrarse en IDEs o pipelines de revision de codigo que se ejecutan en hardware modesto sin depender de APIs externas.
- Agentes de razonamiento multi-paso en entornos embebidos: sus trazas agenticas de entrenamiento y su tamano de ~1,2 B lo hacen apto para prototipos de agentes que necesitan razonamiento encadenado con presupuesto de computo reducido.
- Evaluacion de tecnicas de razonamiento destilado: los cuatro niveles de esfuerzo (med a xhyper) permiten estudiar el compromiso entre profundidad de razonamiento y consumo de tokens en un modelo pequeno.
- Clasificacion y analisis de texto con justificacion: el modo thinking permanente obliga al modelo a razonar antes de responder, util para tareas donde se requiere trazabilidad del razonamiento (por ejemplo, moderacion o analisis de casos).
- Prototipado rapido de asistentes conversacionales en local: con llama.cpp y cuantizacion Q8_0, el modelo cabe en una maquina de escritorio y sirve para validar flujos conversacionales antes de escalar a modelos mayores.
- Investigacion sobre plantillas de chat y control de esfuerzo de razonamiento: el mecanismo `reasoning_effort` con errores por diseno ante valores invalidos (incluido "off") es un caso de estudio de diseno de plantillas para modelos thinking.

## Benchmarks y rendimiento

Resultados de smoke benchmarks verificados el 2026-12-20 sobre el GGUF corregido (SHA-256 `3d8d4a3e...`), con llama.cpp (llama-cpp-python 0.3.38) en CPU de Kaggle, greedy (temperature 0), render de BOS unico. Suite autoria del autor: 20 tareas de codigo estilo HumanEval ejecutadas y 20 problemas de palabras estilo GSM8K con respuesta exacta `####`. Senal de smoke, no reclamacion de leaderboard; los datos de entrenamiento son trazas destiladas, por lo que aplican caveats de contaminacion.

| Prueba | Resultado (GGUF fix) | Resultado (GGUF pre-fix) |
|---|---|---|
| Codigo (20 tareas HumanEval-style, ejecutadas) | 11/20 pass | 11/20 pass |
| Razonamiento (20 problemas GSM8K-style, respuesta exacta `####`) | 18/20 | 0/20 (limitado por formato) |
| Formato thinking: apertura y cierre de etiqueta think | 12/12 | 11/12 |
| Parada limpia con EOS | 10/12 | no disponible |

Palabras de razonamiento por modo med/high/xhigh/xhyper: codigo 41/140/234/417; general 57/109/203/365; matematicas 36 en todos los modos (escalado plano en matematicas). Los modos high/coding y xhyper/coding alcanzaron el limite de 512 tokens.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval oficial, GSM8K oficial) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 pesa 1.246.262.720 bytes (~1,16 GiB); con overhead de runtime, aproximadamente 1,5-2 GB de memoria. Las cuantizaciones comunitarias Q2_K-f16 (version pre-fix) reducen aun mas el requisito.
- GPU recomendadas: no disponible de forma especifica; por tamano, cabe en cualquier GPU de consumo con 2 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.) y en A100/H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 2 GB de VRAM; tambien se verifico ejecucion en CPU (Kaggle CPU) con llama-cpp-python.
- Opciones de despliegue: llama.cpp (requiere build con soporte de arquitectura `lfm2`; builds antiguas sin soporte rechazan cargar el modelo), llama-cpp-python 0.3.38, y cualquier runtime GGUF que implemente `lfm2`. No se mencionan vLLM, Ollama ni TGI como soportados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Se verifico generacion greedy en CPU de Kaggle con limite de 512 tokens; se recomienda fijar un max-token limit especialmente en modo xhyper.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liquid.Claude5.Thinking.1B-GGUF | ~1,17 B | no disponible | Smoke: 11/20 codigo, 18/20 razonamiento (suite propia) | LFM Open License v1.0 | GGUF Q8_0 en HF; cuantizaciones comunitarias pre-fix |
| LiquidAI/LFM2.5-1.2B-Thinking (modelo base) | ~1,2 B | no disponible | no disponible | LFM Open License v1.0 | HF |
| WithinUsAI/Liquid.Claude5.Thinking.1B (bf16) | ~1,17 B | no disponible | Mismo modelo en bf16, sin cuantizar | LFM Open License v1.0 | HF (safetensors) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita; el entrenamiento sobre trazas destiladas de modelos Claude puede heredar sesgos de esos modelos.
- Riesgo de alucinacion: presente como en cualquier modelo de ~1,2 B; los benchmarks son de smoke y autoria del autor, no una medida robusta de fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada; el modelo se entreno sobre datos mayoritariamente en ingles (trazas de Claude), por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: LFM Open License v1.0 con atribucion obligatoria y uso comercial condicionado a un umbral de 10 millones de USD de ingresos anuales. Ademas, el dataset `lordx64/agentic-distill-fable-5-sft` es AGPL-3.0, lo que puede afectar a la distribucion de derivados; las licencias de los datasets son las de sus repositorios de origen.
- Caveat de contaminacion: los datos de entrenamiento son trazas destiladas de modelos Claude, por lo que los benchmarks propios pueden estar contaminados y no deben interpretarse como resultados de leaderboard.
- Cuantizaciones de terceros: las cuantizaciones comunitarias (por ejemplo, de mradermacher, Q2_K-f16) se hicieron a partir de los pesos bf16 pre-fix y no contienen la correccion fix1 ni la plantilla de BOS unico; este repositorio es el GGUF oficial corregido.
- Modo thinking permanente: no existe modo "off"; los valores invalidos de `reasoning_effort` (incluido "off") lanzan error por diseno en la plantilla. Los runtimes que no pasan kwargs de plantilla usan el modo `high` por defecto.
- Limite de tokens: en los modos high/coding y xhyper/coding se alcanzo el limite de 512 tokens; conviene fijar un max-token limit, especialmente en xhyper.
- Compatibilidad de runtime: requiere un build de llama.cpp con soporte de arquitectura `lfm2`; builds antiguas rechazan cargar el modelo.

## Enlaces

- Hugging Face (este repo GGUF): https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF
- Modelo base bf16: https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B
- Modelo origen de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Cuantizaciones comunitarias pre-fix (mradermacher): https://huggingface.co/mradermacher/Liquid.Claude5.Thinking.1B-GGUF
- Script de conversion y publicacion incluido en el repo: `LiquidClaude5_GGUF_Publish_Kaggle_Cell.py`
- Plantilla de chat incluida en el repo: `chat_template.jinja`
