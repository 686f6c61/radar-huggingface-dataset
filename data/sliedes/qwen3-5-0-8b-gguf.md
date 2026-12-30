# sliedes/Qwen3.5-0.8B-GGUF

## Resumen
Qwen3.5-0.8B-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-0.8B, preparada por el usuario sliedes para su uso en llama.cpp estandar. El modelo base, Qwen/Qwen3.5-0.8B, es un modelo de tipo conversacional con 772.845.888 parametros completos segun los metadatos del Hub, aunque su arquitectura concreta, contexto y datos de entrenamiento no se detallan en la informacion disponible.

El archivo principal, `Qwen3.5-0.8B-D-Q3_K_XL.gguf`, ocupa 0.508 GB (unos 0.5 GB) y emplea cuantizacion dinamica: cada tensor tiene su propio tipo, con 5.00 bits por peso en las capas internas y una codificacion mas compacta de los embeddings. El autor reporta una divergencia KL (KL divergence) respecto al modelo original (BF16) de 0.016 nats por token en texto web, inferior a la obtenida con herramientas alternativas al mismo tamano.

La relevancia de esta ficha radica en que cuantiza un modelo de menos de 0.8 GB a un archivo de ~0.5 GB manteniendo buena fidelidad al modelo original, util para entornos con recursos muy limitados. No obstante, el propio autor advierte que en tareas de tool calling el archivo es claramente peor que el original y recomienda modelos mayores para esos usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 772.845.888 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q3_K_XL dinamico (5.00 bits por peso en capas internas) |
| Idiomas soportados | no disponible (el autor reporta evaluacion en cinco idiomas sin listarlos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada (no se indica si es transformer, MoE, hibrido ni su mecanismo de atencion). El modelo base se identifica como Qwen/Qwen3.5-0.8B, conversacional, y los metadatos registran 772.845.888 parametros totales. Tampoco se describe el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO), por lo que estos datos se marcan como no disponibles.

La innovacion destacable de esta ficha reside en el proceso de cuantizacion: sliedes describe un metodo dinamico ("D" en el nombre del archivo) donde cada tensor recibe su tipo propio, con calibracion sobre una mezcla que incluye texto web multilingue, codigo, matematicas, respuestas del propio modelo y prompts de codigo con sus respuestas. El autor indica que un informe tecnico y una implementacion depurada estan en preparacion. Un detalle relevante: la mezcla de calibracion de este archivo no incluye respuestas con thinking activado, segun se indica en la model card.

## Capacidades
- Generacion de texto conversacional en formato de chat.
- Razonamiento de tipo thinking, con modo de pensamiento activado y desactivado (la model card menciona las etiquetas think como parte del comportamiento del modelo base).
- Conocimiento general y resolución de tareas tipo MMLU-Pro (medido en 24.7% frente a 25.2% del original).
- Razonamiento matematico basico (GSM8K: 46.9% frente a 50.1% del original).
- Seguimiento de instrucciones (IFEval: 51.6% frente a 53.6% del original).
- Tool calling / function calling, aunque con penalizacion notable respecto al original (BFCL: 57.2% frente a 64.0%).
- Capacidades multilingues: el autor menciona evaluacion en texto web de cinco idiomas, aunque no se especifican cuales ni se detalla el rendimiento por idioma.
- Compatible con endpoints y despliegue en llama.cpp.

## Casos de uso
- Chat local en equipos con poca memoria: el archivo de 0.508 GB permite ejecutar un modelo conversacional en llama.cpp en portatiles o dispositivos con 1-2 GB de RAM, adecuado para prototipos y uso personal.
- Pruebas rapidas de pipelines de LLM: permite validar integraciones de chat y flujos basicos sin consumir mas de medio gigabyte de disco.
- Aplicaciones embebidas con presupuesto de almacenamiento minimo: por su tamano, cabe en entornos donde no es viable cargar un modelo de 1.5 GB.
- Generacion de texto sencilla sin requisitos de tool calling: turnos cortos y tareas de completado de texto, evitando agentes complejos.
- Evaluacion comparativa de metodos de cuantizacion: su KL divergence documentada (0.016 nats por token) lo hace util como referencia en estudios de cuantizacion dinamica.
- Experimentos academicos sobre degradacion de capacidades: los datos de MMLU-Pro, GSM8K, IFEval y BFCL frente al original permiten ilustrar el impacto de cuantizar a 0.5 GB.
- Sesiones de agente en texto plano (con thinking desactivado): el autor reporta que la tasa de turnos cortados del archivo cuantizado (12,7%) es casi identica a la del original (12,9%).

## Benchmarks y rendimiento
Los datos provienen de la model card, con thinking desactivado y mismas configuraciones para todos los archivos. Precisión en porcentaje.

| Archivo | Tamano | MMLU-Pro | GSM8K | IFEval | Tool calls (BFCL) |
|---|---|---|---|---|---|
| Original (BF16) | 1.558 GB | 25.2 | 50.1 | 53.6 | 64.0 |
| sliedes Q3 | 0.508 GB | 24.7 | 46.9 | 51.6 | 57.2 |
| llama.cpp tool, mezcla del autor | 0.508 GB | 24.3 | 46.3 | 51.8 | 60.4 |
| llama.cpp tool, web/codigo/mates | 0.508 GB | no ejecutado | no ejecutado | no ejecutado | 58.7 |
| Unsloth Q3, mayo | 0.508 GB | no ejecutado | no ejecutado | no ejecutado | 40.5 |
| Unsloth Q8_0 | 0.812 GB | 25.1 | 49.9 | 54.3 | 64.9 |

