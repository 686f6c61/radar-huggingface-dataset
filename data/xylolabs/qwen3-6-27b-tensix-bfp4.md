# Xylolabs/Qwen3.6-27B-Tensix-BFP4

## Resumen

Qwen3.6-27B-Tensix-BFP4 es una cuantizacion del modelo denso Qwen3.6-27B de Qwen Team, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue que reformatea los pesos del modelo base en block floating point (bfloat4_b y bfloat8_b) para que puedan ejecutarse eficientemente sobre el hardware de Tenstorrent mediante las librerias tt-metal, ttnn y tt-forge.

El modelo base Qwen3.6-27B es un transformer denso de 27.781 millones de parametros (27,78 B), presentado por Qwen Team en abril de 2026 como un modelo orientado a codigo de nivel flagship en un tamano contenido. La cuantizacion BFP4 reduce el peso empaquetado a 18,788 GB frente a los 30,963 GB de la variante BFP8, con una divergencia KL media de 0,03097 frente a BF16 en BFP4 y de 0,00081 en BFP8, medida sobre 16.240 posiciones de texto en ingles y coreano.

La relevancia de esta publicacion es doble: por un lado, ofrece una via practica para ejecutar un modelo de 27B en aceleradores Tensix con perdida de calidad controlada; por otro, documenta de forma transparente la metodologia de cuantizacion por bloques (block floating point con GPTQ) y proporciona scripts de empaquetado y verificacion reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.6-27B); pesos reformateados a block floating point para Tensix |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8); atencion, DeltaNet y MLP cuantizados, resto en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros auxiliares quant4.json, model.safetensors.index.json, pack_tensix.py, verify_grid.py) |
| Tamano empaquetado | BFP4: 18,788 GB; BFP8: 30,963 GB |
| Divergencia KL media vs BF16 | BFP4: 0,03097; BFP8: 0,00081 |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Libreria declarada | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso de 27,78 B de parametros. La model card de la cuantizacion menciona explicitamente capas de atencion, capas DeltaNet y bloques MLP como las secciones que se cuantizan a bfloat4_b o bfloat8_b, mientras el resto de tensores permanece en bf16. La presencia de DeltaNet sugiere una arquitectura hibrida que combina atencion clasica con mecanismos de estado lineal, aunque la informacion proporcionada no detalla la proporcion ni la disposicion exacta de dichas capas.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion block floating point con GPTQ (repo tensix-bfp-gptq), que produce pesos empaquetados compatibles con los tipos nativos bfloat4_b y bfloat8_b de ttnn. La validacion se realiza mediante scripts que verifican la ida y vuelta de los valores empaquetados contra los tensores originales, y la calidad se mide con divergencia KL sobre WikiText-2 y Wikipedia en coreano, en texto plano y dentro de la plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.6-27B.
- Generacion de codigo, area en la que el modelo base se posiciona como referencia segun su blog de presentacion.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado), lo que habilita tareas multimodales de entrada.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizador.
- Ejecucion sobre aceleradores Tensix a traves de tt-metal y ttnn, con precision configurable (baseline en la demo).
- Capacidades multilingues: la evaluacion KL incluye coreano, lo que evidencia cobertura al menos de ingles y coreano; el resto no esta documentado.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Un equipo con tarjetas Wormhole o Blackhole puede cargar la carpeta bfp4 (18,788 GB) y ejecutar el modelo mediante la demo text_demo.py de tt-metal, obteniendo inferencia de un modelo de 27B sin depender de GPU convencionales.
- Generacion de codigo en pipelines internos: dado el enfoque del modelo base en codigo, la variante BFP8 (KL de 0,00081, practicamente indistinguible de BF16) es adecuada para autocompletado y generacion de funciones en entornos donde la fidelidad numerica importa mas que el ahorro de memoria.
- Asistentes conversacionales multi-turno: el uso de la plantilla de chat y la evaluacion KL en formato de chat indican que el modelo esta preparado para dialogos estructurados; la variante BFP4 reduce el espacio en DRAM para servir varias sesiones concurrentes.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite tareas de extraccion y descripcion sobre capturas, diagramas o formularios, integrables en flujos de digitalizacion.
- Investigacion en cuantizacion: los scripts pack_tensix.py y verify_grid.py, junto con los ficheros quant4.json e indices de safetensors, permiten reproducir el empaquetado y comparar la perdida de calidad entre BFP4 y BFP8, sirviendo como banco de pruebas para metodos de block floating point.
- Evaluacion comparativa de hardware: al publicar la KL media frente a BF16 y el tamano empaquetado, el artefacto permite medir el impacto real de la cuantizacion en tareas de generacion sobre Tensix frente a ejecuciones en GPU con cuantizaciones tipo GGUF.
- Prototipado de asistentes con contexto largo: si el modelo base conserva su ventana de contexto nativa, la variante BFP4 facilita mantener el modelo completo en memoria del acelerador y dedicar el resto a cache de contexto.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados son las metricas de divergencia KL frente a BF16 y los tamanos empaquetados:

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Atencion, DeltaNet y MLP en bfloat4_b; resto bf16 | 18,788 | 0,03097 |
| Xylolabs BFP8 | Atencion, DeltaNet y MLP en bfloat8_b; resto bf16 | 30,963 | 0,00081 |

