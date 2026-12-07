# ursuswh/psmith-qwen2.5-coder-7b-cleansft-v2

## Resumen

psmith-qwen2.5-coder-7b-cleansft-v2 es un adaptador LoRA publicado por el usuario ursuswh sobre el modelo base unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit. Se trata de un ajuste fino supervisado (SFT) orientado a la generacion de codigo, con enfasis declarado en PowerShell segun las etiquetas del repositorio. El modelo se distribuye exclusivamente como pesos de adaptador PEFT en formato safetensors, con un tamano de repositorio de 0,2 GB, lo que confirma que no incluye los pesos completos del modelo base.

El modelo hereda la arquitectura del Qwen2.5-Coder-7B-Instruct original: un transformer decoder-only denso de aproximadamente 7.600 millones de parametros con atencion por causalidad estandar, ventana de contexto de 32.768 tokens y soporte nativo de tool calling y generacion de codigo multilingue. El adaptador se entreno combinando LoRA, rsLoRA y QLoRA (cuantizacion de 4 bits del base durante el entrenamiento), lo que permite reproducir el ajuste con requisitos de VRAM moderados.

Su relevancia es limitada y muy especifica: se trata de un experimento de la comunidad sin descargas ni likes en el momento de la consulta, con acceso restringido (gated) y sin licencia declarada. Resulta util unicamente como referencia para quienes quieran evaluar ajustes de Qwen2.5-Coder orientados a scripting de Windows, no como modelo de proposito general ni para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) con adaptador LoRA/rsLoRA/QLoRA |
| Parametros totales | Aproximadamente 7.600 millones en el modelo base; el adaptador ocupa 0,2 GB en disco |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | El adaptador se entreno sobre base en 4 bits (bnb-4bit); el adaptador en si es safetensors en fp16/bf16; admite cuantizacion posterior del modelo fusionado (GGUF, AWQ, GPTQ) segun herramientas externas |
| Idiomas soportados | Ingles (declarado en la model card); el base soporta multiples lenguajes de programacion |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere fusion con el base para uso standalone |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE, SwiGLU en las capas feed-forward y normalizacion RMSNorm. El modelo base fue entrenado por Alibaba Qwen con un corpus masivo de codigo y texto, e incluye ajuste por instrucciones y preferencias; el adaptador de ursuswh anade una capa de SFT especifica sobre ese base ya alineado.

El entrenamiento del adaptador emplea PEFT con las variantes LoRA, rsLoRA y QLoRA, tal como indican las etiquetas del repositorio. QLoRA implica que el base se mantuvo cuantizado a 4 bits durante el entrenamiento, lo que reduce drasticamente los requisitos de memoria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO adicional ni hiperparametros del ajuste. La etiqueta "cleansft" sugiere un proceso de limpieza del dataset supervisado, pero no se documenta en la informacion disponible.

## Capacidades

