# onekhe/onekhe-1.1b-alio

## Resumen

onekhe 1.1b-alio es un modelo multimodal unificado de tipo any-to-any desarrollado por onekhe que procesa texto, imagenes, video y audio de 16 kHz sin codificadores externos, dentro de un unico espacio de representacion. Se distribuye bajo licencia Apache-2.0 con pesos en safetensors en precision bfloat16 (unos 23,92 GB) y requiere codigo personalizado (`model_type: onekhe_alio`) en transformers 5.10.0 o superior.

Aunque la denominacion comercial indica "1.1b", los metadatos del Hub registran 11.959.730.224 parametros reales, lo que lo situa en la categoria de modelos de aproximadamente 12.000 millones de parametros. Su rasgo diferencial es una ventana de contexto nativa de 262.144 tokens (256K), pensada para repositorios completos, especificaciones tecnicas y sesiones multimodales largas, junto con un modo de razonamiento activado por defecto mediante etiquetas think.

El modelo esta orientado a ingenieria de software: arquitectura de sistemas, depuracion de causa raiz, codigo de produccion con tipado estricto y tool calling estructurado para flujos agenteicos. Su relevancia actual radica en combinar contexto de 256K, multimodalidad sin encoder y licencia permisiva en un unico checkpoint, aunque con un ecosistema muy incipiente: 8 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OnekheAlioForConditionalGeneration (causal multimodal unificado, atencion hibrida sliding/full, patron 5:1, sliding_window=1024) |
| Parametros totales | 11.959.730.224 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | no disponible (solo pesos publicados en bfloat16) |
| Idiomas soportados | en, id (la model card menciona cobertura multilingue amplia, sin detallar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, ~23,92 GB) |
| Capas del decoder | 48 |
| Hidden size / FFN | 3.840 / 15.360 (gelu_pytorch_tanh) |
| Vocabulario | 262.144 tokens (pad=0, eos=1, bos=2, turn=106) |
| Modalidades | Texto, imagen (patch_size=16, pooling_kernel_size=3), video, audio a 16 kHz (40 ms/token) |
| Modo de razonamiento | Activado por defecto con etiquetas think |
| Muestreo por defecto | do_sample=true, temperature=0.7, top_p=0.95, top_k=64, eos_token_id=[1, 106, 50] |
| Libreria | transformers (>= 5.10.0) con trust_remote_code |

## Arquitectura y entrenamiento

La arquitectura es un modelo causal multimodal unificado sin encoder, definido como `OnekheAlioForConditionalGeneration` con `model_type: onekhe_alio`. Consta de 48 capas con atencion hibrida que alterna `sliding_attention` y `full_attention` en patron 5:1 con ventana deslizante de 1024 tokens, `hidden_size` de 3.840 y FFN de 15.360 con activacion `gelu_pytorch_tanh`. El vocabulario es de 262.144 tokens y los tokens multimodales se integran directamente en el espacio de representacion unificado: imagenes con patch_size 16 y pooling 3, audio a 16 kHz con 40 ms por token y frames de video.

La model card no publica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos figuran como no disponibles. Si se describe el comportamiento por defecto: el `chat_template.jinja` inyecta una persona de ingenieria de software cuando no hay mensaje de sistema o desarrollador, activa el modo de razonamiento y compone bloques de herramienta y llamada a herramienta para function calling. El razonamiento se emite dentro de un canal de pensamiento disponible por defecto, lo que condiciona la longitud de salida en cada turno.

## Capacidades

- Generacion de texto y conversacion tecnica multilingue, respondiendo en el idioma del usuario.
- Razonamiento paso a paso activado por defecto mediante etiquetas think, con analisis de complejidad algoritmica y compromisos de diseno.
- Ingenieria de software: codigo limpio, principios SOLID, modularidad, seguridad de tipos, conciencia de seguridad y rendimiento.
- Depuracion de causa raiz: inspeccion de trazas, condiciones de fallo, casos limite y riesgos de concurrencia.
- Vision: comprension de imagenes, maquetas de interfaz, diagramas y capturas de pantalla.
- Video: procesamiento de frames de video dentro de la misma representacion unificada.
- Audio: entrada de audio en crudo a 16 kHz con tokenizacion de 40 ms por token y tarea automatic-speech-recognition declarada en los tags.
- Tool calling estructurado y flujos agenteicos mediante bloques de herramienta y llamada a herramienta.
- Contexto de 262.144 tokens para repositorios, registros y sesiones multimodales extensas.

