# obito97/cheap-sft-a2-qwen3-8b-lora-r64

## Resumen

`obito97/cheap-sft-a2-qwen3-8b-lora-r64` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-8B mediante el framework `cheap-sft` (repositorio `pmahdavi/cheap-sft`) y la librería TRL v1.20.0. Se trata de un ajuste fino supervisado (SFT) orientado a tareas agénticas, con configuración LoRA de rango 64 y alpha 128 aplicada sobre los módulos de proyección `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se ejecutó en 323 pasos sobre 163,7 millones de tokens con FSDP2 en 8 GPUs y una ventana de 32K tokens.

El adaptador está pensado para mejorar las capacidades de instrucción, razonamiento y uso de herramientas del modelo base Qwen3-8B en escenarios de agentes. El autor publica un resumen de benchmarks verificados (IFEval, GPQA Diamond, BFCL y GSM8K) que sitúa el adaptador en un nivel competitivo dentro de la familia de modelos de 8B. Su relevancia radica en que permite reproducir un ajuste fino agéntico de bajo coste sobre un modelo base ampliamente disponible, con el adaptador ocupando solo 0,7 GB en disco.

Al ser un adaptador PEFT, no es un modelo autónomo: requiere cargar Qwen/Qwen3-8B como base y aplicar los pesos LoRA encima. La ficha documenta tanto el adaptador como las características heredadas del modelo base cuando resultan relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 6.946.075.648 (parámetros no-embedding del modelo base, según el run) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 1 archivo, 504 tensores) |
| Modelo base | Qwen/Qwen3-8B |
| Configuracion LoRA | r=64, alpha=128, target_modules: up_proj, down_proj, q_proj, o_proj, gate_proj, v_proj, k_proj |
| Libreria | peft (TRL v1.20.0 para entrenamiento) |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer denso de 8B parámetros. La configuración LoRA utiliza rango 64 y alpha 128, con adaptadores en las siete proyecciones lineales principales de cada capa de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizó con TRL v1.20.0 dentro del pipeline `cheap-sft`, en modo LoRA con FSDP2 sobre 8 GPUs (world_size=8), 36 capas con prefetch FSDP2 y una ventana de 32K tokens.

Los datos de entrenamiento suman 163.703.156 tokens en 1 época y 323 pasos globales, con un dataset estratificado de 10K ejemplos de tipo `skill_based` (según la descripción del benchmark). El run consumió 4.028 segundos de tiempo de pared, con un throughput de 15.948 tokens/s agregados (1.993,5 tokens/s por GPU) y un 26,63% de MFU. La auditoría de integridad reporta 252 tensores LoRA-B, 504 tensores totales, norma L2 total de 78,88 y norma L2 de LoRA-B de 15,41. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto e instrucciones en el modelo base Qwen3-8B, reforzada por el SFT agéntico del adaptador.
- Razonamiento y matemáticas: el resumen de benchmarks reporta GSM8K del 96,0% y GPQA Diamond del 50,4% ± 2,7%.
- Seguimiento de instrucciones: IFEval del 75,5% / 81,1% (dos métricas reportadas).
- Uso de herramientas y function calling: BFCL del 70,4%, indicativo de soporte para tool calling en el adaptador.
- Capacidades agénticas y razonamiento multi-paso: el entrenamiento se etiqueta como `agentic-sft` con datos `skill_based`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible; el modelo base Qwen3-8B es de texto.

## Casos de uso

- Agentes de uso de herramientas: el adaptador está entrenado específicamente con datos agénticos (`agentic-sft`) y obtiene 70,4% en BFCL, por lo que es adecuado para pipelines donde el modelo debe seleccionar y llamar funciones de forma fiable.
- Asistentes de razonamiento matemático: con GSM8K del 96,0%, puede emplearse en resolución de problemas aritméticos y tutoría paso a paso en contextos educativos o de análisis financiero básico.
- Atención al cliente multi-turno: la ventana de 32K tokens del modelo base permite mantener conversaciones largas con historial extenso, y el SFT mejora el seguimiento de instrucciones (IFEval 75,5%/81,1%) necesario para respuestas consistentes.
- Generación y revisión de código en pipelines: el modelo base Qwen3-8B tiene capacidades de código; el adaptador puede integrarse en flujos de CI/CD para sugerencias y revisión, aunque no se reportan benchmarks de código específicos del adaptador.
- Evaluación de modelos y reproducibilidad de SFT: al ser un adaptador LoRA de 0,7 GB con run documentado (semillas, pasos, tokens, configuración FSDP2), es útil como referencia reproducible para investigar ajuste fino de bajo coste.
- Clasificación y extracción estructurada con function calling: el soporte de tool calling permite usarlo como extractor de entidades o generador de JSON validado en pipelines de datos.
- Despliegue en entornos con VRAM limitada: al ser un adaptador, puede combinarse con cuantizaciones del modelo base (GGUF, AWQ, GPTQ) para servir en GPUs de consumo, aunque la cuantización no está documentada por el autor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| IFEval | 75,5% / 81,1% | Dos métricas reportadas por el autor |
| GPQA Diamond | 50,4% ± 2,7% | Con intervalo de confianza |
| BFCL | 70,4% | Berkeley Function Calling Leaderboard |
| GSM8K | 96,0% | Razonamiento matemático |

Los resultados corresponden al "Anchor #2 Nemotron-Terminal-8B Qwen3-8B LoRA r=64" entrenado con 4x2 FSDP2 a 32K, 323 pasos y 10K ejemplos estratificados `skill_based`. No se proporcionan comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador añade un overhead mínimo (0,7 GB en disco). El modelo base Qwen3-8B en fp16 requiere aproximadamente 16 GB de VRAM; en cuantización 8-bit unos 8-9 GB; en 4-bit unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 con contexto largo (32K). Para cuantización 4-bit, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización 4-bit u 8-bit; en fp16 completo no cabe en 24 GB con contexto 32K.
- Opciones de despliegue: vLLM (con soporte PEFT/LoRA), TGI, llama.cpp (requiere fusionar el adaptador con el base y convertir a GGUF), Ollama (previa fusión y conversión), Transformers + PEFT para cargas directas.
- Latencia y throughput: no se reportan métricas de inferencia. El entrenamiento alcanzó 1.993,5 tokens/s por GPU con 8 GPUs y 26,63% MFU, pero no es extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| obito97/cheap-sft-a2-qwen3-8b-lora-r64 | 8B (base) + LoRA | 32K | No disponible | Hugging Face (adaptador) | SFT agéntico, benchmarks IFEval/GPQA/BFCL/GSM8K |
| Qwen/Qwen3-8B (base) | 8B | 32K (según base) | No disponible en esta ficha | Hugging Face | Modelo base sin SFT agéntico |
| Nemotron-Terminal-8B (referencia del autor) | 8B | No disponible | No disponible | No disponible | Usado como ancla de comparación en el resumen del autor |

No se dispone de datos suficientes en la información proporcionada para una comparativa detallada con alternativas de la misma categoría (por ejemplo, Llama-3.1-8B-Instruct o Mistral-7B-Instruct); se indica "no disponible".

## Limitaciones y advertencias

- Al ser un adaptador LoRA, no funciona de forma autónoma: requiere cargar Qwen/Qwen3-8B y aplicar los pesos PEFT. Un uso incorrecto (cargar solo el adaptador) fallará.
- La licencia no está especificada en la información disponible; es imprescindible verificar la licencia del modelo base Qwen3-8B y la del adaptador antes de uso comercial.
- Los benchmarks publicados provienen del propio autor y no se acompañan de comparativas independientes ni de intervalos de confianza para todas las métricas (solo GPQA Diamond reporta ± 2,7%).
- El adaptador se entrenó con 10K ejemplos estratificados `skill_based` y 1 época; el riesgo de sobreajuste a ese dominio concreto no está evaluado en la información disponible.
- Riesgo de alucinación: no se reportan evaluaciones de factualidad ni de tasas de alucinación; como cualquier modelo de 8B, puede generar contenido plausible pero incorrecto.
- Capacidades multilingües no documentadas: no se especifica qué idiomas cubre el adaptador ni si el SFT preserva el multilingüismo del base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; se trata de un artefacto de investigación sin validación comunitaria.
- La cuantización no está documentada por el autor; cualquier cuantización debe aplicarse sobre el modelo base fusionado con el adaptador, con la pérdida de precisión asociada.
- No se dispone de información sobre sesgos, filtros de seguridad ni comportamiento en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-a2-qwen3-8b-lora-r64
- Repositorio cheap-sft: https://github.com/pmahdavi/cheap-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
