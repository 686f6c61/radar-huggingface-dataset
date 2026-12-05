# Openwist/Chelone-1.0-GGUF

## Resumen

Chelone 1.0 es un modelo de lenguaje de tipo transformer desarrollado por Openwist, orientado a ingenieria y matematicas avanzadas. Esta ficha corresponde a su distribucion en formato GGUF, concretamente una cuantizacion Q8_0, pensada para su ejecucion local con herramientas como Ollama y llama.cpp. El modelo base cuenta con aproximadamente 1.170 millones de parametros, lo que lo situa en la gama de modelos pequenos y eficientes aptos para hardware de consumo.

La relevancia de esta publicacion reside en que facilita el despliegue local de un modelo especializado en razonamiento tecnico y matematico sin necesidad de infraestructura de GPU de datacenter. Al estar empaquetado en GGUF, puede ejecutarse en CPU o en GPU modestas, y su integracion con Ollama simplifica la puesta en marcha mediante un `Modelfile` que define la plantilla de chat, el token de parada y el prompt de sistema por defecto con las definiciones de herramientas.

No obstante, la informacion publica disponible es limitada: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento, los resultados de benchmarks ni los idiomas soportados mas alla del ingles. Esta ficha refleja unicamente los datos verificables en la model card y en los metadatos del repositorio, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta build); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de tratarse de un modelo de generacion de texto. Por el numero de parametros (aproximadamente 1.170 millones) y la licencia LFM Open License v1.0, es plausible que derive de la familia LFM de Liquid AI, aunque esta circunstancia no se confirma explicitamente en la informacion disponible. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La build GGUF incluida en este repositorio aplica cuantizacion Q8_0 sobre el modelo base, lo que reduce el peso a aproximadamente 1,2 GB conservando una precision cercana a la de los pesos originales. El `Modelfile` de Ollama define la plantilla de chat, el token de parada y un prompt de sistema por defecto que incluye las definiciones de herramientas, lo que sugiere que el modelo fue ajustado para soportar llamadas a funciones en un formato de texto propio.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento orientado a ingenieria y matematicas avanzadas, segun la descripcion del autor.
- Soporte de tool calling / function calling: las llamadas se devuelven como texto en el formato propio del modelo y deben ser parseadas por la aplicacion.
- Integracion con Ollama mediante `Modelfile` con plantilla de chat y prompt de sistema preconfigurados.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: solo se declara ingles; no hay datos sobre otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistencia en calculo tecnico y resolucion de problemas matematicos: el modelo esta especializado en matematicas avanzadas e ingenieria, por lo que puede emplearse como apoyo en tareas de derivacion, algebra o resolucion de ecuaciones paso a paso en entornos de escritorio.
- Despliegue local en estaciones de trabajo sin GPU dedicada: al estar en GGUF Q8_0 y ocupar aproximadamente 1,2 GB, puede ejecutarse en CPU mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipos en portatiles.
- Automatizacion de flujos con herramientas: su soporte de tool calling permite integrarlo en agentes que invocan calculadoras, APIs o scripts, parseando las llamadas devueltas en el formato del modelo.
- Chatbot tecnico de soporte interno: puede gestionar conversaciones multi-turno en ingles sobre cuestiones de ingenieria, con la ventaja de ejecutarse en local y no enviar datos a servicios externos.
- Generacion de explicaciones didacticas: util para producir explicaciones de conceptos matematicos o de ingenieria en documentacion interna o material formativo.
- Filtrado y clasificacion de consultas tecnicas: puede emplearse como primer nivel en pipelines de atencion donde se requiere interpretar y reformular preguntas de caracter tecnico antes de derivarlas a un modelo mayor.
- Pruebas de integracion de agentes: su bajo coste de ejecucion lo convierte en un banco de pruebas para validar el parseo de tool calls y la orquestacion de agentes antes de migrar a modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB con cuantizacion Q8_0 (pesos de 1,2 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son mas que suficientes. En gama profesional, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: Ollama (soporte documentado mediante `Modelfile`), llama.cpp y, previsiblemente, otros runners compatibles con GGUF como LM Studio; vLLM y TGI no se documentan para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Chelone 1.0 (GGUF Q8_0) | ~1,17 B | no disponible | LFM Open License v1.0 | GGUF | Especializado en ingenieria y matematicas |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32 K (segun version) | Apache 2.0 | safetensors, GGUF | Proposito general, multilingue |
| Llama 3.2 1B Instruct | ~1,2 B | 128 K | Llama 3.2 Community License | safetensors, GGUF | Proposito general, multilingue |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8 K | Apache 2.0 | safetensors, GGUF | Proposito general, eficiente |

Los datos de contexto y licencia de los modelos comparados corresponden a informacion publica general; los de Chelone 1.0 se limitan a lo declarado en su model card. No se dispone de resultados de benchmarks para establecer una comparacion de rendimiento objetiva.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse presumiblemente en ingles, puede presentar sesgos culturales y linguisticos propios de ese corpus.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en calculos complejos donde puede producir resultados plausibles pero incorrectos.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas de contexto largo.
- Soporte limitado al ingles segun los metadatos; el rendimiento en castellano no esta verificado.
- La licencia LFM Open License v1.0 impone condiciones especificas para uso comercial; es necesario revisar `LICENSE` y `NOTICE` antes de desplegarlo en produccion.
- El tool calling se devuelve como texto en un formato propio y requiere parseo en la aplicacion; no es compatible de forma nativa con protocolos estandar sin adaptacion.
- Modelo de nicho con muy pocas descargas (197) y sin likes, lo que implica escasa validacion por parte de la comunidad.
- No se documentan procesos de evaluacion de seguridad ni de alineacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Openwist/Chelone-1.0-GGUF
- Modelo base: https://huggingface.co/Openwist/Chelone-1.0
- Perfil del autor: https://huggingface.co/Openwist
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
