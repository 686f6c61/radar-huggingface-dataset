# pearsonkyle/gemma4-e4b-coder-gptq-w4a16

## Resumen

`pearsonkyle/gemma4-e4b-coder-gptq-w4a16` es una cuantizacion de 4 bits del modelo `gemma4-e4b-coder`, un ajuste fino de Gemma 4 E4B de Google orientado a agentes que invocan herramientas a traves del Model Context Protocol (MCP). El autor, pearsonkyle, comprime los pesos originales en 16 bits a 4 bits mediante GPTQ con esquema W4A16 (pesos de 4 bits, activaciones de 16 bits), reduciendo el tamano de descarga de 14,9 GiB a 9,6 GiB.

La relevancia de esta version radica en que vLLM la carga directamente sin conversion adicional, lo que facilita el despliegue en produccion de un modelo de codigo y uso de herramientas en hardware moderado. El repositorio incluye ademas un drafter (modelo pequeno para decodificacion especulativa) entrenado sobre la propia salida del modelo, con una tasa de aceptacion del primer token predicho del 87-91% en turnos de aplicacion reservados.

La ficha se centra en la version cuantizada; los datos de arquitectura, entrenamiento y capacidades heredados del modelo base se indican como tales cuando la informacion disponible lo permite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del Hub no esta verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue con `--max-model-len 131072`) |
| Tipos de cuantizacion | GPTQ W4A16 (int4, 4-bit) con compressed-tensors; build GGUF separado para llama.cpp |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors (compatible con transformers y vLLM); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GPTQ W4A16 de un ajuste fino de Gemma 4 E4B. La cuantizacion se realizo con `llm-compressor` y produce pesos en formato `compressed-tensors`, cargables por vLLM. El modelo base `pearsonkyle/gemma4-e4b-coder` esta especializado en agentes que llaman herramientas sobre MCP, con soporte de tool use, function calling y "coding harnesses".

El repositorio incluye un drafter para decodificacion especulativa entrenado sobre la salida del propio modelo. Segun la model card, la primera prediccion del drafter se acepta en el 87-91% de tokens en turnos reservados de aplicacion (frente al 79-85% del drafter de Google), y las llamadas a herramientas se decodifican hasta 1,9 veces mas rapido que sin drafter bajo llama.cpp. Los tags mencionan tambien MTP (multi-token prediction) y decodificacion especulativa. No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Uso de herramientas y function calling, con parser de tool calls especifico de Gemma 4 en vLLM (`--tool-call-parser gemma4`).
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento (`--reasoning-parser gemma4`) y etiquetas think.
- Integracion con herramientas MCP (Model Context Protocol) en modo agente.
- Generacion de codigo y asistencia en tareas de programacion.
- Decodificacion especulativa mediante drafter incluido en el repositorio.
- Modo de razonamiento activable o desactivable (los resultados de la model card distinguen "thinking off").
- Capacidades multilingues limitadas al ingles segun el campo `language`.

## Casos de uso

- Agentes de codigo con MCP: el modelo puede invocar herramientas externas (editores, linters, ejecutores de tests) en un bucle agentico; su ajuste especifico para MCP y su soporte de function calling lo hacen adecuado para harnesses de programacion automatizada.
- Automatizacion de tareas de desarrollo en CI/CD: integrado via vLLM con `--enable-auto-tool-choice`, puede ejecutar llamadas a herramientas tipadas (parser `gemma4_typed_args.py`) para consultar estado de repositorios, lanzar builds o interpretar resultados.
- Asistentes conversacionales de dominio tecnico en ingles: con 131.072 tokens de contexto puede mantener conversaciones multi-turno con documentacion extensa cargada en el prompt.
- Evaluacion y prototipado de agentes: el build de 9,6 GiB permite desplegar un agente funcional en una unica GPU de gama media-alta sin necesidad de conversion manual de pesos.
- Servicio de inferencia con vLLM: la compatibilidad directa con `vllm serve` y el formato compressed-tensors facilitan el despliegue en produccion con cache KV en fp8 (`--kv-cache-dtype fp8_e4m3`).
- Aceleracion de inferencia en entornos con llama.cpp: para despliegues en CPU o GPU consumer, el repo GGUF separado y el drafter incluido permiten reducir latencia en llamadas a herramientas.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son pruebas propias del autor sobre aplicaciones, comparando la version cuantizada con el modelo en precision completa:

| Prueba | W4A16 (este modelo) | Precision completa |
|---|---|---|
| Deck Doctor MCP, llamada unica | 0,943 | 0,939 |
| Exoplanet Science Lab MCP (thinking off) | 0,684 | 0,700 |
| Loop benchmark: intentos con bucle | 0 de 84 | 0 de 84 |
| Loop benchmark: tasa de resolucion | 45% | 45% |
| Aceptacion del primer token del drafter | 87-91% | Drafter de Google: 79-85% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos en 4 bits: 9,6 GiB segun la model card (descarga de 14,9 GiB en precision completa).
- VRAM estimada para inferencia: no disponible de forma explicita; los 9,6 GiB de pesos mas la cache KV (configurable en fp8 con `--kv-cache-dtype fp8_e4m3`) determinan el requisito, que no se concreta en la informacion.
- GPU recomendadas: no disponible; el ejemplo de despliegue usa vLLM, lo que sugiere GPUs con soporte CUDA, pero no se especifican modelos concretos.
- Cabe en GPU consumer: no confirmado en la informacion; el tamano de pesos de 9,6 GiB es compatible con GPUs de 12-16 GB o superiores, pero no se detalla.
- Opciones de despliegue: vLLM 0.31.0 con transformers 5.17.0 (carga directa), llama.cpp mediante el repo GGUF separado.
- Latencia y throughput: no disponible; solo se indica una aceleracion de hasta 1,9 veces en llamadas a herramientas con drafter bajo llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-e4b-coder-gptq-w4a16 | No disponible | 131.072 | Pruebas de aplicacion propias (ver tabla) | Gemma | Hugging Face |
| gemma4-e4b-coder (precision completa) | No disponible | No disponible | Deck Doctor MCP 0,939; Exoplanet 0,700 | Gemma | Hugging Face |
| gemma4-e4b-coder-gguf | No disponible | No disponible | No disponible | Gemma | Hugging Face |

No se dispone de datos de modelos alternativos de terceros en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language`; no hay evidencia de capacidades multilingues.
- La cuantizacion a 4 bits introduce una ligera perdida en tareas de razonamiento: Exoplanet Science Lab MCP baja de 0,700 a 0,684 en modo sin razonamiento.
- El modelo esta especializado en agentes con MCP y codigo; su comportamiento en tareas generales fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o alucinacion.
- La licencia Gemma impone restricciones de uso comercial segun los terminos de Google; es necesario revisarlos antes de desplegar en produccion.
- El recuento de parametros del Hub no esta verificado y no debe usarse para estimar VRAM.
- El drafter incluido esta entrenado sobre la salida del propio modelo; su tasa de aceptacion puede degradarse fuera de los dominios de aplicacion evaluados.
- La configuracion de muestreo recomendada (temperatura 0,6, top_k 64, top_p 0,95, sin penalizacion de repeticion) es la de `generation_config.json`; desviarse de ella puede afectar a la calidad de las llamadas a herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gptq-w4a16
- Modelo base: https://huggingface.co/pearsonkyle/gemma4-e4b-coder
- Build GGUF: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gguf
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
