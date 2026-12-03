# pranil00/ONIX-Phi-3-mini-4k-instruct-GGUF

## Resumen

ONIX-Phi-3-mini-4k-instruct-GGUF es una cuantizacion en formato GGUF (concretamente Q5_K_M) del modelo Phi-3-mini-4k-instruct desarrollado originalmente por Microsoft. Lo publica el usuario pranil00 bajo la etiqueta "ONIX Community", con un peso de fichero de 2,57 GB y licencia Apache 2.0 heredada del modelo base. No se trata de un modelo nuevo ni de un fine-tuning: es una conversion de pesos para su uso con llama.cpp y Ollama.

El modelo subyacente, Phi-3-mini-4k-instruct, es un transformer denso de aproximadamente 3.821 millones de parametros (3,8 B) entrenado sobre un corpus de datos sinteticos y filtrados de alta calidad, con una ventana de contexto de 4.096 tokens y ajuste por instrucciones. Su relevancia practica esta en que cabe en GPUs de consumo y en equipos con poca VRAM, y esta cuantizacion concreta reduce el peso a 2,57 GB, lo que permite inferencia en portatiles y mini-PC.

La ficha del repositorio es extremadamente escasa: no incluye datos de benchmarks, no declara idiomas soportados y no aporta informacion sobre el proceso de cuantizacion mas alla de indicar que se realizo en Apple Silicon con Metal y que los tensores se verificaron con llama.cpp. Todo lo que se describe a continuacion sobre capacidades y arquitectura proviene del modelo base de Microsoft, no de documentacion adicional del autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), arquitectura Phi-3 |
| Parametros totales | 3.821.079.552 (3,8 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (segun nombre del modelo base) |
| Tipos de cuantizacion | Q5_K_M (unico fichero publicado); no se ofrecen otras variantes en el repo |
| Idiomas soportados | no disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero de 2,57 GB); el modelo base esta en safetensors |
| Tamano del repo | 2,8 GB |
| Libreria | gguf (llama.cpp) |
| Modelo base | microsoft/Phi-3-mini-4k-instruct |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Phi-3-mini de Microsoft: un transformer decoder-only denso de 3,8 B parametros, con atencion multi-cabeza estandar y sin mecanismos MoE ni hibridos. El contexto maximo es de 4.096 tokens, de ahi el sufijo "4k" en el nombre. Microsoft entreno Phi-3-mini sobre un dataset compuesto principalmente por datos sinteticos generados por modelos mayores y datos web filtrados por calidad, con una fase posterior de ajuste supervisado y optimizacion por preferencias (DPO) para el comportamiento de instrucciones.

Esta publicacion concreta no aporta informacion sobre el proceso de cuantizacion mas alla de indicar que se realizo en Apple Silicon con Metal y que los tensores se verificaron con llama.cpp. La cuantizacion Q5_K_M es un esquema de cuantizacion por bloques de llama.cpp que mantiene pesos de 5 bits con una mezcla de precisiones en determinadas capas para preservar calidad. No hay datos en la model card sobre perplejidad resultante ni sobre perdida de calidad respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno, con formato de chat instructivo heredado del ajuste del modelo base.
- Razonamiento basico y resolucion de problemas de complejidad media (aritmetica, logica sencilla).
- Generacion de codigo en lenguajes habituales (Python, JavaScript, etc.), con calidad limitada por el tamano del modelo.
- Comprension lectora y resumen de documentos que quepan en la ventana de 4.096 tokens.
- Soporte de tool calling: no documentado en la model card de esta cuantizacion; el modelo base de Microsoft no lo declara de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta publicacion.
- Capacidades multilingues: no declaradas; el modelo base esta optimizado principalmente para ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en este modelo.

## Casos de uso

- Asistente local en portatil: con 2,57 GB de pesos en Q5_K_M, el modelo se puede ejecutar en CPU o en GPU integrada mediante Ollama o llama.cpp, ofreciendo un chatbot privado sin conexion a internet.
- Prototipado rapido de aplicaciones conversacionales: util para validar prompts y flujos de chat antes de migrar a modelos mayores, gracias a su baja huella de memoria y su formato GGUF listo para usar.
- Generacion de codigo en entornos con recursos limitados: puede autocompletar funciones y explicar fragmentos de codigo en un IDE o script local, aunque no es adecuado para tareas de ingenieria de software complejas.
- Resumen de documentos cortos: articulos, correos o informes de hasta unos miles de tokens se pueden resumir en local, sin enviar datos a servicios en la nube.
- Educacion y demostraciones: sirve para ensenar conceptos de cuantizacion e inferencia local en talleres, ya que el fichero es pequeno y el despliegue con Ollama es de un solo comando.
- Filtrado y clasificacion de texto en pipelines ligeros: con prompts adecuados puede etiquetar o clasificar entradas cortas en procesos batch ejecutados en CPU.
- Chatbot de atencion al cliente para dominios acotados: con contexto de 4.096 tokens puede gestionar conversaciones de varios turnos en escenarios simples, siempre con supervision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni de perplejidad tras la cuantizacion, y tampoco se aportan comparaciones con el modelo base en safetensors.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantizacion Q5_K_M (2,57 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3050, RTX 4060, RTX 4090, A100 o H100 funcionan sobradamente. Tambien es viable en CPU pura.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de escritorio y portatiles recientes con 4 GB o mas de memoria.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Phi-3-mini-4k-instruct-GGUF`), llama.cpp (`llama-cli`), y cualquier frontend compatible con GGUF (LM Studio, Jan, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ONIX-Phi-3-mini-4k-instruct-GGUF (esta publicacion) | 3,8 B | 4.096 | GGUF Q5_K_M | Apache 2.0 | Cuantizacion no oficial, sin benchmarks |
| microsoft/Phi-3-mini-4k-instruct | 3,8 B | 4.096 | safetensors | MIT | Modelo base oficial, con model card completa |
| microsoft/Phi-3-mini-128k-instruct | 3,8 B | 128.000 | safetensors | MIT | Variante de contexto largo del mismo modelo |
| Llama 3.2 3B Instruct | 3,2 B | 128.000 | safetensors/GGUF | Llama 3.2 Community License | Alternativa de tamano similar con contexto mucho mayor |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estas opciones.

## Limitaciones y advertencias

- La model card no declara los idiomas soportados; el modelo base esta optimizado para ingles y su rendimiento en castellano puede ser inferior.
- Riesgo de alucinacion inherente a modelos de 3,8 B: no es fiable para tareas que requieran precision factual alta sin verificacion.
- Ventana de contexto de solo 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- No hay benchmarks publicados de esta cuantizacion; se desconoce la perdida de calidad respecto al modelo original en safetensors.
- Publicacion de terceros (pranil00 / "ONIX Community") sin verificacion oficial de Microsoft; aunque la licencia Apache 2.0 permite la redistribucion, conviene validar la integridad del fichero antes de usarlo en produccion.
- El modelo base de Microsoft se distribuye bajo licencia MIT, mientras que esta cuantizacion declara Apache 2.0; conviene revisar la compatibilidad si se va a usar comercialmente.
- Sin soporte documentado de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes.
- No apto para tareas de codigo complejas ni para razonamiento matematico avanzado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Phi-3-mini-4k-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Paper de Phi-3 (no enlazado en la model card, referencia general): https://arxiv.org/abs/2404.14219
