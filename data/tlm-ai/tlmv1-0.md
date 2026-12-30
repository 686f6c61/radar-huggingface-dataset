# TLM-AI/TLMv1.0

## Resumen
TLM v1.0 es un modelo de lenguaje causal compacto desarrollado por TLM-AI, orientado a ruso e inglés y disenado para conversacion, programacion y tareas de agentes con soporte estructurado de llamadas a herramientas. Emplea una arquitectura hibrida decoder-only que combina bloques de atencion con agrupacion de cabezas clave/valor (GQA) y bloques de mezcla convolucional con compuerta (Gated Conv Mixer), sumando 400 869 120 parametros.

El modelo se esta entrenando desde cero con un objetivo de 3 000 millones de tokens; a la fecha de la informacion disponible (28 de diciembre de 2026) alcanzo el paso 1250 de 91 553, con un mejor rendimiento de validacion de 2,8653 de perdida y perplejidad 17,55 en el paso 1200. Se trata, por tanto, de un punto de control temprano cuyo estado de calidad es todavia basico.

Su relevancia radica en la sencillez de despliegue: con menos de 1 GB en FP16, su ventana de contexto de 2048 tokens y su licencia Apache 2.0, es un candidato practico para prototipado en recursos limitados, pruebas de modelos hibridos ligeros y experimentos con llamadas a herramientas, aunque no para produccion exigente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal LM hibrida: bloques de atencion GQA alternados con Gated Conv Mixer |
| Parametros totales | 400 869 120 (400,87 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible de forma oficial; la informacion solo menciona pesos FP32, FP16/BF16 y GGUF F16 |
| Idiomas soportados | Ruso y ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`state_dict`), NPZ (FP16) y GGUF v3 (F16, con tokenizador embebido) |

Detalles adicionales: 20 bloques en total, dimension oculta 1280, tamano FFN 3520 con SwiGLU, 20 cabezas de consulta y 4 cabezas clave/valor de 64 dimensiones, tokenizador BPE a nivel de byte con 32 768 tokens, codificacion posicional RoPE, normalizacion RMSNorm y embeddings y cabeza LM con pesos compartidos. El peso canonico sin optimizador ocupa aproximadamente 1,60 GB en FP32 y alrededor de 0,80 GB en FP16/BF16.

## Arquitectura y entrenamiento

Los bloques pares (indices 0, 2, ..., 18) implementan atencion GQA con 20 cabezas de consulta y 4 de clave/valor, mascara causal, RoPE y atencion escalar de producto punto de PyTorch. Los bloques impares incorporan un Gated Conv Mixer: una proyeccion punto a punto de `d_model` a `2*d_model` separa contenido y compuerta, aplica una convolucion causal en profundidad (`Conv1d`, kernel de tamano 4), combina con `SiLU(content) * sigmoid(gate)` y proyecta la salida. La mitad de los bloques calcula atencion de forma cuadratica en la longitud y la otra mitad usa una mezcla convolucional lineal, mientras el MLP SwiGLU permanece en todos los bloques. Antes de cada mezclador y MLP hay RMSNorm de pre-normalizacion, con conexiones residuales tras cada subbloque.

El objetivo de entrenamiento es prediccion del siguiente token con 3 000 millones de tokens. El proceso usa una Tesla T4 de 15,6 GB, autocast en FP16 con GradScaler, `torch.compile`, atencion SDPA eficiente en memoria, secuencia de 512 tokens, micro-lote 8 y acumulacion de gradiente 8 (32 768 tokens por paso), aproximadamente 5500 tokens por segundo. El optimizador es AdamW8bit con tasa de aprendizaje 4,5e-4, planificador WSD (calentamiento de 250 pasos, `decay_frac` 0,2, tasa minima 4,5e-5), `weight_decay` 0,1, betas (0,9, 0,95), recorte de gradiente 1,0 y semilla 42. Se guardan puntos de control cada 50 pasos y se evalua cada 100.

Los datos consisten en 212 000 000 tokens unicos de entrenamiento (488 598 registros) y 3 200 000 de validacion (4936 registros), en una mezcla de 40 % conversacion, 35 % codigo y 25 % agentes, intercalada por bloques de 1 millon de tokens. Las fuentes incluyen oasst1, smol-smoltalk, 16 subconjuntos de Orca AgentInstruct, Magicoder-OSS-Instruct-75K, CodeAlpaca-20k, codeparrot-clean filtrado por licencias, glaive-function-calling-v2 y toucan_sft. Para conversaciones se enmascara la perdida salvo en tokens del asistente; para codigo bruto se aplica perdida completa. El tokenizador BPE se entreno desde cero con tokens especiales como `<|im_start|>`, `<|im_end|>`, `<|tool_call|>` y `<|tool_result|>`, y un formato de chat encabezado con `<|im_start|>role`.

## Capacidades
- Generacion de texto autoregresiva con ventana de contexto de 2048 tokens.
- Conversacion estructurada mediante formato de chat con roles system, user, assistant y tool.
- Llamadas a herramientas o funciones con sintaxis explicita `<|tool_call|>` y resultados mediante `<|tool_result|>`.
- Razonamiento multi-paso orientado a agentes, reforzado por el 25 % de datos de agentes en la mezcla.
- Generacion de codigo y soporte de edicion con tokens de relleno en medio (FIM), aunque sin metricas publicadas de calidad.
- Capacidades multilingues limitadas al ruso y al ingles.
- No dispone de capacidades de vision, audio, modo de pensamiento explicito ni recuperacion aumentada integrada.

