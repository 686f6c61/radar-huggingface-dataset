# rvindra/Qwenputer-2B-SPSQ-RL

## Resumen

Qwenputer-2B-SPSQ-RL es un ajuste fino (SFT + RL) del modelo Qwen3.5-2B de 2 mil millones de parametros, desarrollado por el usuario rvindra, que incorpora una CPU RISC-V de 32 bits (rv32im_zba) con un coprocesador de enteros grandes de 62 digitos compilada directamente en los pesos del modelo. El resultado es un modelo de lenguaje que delega de forma nativa los calculos aritmeticos multi-paso a esa CPU embebida en lugar de intentar resolverlos "de cabeza", lo que dispara su precision en problemas matematicos de enunciado.

El problema que resuelve es concreto: los modelos pequenos de 2B fallan masivamente en aritmetica cuando se les fuerza a razonar sin herramientas, agotando el presupuesto de tokens sin cerrar el bloque de razonamiento. Este ajuste elimina las heuristicas de decodificacion del modelo base y ensena al modelo a invocar su herramienta interna `calc`, logrando un 70,43 % en GSM8K completo frente al 6,07 % del Qwen3.5-2B original.

Es relevante ahora porque demuestra una via poco explorada: compilar capacidades deterministas (una ALU y un coprocesador bignum) dentro de los pesos de un transformer pequeno y entrenarlo con RLVR para que las use de forma fiable, con cero desajustes de sincronia en 25,39 millones de tokens de traza RISC-V verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con capas Gated DeltaNet; CPU RISC-V rv32im_zba compilada en pesos |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (group-128), pesos exportados en 4 bits con activaciones de 16 bits |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 3,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer de 2B parametros con capas Gated DeltaNet, sobre el que se ha compilado una CPU RISC-V de 32 bits (rv32im_zba) junto con un coprocesador de enteros grandes de 62 digitos. El modelo invoca esta CPU mediante una herramienta interna `calc` que ejecuta en lockstep con la generacion de tokens; las trazas RISC-V se verifican token a token, con cero desajustes en 25,39 millones de tokens de traza.

El entrenamiento consta de dos fases. Primero, SFT con adaptadores LoRA sobre trayectorias de razonamiento multi-paso verificadas en las que los subpasos numericos se delegan a `calc`; se aplica enmascaramiento de propiedad a nivel de token para supervisar solo el razonamiento del modelo, la sintaxis de llamada a herramienta y las respuestas finales, enmascarando los tramos de prompt y de `<tool_response>` emitidos por el firmware. Despues, RLVR con rollouts on-policy de grupo, entrenado directamente con cuantizacion straight-through W4A16 para que el comportamiento de la politica coincida con los pesos de 4 bits exportados; la recompensa combina correccion exacta de la respuesta, delegacion verificada a `calc`, terminacion limpia dentro del presupuesto y un ancla KL para preservar el comportamiento linguistico general. Los 168 modulos LoRA entrenados se fusionan de vuelta en los pesos W4A16 group-128 con todas las heuristicas de decodificacion desactivadas (`heuristic_decoding: false`).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico multi-paso con delegacion nativa a la CPU RISC-V embebida (95,5 % de tasa de delegacion verificada, 2,95 llamadas a `calc` por problema).
- Modo de razonamiento explicito dentro de `` con cierre limpio del bloque (99,4 % de cierre en el presupuesto de 768 tokens).
- Tool calling interno mediante la herramienta `calc`, ejecutada en lockstep con los pesos del modelo.
- Aritmetica de enteros grandes de hasta 62 digitos gracias al coprocesador bignum.
- Capacidad de ejecucion de codigo RISC-V rv32im_zba dentro del propio modelo.
- No se documentan capacidades de vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso

- Resolucion de problemas aritmeticos de enunciado en produccion: el modelo delega los subpasos numericos a su CPU interna y cierra el razonamiento en unos 372 tokens de media, frente a los 760 del base, lo que reduce coste por consulta en entornos de alto volumen.
- Tutoria educativa de matematicas: puede mostrar el desglose de un problema paso a paso y ejecutar cada operacion de forma verificable, lo que permite auditar el calculo intermedio.
- Generacion de pipelines de calculo reproducible: al ejecutar aritmetica en una CPU determinista embebida, los resultados son verificables por traza, util en entornos donde se exige trazabilidad del calculo.
- Investigacion en neurosimbolico y modelos con herramientas compiladas: sirve como referencia reproducible para estudiar la fusion de capacidades deterministas en pesos de transformer pequenos.
- Despliegue en hardware de bajos recursos: con 3,0 GB de repo y pesos W4A16, cabe en GPUs de consumo y en entornos edge donde un modelo mayor no es viable.
- Evaluacion de tecnicas RLVR con cuantizacion straight-through: el modelo documenta el flujo completo SFT + RLVR sobre pesos de 4 bits, util como caso de estudio metodologico.
- Prototipado de agentes con tool calling interno: el patron de delegacion verificada con recompensas de terminacion limpia es replicable en otros dominios con herramientas deterministas.

