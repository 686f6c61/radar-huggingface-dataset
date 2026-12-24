# Thox-ai/ThoxCode-8B

## Resumen

ThoxCode-8B es un modelo de generacion de codigo publicado por THOX.ai como derivado configurado de Qwen/Qwen2.5-Coder-7B. No se trata de un entrenamiento propio: THOX no entrena los pesos, sino que empaqueta los pesos upstream de Qwen con un perfil de sistema propio (el THOX Code system profile: "codigo funcional primero, defectos primero en revision, sin APIs inventadas") y con el THOX Knowledge Pack v0.1, una version concreta de su paquete de conocimiento. El nombre "8B" responde a la etiqueta de la familia de producto, no al tamano real de los parametros, que es de 7B.

La relevancia del modelo esta en su enfoque "local-first": se distribuye como build ejecutable en Ollama (`ollama run Thox-ai/thoxcode-8b`), con un unico fichero Q4_K_M de 4,68 GB y licencia Apache-2.0 heredada de Qwen2.5-Coder. El autor reporta mediciones propias en CPU (9,2 tokens/s en generacion larga, huella de 5,47 GB) y una evaluacion estandar THOX fechada el 13 de diciembre de 2026 con GSM8K al 84,7 %, MATH niveles 1–4 al 70,0 % y ARC-Challenge al 80,7 %. El dato mas llamativo de esa evaluacion es que el soporte de tool calling es nulo: 0 % de llamadas nativas y 0 % de coincidencia exacta en 146 prompts de funcion.

Para un desarrollador que evalue el modelo, hay que leerlo como lo que es: un empaquetado de inferencia listo para portatil sobre un base coder solido, no un modelo nuevo ni afinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B) |
| Parametros totales | 7B (etiquetado comercial como "8B" por la familia THOX) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico publicado, fichero de 4,68 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0, heredada de Qwen2.5-Coder (conservar el aviso Apache) |
| Formato de pesos | GGUF empaquetado como Ollama Modelfile; el repo contiene empaquetado y documentacion, los pesos se descargan de la base fijada |
| Modelo base | Qwen/Qwen2.5-Coder-7B |
| Repositorio | Tamano 0,0 GB, sin pesos propios |
| Hash del build | thoxcode-8b:latest, 4.683.074.048 B, SHA256 60e05f21...bfc2463 |

## Arquitectura y entrenamiento

La arquitectura es la del base: un transformer decoder-only de la familia Qwen2.5-Coder-7B, entrenado por Alibaba/Qwen para tareas de codigo. THOX no ha realizado entrenamiento adicional, RLHF ni DPO sobre estos pesos; la unica modificacion es la capa de configuracion (Modelfile, perfil de sistema y Knowledge Pack v0.1). El autor lo declara explicitamente en la model card: "THOX did not train these weights", y califica el estado del repositorio como "PACKAGING ONLY — RUNNABLE BUILD ON OLLAMA".

La innovacion tecnica no esta en el modelo sino en el empaquetado: el perfil de codigo impone instrucciones de comportamiento (priorizar codigo que funcione, priorizar defectos en revision, no inventar APIs) y el Knowledge Pack se inyecta como contexto versionado. Segun la ficha, este empaquetado se rebaso en la v0.2 del registro desde una configuracion sobre Qwen3-8B hacia un base coder, precisamente para que el perfil de codigo operase sobre un modelo entrenado en codigo. La distribucion se hace por Ollama (probado en ollama 0.40.22), lo que cubre la parte de cuantizacion y ejecucion en hardware modesto.

## Capacidades

- Generacion de codigo y revision de codigo: el perfil de sistema esta orientado a codigo funcional y a senalar defectos en revisiones.
- Razonamiento matematico y aritmetico: la evaluacion publicada incluye GSM8K (84,7 %) y MATH niveles 1–4 (70,0 %).
- Razonamiento de sentido comun y preguntas de opcion multiple tipo ARC-Challenge (80,7 %).
- Grounding sobre el Knowledge Pack: el autor reporta 8/8 en pruebas de anclaje al paquete de conocimiento.
- Code smoke test: 3/3 en las pruebas basicas de codigo del autor.
- Modo "sin pensamiento": la evaluacion se ejecuto sin thinking mode; la model card no describe capacidades de razonamiento extendido step-by-step.
- Tool calling / function calling: no operativo en la practica; la evaluacion reporta 0 % de llamadas nativas y 0 % de coincidencia exacta, aunque si acierta a no llamar cuando ninguna herramienta encaja (100 %).
- Idiomas: solo ingles declarado.
- Capacidades multimodales: no disponibles (texto unicamente).