## Casos de uso
- Prototipado de agentes con llamadas a herramientas: el modelo permite ensayar ciclos de peticion, ejecucion y respuesta usando los tokens de llamada y resultado dentro del contexto de 2048 tokens, util para validar disenos de agente antes de escalar a modelos mayores.
- Prototipado de atencion al cliente en ruso o ingles: con su formato de roles y 2048 tokens puede gestionar conversaciones breves de varios turnos en entornos de prueba, siempre que se asuma la calidad basica del punto de control.
- Generacion de codigo en entornos de desarrollo con pocos recursos: al ocupar menos de 1 GB en FP16 puede ejecutarse en portatiles y servir para autocompletado o respuesta a peticiones sencillas en pipelines locales de CI.
- Experimentacion con arquitecturas hibridas: su alternancia de atencion GQA y Conv Mixer permite comparar coste y calidad frente a transformers puros en entornos academicos o de investigacion.
- Evaluacion de tokenizadores y formatos de chat propios: el modelo expone un tokenizador BPE de 32 768 tokens y una plantilla con marcadores especificos que puede reutilizarse para estudiar el efecto del formato en tareas de razonamiento y herramientas.
- Ejecucion local con GGUF en CPU o GPU de gama baja: el archivo F16 de aproximadamente 803 MB permite realizar inferencias en estaciones modestas y validar flujos con llama.cpp, antes de decidir si merece la pena invertir en un modelo mayor.
- Generacion aumentada de codigo con recuperacion en dominios concretos: al admitir instrucciones y contexto corto, puede emplearse como generador barato en tareas repetitivas como transformar fragmentos o producir funciones simples a partir de especificaciones breves.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta evolucion de perdida de validacion durante el entrenamiento:

| Paso | val_loss | Perplejidad |
|---|---:|---:|
| 500 | 3,7696 | 43,4 |
| 600 | 3,4756 | 32,3 |
| 700 | 3,3035 | 27,2 |
| 800 | 3,1705 | 23,8 |
| 900 | 3,0709 | 21,6 |
| 1000 | 2,9887 | 19,9 |
| 1100 | 2,9143 | 18,4 |
| 1200 | 2,8653 | 17,55 |

El punto de control exportado corresponde al paso 1200 (39 321 600 tokens, 1,31 % del objetivo). No hay metricas de MMLU, HumanEval, GSM8K ni de otras tareas evaluadas.

## Requisitos de hardware
- Inferencia en FP16/BF16 con unos 0,80 GB de pesos, aproximadamente 9,1 GB de VRAM durante el entrenamiento con activaciones; la inferencia con contexto corto requiere bastante menos.
- Cabe con holgura en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, incluso con cuantizacion a 8 o 4 bits si se genera con herramientas compatibles, aunque el autor solo publica GGUF F16.
- GPU de centro de datos como A100, H100 o T4 pueden ejecutarlo sobradamente; la T4 de 15,6 GB usada en entrenamiento demuestra que la inferencia es viable en equipos modestos.
- Despliegue previsto con llama.cpp u otras herramientas compatibles con GGUF, y carga directa en PyTorch mediante `TLMForCausalLM.from_checkpoint()`. No se confirma soporte de vLLM, Ollama o TGI.
- Rendimiento de entrenamiento medido: alrededor de 5500 tokens por segundo en una T4 a secuencia 512. No se informa de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado y disponibilidad |
|---|---:|---:|---|---|---|
| TLM v1.0 | 400,87 M | 2048 | Hibrida: GQA + Gated Conv Mixer | Apache 2.0 | Entrenamiento en curso, paso 1250/91 553; pesos FP16 y GGUF en drive externo |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables especificos de la misma categoria y tamano dentro de la informacion proporcionada.

## Limitaciones y advertencias
- El entrenamiento esta incompleto: solo se ha procesado aproximadamente el 1,37 % del objetivo de 3 000 millones de tokens. La propia model card indica que la calidad de generacion es todavia basica.
- Las perdidas de validacion de 2,8653 y perplejidad 17,55 reflejan un ajuste insuficiente y probablemente errores gramaticales, incoherencias y alucinaciones frecuentes.
- Sin evaluacion estandarizada de sesgos, seguridad, seguimiento de instrucciones ni fiabilidad de llamadas a herramientas.
- Cobertura linguistica limitada a ruso e ingles; no hay soporte de espanol.
- Ventana de contexto de 2048 tokens, insuficiente para tareas que requieran contexto largo o codigo extenso.
- Los pesos publicados son preliminares, estan alojados fuera de Hugging Face (Google Drive) y no se garantiza su permanencia; puede haber divergencia con el codigo del repositorio.
- No se documentan procesos de alineacion como RLHF o DPO, por lo que son esperables respuestas poco seguras o no ajustadas a directrices.
- Aunque la licencia Apache 2.0 permite uso comercial, el estado de entrenamiento y la falta de benchmarks desaconsejan usarlo en produccion sin evaluacion propia.
- La arquitectura hibrida confronta atencion cuadratica y convolucion causal con compuerta, lo que puede traducirse en comportamiento desigual en tareas que requieran atencion de largo alcance.
- No se documentan cuantizaciones oficiales distintas de F16 en GGUF, por lo que las opciones de despliegue estan mas acotadas que en modelos con formatos GGUF Q4/Q8.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TLM-AI/TLMv1.0
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
