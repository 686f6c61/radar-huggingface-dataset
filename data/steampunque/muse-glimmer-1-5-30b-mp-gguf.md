# steampunque/Muse-Glimmer-1.5-30B-MP-GGUF

## Resumen

Muse-Glimmer-1.5-30B-MP-GGUF es una cuantizacion GGUF de precision mixta (MP, *mixed precision*) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario steampunque el 21 de diciembre de 2026. El modelo base es un transformer denso de tipo RL con capacidad de vision, pensado para procesar entradas multimodales (imagen y texto) y generar texto, segun la model card del autor de la cuantizacion.

El aporte principal de esta variante es la cuantizacion por capas: en lugar de aplicar un unico tipo de cuantizacion a todo el modelo, se asigna un nivel distinto a cada capa (desde Q4_K hasta Q6_K en las capas superiores), con embeddings de tokens y tensores de salida en Q6_K. El resultado es un archivo de 17,6e9 bytes (frente a los 19,2e9 bytes de un Q4_K_M estandar de ggml.org), con una perplejidad reportada de 6,9, disenado para caber completamente en 24 GB de VRAM con margen para el tower de vision y el contexto.

La relevancia practica es inmediata para desarrolladores: la cuantizacion esta optimizada para ejecutarse con offload completo en dos RTX 4070 (via RPC), y el autor publica cifras de rendimiento (25 tokens/s de generacion sin especulacion, hasta 76 tokens/s con el especulador DFLASH2) junto con un asistente DFLASH2 propio para decodificacion especulativa. El repositorio ocupa 46,4 GB e incluye el archivo mmproj necesario para el soporte de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capacidades de vision (segun model card); cuantizacion GGUF de precision mixta por capas |
| Parametros totales | 2.772.159.744 (metadatos del Hub); el repo se etiqueta como 30B y el archivo Q4_E_H mide 17,6e9 bytes |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona presupuestos de KV en tokens (347k+ en F16, 607k+ en Q8_0 en 24 GB) |
| Tipos de cuantizacion | Q4_E_H (definicion extendida por capas): minimo Q4_K, Q5_K y Q6_K en capas superiores; embeddings y output en Q6_K; tambien Q4_K_M y Q8_0/F16 para KV cache |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision y asistente DFLASH2 cuantizado de 1,5 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un "vision capable dense RL model": un transformer denso entrenado con refuerzo (RL) que se usa junto con sus capas de proyector multimedia (mmproj, incluido en el repositorio) para procesar imagenes y texto. La definicion de cuantizacion por capas revela la estructura interna: 52 capas indexadas de 0 a 51 con tensores de atencion (Q, K, V, O), un modulo SSM (identificado como "ssm" en el mapa de tipos de capa) y tensores FFN (ffn, ffn_g, ffn_u, ffn_d), ademas de una fusion QKV controlada por el mapa de tipos. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion de precision mixta por capa: las capas 0-1 usan Q5_K_666/665, las capas 2-27 usan mayoritariamente Q4_K_554/665, las capas 28-47 alternan Q4_K_654/665, y las capas 48-51 escalan a Q5_K_665/666/668 y Q6_K_866. El autor indica que el esquema se optimizo para alcanzar cerca del 100% de exito en un conjunto curado de prompts de razonamiento con muestreo greedy determinista, y que el cambio a embeddings Q6_K (del 21/12/2026) sacrifico el dithering de ruido en los vectores de embedding a cambio de un rendimiento solido en generacion de codigo. Se menciona tambien un especulador DFLASH2 (asistente de decodificacion especulativa) que no comparte contexto con el modelo principal y consume aproximadamente 84k tokens de KV en F16.

## Capacidades

- Generacion de texto conversacional (tag "conversational" y "endpoints_compatible" en el Hub).
- Procesamiento multimodal: imagenes y texto como entrada, texto como salida, mediante el archivo mmproj incluido en el repositorio.
- Razonamiento: el autor evalua el modelo con un conjunto curado de prompts de razonamiento ("goldcoin") y reporta optimizacion para razonamiento greedy determinista.
- Generacion de codigo: la model card cita evaluacion con prompts de HumanEval ("humaneval.txt") y rendimiento "rock solid" en un pequeno conjunto de evaluacion de generacion de codigo.
- Decodificacion especulativa con el asistente DFLASH2: el autor reporta precision de borrador de 0,81 con longitud de bloque 1, 0,72 con 2, 0,61 con 3 y 0,46 con 4, y hasta 0,78 con bloque 4 en el prompt de HumanEval.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el tag de razonamiento y el conjunto goldcoin sugieren capacidades de razonamiento encadenado, pero no se detalla.
- Capacidades multilingues: no disponibles en los metadatos del Hub.
- Capacidades especiales: soporte de vision via mmproj; decodificacion especulativa via DFLASH2.

## Casos de uso

- Asistente de codigo en local: el autor reporta rendimiento solido en prompts de HumanEval con el esquema Q4_E_H y hasta 76 tokens/s con DFLASH2 (bloque 4). Para un entorno de desarrollo con dos RTX 4070 y 24 GB de VRAM, el modelo puede servir de copiloto o generador de funciones en un servidor llama.cpp local.
- Procesamiento de documentos con imagen: el archivo mmproj permite usar el modelo con entradas de imagen y texto, utiles para extraer informacion de capturas de pantalla, diagramas o documentos escaneados en un pipeline local sin depender de APIs en la nube.
- Razonamiento determinista y reproducible: la cuantizacion se optimizo para muestreo greedy en un conjunto de prompts de razonamiento; es adecuada para tareas donde se requiere alta reproducibilidad (evaluation harness, clasificacion con cadena de razonamiento).
- Despliegue en hardware de consumo: el modelo cabe completamente en 24 GB de VRAM (dos RTX 4070 via RPC segun el autor), lo que habilita inferencia privada en estaciones de trabajo sin GPU de datacenter.
- Servidor conversacional compatible con endpoints: el tag "endpoints_compatible" indica que puede servirse detras de una API compatible con el formato de endpoints del Hub, integrable en aplicaciones de chat o backends propios.
- Aceleracion con decodificacion especulativa: dentro de un servidor llama.cpp con el asistente DFLASH2 (1,5 GB cuantizado), se puede casi duplicar la tasa de generacion (de 25 a 48-54 tokens/s segun bloque de borrador), apropiado para aplicaciones interactivas sensibles a latencia.
- Evaluacion comparativa de cuantizaciones: el repo incluye tablas comparativas Q4_K_M frente a Q4_E_H con perplejidad, util para equipos que deciden el compromiso tamano/calidad en despliegues GGUF.

## Benchmarks y rendimiento

El autor publica datos de perplejidad y de rendimiento de inferencia, pero no de benchmarks academicos estandar (MMLU, HumanEval score, GSM8K). La tabla siguiente recoge los datos disponibles en la model card:

| Metrica | Q4_K_M | Q4_E_H |
|---|---|---|
| Tamano | 19,2e9 bytes | 17,6e9 bytes |
| Perplejidad | No disponible | 6,9 |

Rendimiento de inferencia reportado por el autor (CPU Intel 9900K + 2x RTX 4070 via RPC):

| Configuracion | KV | Bloque borrador (ND) | gen tokens/s | Precision de borrador | pp tokens/s |
|---|---|---|---|---|---|
| 2x4070, Q4_E_H | F16 (347k+) | 0 | 25 | - | 650 |
| 2x4070, Q4_E_H | Q8_0 (607k+) | 0 | 25 | - | No disponible |
| 2x4070 + DFLASH2 | F16 (263k) | 1 | 37 | 0,81 | No disponible |
| 2x4070 + DFLASH2 | F16 (263k) | 2 | 48 | 0,72 | No disponible |
| 2x4070 + DFLASH2 | F16 (263k) | 3 | 54 | 0,61 | No disponible |
| 2x4070 + DFLASH2 | F16 (263k) | 4 | 53 | 0,46 | No disponible |
| 2x4070 + DFLASH2 (prompt HumanEval) | F16 (263k) | 4 | 76 | 0,78 | No disponible |