## Casos de uso

- Asistente de codigo en portatil sin GPU: el techo de cuantizacion Q4_K_M de 4,68 GB y el rendimiento medido en CPU (9,2 tokens/s en respuesta larga) permiten autocompletado, explicacion de fragmentos y generacion de funciones cortas en una maquina de desarrollo sin acelerador dedicado.
- Revision de codigo en pre-commit o en local: el perfil de sistema prioriza defectos primero en revision, y el Knowledge Pack aporta reglas de proyecto versionadas que se inyectan como contexto; encaja en un flujo donde no se quieren enviar fuentes a un servicio en la nube.
- Entornos con requisitos de privacidad o soberania de datos: el peso se ejecuta integramente en local con Ollama, sin llamadas salientes, lo que facilita el cumplimiento en equipos de desarrollo con restricciones de tratamiento de datos.
- Generacion de tests y casos borde: la combinacion de razonamiento aritmetico (GSM8K 84,7 %) y conocimiento de codigo permite construir aserciones y datos de prueba a partir de una funcion dada.
- Prototipado y ayuda a la version heredada: el Knowledge Pack versionado puede almacenar convenciones y documentacion de un proyecto concreto, de modo que las respuestas se anclen a esas notas en lugar de a conocimiento generico.
- Evaluacion comparativa de perfilado de prompts: como build reproducible con SHA256, sirve como referencia para medir cuanto aporta el perfil de sistema frente a la misma base sin perfil (el autor no ha publicado todavia la columna de base).
- uso como base para experimentos academicos en modelos configurados: al ser Apache-2.0 y tener el `Modelfile` en el repo, se puede reconstruir el perfil y modificar el Knowledge Pack para estudiar efectos de contexto inyectado.

No es recomendable para pipelines de agentes con tool calling: la evaluacion publicada da 0 % de llamadas nativas y 0 % de coincidencia exacta en 146 prompts.

## Benchmarks y rendimiento

Evaluacion estandar THOX ejecutada el 13-12-2026 sobre el modelo publicado en Ollama, 150 elementos por conjunto, ollama 0.40.22, sin thinking mode, semilla por elemento y prompt de sistema plano (se sustituye el prompt de persona propio de la pagina). A proposito: el autor advierte de que la crema de error es de +-4 puntos con 150 elementos y +-7 con 50, y que no existe columna de base porque no se ha evaluado.

| Test | Base Qwen2.5-Coder-7B | ThoxCode-8B |
|---|---|---|
| GSM8K accuracy | no medida | 84,7 % |
| MATH L1–4 accuracy | no medida | 70,0 % |
| ARC-Challenge accuracy | no medida | 80,7 % |
| Tool calls: llamada nativa realizada | no medida | 0,0 % |
| Tool calls: exact match | no medida | 0,0 % |
| No llamar cuando ninguna herramienta encaja | no medida | 100,0 % |
| GSM8K mediana de tokens de respuesta | no medida | 282 |
| MATH mediana de tokens de respuesta | no medida | 371 |
| ARC mediana de tokens de respuesta | no medida | 8 |

