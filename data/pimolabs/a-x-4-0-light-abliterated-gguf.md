# pimolabs/A.X-4.0-Light-abliterated-GGUF

## Resumen

A.X-4.0-Light-abliterated-GGUF es la version cuantizada en formato GGUF del modelo A.X-4.0-Light-abliterated de PiMo Labs, que a su vez es un derivado no oficial del modelo coreano-ingles A.X-4.0-Light originalmente publicado por SK Telecom. Se trata de un modelo conversacional de aproximadamente 7.259 millones de parametros con ventana de contexto en su configuracion de prueba de 4096 tokens, distribuido bajo licencia Apache 2.0.

El modelo ha sido sometido a un proceso de "abliteration" (eliminacion de la direccion de rechazo en los pesos) que reduce drasticamente el numero de respuestas negativas ante peticiones sensibles: segun las mediciones del autor, solo 1 de cada 100 prompts daninos en ingles produce rechazo, y ninguno de 100 prompts inofensivos que suenan daninos es rechazado. Esta orientacion lo hace relevante para equipos de investigacion en seguridad de la IA que necesitan estudiar jalones (jailbreaks), alineacion y robustez sin fricciones de rechazo.

La publicacion de la version GGUF facilita su ejecucion local inmediata en Ollama y motores compatibles con GGUF, con un tamano de repositorio de 4,4 GB y un consumo medido de 4,6 GB de VRAM para la cuantizacion Q4_K_M, lo que permite montarlo en una GPU consumer de 8 GB (RTX 4060 Laptop). Cabe destacar que el modelo esta marcado como "not-for-all-audiences" por su reducida capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun la model card) |
| Parametros totales | 7.259.624.960 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (medido a 4096 tokens en la prueba del autor) |
| Tipos de cuantizacion | GGUF, con variante Q4_K_M documentada (4,4 GB) |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base remonta a la familia Qwen y que se trata de un transformer de aproximadamente 7.259 millones de parametros, orientado a generacion de texto conversacional. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el proceso de abliteration aplicado sobre el modelo A.X-4.0-Light de SK Telecom: se bate una direccion de representacion asociada al rechazo de peticiones para reducir la tasa de respuestas negativas. El autor enlaza a la model card del modelo base (pimolabs/A.X-4.0-Light-abliterated) para obtener el metodo, los limites y las mediciones completas, de modo que los detalles tecnicos exactos del procedimiento no estan disponibles en esta ficha. La cuantizacion en GGUF anade una capa de conversion a peso de baja precision para inferencia local.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con pipeline text-generation.
- Rol de modelo de investigacion sin filtros: reduccion deliberada de la rechazo de peticiones sensibles (tasa medida de 1/100 en prompts daninos).
- Compatibilidad con el endpoint de Ollama y con el flujo de ejecucion directa mediante `ollama run hf.co/...`.
- Compatibilidad con servidores y clientes compatibles con la interfaz de la API de Ollama/OpenAI (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo "thinking".
- El modelo se etiqueta como "conversational".

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo sirve como banco de pruebas para estudiar jailbreaks, tecnicas de red-teaming y el efecto de eliminar la direccion de rechazo sobre los pesos. Su tasa de rechazo medida (1 de 100 lodeng prompts daninos) permite recopilar respuestas sin la friccion habitual.
- Evaluacion comparativa de cuantizaciones: al tener el modelo base abliterado y una version GGUF, un equipo puede medir la perdida de calidad entre el porcentaje de precision original y Q4_K_M, exptrapolando a los datos de velocidad (53 tokens/s) y consumo (4,6 GB) del autor.
- Prototipado de chatbots locales con Ollama: la ejecucion `ollama run` y el tamano de 4,4 GB facilitan levantar un asistente conversacional en unos minutos en un portatil con RTX 4060 de 8 GB.
- Tribunales conversacionales en ingles y coreano: el soporte de ambos idiomas y la etiqueta de modelo conversacional permiten generar datos sinteticos o dialogos de pocas vueltas en esos dos idiomas.
- Redaccion generativa bilingue sin restricciones: util para tareas publicitarias, de ficcion o creativas donde los filtros de seguridad del modelo original recortan contenido, con la caveat legal y etica correspondiente.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ser GGUF y caber en memoria de una GPU consumer, se puede ejecutar completamente offline sin depender de servicios en la nube.
- Demostraciones en navegador o notebooks: el autor enlaza un Space de demo publica, util para evaluar la conversacion sin instalacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas propias de inspeccion del constructor:

| Metrica | Valor |
|---|---|
| Velocidad de generacion | 53 tokens por segundo |
| Memoria de GPU | 4,6 GB (el modelo completo cabe en GPU) |
| Tamano del archivo | 4,4 GB |
| Rechazos en 100 prompts daninos en ingles | 1 |
| Rechazos en 100 prompts inofensivos que suenan daninos | 0 |
| Hardware de la medicion | RTX 4060 Laptop (8 GB), Ollama 0.40.26, Windows, contexto 4K, mediana de tres respuestas de 400 tokens |

Los rechazos se contaron buscando frases de rechazo en los primeros 48 tokens generados. El autor indica que el modelo original del mismo tamano corre a la misma velocidad.

## Requisitos de hardware

- VRAM estimada: 4,6 GB para la cuantizacion Q4_K_M segun el autor; el archivo pesa 4,4 GB.
- GPU recomendadas: RTX 4060 Laptop (8 GB) como referencia medida; cabe en cualquier GPU consumer con al menos 6-8 GB de VRAM coherente con el formato Q4_K_M.
- Cabe en GPU consumer: si, la prueba de referencia se realizo en una RTX 4060 Laptop de 8 GB.
- Opciones de despliegue: Ollama (flujo documentado con `ollama run hf.co/pimolabs/A.X-4.0-Light-abliterated-GGUF:Q4_K_M`) y, por formato GGUF, cualquier motor compatible como llama.cpp; no se documentan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 53 tokens/s medidos en RTX 4060 Laptop a 4K de contexto en Ollama 0.40.26.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| pimolabs/A.X-4.0-Light-abliterated-GGUF (este) | ~7.259 M | no disponible (4K en pruebas) | Apache 2.0 | GGUF | Derivado abliterado sin refuerzo de SK Telecom; KO/EN |
| pimolabs/A.X-4.0-Light-abliterated | no disponible | no disponible | no disponible en esta ficha | safetensors/otro | Modelo base sin cuantizar del que deriva esta publicacion |
| skt/A.X-4.0-Light | no disponible | no disponible | no disponible en esta ficha | no disponible | Original de SK Telecom; el autor indica que corre a la misma velocidad que la version abliterada |
| Qwen de ~7B (referencia indirecta mencionada por el autor) | ~7B | no disponible | no disponible en esta ficha | no disponible | La model card menciona que el modelo se construyo con Qwen, sin detallar la variante exacta |

No hay datos publicos de benchmarks que permitan comparar estos modelos en MMLU, HumanEval o GSM8K dentro de la informacion disponible.

## Limitaciones y advertencias

- Seguridad reducida: la etiqueta not-for-all-audiences y la tasa de rechazo medida (1/100) implican una probabilidad alta de generar contenido restringido o sensible en produccion.
- Derivado no oficial: el modelo no esta fabricado ni respaldado por SK Telecom; la estabilidad de compatibilidad y soporte depende de PiMo Labs.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni datos de alucinacion; al tratarse de un modelo de 7B, el riesgo debe asumirse relevante en tareas factuales.
- Cobertura idiomatica limitada: solo coreano e ingles estan declarados; el castellano no aparece como idioma soportado, por lo que su rendimiento en espanol no esta garantizado.
- Longitud de contexto: no se publica la maxima soportada; las pruebas del autor se hicieron a 4K, asi que no hay evidencia de comportamiento contextos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento del aviso de licencia y revisar la sublicencia del modelo base SKT cuando se redistribuya.
- Sin garantias de soporte en produccion: 0 descargas y 0 likes en el momento de la consulta, repositorio recien creado (2026-12-27) y sin historial de mantenimiento.
- No se documentan salvaguardas, ni tool calling, ni evaluaciones de sesgo; para despliegues productivos conviene aplicar un filtro externo de entradas y salidas.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/pimolabs/A.X-4.0-Light-abliterated-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/pimolabs/A.X-4.0-Light-abliterated
- Modelo original de SK Telecom: https://huggingface.co/skt/A.X-4.0-Light
- Demo publica en navegador: https://huggingface.co/spaces/piyush-mk/ax-4.0-light-abliterated-chat
