# orcarouter/DeepSeek-V4-Flash-Vision-Uncensored-GGUF

## Resumen

DeepSeek-V4-Flash-Vision-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo orcarouter/DeepSeek-V4-Flash-Vision-Uncensored, un derivado del modelo DeepSeek-V4 en su variante Flash con capacidades de vision y un proceso de "abliteration" que elimina los mecanismos de rechazo. Lo publica el usuario orcarouter, vinculado al servicio de pasarela de IA OrcaRouter, que ofrece endpoints compatibles con OpenAI, Anthropic y Gemini. El modelo base declara 284.334.567.511 parametros totales en safetensors, lo que lo situa en la categoria de modelos masivos con arquitectura MoE segun las etiquetas del repositorio, aunque no se detalla el numero de parametros activos.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras cuantizaciones GGUF de la familia DeepSeek-V4, pensada para ejecucion local con llama.cpp; por otro, su naturaleza "uncensored" y "abliterated" lo orienta explicitamente a tareas de red teaming y evaluacion de seguridad de IA. El repositorio tiene acceso restringido (gated) y requiere aceptar condiciones en Hugging Face antes de descargar.

La informacion disponible es limitada: los resultados de busqueda web se centran en la plataforma OrcaRouter y no aportan datos tecnicos sobre el modelo base, su entrenamiento, benchmarks ni arquitectura interna. Esta ficha refleja unicamente los datos verificables del repositorio y marca explicitamente como no disponibles aquellos que no se han podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | 284.334.567.511 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles); etiqueta mxfp4 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 156,4 GB); safetensors en el modelo base |

## Arquitectura y entrenamiento

El repositorio etiqueta el modelo como MoE (mixture of experts) y como derivado de DeepSeek-V4 en variante Flash, con soporte de vision y modo de razonamiento. El dato de parametros totales (284.334.567.511) procede del modelo base en safetensors. No se dispone de informacion sobre el numero de expertos, la proporcion de parametros activos por token, la longitud de contexto nativa, el volumen de tokens de entrenamiento ni la composicion del dataset.

El proceso de "abliteration" aplicado al modelo base elimina o modifica las direcciones de activacion asociadas al rechazo, de modo que el modelo responde a peticiones que el modelo original rechazaria. No se documenta en la informacion disponible la metodologia concreta de abliteration, el numero de capas intervenidas ni si hubo fases de RLHF o DPO posteriores. La cuantizacion a GGUF esta pensada para llama.cpp y emplea la etiqueta mxfp4, un formato de microescalado en coma flotante de 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno, con etiquetas del repositorio que indican soporte de razonamiento (reasoning).
- Procesamiento de vision: el nombre del modelo incluye "Vision", aunque no se detallan resoluciones, numero de imagenes por prompt ni tareas visuales soportadas.
- Razonamiento multi-paso en modo "thinking" mediante etiquetas think, segun la etiqueta reasoning del repositorio.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Respuestas sin rechazo por diseno (abliterated/uncensored), orientadas a evaluacion de seguridad.
- No se confirma soporte de tool calling ni function calling en la informacion disponible.
- No se confirma soporte de audio ni otras modalidades.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo esta disenado para generar respuestas que los modelos alineados rechazan, lo que permite a equipos de seguridad probar clasificadores, filtros y sistemas de moderacion con entradas adversariales realistas.
- Investigacion sobre alineacion y abliteration: comparar las respuestas del modelo abliterated con las del modelo base permite estudiar que direcciones de activacion codifican el rechazo y como afecta la intervencion al resto de capacidades.
- Pruebas de robustez de pipelines de moderacion: integrar el modelo como generador adversarial en un banco de pruebas que alimente clasificadores de contenido y medir tasas de falsos negativos.
- Analisis de sesgos y contenido sensible en ingles y chino: generar corpus controlados en ambos idiomas para auditar la cobertura de los filtros de una plataforma.
- Despliegue local con llama.cpp para experimentacion: el formato GGUF permite ejecutar el modelo en infraestructura propia sin depender de APIs externas, util para laboratorios con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: al existir el modelo base en safetensors y esta version GGUF, se puede medir la degradacion de calidad y el ahorro de memoria entre precisiones.
- Demostraciones de investigacion sobre vision y razonamiento: el modelo combina entrada visual y modo de razonamiento, lo que permite explorar tareas de analisis de imagenes con cadenas de pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 284.334.567.511 parametros totales, una cuantizacion de 4 bits requiere del orden de 140-160 GB solo para los pesos, mas overhead de contexto y cache KV. El repo completo ocupa 156,4 GB, lo que es coherente con esa estimacion.
- GPU recomendadas: para inferencia comoda se necesita un nodo multi-GPU con 8x H100 80 GB, 8x A100 80 GB o configuraciones equivalentes con al menos 160-192 GB de memoria agregada.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB) ni en configuraciones de dos unidades. Solo seria viable con offloading masivo a RAM del sistema, con latencias muy altas.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) para el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelos, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles. Con offloading a RAM la generacion seria de pocos tokens por segundo; en un nodo multi-GPU la latencia depende de la tasa de expertos activos, que no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-Vision-Uncensored-GGUF | 284,3 B (MoE) | no disponible | MIT | GGUF | Abliterated, vision, en/zh |
| DeepSeek-V4 (variante Flash, original) | no disponible | no disponible | no disponible | safetensors | Modelo base de referencia, alineado |
| orcarouter/Qwen3.8-27B-Uncensored | 27 B | 262K (segun Ollama) | no disponible | GGUF | Alternativa mucho menor, con vision y tool calling |
| Modelos MoE abiertos de gran escala (p. ej. familia DeepSeek V3) | ~600 B+ | 128K en variantes conocidas | licencias abiertas | safetensors/GGUF | Referencia de categoria; datos no verificados en esta busqueda |

La comparativa es limitada porque no se dispone de especificaciones del modelo base ni de benchmarks publicados. El unico punto de comparacion directo con datos concretos es el modelo Qwen3.8-27B-Uncensored del mismo autor, mucho mas pequeno y desplegable en hardware de consumo.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion del rechazo puede producir contenido danino, ilegal o inseguro. No debe exponerse a usuarios finales sin filtros externos.
- Riesgo elevado de alucinacion: no hay datos de evaluacion que permitan acotar la fiabilidad factua.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que anade friccion a despliegues automatizados.
- Requisitos de hardware extremos: 156,4 GB de pesos en GGUF implican infraestructura multi-GPU o offloading a RAM; no es viable en estaciones de trabajo convencionales.
- La licencia MIT del repositorio no exime de las obligaciones de la licencia del modelo base, que no se ha podido verificar en la informacion disponible; conviene revisarla antes de uso comercial.
- No se confirma soporte de tool calling, lo que limita su uso en pipelines de agentes.
- El proceso de cuantizacion puede degradar capacidades de razonamiento y vision respecto al modelo base; no hay mediciones publicadas de esa perdida.
- El repositorio no incluye model card detallada ni documentacion de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/orcarouter/DeepSeek-V4-Flash-Vision-Uncensored-GGUF
- Modelo base: https://huggingface.co/orcarouter/DeepSeek-V4-Flash-Vision-Uncensored
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- OrcaRouter (documentacion): https://docs.orcarouter.ai/introduction
- OrcaRouter (obtencion de API key): https://docs.orcarouter.ai/getting-started/get-api-key
- Qwen3.8-27B-Uncensored en Ollama (mismo autor): https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored
