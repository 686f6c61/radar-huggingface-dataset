# XOPC/RWKV7-Extended-1.5B-v2.0

## Resumen

RWKV7-Extended 1.5B v2.0 es un ajuste fino del modelo base RWKV7-G1k-1.5B-20260930, publicado por el usuario XOPC en Hugging Face. Se presenta como una arquitectura recurrente hibrida que anade a RWKV-7 un sistema de memoria sesional multicontorno, con adaptadores LoRA duales y un entrenamiento de refinamiento mediante GRPO (Group Relative Policy Optimization). El modelo esta orientado a tareas de razonamiento y a la retencion de informacion a lo largo de sesiones largas, un punto debil clasico de las arquitecturas puramente recurrentes.

La propuesta tecnica combina varios componentes: un contorno simbolico con automata de sufijos en C++17 (token ROSA) y un engram de sesion predictivo, una capa de memoria semantica y episodica basada en ColBERT con bus de 768 dimensiones, un buffer circular VCRO y mecanismos de lectura como MAC Residual Readout y una cabeza Pointer-Generator de copia. El objetivo declarado es mejorar el razonamiento de multiples pasos y la fidelidad de copia de contexto sin disparar el coste computacional de un transformer denso equivalente.

El modelo es relevante para quienes investigan alternativas a la atencion cuadratica y buscan arquitecturas recurrentes con memoria externa. Sin embargo, la informacion publicada es muy limitada: no hay licencia declarada, no se especifican idiomas, el pipeline no esta definido y el repositorio apenas ocupa 0,3 GB, lo que sugiere que los pesos del adaptador se distribuyen por separado del checkpoint base. La evaluacion publicada se limita a un test propio de 25 tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente hibrida) con memoria sesional multicontorno, Dual-LoRA y GRPO |
| Parametros totales | 1.5B (modelo base); adaptadores LoRA adicionales (r=16 en capas 0-5, r=32 en capas 6-23) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y W8A16 (mencionados en la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt` para el adaptador); checkpoint base en formato nativo RWKV |

## Arquitectura y entrenamiento

El modelo parte de RWKV-7, una arquitectura recurrente con formulacion de atencion lineal que sustituye la atencion cuadratica por una recurrencia con estado. Sobre esa base, XOPC anade un sistema de "memoria extendida" compuesto por un contorno simbolico (token ROSA implementado como automata de sufijos en C++17 y un engram de sesion predictivo dinamico), una memoria semantica y episodica v4.6 con ColBERT M+ sobre un bus de 768 dimensiones, un buffer circular VCRO y una FIFO en VRAM. La lectura de esa memoria se realiza mediante MAC Residual Readout en las capas 15 y 22, y una cabeza Pointer-Generator Copy Head v2 que permite copiar fragmentos del contexto de entrada.

El ajuste se realiza con Dual-LoRA de rangos distintos segun la profundidad de la red y se refina con GRPO, una variante de optimizacion por politica relativa que suele emplearse para mejorar el razonamiento. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. Tampoco se detalla la innovacion de decodificacion especulativa ni el mecanismo exacto de integracion entre el estado recurrente y la memoria externa.

## Capacidades

- Generacion de texto autoregresiva sobre arquitectura recurrente RWKV-7.
- Razonamiento de multiples pasos, reforzado mediante entrenamiento GRPO.
- Memoria sesional: retencion de informacion entre turnos mediante el bus de memoria y el engram de sesion.
- Copia fiel de contexto gracias a la cabeza Pointer-Generator Copy Head v2.
- Soporte de tool calling y function calling: no disponible en la informacion publicada.
- Soporte de agentes: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible; la model card esta redactada en ruso e ingles, pero no se declaran idiomas soportados.
- Capacidades especiales: memoria semantica y episodica, contorno simbolico, modo de cuantizacion W8A16.

## Casos de uso

- Razonamiento sobre documentos largos: el bus de memoria de 768 dimensiones y el engram de sesion permiten mantener el hilo de un analisis a lo largo de varios turnos, util para resumenes iterativos o auditoria de contratos.
- Asistentes conversacionales con estado: al ser una arquitectura recurrente, el coste por token no crece con la longitud de la conversacion, lo que facilita desplegar chatbots de sesion larga en hardware modesto.
- Extraccion y copia de entidades: la Pointer-Generator Copy Head v2 esta pensada para tareas de copia literal (nombres, cifras, referencias), adecuada para generacion de informes a partir de plantillas.
- Procesamiento en streaming: el estado recurrente permite alimentar tokens de forma continua sin recalcular el contexto completo, util en transcripcion o monitorizacion en tiempo real.
- Investigacion en arquitecturas recurrentes: sirve como banco de pruebas para comparar RWKV-7 con memoria externa frente a transformers de tamano similar en tareas de razonamiento.
- Despliegue en GPU de consumo: con 1.5B parametros y cuantizacion W8A16 alcanza 125-131 tok/s en una RTX 3060 de 12 GB, lo que permite prototipado local sin infraestructura dedicada.
- Evaluacion de tecnicas GRPO: el modelo documenta su pipeline de refinamiento, lo que lo hace util para reproducir experimentos de optimizacion por politica relativa sobre modelos recurrentes.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al test propio "Simple Test Extended" de 25 tareas con decodificacion greedy:

| Modelo / configuracion | Precision | Resultado |
|---|---|---|
| RWKV7-Extended v2.0 (BF16, Reset) | BF16 | 14/25 (56.0%) |
| RWKV7-Extended v2.0 (W8A16, Reset) | W8A16 | 15/25 (60.0%) |

Throughput medido en una RTX 3060 de 12 GB:

| Configuracion | Batch | Throughput |
|---|---|---|
| BF16 | B=1 | 85.1 tok/s |
| W8A16 | B=1 | 125.4-131.9 tok/s |
| W8A16 | B=8 | 564-682 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.5B en BF16 ocupa aproximadamente 3 GB de pesos; en W8A16 baja a unos 1,5-2 GB. La memoria semantica y el buffer VCRO anaden consumo adicional no cuantificado en la informacion disponible.
- GPU recomendadas: RTX 3060 12 GB es la referencia medida por el autor; tambien cabe en RTX 4060 Ti, RTX 4070 y superiores. Para lotes grandes (B=8) conviene al menos 12-16 GB.
- Cabe en GPU de consumo: si, con 8-12 GB de VRAM es suficiente para inferencia en BF16 o W8A16 a batch 1.
- Opciones de despliegue: el autor proporciona un script de evaluacion en PyTorch (`benchmarks/eval_simple_test.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que RWKV-7 requiere su propio runtime.
- Latencia y throughput: 85,1 tok/s en BF16 y 125,4-131,9 tok/s en W8A16 a batch 1; 564-682 tok/s a batch 8 en W8A16 sobre RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RWKV7-Extended 1.5B v2.0 | 1.5B + LoRA | no disponible | no disponible | Hugging Face (adaptador) |
| RWKV7-G1k-1.5B-20260930 (base) | 1.5B | no disponible | no disponible | Hugging Face |
| Alternativas transformer de ~1.5B | ~1.5B | 4k-32k tipico | variable | Amplia |

No se dispone de datos de rendimiento comparables con otros modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; es un bloqueo critico para produccion.
- No se especifican los idiomas soportados ni la composicion del dataset de entrenamiento, por lo que el comportamiento multilingue es incierto.
- El unico benchmark publicado es un test propio de 25 tareas, insuficiente para extrapolar rendimiento general; no hay resultados en MMLU, HumanEval ni GSM8G.
- El modelo requiere el checkpoint base `RWKV7-G1k-1.5B-20260930` y el codigo del proyecto, que no se distribuye en el repositorio de Hugging Face; el adaptador solo no es autosuficiente.
- La model card esta parcialmente en ruso, lo que puede dificultar la reproducibilidad para equipos que no lo lean.
- Riesgo de alucinacion no cuantificado; la cabeza de copia mitiga errores de fidelidad pero no los elimina.
- Los componentes de memoria (ColBERT, VCRO, engram) anaden complejidad operativa y consumo de VRAM no documentado.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/XOPC/RWKV7-Extended-1.5B-v2.0
- Modelo base: https://huggingface.co/RWKV/RWKV7-G1k-1.5B-20260930
- Repositorio oficial de RWKV: no disponible en la informacion proporcionada
- Paper de RWKV-7: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