## Casos de uso

- Revision de codigo en repositorios completos: con 256K tokens de contexto se puede cargar el arbol de un repositorio mediano y un conjunto de ficheros relacionados para buscar incoherencias entre interfaces, tipos y llamadas sin trocear el material.
- Depuracion guiada por trazas y capturas: el modelo acepta logs, stack traces e imagenes de pantalla de forma conjunta, lo que permite correlacionar el error visual con la excepcion del backend en un mismo turno.
- Asistente de arquitectura de sistemas: la persona inyectada por defecto fuerza a analizar requisitos, restricciones y compromisos de diseno antes de proponer codigo, util para decisiones de modularizacion y patrones de concurrencia.
- Transcripcion y analisis de reuniones tecnicas: la entrada de audio a 16 kHz con 40 ms por token permite transcribir y resumir sesiones de arquitectura, vinculando lo hablado con documentos adjuntos en el mismo contexto.
- Automatizacion de agentes con herramientas: el soporte nativo de bloques de llamada a herramienta facilita orquestar consultas a APIs, ejecucion de tests o lectura de ficheros en pipelines de CI/CD.
- Analisis de interfaces a partir de maquetas o capturas: la entrada de imagen con patch 16 y pooling 3 permite pasar una maqueta de interfaz y pedir la implementacion correspondiente o detectar discrepancias con un diagrama.
- Atencion de soporte tecnico bilingue: cubre ingles e indonesio de forma nativa, adecuado para equipos o productos dirigidos a mercados del sudeste asiatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: por encima de 24 GB solo para pesos (el repositorio ocupa 24,0 GB y los pesos ~23,92 GB), mas memoria para la cache KV, que crece con la ventana de 262.144 tokens y las 48 capas; el uso de contexto completo exige despliegue multi-GPU o cuantizacion no publicada.
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB o configuraciones multi-GPU de 24 a 48 GB; una unica RTX 4090 de 24 GB queda en el limite de los propios pesos y no deja margen para la cache KV.
- Encaje en GPU de consumo: no cabe en GPU de consumo en bfloat16 sin cuantizar; no se publican pesos GGUF ni AWQ/GPTQ para habilitarlo.
- Libreria de despliegue: transformers >= 5.10.0 con `trust_remote_code=True` y `AutoModelForMultimodalLM` o `AutoModelForImageTextToText` segun el caso; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoria, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| onekhe/onekhe-1.1b-alio | 11,96 mil millones | 262.144 | texto, imagen, video, audio | Apache-2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La denominacion "1.1b" no se corresponde con los 11.959.730.224 parametros registrados en el Hub, lo que puede llevar a errores de dimensionamiento de hardware si se confia en el nombre.
- Repositorio muy reciente y sin traccion: 8 descargas y 0 likes en el momento de la consulta, sin evidencia publica de resultados de evaluacion.
- La model card no documenta el dataset de entrenamiento ni el proceso de alineacion, por lo que no es posible evaluar sesgos ni cobertura efectiva fuera de ingles e indonesio.
- Riesgo de alucinacion tipico en modelos generativos; agravado en codigo y arquitectura, donde las salidas deben verificarse siempre con tests y revision humana.
- El modo de razonamiento esta activado por defecto, lo que incrementa el coste en tokens de salida y la latencia en cada respuesta si no se desactiva explicitamente.
- Requiere `trust_remote_code=True` y codigo personalizado (`onekhe_alio`), lo que implica ejecutar codigo del autor y una dependencia estricta de transformers >= 5.10.0.
- La cache KV para el contexto de 262.144 tokens hace inviable el contexto completo en GPU de consumo; no se ofrecen pesos cuantizados para reducir requisitos.
- La licencia Apache-2.0 permite uso comercial, pero no se publica informacion sobre licencias de componentes de terceros ni sobre datos de entrenamiento que puedan afectar a produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onekhe/onekhe-1.1b-alio
- Licencia: https://huggingface.co/onekhe/onekhe-1.1b-alio/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