- Generacion de codigo en multiples lenguajes, heredada del base Qwen2.5-Coder-7B-Instruct.
- Especializacion declarada en PowerShell segun las etiquetas del repositorio.
- Generacion de texto conversacional y respuesta a instrucciones (pipeline text-generation, conversational).
- Soporte de tool calling y function calling heredado del base Qwen2.5-Coder-Instruct.
- Razonamiento multi-paso y uso en flujos de agente, segun capacidades del base.
- Capacidades multilingues en lenguaje natural limitadas al ingles segun la model card, aunque el base soporta mas idiomas.
- No se declaran capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Generacion de scripts de automatizacion en PowerShell: el ajuste esta orientado a este lenguaje, por lo que se puede emplear para producir scripts de administracion de Windows, tareas programadas o gestion de Active Directory, validando siempre la salida antes de ejecutarla en produccion.
- Asistente de codigo en IDE para entornos Windows: integrado mediante un servidor compatible con la API de OpenAI (por ejemplo, llama.cpp o vLLM tras fusionar el adaptador), puede ofrecer autocompletado y explicaciones de comandos de PowerShell.
- Migracion de scripts heredados: el modelo puede reescribir scripts de batch o VBScript a PowerShell moderno, aprovechando su conocimiento del base en multiples lenguajes.
- Documentacion tecnica de infraestructura: generar comentarios y documentacion para scripts existentes en repositorios internos de operaciones.
- Formacion y soporte interno: responder preguntas sobre cmdlets, parametros y buenas practicas de PowerShell en un chatbot corporativo con contexto de 32.000 tokens para volcar documentacion extensa.
- Experimentacion en investigacion de ajuste fino: sirve como caso de estudio reproducible de QLoRA sobre Qwen2.5-Coder para quienes investiguen adaptaciones de bajo coste a dominios concretos.
- Evaluacion comparativa de adaptadores: util para medir la degradacion o mejora respecto al base en tareas de codigo general, dado su caracter de experimento comunitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo fusionado: aproximadamente 16 GB en fp16/bf16, unos 8-9 GB en cuantizacion de 8 bits y unos 5-6 GB en 4 bits (GGUF Q4_K_M o similar).
- Para entrenar o reproducir el adaptador con QLoRA: se estima entre 10 y 16 GB de VRAM segun longitud de secuencia y tamano de lote, aunque no se documentan los hiperparametros exactos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 y entrenamiento QLoRA; RTX 4060 Ti 16 GB o RTX 4070 Ti Super para inferencia en 8 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 u 8 bits cabe en tarjetas de 8 GB o mas, y en fp16 en tarjetas de 16-24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, LM Studio y Transformers con PEFT. Requiere fusionar el adaptador con el base (por ejemplo, con `peft` y `merge_and_unload`) antes de exportar a GGUF.
- Latencia y throughput: no disponibles. Como referencia orientativa del base de 7B en una RTX 4090 con vLLM, cabria esperar decenas de tokens por segundo, pero no se aportan mediciones del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| psmith-qwen2.5-coder-7b-cleansft-v2 | ~7,6B (base) + adaptador | 32.768 | No disponible | Gated, 0 descargas | Ajuste comunitario en PowerShell |
| Qwen2.5-Coder-7B-Instruct (base) | ~7,6B | 32.768 | Apache 2.0 (segun el modelo original de Alibaba) | Publico en Hugging Face | Referencia oficial, sin especializacion en PowerShell |
| Qwen2.5-Coder-14B-Instruct | ~14,7B | 32.768 | Apache 2.0 | Publico | Mayor capacidad a costa de mas VRAM |
| DeepSeek-Coder-V2-Lite-Instruct | ~16B (MoE, 2,4B activos) | 128.000 | DeepSeek License | Publico | Alternativa MoE con contexto mucho mayor |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el adaptador.
- Licencia no declarada: no se especifican terminos de uso comercial; debe contactarse con el autor o asumirse uso solo de investigacion hasta aclararlo. Ademas, la licencia del modelo base (Qwen2.5-Coder) condiciona el uso derivado.
- Sin benchmarks publicados: el rendimiento real del ajuste no esta medido de forma objetiva.
- Proyecto comunitario sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la confianza sobre su calidad y mantenimiento.
- Riesgo de alucinacion de cmdlets o parametros inexistentes en PowerShell, especialmente en modulos poco comunes; validar siempre los scripts generados.
- Especializacion estrecha: el ajuste puede degradar el rendimiento en otros lenguajes o tareas respecto al base original.
- Idioma declarado solo en ingles: la calidad en castellano no esta garantizada.
- Requiere fusion con el base para un uso sencillo; el adaptador aislado no es autosuficiente.
- Posibles sesgos heredados del corpus de entrenamiento del base y del dataset de ajuste, no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ursuswh/psmith-qwen2.5-coder-7b-cleansft-v2
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Modelo original Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Unsloth: https://github.com/unslothai/unsloth