Otras mediciones declaradas por el autor, no repetidas en la pagina actual: 9,2 tokens/s en generacion larga en CPU (31-10-2026), huella de 5,47 GB, grounding 8/8 y code smoke 3/3 (3/3 y 8/8 son conjuntos pequenos y no equivalen a evaluacion estandar). No constan resultados de HumanEval, MBPP ni otros benchmarks de codigo publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como medicion de CUDA. El fichero Q4_K_M ocupa 4,68 GB y la huella total medida en ejecucion es de 5,47 GB; en GPU cabe holgadamente en tarjetas de 8 GB o superiores.
- GPU recomendadas: no hay lista oficial en la ficha. Por tamano de fichero (4,68 GB), una RTX 3060 de 8 GB, RTX 4060 Ti de 8-16 GB o RTX 4090 de 24 GB pueden alojar el modelo cuantizado; A100/H100 no son necesarias y tampoco estan recomendadas explicitamente.
- CPU: el propio autor mide el modelo en CPU (9,2 tokens/s en generacion larga, 2026-10-31), por lo que es viable en equipos de sobremesa o portatiles sin GPU dedicada, con el inconveniente de latencia por token.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxcode-8b`), construyendo desde el `Modelfile` del repositorio, y llama.cpp por ser pesos GGUF. No hay soporte documentado de vLLM ni TGI para este empaquetado.
- Latencia y throughput: unico dato publicado, 9,2 tokens/s en generacion larga sobre CPU. En GPU no hay mediciones publicadas.
- Estado de compatibilidad con dispositivos THOX: la propia ficha indica "Not sized for THOX devices: device fit not measured yet", es decir, el encaje en esos dispositivos no estaba medido en el momento de redactar la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxCode-8B | 7B (etiqueta 8B) | no disponible | GSM8K 84,7 %, MATH L1–4 70,0 %, ARC-C 80,7 % (eval THOX) | Apache-2.0 | Ollama, GGUF Q4_K_M |
| Qwen2.5-Coder-7B | 7B | no disponible en la ficha | no medida en la ficha de THOX | Apache-2.0 | Hugging Face, multiples cuantizaciones |
| Qwen3-8B (configuracion previa de la familia THOX) | 8B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros coder de 7-8B en GGUF | 7-8B | no disponible | no disponible | variable | variable |

La comparacion directa solo es saneada frente a la base: los pesos son los mismos que Qwen2.5-Coder-7B, de modo que la unica diferencia medible es el perfil de sistema y el Knowledge Pack. El autor no ha publicado la evaluacion de la base, por lo que no es posible cuantificar la mejora atribuible al empaquetado. Frente a alternativas de terceros (CodeLlama, DeepSeek-Coder, StarCoder2 y similares) no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Tool calling inoperativo: 0 % de llamadas nativas y 0 % de exact match en 146 prompts de evaluacion. No usarlo en agentes ni en funciones que dependan de llamadas a herramientas.
- Solo ingles declarado: no hay soporte documentado de espanol ni de otros idiomas; las respuestas en castellano pueden degradarse.
- No es un modelo afinado: se trata de un empaquetado de Qwen2.5-Coder-7B con un perfil de sistema y un paquete de conocimiento versionado; cualquier mejora real de calidad frente al base esta sin demostrar.
- Resultados medidos en un solo PC con conjuntos de 150 elementos: el propio autor advierte de sus intervalos (+-4 puntos a 150 items, +-7 a 50) y de que las cifras cercanas deben tratarse como empates.
- Capacidad de contexto no documentada: no hay longitud de contexto declarada en la informacion disponible, lo que impide planificar tareas de repositorio completo o analisis de ficheros largos con garantias.
- Riesgo de alucinacion en APIs: el perfil de sistema prohibe inventar APIs, pero es una instruccion, no una garantia; en un modelo sin tool calling no hay verificacion automatica de firmas ni de simbolos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero obliga a conservar el aviso de la licencia; los elementos propios de THOX (perfil de sistema, Knowledge Pack, empaquetado) se rigen por lo que indique el repositorio, y la ficha menciona "THOX-owned elements" sin detallar terminos adicionales.
- Cero traccion publica: 0 descargas y 0 likes en el momento de la consulta, repositorio de 0,0 GB sin pesos propios, lo que limita la comunidad y el soporte.
- Estado del repositorio: el paquete no incluye los pesos; dependes de que Ollama resuelva correctamente la base fijada. Un cambio en la base o en la disponibilidad del Knowledge Pack afectaria al resultado.
- Compatibilidad con dispositivos THOX no verificada: la propia ficha indica que el encaje en esos dispositivos no se ha medido.
- Modo thinking no evaluado: la evaluacion se hizo sin thinking mode, por lo que no hay datos de comportamiento en modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxCode-8B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Ejecucion en Ollama: `ollama run Thox-ai/thoxcode-8b`
- Assets de la model card: badges, diagrama de stack y graficas de accuracy, tool calling y tokens de respuesta disponibles en `assets/` del repositorio
- Paper, blog del autor y demos: no disponibles en la informacion proporcionada
