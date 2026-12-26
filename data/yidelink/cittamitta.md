# yidelink/CittaMitta

## Resumen

CittaMitta es un modelo de lenguaje en indonesio de formato ultraligero derivado de Qwen/Qwen3.5-0.8B mediante cuantizacion Q4_K_M y poda de vocabulario especifica para bahasa indonesia, lo que deja un total de 697.604.928 parametros. Lo publica el usuario yidelink en Hugging Face bajo licencia Apache 2.0 y esta pensado para inferencia en CPU, moviles Android y asistentes de voz conversacionales con llama.cpp u Ollama.

El modelo se distribuye en GGUF y opera en modo no-thinking (con `--reasoning off`), con una ventana de contexto de 4096 tokens segun los comandos de ejemplo de la model card. La version v2 anade SFT sobre dialogos orales indonesios (IndoQA, TyDiQA-ID, Aya ID, Evol-Instruct-ID y calculo oral de rupias) y un ajuste DPO orientado a reducir alucinaciones, con salida deliberadamente libre de markdown para ser compatible con sistemas TTS como Piper o PocketTTS.

Su relevancia actual reside en el nicho de LLM en indonesio de tamano sub-1B, donde hay muy poca oferta especifica: el modelo cabe en menos de 500 MB de pesos y esta optimizado para conversacion multi-turno de baja latencia en hardware marginal, no para tareas de razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer, segun model card) |
| Parametros totales | 697.604.928 (~0.8B, reducidos por poda de vocabulario en indonesio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor recomendado en los comandos de la model card) |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de Qwen/Qwen3.5-0.8B, con arquitectura declarada como `qwen35` en la model card. Se aplica poda de vocabulario para indonesio, lo que reduce el numero de parametros efectivos a ~698 millones, y una cuantizacion Q4_K_M que produce archivos de aproximadamente 486,6 MB. No se detalla en la informacion disponible el numero de capas, dimensiones de atencion ni mecanismos de atencion especificos.

La version v2 se entrena con SFT sobre conversacion multi-turno en indonesio (dialogos orales, IndoQA, TyDiQA-ID, Aya ID, Evol-Instruct-ID y calculo oral de rupias) y con DPO sobre pares chosen/rejected orientados a "anti-alucinacion": el modelo aprende a admitir desconocimiento en datos en tiempo real, pronosticos o entidades ficticias y a corregir premisas falsas. El entrenamiento se realiza en modo no-thinking, algo que la model card indica explicitamente al recomendar `--reasoning off`. No se indica el volumen total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto en indonesio e ingles, orientada a conversacion de tono coloquial y oral.
- Conversacion multi-turno en indonesio, reforzada en v2 con dialogos orales diarios.
- Ajuste DPO anti-alucinacion: el modelo tiende a admitir desconocimiento en lugar de inventar sobre hechos no verificables.
- Salida libre de markdown (sin `**`, `*`, `#`, backticks ni emojis), pensada para lectura directa por TTS.
- Calculo oral de cantidades en rupias indonesias (segun los datos de entrenamiento de la model card).
- Ejecucion en modo no-thinking, recomendada por el autor.
- Integracion con llama.cpp (`llama-server`, `llama-cli`) y Ollama.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o razonamiento extendido: no disponibles.

## Casos de uso

- Asistentes de voz en indonesio: la salida libre de markdown y el modo no-thinking hacen que el texto generado se pueda pasar directamente a Piper, PocketTTS o Voca sin limpieza previa, con ventanas de 4K tokens suficientes para chat por turnos.
- Chat conversacional en moviles Android con llama.cpp: los ~486 MB de pesos Q4_K_M caben en RAM de un telefono de gama media, permitiendo un companero de conversacion local sin red.
- Atencion al cliente con FAQ y consultas de precios en rupias: el ajuste sobre calculo oral de rupias y QA en indonesio lo hace util para consultas sencillas de importes y listas de precios.
- Integracion en sistemas de IVR o kioscos: mediante `llama-server` con contexto de 4096 tokens se pueden gestionar conversaciones multi-turno con resupuestas cortas (3-5 frases) y latencia baja en CPU.
- Correccion de premisas falsas en formularios o cuestionarios: el entrenamiento DPO reduce respuestas inventadas cuando el usuario afirma un dato incorrecto, util en asistentes de orientacion donde conviene corregir en lugar de asentir.
- Despliegue en edge para demos offline: adecuado para prototipos de asistencia local en entornos sin conectividad, siempre que el uso no exija razonamiento complejo.
- Filtro o preprocesado de texto indonesio en pipelines de datos: el modelo puede usarse como clasificador informal o generador de parrafos cortos en indonesio dentro de un pipeline mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni evaluaciones comparativas en indonesio.

## Requisitos de hardware

- VRAM/RAM para inferencia: con Q4_K_M, aproximadamente 0,5 GB de pesos mas overhead; el archivo pesa ~486,6 MB, por lo que cabe en torno a 1 GB de memoria total para contexto de 4096 tokens.
- GPU recomendadas: al ser un modelo sub-1B, puede correr en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090). En entornos profesionales, A100 y H100 ejecutan el modelo con holgura pero no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien en CPU y en Android.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`), Ollama (`ollama run hf.co/yidelink/CittaMitta:Q4_K_M`) y cualquier runtime compatible con GGUF (vLLM no figura en la model card).
- Latencia y throughput estimados: no disponible; la model card no aporta medidas numeric-ninguna, solo describe el objetivo de "respuesta rapida" en CPU y moviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CittaMitta 0.8B (este) | ~698M (poda de vocabulario id) | 4096 tokens | Apache 2.0 | Especializado en indonesio conversacional, GGUF Q4_K_M, sin markdown |
| ManoMitta 1.7B | 1.7B | no disponible | no disponible en la informacion proporcionada | Hermano en la familia Mitta, ~1,0 GB, equilibrio velocidad/calidad en indonesio |
| BudhiMitta 2B | 2B | no disponible | no disponible en la informacion proporcionada | Hermano de la misma familia, ~1,2 GB, orientado a razonamiento y conversacion |
| Qwen/Qwen3.5-0.8B | 0.8B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Modelo base original sin ajuste en indonesio ni cuantizacion para edge |

## Limitaciones y advertencias

- No es un modelo de razonamiento: la model card indica que debe usarse en modo no-thinking (`--reasoning off`). Forzar razonamiento extendido puede degradar la calidad.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o historiales extensos.
- Alucinaciones no eliminables: aunque el DPO anti-alucinacion reduce invenciones sobre hechos no verificables, el modelo sigue siendo de 0.8B y puede equivocarse en datos factuales, matematicas complejas o codigo.
- El ingles es secundario: el ajuste se centra en indonesio, por lo que el rendimiento en ingles puede ser inferior al del modelo base.
- Salida sin markdown deliberada: no es adecuado si se necesita estructura en listas, encabezados o bloques de codigo para consumo por otra aplicacion.
- No se han publicado benchmarks que respalden las afirmaciones de mejora de v2 frente a v1.0.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican condiciones sobre el dataset ni los terminos del modelo base Qwen, que el usuario debe verificar antes de produccion.
- Tamano reducido: el modelo no es apto para tareas de largo horizonte, agentes complejos ni generacion de codigo extenso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yidelink/CittaMitta
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- ManoMitta 1.7B: https://huggingface.co/yidelink/ManoMitta
- BudhiMitta 2B: https://huggingface.co/yidelink/BudhiMitta