## Benchmarks y rendimiento

Evaluacion sobre los conjuntos completos GSM8K y GSM-Hard (2.638 problemas), decodificacion greedy, `enable_thinking=True`, presupuesto de 768 tokens y `heuristic_decoding=False`.

| Benchmark | Problemas | Qwen3.5-2B (BF16) | SPSQ-2B (pre-SFT) | Qwenputer-2B-SPSQ-RL |
|---|---:|---:|---:|---:|
| GSM8K completo | 1.319 | 6,07 % | 10,54 % | 70,43 % |
| GSM-Hard completo | 1.319 | 1,21 % | 2,96 % | 60,80 % |
| Global | 2.638 | 3,64 % | 6,75 % | 65,62 % |
| Held-out | 200 | 1,50 % | 6,00 % | 62,50 % |

Con presupuesto de 4.096 tokens sobre 200 problemas held-out:

| Modelo | GSM8K (100) | GSM-Hard (100) | Global (200) | Tokens medios | Cierra `` | Impactos de tope | Delega |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3.5-2B | 23,0 % | 2,0 % | 12,5 % | 3.733,8 | 13,0 % | 87,0 % | 0,0 % |
| Baseline SPSQ-2B | 10,0 % | 2,0 % | 6,0 % | 3.863,3 | 6,5 % | 93,5 % | 0,0 % |
| Qwenputer-2B-SPSQ-RL | 73,0 % | 52,0 % | 62,5 % | 421,2 | 98,5 % | 1,5 % | 96,5 % |

Uso de tokens sobre 2.638 problemas: media de 372,4 tokens (mediana 352, P95 592), frente a 760,4 del base y 747,5 del SPSQ pre-SFT. Delegacion verificada del 95,5 % (2.518 problemas), 7.773 llamadas a `calc` (2,95 por problema) y solo 1,6 % de aritmetica manual en el razonamiento.

## Requisitos de hardware

- VRAM estimada: los pesos W4A16 ocupan aproximadamente 1,5-2 GB; con overhead de activaciones y KV cache, el modelo cabe en torno a 3-4 GB de VRAM en inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. En A100/H100 el modelo queda sobredimensionado en memoria y el cuello de botella sera el throughput.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con 4 GB o mas (RTX 3050 en adelante).
- Opciones de despliegue: transformers (libreria declarada), con soporte de endpoints compatibles segun los tags; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de pesos compilados con CPU embebida hace probable que requiera el runtime especifico del autor.
- Latencia y throughput: no disponibles. Los datos de tokens por problema (media 372,4) permiten estimar el coste de generacion, pero no se publican metricas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | GSM-Hard | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwenputer-2B-SPSQ-RL | 2B (W4A16) | no disponible | 70,43 % | 60,80 % | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2B | no disponible | 6,07 % | 1,21 % | Apache 2.0 | Hugging Face |
| SPSQ-2B (pre-SFT) | 2B (W4A16) | no disponible | 10,54 % | 2,96 % | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados en la model card; no se dispone de datos de otros modelos de 2B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- El rendimiento esta especializado en aritmetica de enunciado: no se publican resultados en otras tareas (codigo, conocimiento general, razonamiento no numerico).
- La CPU RISC-V embebida y el formato de pesos compilado implican dependencia del runtime del autor; la portabilidad a otros frameworks de inferencia no esta garantizada.
- El modelo depende de la herramienta interna `calc`; fuera del entorno de ejecucion previsto, la delegacion puede fallar.
- Riesgo de alucinacion en dominios no cubiertos por el entrenamiento SFT/RLVR; no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El ancla KL se usa para preservar el comportamiento linguistico general, pero no se cuantifica la degradacion en tareas ajenas a las matematicas.
- Presupuesto de tokens recomendado de 768; con presupuestos mayores el modelo mantiene la precision pero el coste aumenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rvindra/Qwenputer-2B-SPSQ-RL
- Modelo base pre-SFT: https://huggingface.co/rvindra/Qwen3.5-2B-Qwenputer-SPSQ
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