La KL se calcula sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y dentro de la plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: la variante BFP4 ocupa 18,788 GB empaquetados y la BFP8 30,963 GB; a ello hay que sumar el resto de tensores en bf16 y la cache de contexto, por lo que el consumo real en dispositivo supera esas cifras.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. La demo oficial se ejecuta con tt-metal v0.81.1 y el modelo qwen38_27b_qb2.
- GPU consumer: no es el objetivo del artefacto. La carga en transformers con dtype bfloat16 y device_map="auto" requiere aproximadamente 56 GB solo para pesos en bf16, lo que excede cualquier GPU consumer de 24 GB; en una RTX 4090 no cabe sin cuantizacion adicional distinta de la aqui publicada.
- GPU de datacenter: para la ruta transformers en bf16 harian falta A100 80 GB, H100 80 GB o varias GPU con reparto por device_map.
- Opciones de despliegue: transformers (ruta de referencia en la model card), tt-metal/ttnn sobre Tensix, y los scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tensix-BFP4 (esta ficha) | 27,78 B | No disponible | BFP4 / BFP8 (block floating point) | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.6-27B (modelo base) | 27,78 B | No disponible | bf16 original | Apache 2.0 | GPU/CPU genericas |
| Qwen3.6-27B-Tenstorrent-Tensix-BFP8 (misma familia) | 27,78 B | No disponible | BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Cuantizaciones GGUF Q4_K_M del modelo base | 27,78 B | No disponible | Q4_K_M (referencia de KL) | Apache 2.0 | CPU/GPU consumer |

La comparativa con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de cuantizacion, no un modelo nuevo: todas las capacidades y limitaciones del modelo base Qwen3.6-27B se heredan, incluidos sus sesgos y su tasa de alucinacion, que no se documentan aqui.
- Perdida de calidad medible en BFP4: la KL media de 0,03097 es unas 38 veces superior a la de BFP8 (0,00081); para tareas sensibles a la fidelidad numerica conviene usar BFP8.
- Validacion limitada a dos idiomas: la evaluacion KL cubre solo ingles y coreano, por lo que el comportamiento en castellano u otros idiomas no esta verificado.
- Dependencia fuerte de hardware: el formato bfloat4_b y bfloat8_b es nativo de ttnn; fuera de Tensix los pesos deben tratarse como tensores empaquetados y no son directamente utilizables por runtimes convencionales sin conversion.
- Requiere version concreta de tt-metal (v0.81.1) y la demo qwen38_27b_qb2, lo que limita la portabilidad a otras versiones del stack.
- El repositorio pesa 104,3 GB porque incluye ambas variantes; es necesario descargar selectivamente la carpeta bfp4 o bfp8 con el parametro include.
- No se documentan politicas de uso aceptable adicionales a la licencia Apache 2.0, que permite uso comercial sin restricciones mas alla de la atribucion.
- Contexto maximo, idiomas soportados y soporte de tool calling no estan declarados en la informacion disponible; conviene consultar la model card del modelo base antes de disenar un sistema en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-27b
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio del modelo
