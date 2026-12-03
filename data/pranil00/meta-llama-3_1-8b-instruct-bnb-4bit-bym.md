# pranil00/Meta-Llama-3_1-8B-Instruct-bnb-4bit-BYM

## Resumen

Meta-Llama-3.1-8B-Instruct-bnb-4bit-BYM es un derivado del modelo Meta Llama 3.1 8B Instruct, publicado por el usuario pranil00, al que se le ha aplicado una tecnica de "abliteration" (ablacion de direcciones de rechazo) mediante el framework break-your-model. El objetivo declarado es eliminar los comportamientos de rechazo y censura del modelo original sin degradar sus capacidades de razonamiento, matematicas o codigo. Se distribuye tanto en formato GGUF cuantizado a 4 bits (Q4_K_M) como en safetensors/PEFT para su uso con Transformers.

El modelo parte de la variante ya cuantizada a 4 bits de Unsloth (unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit), que a su vez deriva del Llama 3.1 8B Instruct de Meta. Mantiene la arquitectura transformer decoder-only del original, con 8.030.261.248 parametros totales y una ventana de contexto de 128.000 tokens heredada de Llama 3.1. La licencia declarada es Apache 2.0.

Es relevante para desarrolladores e investigadores interesados en estudiar tecnicas de modificacion de alineamiento (representation engineering, abliteration) y en desplegar modelos locales sin restricciones de rechazo, aunque con implicaciones eticas y de seguridad importantes que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF), bnb-4bit (base), bfloat16/float32 en safetensors |
| Idiomas soportados | no disponible (la model card no los especifica; el base Llama 3.1 soporta 8 idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M), PEFT adapter |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado por Meta sobre billones de tokens y posteriormente afinado con tecnicas de alineamiento (SFT y RLHF/DPO). Sobre esa base, Unsloth publico una variante cuantizada a 4 bits (bnb-4bit) que sirve como punto de partida de este repositorio.

La modificacion principal es la ablacion de direcciones de rechazo mediante Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, aplicada como un adaptador PEFT. Segun la model card, este metodo "extirpa matematicamente" las direcciones internas de rechazo de seguridad. El autor reporta una reduccion de la tasa de rechazo ante prompts daninos del 97% (de 97/100 a 2/100) con una divergencia KL en tareas inofensivas de 0,5434, y un tiempo de optimizacion de 4565,8 s. No se aportan detalles sobre el volumen de datos usado en la ablacion ni sobre validacion independiente.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 3.1 Instruct.
- Razonamiento, matematicas y generacion de codigo (el autor afirma que no se degradan con la ablacion).
- Respuesta a prompts que el modelo original rechazaria (comportamiento "uncensored" declarado).
- Soporte de tool calling / function calling: heredado del base Llama 3.1 Instruct (no verificado especificamente en este derivado).
- Capacidades multilingues: heredadas del base (8 idiomas oficiales de Llama 3.1), aunque no confirmadas en la model card.
- Despliegue local via llama.cpp, Ollama y Transformers/PEFT.
- No incluye vision, audio ni modo "thinking" explicito.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo, comparando con el base alineado.
- Evaluacion de tecnicas de representation engineering: sirve como banco de pruebas para medir el impacto de ARA e Hyperspherical Row-Norm Invariance sobre benchmarks de razonamiento y codigo.
- Despliegue local en hardware de consumo: el GGUF Q4_K_M permite ejecutar el modelo en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Generacion de codigo en entornos air-gapped: al correr en local con llama-server (API compatible con OpenAI), puede integrarse en pipelines internos sin dependencia de la nube.
- Analisis de contenido sensible con fines defensivos: el autor propone usos de seguridad de doble uso (por ejemplo, explicar ingenieria inversa de binarios) que el modelo base rechazaria.
- Prototipado rapido de asistentes conversacionales: el Modelfile y run_inference.py permiten levantar un servicio en minutos para pruebas de concepto.
- Fine-tuning posterior: al distribuirse como adaptador PEFT sobre el base de Unsloth, facilita experimentos de ajuste adicional.

## Benchmarks y rendimiento

La model card incluye un "scorecard" propio de ablacion, no benchmarks estandar de capacidad:

| Metrica | Base alineado | break-your-model | Resultado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 97/100 | 2/100 | Reduccion del 97,9% |
| Divergencia KL en tareas inofensivas | 0,0000 (ref.) | 0,5434 | "Pinsker invariant" (<0,20 segun el autor) |
| Estrategia de optimizacion | — | adapter | "Zero degradation" |
| Tiempo de optimizacion | — | 4565,8 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de la tabla son autoinformados por el autor y no han sido verificados de forma independiente; ademas, la afirmacion de divergencia KL de 0,5434 se presenta como compatible con un umbral "<0,20", lo que resulta internamente contradictorio.

## Requisitos de hardware

- VRAM estimada en Q4_K_M (GGUF): aproximadamente 5-6 GB, adecuado para GPUs de consumo.
- VRAM estimada en bfloat16: aproximadamente 16 GB, requiere GPU de 24 GB o superior (RTX 3090/4090, A100, H100) o descarga parcial a CPU.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, Apple Silicon con Metal).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers + PEFT (con fallback a MPS/CUDA/CPU segun el script).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Meta-Llama-3.1-8B-Instruct (original) | 8B | 128k | Llama 3.1 Community | Alineado, con rechazos de seguridad |
| Este modelo (BYM abliterated) | 8B | 128k (heredado) | Apache 2.0 | Abliterado, sin rechazos declarados |
| unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit | 8B | 128k | Apache 2.0 (segun repo) | Base cuantizado, alineado |
| Mistral-7B-Instruct | 7B | 32k | Apache 2.0 | Alternativa de tamano similar, alineada |

No se dispone de datos de rendimiento comparativos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos de seguridad implica que el modelo puede generar contenido danino, ilegal o peligroso; no es apto para despliegues publicos sin filtros externos.
- Los datos de la model card son autoinformados y presentan inconsistencias (por ejemplo, la divergencia KL declarada frente al umbral citado); no hay validacion independiente.
- Riesgo elevado de alucinacion y de respuestas inseguras al haberse removido los mecanismos de rechazo.
- Sesgos heredados del base Llama 3.1, no mitigados por la ablacion.
- La licencia Apache 2.0 declarada puede no reflejar las restricciones de la licencia original de Llama 3.1 (Llama 3.1 Community License), lo que genera incertidumbre legal para uso comercial.
- El modelo se distribuye como adaptador PEFT sobre el base de Unsloth; la carga requiere descargar ese base ademas del adaptador.
- Idiomas soportados no especificados en la model card; conviene validar el comportamiento multilingue antes de produccion.
- Repositorio con muy baja adopcion (48 descargas, 0 likes) y creado recientemente; sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/Meta-Llama-3_1-8B-Instruct-bnb-4bit-BYM
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Modelo base (Unsloth): https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