El autor senala que el asistente DFLASH2 ocupa 1,5 GB cuantizado y aproximadamente 84k tokens de KV en F16, y que reduce el presupuesto de contexto disponible en comparacion con especuladores mas pequenos como Qwen3-4 o Gemma4 MTP.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval score, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_E_H mide 17,6e9 bytes; el autor indica que el modelo cabe completamente en 24 GB de VRAM con espacio para el tower de vision y el contexto. El repo total ocupa 46,4 GB (incluye mmproj y otras variantes).
- GPU recomendadas: el autor reporta configuraciones funcionales con 2x RTX 4070 (via RPC) y CPU Intel 9900K. No se han publicado pruebas en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: si, segun el autor, en 24 GB de VRAM (por ejemplo, dos RTX 4070; no se confirma que quepa en una unica GPU de 24 GB como la RTX 4090).
- Opciones de despliegue: llama.cpp (servidor downstream citado por el autor), con soporte de RPC para repartir capas entre GPUs. No se mencionan vLLM, Ollama ni TGI en la informacion disponible, aunque el formato GGUF es compatible con motores que lo soporten.
- Latencia y throughput estimados: 25 tokens/s de generacion sin especulacion y 650 tokens/s de prompt processing en 2x RTX 4070; hasta 76 tokens/s con DFLASH2 en el prompt de HumanEval. La decodificacion especulativa del autor usa bloques fijos de ND tokens.
- Presupuesto de KV: 347k+ tokens en F16 o 607k+ en Q8_0 sin tower de vision; con tower de vision, 200k+ (F16) o 316k+ (Q8_0); con DFLASH2, aproximadamente 263k tokens en F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| steampunque/Muse-Glimmer-1.5-30B-MP-GGUF (Q4_E_H) | 2.772.159.744 en metadatos Hub; etiquetado 30B | No disponible (347k+ tokens KV en F16 en 24 GB) | PPL 6,9; 25-76 tokens/s en 2x4070 | apache-2.0 | Hugging Face, 4.324 descargas |
| Q4_K_M ggml.org del mismo modelo base | Etiquetado 30B | No disponible | PPL no disponible; tamano 19,2e9 bytes | apache-2.0 (heredada del base segun el repo) | Referenciada en la model card |
| meta-models/Muse-Glimmer-1.5-30B (base) | Pesos completos; parametros exactos no disponibles | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos comparativos con otros modelos de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada; la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base no documenta analisis de sesgos.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion. El autor senala que un prompt ambiguo del conjunto de pruebas falla con embeddings Q6_K (aunque lo atribuye a razonamiento incorrecto con respuesta acertada, no a degradacion real).
- Limitaciones de contexto: la ventana maxima no esta documentada; el presupuesto de KV depende de la configuracion (F16 frente a Q8_0) y se reduce con el tower de vision y con el asistente DFLASH2 (263k tokens en F16).
- Restricciones de licencia: apache-2.0 en el repo de cuantizacion; conviene verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, que no esta disponible en la informacion proporcionada.
- Caveats para produccion: la cuantizacion esta optimizada para muestreo greedy determinista en un conjunto de prompts curado; el comportamiento en muestreo estocastico y en otros dominios no esta validado. El rendimiento se ha medido en un servidor llama.cpp con un especulador DFLASH2 custom (desarrollado por el autor con asistencia de Qwen4 35B A3B segun la model card), lo que puede no ser reproducible con versiones estandar de llama.cpp. El DFLASH2 consume 1,5 GB cuantizado y aproximadamente 84k tokens de KV en F16, con precision de borrador que cae del 0,81 (bloque 1) al 0,46 (bloque 4). Los numeros de throughput corresponden a un hardware concreto (9900K + 2x RTX 4070 via RPC) y no se generalizan a otras configuraciones.
- Inconsistencia de etiquetado: el nombre indica 30B pero los metadatos del Hub registran 2.772.159.744 parametros de pesos completos; conviene verificar el tamano real antes de planificar recursos.
- Idiomas: no se documenta el conjunto de idiomas soportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/Muse-Glimmer-1.5-30B-MP-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Prompts de prueba (goldcoin): https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompts de prueba (humaneval): https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
