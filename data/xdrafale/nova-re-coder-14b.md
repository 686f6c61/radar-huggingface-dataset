# xdrafale/Nova-RE-Coder-14B

## Resumen

Nova-RE-Coder-14B es un ajuste fino (fine-tune) de Qwen/Qwen2.5-Coder-14B-Instruct orientado a ingeniería inversa, análisis estático de binarios y malware, ensamblador y redacción de reglas YARA-X. Lo publica el usuario xdrafale en Hugging Face con licencia Apache 2.0 y sin gating, lo que permite su descarga y uso comercial directo. El modelo conserva la arquitectura Transformer densa del Qwen2.5-Coder de 14B parámetros y añade especialización mediante QLoRA de 4 bits.

El ajuste se realizó con Unsloth sobre una NVIDIA A100-SXM4-40GB en bf16 durante aproximadamente 7,3 minutos, con un dataset curado de 2.203 muestras de ingeniería inversa, ensamblador, análisis estático de malware y reglas YARA-X. El adaptador LoRA tiene rango 16, alpha 32 y 68,8 millones de parámetros entrenables. La pérdida de validación descendió de 0,9834 en el paso 50 a 0,9054 en el paso 131.

Es relevante porque cubre un nicho poco atendido por los modelos generalistas: asistencia técnica en desensamblado, análisis de binarios y generación de firmas YARA, con soporte para inglés y turco y distribución lista para Ollama mediante un GGUF Q4_K_M de unos 8,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder), ajuste fino con QLoRA 4 bits |
| Parametros totales | 14B (heredados del modelo base; el adaptador LoRA tiene 68,8M entrenables) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M GGUF; adaptador LoRA en precision original |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA en `lora_adapter/`), GGUF (`Nova-RE-Coder-14B.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-14B-Instruct, un Transformer denso de 14B parámetros especializado en código. Sobre esa base se aplicó un ajuste fino con QLoRA de 4 bits usando Unsloth, con un adaptador de rango 16 y alpha 32 que entrena 68,8 millones de parámetros. El entrenamiento se ejecutó en una NVIDIA A100-SXM4-40GB en bf16 y duró aproximadamente 7,3 minutos.

El dataset consta de 2.203 muestras curadas de ingeniería inversa, ensamblador, análisis estático de malware y redacción de reglas YARA-X. La pérdida de validación registrada fue de 0,9834 en el paso 50, 0,9124 en el paso 100 y 0,9054 en el paso 131. No se documentan en la información disponible detalles sobre composición exacta del dataset, número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto técnico en el dominio de ingeniería inversa y análisis de binarios.
- Asistencia en análisis estático de malware y artefactos binarios.
- Explicación y generación de código ensamblador.
- Redacción y depuración de reglas YARA y YARA-X.
- Soporte de flujos de trabajo con Ghidra (etiquetado del modelo y del repositorio).
- Generación de código general heredada del modelo base Qwen2.5-Coder-14B-Instruct.
- Conversación multi-turno (etiqueta `conversational`).
- Capacidades multilingües limitadas a inglés y turco según la model card.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Redacción de reglas YARA-X para detección de malware: el modelo puede generar y refinar reglas a partir de descripciones de cadenas, opcodes o patrones de comportamiento, aprovechando su ajuste específico en YARA y YARA-X.
- Análisis estático de binarios sospechosos: se le puede pedir que interprete fragmentos de desensamblado o cadenas extraídas de un ejecutable para identificar indicadores de compromiso.
- Asistencia en sesiones de ingeniería inversa con Ghidra: como copiloto para explicar funciones descompiladas, sugerir nombres de símbolos o resumir el propósito de rutinas.
- Explicación de código ensamblador: traducción de rutinas en ensamblador a pseudocódigo o descripción en lenguaje natural para documentación técnica.
- Formación y concienciación en ciberseguridad: generación de ejemplos didácticos de patrones maliciosos y sus firmas correspondientes en un entorno controlado.
- Automatización de triaje en pipelines de análisis: integración vía Ollama o llama.cpp para clasificar y resumir muestras antes de un análisis más profundo.
- Soporte bilingüe inglés-turco en equipos de seguridad que operen en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la evolución de la pérdida de validación durante el ajuste (0,9834 en el paso 50, 0,9124 en el paso 100 y 0,9054 en el paso 131), sin métricas estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8,4 GB con la cuantización Q4_K_M GGUF incluida; en bf16 completo del modelo base de 14B se requerirían aproximadamente 28-30 GB.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (usada en el entrenamiento); para inferencia en bf16, A100 40GB, H100 o RTX 4090 24GB.
- Compatibilidad con GPU de consumo: sí, en cuantización Q4_K_M cabe en GPUs de 12 GB o superiores (RTX 3060 12GB, RTX 4070, RTX 4090) y en configuraciones con descarga parcial a CPU.
- Opciones de despliegue: Ollama (incluye `Modelfile` listo para usar), llama.cpp, LM Studio y transformers con el adaptador LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova-RE-Coder-14B | 14B | No disponible | Ingenieria inversa, malware, YARA-X | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-14B-Instruct | 14B | No disponible en esta ficha | Codigo general | Apache 2.0 | Hugging Face |
| Modelos generalistas de ciberseguridad de 7B-14B | Variable | Variable | Ciberseguridad general | Variable | Variable |

La comparación directa con alternativas especializadas en ingeniería inversa no está disponible en la información proporcionada. Frente a su modelo base, Nova-RE-Coder-14B añade especialización en análisis de binarios y YARA-X a costa de un dataset de ajuste pequeño (2.203 muestras).

## Limitaciones y advertencias

- El dataset de ajuste es pequeño (2.203 muestras), lo que puede limitar la generalización fuera de los patrones cubiertos.
- Riesgo de alucinación en la generación de reglas YARA-X o interpretaciones de desensamblado: conviene validar siempre las salidas en un entorno controlado.
- Soporte multilingüe limitado a inglés y turco; el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo está orientado a ciberseguridad ofensiva/defensiva y su uso debe cumplir la legislación aplicable sobre análisis de malware y acceso a sistemas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento en producción.
- No se han publicado benchmarks estandarizados que permitan comparar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/xdrafale/Nova-RE-Coder-14B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio GitHub: https://github.com/dRafaleD/Nova-RE-Coder-14B