Divergencia KL como razon respecto a alternativas (por debajo de 1 indica mayor fidelidad del archivo de sliedes):

| Metrica | Frente a llama.cpp (mejor archivo) | Frente a Unsloth mayo | Frente a Unsloth marzo |
|---|---|---|---|
| Texto web en cinco idiomas, codigo y matematicas | 0.56–0.58 | 0.157 | 0.165 |
| Chats propios, thinking activado | 0.64–0.77 | 0.186 | 0.195 |
| Chats propios, thinking desactivado | 0.61–0.78 | 0.176 | 0.185 |
| Prompts de codigo, thinking desactivado | no disponible | 0.167 | no disponible |
| Transcripciones de agente | no disponible | 0.187 | 0.199 |

Otros resultados: la fraccion de los primeros 32 tokens identicos al original (700 prompts de codigo y documentos largos) es de 8,3% (thinking off) y 22,6% (thinking on) frente a 0,3% y 2,3% de Unsloth mayo. En tool calls, el archivo de sliedes responde en texto donde se necesita una llamada 302 veces de 1000, frente a 211 del original y 500 de Unsloth Q3.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente 0.5 GB para el archivo de pesos, mas overhead de llama.cpp (unos 0.1-0.3 GB adicionales segun contexto y backend). Total practico: 1-2 GB de memoria.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (RTX 3050, GTX 1050 Ti, RTX 4060, etc.). Tambien funciona exclusivamente en CPU.
- Cabe en GPUs de gama entrada y en dispositivos ARM; con 0.508 GB es uno de los GGUF mas ligeros del catalogo de modelos Qwen3.5.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`), Ollama (importando el GGUF), y LM Studio como interfaz. Tambien es compatible con `endpoints_compatible` segun las etiquetas del Hub.
- Latencia y throughput: no se reportan cifras exactas de tokens/segundo en la informacion disponible.
- Alternativa recomendada por el autor: si se dispone de 1.2 GB, su Q3 de Qwen3.5-2B saca entre 8 y 22 puntos mas en las cuatro tareas evaluadas.

## Comparativa con modelos similares

| Modelo | Tamano del archivo | MMLU-Pro | GSMA8K | IFEval | BFCL | Licencia |
|---|---|---|---|---|---|---|
| sliedes Qwen3.5-0.8B Q3 | 0.508 GB | 24.7 | 46.9 | 51.6 | 57.2 | Apache 2.0 |
| llama.cpp tool (mezcla) | 0.508 GB | 24.3 | 46.3 | 51.8 | 60.4 | Apache 2.0 |
| Unsloth Qwen3.5-0.8B Q3 (mayo) | 0.508 GB | no ejecutado | no ejecutado | no ejecutado | 40.5 | Apache 2.0 |
| Unsloth Qwen3.5-0.8B Q8_0 | 0.812 GB | 25.1 | 49.9 | 54.3 | 64.9 | Apache 2.0 |
| sliedes Qwen3.5-2B Q3 | 1.2 GB | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

Comparativas clave: frente a la alternativa de llama.cpp al mismo tamano, el archivo de sliedes es mas fiel en divergencia KL pero pierde 2-3,2 puntos en tool calls. Frente a Unsloth Q3 gana 16,7 puntos en BFCL y reduce la KL entre un 80% y un 84%. El archivo de 0.8 GB (Unsloth Q8_0) supera al de 0.5 GB en todas las metricas; por tanto, si hay margen de almacenamiento, es preferible.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos especificos en la model card; se aplican los del modelo base Qwen3.5-0.8B.
- Riesgo de alucinacion: inherente a un modelo de 0,8B; no se aporta una medicion especifica de factualidad.
- Contexto: la longitud de contexto del modelo base no se documenta en la informacion disponible.
- Idiomas: no se listan los idiomas soportados; la evaluacion en "cinco idiomas" es un detalle metodologico, no una lista verificable.
- Tool calling: el autor advierte explicitamente que el archivo es "claramente peor que el original" en llamadas a herramientas; recomienda un modelo mayor para esos usos. En BFCL pierde 6,8 puntos frente al original.
- Turnos cortados: en sesiones de agente en texto plano con thinking desactivado, el 12,7% de los turnos se cortan (frente al 12,9% del original). Unsloth mayo consigue solo un 2,9%, por lo que el archivo de sliedes se comporta mas parecido al original pero con mas cortes que Unsloth.
- Licencia: Apache 2.0 permite uso comercial sin restricciones practicas, pero conviene revisar la licencia de Qwen3.5-0.8B original para confirmar la compatibilidad.
- Produccion: el repo tiene 246 descargas y 0 likes; es un archivo muy reciente (creado el 27-12-2026) y sin un informe tecnico publicado aun (en preparacion). No hay garantias de mantenimiento continuo.
- La mezcla de calibracion no incluye respuestas con thinking activado, algo que el autor reconoce y podria afectar al rendimiento en modo thinking frente a otros archivos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sliedes/Qwen3.5-0.8B-GGUF
- Metodologia del autor: METHOD.md en el repositorio de Hugging Face
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Alternativa Unsloth Qwen3.5-0.8B-MTP-GGUF: https://huggingface.co/unsloth/Qwen3.5-0.8B-MTP-GGUF
- Alternativa Unsloth Qwen3.5-0.8B-GGUF: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Version Q3 de Qwen3.5-2B del mismo autor: https://huggingface.co/sliedes/Qwen3.5-2B-GGUF
- Llama.cpp (documentacion de despliegue): https://github.com/ggen-minnen/llama.cpp (repo estandar de llama.cpp)
