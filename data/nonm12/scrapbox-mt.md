# nonm12/ScrapBox-MT

## Resumen

ScrapBox-MT es un modelo de traduccion neuronal multilingue (chino, ingles y ruso) de 1.791.080.448 parametros, publicado por el usuario nonm12 en Hugging Face. Su proposito es muy concreto: servir como motor de traduccion offline dentro de ScrapBox, una aplicacion nativa ligera escrita en Rust que acompana a videojuegos y traduce las llamadas tacticas (callouts) de los jugadores en tiempo real. No es un modelo de proposito general, sino un componente especializado de un producto concreto.

El modelo se distribuye principalmente en formato GGUF con cuantizacion Q5_K_M, pensado para ejecutarse con llama.cpp a traves de binarios precompilados de `llama-server` para Windows x64 (variantes Vulkan y CPU). Esto lo orienta a equipos de escritorio sin GPU dedicada potente, priorizando latencia baja y funcionamiento sin conexion frente a la maxima calidad de traduccion.

Por su tamano (1,8B) y su enfoque trilingue restringido, ScrapBox-MT se situa en la categoria de modelos de traduccion compactos y desplegables en local. Es relevante para desarrolladores que necesiten un motor de traduccion embebido de bajo coste, pero no debe confundirse con modelos de traduccion generalistas de mayor tamano: su ajuste esta sesgado hacia el dominio de los juegos de disparos y la comunicacion tactica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, inferido del uso con llama.cpp); detalles no disponibles |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (unica publicada) |
| Idiomas soportados | chino (zh), ingles (en), ruso (ru) |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | GGUF (`scrapbox-mt-v3-q5_k_m.gguf`) |
| Tamano del repositorio | 1,4 GB |
| SHA-256 del GGUF | 6e117c5b1cae6bdb8752484c94a91e859f27b6cee0eac7f3c55364890f682bbb |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo se ejecuta con llama.cpp, lo que implica una arquitectura transformer decoder-only compatible con GGML. El numero de parametros (1,8B) y la cuantizacion Q5_K_M son los unicos datos estructurales confirmados. No se especifican la longitud de contexto nativa, el numero de capas, las dimensiones ocultas ni el mecanismo de atencion.

Tampoco se publican detalles sobre el proceso de entrenamiento: no hay informacion sobre el volumen de tokens, la composicion del dataset, el uso de RLHF o DPO, ni la tecnica de ajuste empleada. La model card solo indica que el modelo esta "tuned for Rust in-game tactical callouts", es decir, ajustado para frases cortas de coordinacion en partidas. El sufijo "v3" del nombre del archivo sugiere iteraciones previas no publicadas en este repositorio. No hay innovaciones tecnicas documentadas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Traduccion de texto entre chino, ingles y ruso, en el dominio de llamadas tacticas de videojuegos.
- Generacion conversacional (etiqueta `conversational` en los metadatos de Hugging Face).
- Ejecucion offline mediante llama.cpp, sin dependencia de servicios en la nube.
- Integracion con `llama-server` con endpoint compatible con la API de OpenAI (`endpoints_compatible`).
- Despliegue en Windows x64 con binarios precompilados (Vulkan y CPU).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion en tiempo real de callouts en juegos multijugador: el modelo traduce frases cortas entre jugadores de habla china, inglesa y rusa dentro de ScrapBox, con latencia baja gracias a su tamano de 1,8B y a la cuantizacion Q5_K_M.
- Aplicacion de escritorio offline: al distribuirse como GGUF con binarios de llama.cpp, permite a usuarios sin conexion estable o con privacidad estricta traducir sin enviar texto a terceros.
- Prototipado de funciones de traduccion embebida: desarrolladores que construyan herramientas de acompanamiento para juegos pueden integrar el modelo via `llama-server` con la API compatible de OpenAI.
- Traduccion de mensajes cortos en comunidades de jugadores: chats de equipo, mensajes predefinidos y comandos rapidos en los tres idiomas soportados.
- Evaluacion de modelos de traduccion compactos: sirve como referencia de hasta donde llega un modelo de 1,8B cuantizado en tareas de traduccion de dominio restringido.
- Despliegue en hardware modesto: equipos con CPU integrada o GPU de gama baja pueden ejecutar el modelo mediante la variante Vulkan o CPU de llama.cpp, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion Q5_K_M y 1,8B de parametros, el archivo ronda 1,2-1,4 GB; la inferencia completa cabe holgadamente en 2-4 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU con soporte Vulkan (integradas modernas, GTX 1050 o superiores, RTX 3050 en adelante); tambien funciona en CPU pura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo reciente y en muchas integradas.
- Opciones de despliegue: llama.cpp (`llama-server` b12927, binarios oficiales de ggml-org), variantes Vulkan y CPU para Windows x64.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia de decenas de milisegundos por frase corta en hardware de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ScrapBox-MT | 1,8B | no disponible | zh, en, ru | other | GGUF |
| NLLB-200 distilled 600M | 600M | 512 tokens | 200 idiomas | CC-BY-NC-4.0 | safetensors, GGUF (comunitario) |
| M2M-100 418M | 418M | 1024 tokens | 100 idiomas | MIT | safetensors |
| Helsinki-NLP opus-mt (pares) | ~75M por par | 512 tokens | por par | CC-BY-4.0 | safetensors |

No se dispone de datos de rendimiento comparativo para ScrapBox-MT, por lo que la comparacion se limita a parametros, cobertura idiomatica y licencia. Frente a NLLB o M2M-100, ScrapBox-MT cubre solo tres idiomas pero esta especializado en un dominio concreto y se distribuye listo para llama.cpp.

## Limitaciones y advertencias

- Dominio muy restringido: ajustado para callouts de videojuegos, su calidad fuera de ese contexto (texto tecnico, legal, literario) es incierta y probablemente inferior a la de modelos de traduccion generalistas.
- Solo tres idiomas: no cubre otros pares linguisticos.
- Licencia "other" sin terminos publicados: no queda claro si se permite uso comercial; es imprescindible contactar con el autor antes de integrarlo en un producto.
- Sin datos de entrenamiento ni evaluacion: no hay benchmarks, lo que impide estimar su calidad objetiva frente a alternativas.
- Riesgo de alucinacion y de traducciones inventadas en frases largas o ambiguas, comun en modelos pequenos cuantizados.
- Longitud de contexto desconocida: no se recomienda para documentos largos ni conversaciones multi-turno extensas.
- Dependencia de binarios de terceros: los ejecutables de llama.cpp incluidos son un espejo de ggml-org; conviene verificar su integridad y actualizarlos por seguridad.
- Un unico archivo GGUF (Q5_K_M): no hay variantes de mayor o menor cuantizacion publicadas en el repositorio.
- Con 0 likes y 119 descargas, es un proyecto de nicho con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nonm12/ScrapBox-MT
- Repositorio de ScrapBox: https://github.com/jnie49964-dotcom/ScrapBox
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
