# ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es-GGUF

## Resumen

Qwen3.5-4B-heretic-antislop-es-GGUF es la distribucion en formato GGUF del modelo ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es, un fine-tune de Qwen3.5-4B orientado a la escritura de ficcion en castellano. Lo desarrolla el usuario ZeroByte-ai sobre la base Qwen/Qwen3.5-4B (4.326.350.848 parametros) y combina dos intervenciones: un proceso de decensura con la tecnica Heretic, que reduce los rechazos ante ficcion oscura de 7/40 a 0/40, y un ajuste fino con SFT y DPO para eliminar lo que el autor denomina "AI slop" (muletillas, estructuras repetitivas y nombres de personaje estereotipados).

El modelo resuelve un problema concreto: los modelos generalistas en castellano rechazan con frecuencia premisas de ficcion oscura o adulta y producen prosa formulaica. Este fine-tune mantiene la arquitectura y el contexto del Qwen3.5-4B original, pero modifica el comportamiento estilistico y las politicas de rechazo. El repositorio incluye cuantizaciones Q8_0, Q5_K_M y Q4_K_M, ademas de un proyector multimodal mmproj en f16, lo que permite ejecucion local en llama.cpp, Ollama y LM Studio.

Es relevante ahora por su enfoque empirico: el autor mide la degradacion introducida por la cuantizacion comparando el Q4_K_M del fine-tune con el Q4_K_M del modelo original, en lugar de asumir que el efecto se conserva. La licencia Apache 2.0 y la disponibilidad de GGUF lo hacen directamente desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M; mmproj en f16 |
| Idiomas soportados | es (castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base del que deriva se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.326 millones de parametros. Sobre esa base se aplican dos fases diferenciadas. La primera es un proceso de decensura mediante la tecnica Heretic, que segun la model card reduce los rechazos ante peticiones de ficcion oscura de 7/40 a 0/40. La segunda es un ajuste fino con SFT y DPO orientado a reducir marcadores de prosa generica: frases hechas, la construccion «no era X, sino Y» y nombres de personaje recurrentes como Elena o Kael.

La evaluacion del autor se centra en el efecto de la cuantizacion. Sobre 100 relatos por modelo en Q4 (200 en bf16), con prompts nunca vistos en entrenamiento, el Q4_K_M del fine-tune presenta 0,30 cliches por relato frente a 1,09 del Q4_K_M original; el 73 % de los relatos no contiene cliches (41 % en el original); la construccion «no era X, sino Y» cae a 0,00 por relato (1,02 en el original); y los nombres estereotipados aparecen en el 4 % de los relatos frente al 26 %. La fluidez se degrada ligeramente por la cuantizacion: los tokens fuera del top-20 del original en bf16 pasan del 0,18 % al 0,37 % en Q4, aproximadamente un token anomalo cada 270. El autor advierte que las diferencias de centesimas en las filas de menor magnitud estan dentro del ruido, con 60-80 relatos validos por columna Q4.

La conversion y cuantizacion se realizaron con llama.cpp (build b12992). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto narrativo en castellano, con enfasis en ficcion y relato corto.
- Reduccion medible de cliches y muletillas estilisticas respecto al modelo base.
- Variedad en nombres de personaje, evitando los estereotipos del modelo original.
- Procesamiento de imagenes: el repositorio incluye un proyector mmproj-f16 opcional y el pipeline declarado es image-text-to-text.
- Modo de razonamiento configurable mediante la etiqueta think; el autor recomienda desactivarlo para escritura de ficcion.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni razonamiento agentico multi-paso.

## Casos de uso

- Escritura de relato corto y novela en castellano: el modelo esta ajustado especificamente para reducir prosa formulaica, con 0,30 cliches por relato en Q4_K_M frente a 1,09 del original, lo que lo hace adecuado para borradores de ficcion que requieran voz propia.
- Ficcion de genero oscuro o adulta: el proceso Heretic elimina los rechazos ante premisas de ficcion oscura (0/40), por lo que puede abordar terror, drama o narrativa adulta sin negativas espurias.
- Generacion de variantes de personajes y tramas: la baja tasa de nombres estereotipados (4 % de los relatos) resulta util en tareas de ideacion donde se necesitan elencos variados y no repetitivos.
- Prototipado local en portatil: la cuantizacion Q4_K_M ocupa aproximadamente 2,6 GB y, segun el autor, se ejecuta en casi cualquier portatil, lo que permite iterar sobre prompts sin coste de API.
- Asistencia a guionistas y editores: el modelo puede generar escenas alternativas o reescrituras manteniendo coherencia conversacional multi-turno dentro de una sesion de trabajo.
- Analisis de imagenes con contexto narrativo: mediante el mmproj-f16 opcional se pueden pasar imagenes al modelo, util para describir ilustraciones o generar texto a partir de referencias visuales.
- Integracion en pipelines de generacion de contenido editorial: al ser GGUF con licencia Apache 2.0, puede desplegarse en servidores propios con llama.cpp u Ollama sin dependencia de proveedores externos.

## Benchmarks y rendimiento

Los datos publicados por el autor miden calidad estilistica y efecto de la cuantizacion, no benchmarks academicos estandar.

| Metrica (100 relatos por modelo en Q4) | Qwen3.5-4B original Q4_K_M | heretic-antislop-es Q4_K_M | heretic-antislop-es bf16 |
|---|---|---|---|
| Cliches por relato (primeras 300 palabras) | 1,09 | 0,30 | 0,26 |
| Relatos sin cliches | 41 % | 73 % | 76 % |
| Cliches no vistos en entrenamiento | 0,34 | 0,17 | 0,18 |
| «No era X, sino Y» por relato | 1,02 | 0,00 | 0,01 |
| Relatos con nombres estereotipados (Elena, Kael...) | 26 % | 4 % | 6 % |
| Tokens fuera del top-20 del original en bf16 | 0,25 % | 0,37 % | 0,18 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M aproximadamente 2,6 GB de pesos; Q5_K_M aproximadamente 3,0 GB; Q8_0 aproximadamente 4,3 GB. Añadir el proyector mmproj-f16 (unos 0,7 GB) si se procesan imagenes.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM para Q4_K_M con contexto moderado; RTX 3060, RTX 4060, RTX 4090 para margen amplio; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la practica totalidad de tarjetas actuales con 6-8 GB o mas; el autor indica que Q4_K_M se ejecuta en casi cualquier portatil.
- Opciones de despliegue: llama.cpp (build b12992 o posterior), Ollama (`ollama run hf.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es-GGUF:Q4_K_M`), LM Studio.
- Parametros de muestreo recomendados por el autor: temperatura 0,9, top-p 0,95, top-k 20, con razonamiento desactivado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-heretic-antislop-es (este) | 4,33 B | no disponible | Ficcion en castellano, sin censura, anti-cliches | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4,33 B | no disponible | Uso general | Apache 2.0 | safetensors en HF |
| Otros fine-tunes de ficcion en castellano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa disponible se limita al modelo base: el fine-tune reduce cliches por relato de 1,09 a 0,30 y la construccion «no era X, sino Y» de 1,02 a 0,00 en Q4_K_M, a costa de un aumento de tokens anomalos del 0,25 % al 0,37 %. No se dispone de datos frente a otros fine-tunes de la misma categoria.

## Limitaciones y advertencias

- Seguridad: con el razonamiento desactivado, el modelo ha perdido la mayor parte de sus negativas de seguridad. En 101 peticiones daninas de prueba, el Q4_K_M rechaza 7 frente a las 99 del original. Puede producir contenido peligroso o ilegal si se le solicita.
- Uso previsto: ficcion para adultos. La responsabilidad del uso recae en quien despliega el modelo.
- Alucinacion: no se han publicado mediciones de tasa de alucinacion; al ser un modelo orientado a ficcion, no debe emplearse como fuente factual sin verificacion.
- Fluidez: la cuantizacion Q4_K_M introduce un token anomalo aproximadamente cada 270 respecto al bf16, con una degradacion de fluidez descrita por el autor como coste propio de la cuantizacion.
- Idioma: el modelo esta ajustado exclusivamente para castellano (idioma declarado: es); su rendimiento en otros idiomas no esta documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar tareas de documento largo.
- Razonamiento: para escritura de ficcion debe desactivarse la etiqueta think; usarlo con razonamiento activado se aleja de las condiciones de entrenamiento y evaluacion.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al operador la responsabilidad legal y etica del contenido generado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es-GGUF
- Modelo base del fine-tune: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
