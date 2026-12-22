# ThowiLabs/Qwen4-35B-A3B-Heretic-v3-IQ3XXS-repack

## Resumen

Qwen4-35B-A3B-Heretic-v3-IQ3XXS-repack es un empaquetado de cuantizacion GGUF del modelo Qwen4-35B-A3B en su variante "uncensored" (Heretic v3), publicado por ThowiLabs sobre el trabajo de OS-Software y PabloJuGo. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (35B parametros totales, 3B activos segun la nomenclatura A3B) que combina un tronco cuantizado en IQ3_XXS con una tabla PLE separada que se carga en RAM, mas un proyector de vision en BF16.

Su relevancia practica reside en el empaquetado: incluye runtime llama.cpp b13267 precompilado con CUDA 12.8, un script `serve.sh` de arranque adaptativo que presupuesta VRAM y asigna contexto automaticamente, plantillas LoopGuard contra bucles de tool-calling y un cuaderno listo para ejecutar. El objetivo declarado es poder correr el modelo completo con vision en una GPU T4 de 16 GB, algo que otras cuantizaciones Q3 no permiten por falta de espacio para la KV cache.

El modelo deriva de la familia Qwen4 y esta publicado bajo licencia Apache 2.0, con pesos en formato GGUF para llama.cpp y compatibilidad con endpoints estilo OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal con proyector de vision; nomenclatura Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B en la nomenclatura del modelo |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens en la receta Vector; 131.072 asignados automaticamente en T4 por `serve.sh` |
| Tipos de cuantizacion | IQ3_XXS (tronco 15.54 GB + tabla PLE 11.52 GB); mmproj en BF16 (0.90 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards; mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con capacidades multimodales (image-text-to-text), con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a modelos densos del mismo tamano. La variante Heretic v3 corresponde a un ajuste "uncensored" del modelo base Qwen4-35B-A3B, orientado a eliminar rechazos de contenido; el detalle exacto del proceso de entrenamiento, el numero de tokens y la composicion del dataset no estan disponibles en la informacion proporcionada.

La innovacion tecnica del repack es la separacion del tronco cuantizado (IQ3_XXS, 15.54 GB) y la tabla PLE (11.52 GB) que se carga en RAM mediante el flag `--ple`, tomada de la receta Vector de PabloJuGo. Esto permite que el tronco y el proyector de vision (BF16, 0.90 GB) quepan en una GPU de 16 GB mientras la tabla PLE reside en los 32 GiB de RAM del sistema. El paquete incluye MTP (multi-token prediction) activo por defecto, runtime llama.cpp b13267 con CUDA 12.8 y plantillas LoopGuard para mitigar bucles en tool-calling.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens segun la receta).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante el proyector mmproj BF16.
- Razonamiento y generacion de codigo, propio de la familia Qwen4 (no se detallan benchmarks en la informacion disponible).
- Soporte de tool calling / function calling, con plantillas LoopGuard incluidas para evitar bucles.
- Uso en agentes y razonamiento multi-paso, con MTP activo por defecto.
- Variante "uncensored": menor tasa de rechazos en contenido sensible.
- Compatibilidad con API estilo OpenAI en `http://localhost:8080/v1` e interfaz web en `/`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131.072-262.144 tokens de contexto, adecuado para historiales largos y bases de conocimiento extensas, con tool calling para consultar sistemas internos.
- Analisis de documentos con imagenes: al soportar image-text-to-text, permite procesar capturas, formularios o diagramas junto con texto, util para extraccion de datos en flujos administrativos.
- Generacion de codigo en produccion: el soporte de tool calling y las plantillas LoopGuard lo hacen apto para integrarse en pipelines de CI/CD o asistentes de IDE, evitando bucles infinitos en llamadas a herramientas.
- Despliegue en entornos con GPU de gama media: el repack esta disenado para correr en T4 de 16 GB con 32 GiB de RAM, lo que facilita prototipado y demos en infraestructura cloud economica (Modal, etc.).
- Agentes autonomos multi-paso: con MTP activo y contexto largo, puede encadenar razonamiento y llamadas a herramientas en tareas de automatizacion.
- Investigacion sobre alineacion y seguridad: la variante Heretic v3 permite estudiar comportamiento sin rechazos en entornos controlados.
- Chat multimodal en local: con llama.cpp y el mmproj BF16, se puede montar un asistente con vision en una maquina con GPU consumer y RAM suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: tronco IQ3_XXS 15.54 GB + mmproj BF16 0.90 GB = 16.44 GB, justo en el limite de una T4 de 16 GB.
- RAM estimada: unos 32 GiB por la tabla PLE (11.52 GB) cargada con `--ple`.
- GPU recomendadas: T4 de 16 GB (probado, con saturacion en peticiones largas), L4 de 24 GB (recomendada para contexto 262.144 o mayor margen). No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: no confirmado; el repack esta orientado a T4/L4. El IQ3_S de 16.61 GB no deja sitio a la KV en 16 GB, por lo que este IQ3_XXS es el Q3 que si cabe con vision.
- Opciones de despliegue: llama.cpp b13267 precompilado con CUDA 12.8 (incluido en el repo), script `serve.sh` de arranque adaptativo, API compatible OpenAI en `http://localhost:8080/v1`, interfaz web en `/`, cuaderno `Qwen4-35B-A3B-Heretic.ipynb` y `tunnel.py` para exponer el servidor.
- Latencia y throughput: no disponibles; el autor advierte que en T4 el servidor se satura con peticiones largas y puede tardar en responder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThowiLabs/Qwen4-35B-A3B-Heretic-v3-IQ3XXS-repack | 35B (A3B), MoE | Hasta 262.144 | Apache 2.0 | GGUF en Hugging Face |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF | 35B (A3B), MoE | no disponible | no disponible | GGUF en Hugging Face |
| PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF | 35B (A3B), MoE | 262.144 | no disponible | GGUF en Hugging Face |

El repack de ThowiLabs anade sobre los dos modelos base el empaquetado con runtime, `serve.sh`, LoopGuard y mmproj BF16, ademas de la combinacion IQ3_XXS + tabla PLE en RAM. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Al ir tan justo de VRAM en T4 (16.44 GB sobre 16 GB), el servidor se satura con peticiones largas y puede tardar en responder.
- Requiere aproximadamente 32 GiB de RAM por la tabla PLE; sin esa RAM el despliegue no funciona.
- La variante "uncensored" reduce los rechazos de contenido, lo que implica mayor riesgo de generar contenido inapropiado o no alineado; requiere filtros y politicas propias en produccion.
- Riesgo de alucinacion: no se han publicado benchmarks ni evaluaciones en la informacion disponible.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- El contexto de 262.144 solo es viable en GPUs con mas margen (L4 de 24 GB); en T4 se asigna 131.072.
- El repo tiene 0 descargas y 0 likes, y fue creado el 2026-12-22; es un empaquetado reciente sin validacion comunitaria.
- Licencia Apache 2.0 declarada, pero el modelo base y los modelos de origen tienen licencias no disponibles en la informacion proporcionada; conviene verificar antes de uso comercial.
- El contenido de la model card proviene de datos del autor y no debe interpretarse como instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThowiLabs/Qwen4-35B-A3B-Heretic-v3-IQ3XXS-repack
- Modelo base 1: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base 2: https://huggingface.co/PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF
