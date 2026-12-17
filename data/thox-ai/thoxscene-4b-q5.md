# Thox-ai/ThoxScene-4B-Q5

## Resumen

ThoxScene-4B-Q5 es un fine-tune de Qwen/Qwen3.5-4B (con una etapa intermedia sobre ccore/Qwen3.5-4B-3D-Coder) desarrollado por Thox-ai, orientado a la generacion de codigo Three.js y escenas 3D interactivas, ademas de razonamiento y function calling. Se distribuye en cuantizaciones Q5_K_M (3,07 GB) y Q8_0 (4,48 GB) en formato GGUF, junto con pesos safetensors en FP16, y esta pensado para ejecucion on-device en dispositivos con 12 GB de RAM (ThoxMini y ThoxClip, basados en Allwinner A733).

El modelo cuenta con 4.205.751.296 parametros y una ventana de contexto de 32.768 tokens segun la tabla de dispositivos publicada. Su relevancia actual radica en que ofrece una alternativa compacta y de licencia Apache 2.0 para generacion de escenas 3D en cliente, con soporte nativo de tool calling y un contrato de uso particular: debe servirse con el modo de razonamiento desactivado, ya que el preambulo de razonamiento del modelo base desplaza la salida directa de escena para la que fue entrenado.

La model card declara resultados propios en GSM8K (78,7 %), MATH niveles 1-4 (64,7 %), ARC-Challenge (92,0 %) y function calling (91,8 % de llamadas nativas, 50,7 % de coincidencia exacta), medidos con 150 items por conjunto y thinking activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun tabla de dispositivos ThoxMini/ThoxClip) |
| Tipos de cuantizacion | Q5_K_M (3,07 GB), Q8_0 (4,48 GB), FP16 safetensors (9,08 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de Qwen/Qwen3.5-4B y pasa por un modelo intermedio ccore/Qwen3.5-4B-3D-Coder antes del fine-tune final. La model card menciona un snapshot de entrenamiento denominado `v2-lora-r64`, lo que sugiere un ajuste mediante LoRA con rango 64 sobre el modelo base. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Como innovacion practica, la ficha documenta un contrato de inferencia especifico: el modelo debe ejecutarse con el razonamiento desactivado (etiquetas think deshabilitadas en la plantilla de chat o `"think": false` en la API de Ollama). Con el razonamiento activado, el preambulo del modelo base interfiere con la salida directa de escena HTML que el fine-tune fue entrenado para producir. Ademas, se recomienda desactivar MTP en LM Studio para esta familia de modelos.

## Capacidades

- Generacion de codigo Three.js: produce archivos HTML autocontenidos con escenas 3D interactivas.
- Razonamiento matematico: GSM8K y MATH niveles 1-4 evaluados en la model card.
- Razonamiento de sentido comun y ciencia: ARC-Challenge con 92,0 % de acierto declarado.
- Tool calling / function calling: 91,8 % de llamadas nativas correctas y 94,0 % de abstencion cuando ninguna herramienta aplica.
- Generacion de texto conversacional en ingles.
- Ejecucion on-device en hardware ARM (Allwinner A733) con 12 GB de RAM.
- Soporte de inferencia via llama.cpp, Ollama y LM Studio.
- Capacidad multilingue: limitada al ingles segun los metadatos.

## Casos de uso

- Generacion de escenas 3D en el navegador: el modelo devuelve un archivo HTML completo con Three.js que renderiza una escena interactiva a partir de una descripcion en lenguaje natural, lo que permite prototipado rapido de visualizaciones 3D sin escribir codigo manualmente.
- Asistentes de diseno 3D integrados en editores web: gracias a su ventana de 32.768 tokens puede mantener el contexto de una escena existente y generar modificaciones coherentes sobre el codigo previo.
- Automatizacion de function calling en agentes ligeros: con un 91,8 % de llamadas nativas y un 94,0 % de abstencion cuando no hay herramienta aplicable, es adecuado para pipelines de agentes con conjuntos de herramientas acotados.
- Inferencia on-device en dispositivos embebidos: los builds Q5_K_M caben en 9.593 MB de RAM pico medidos en Allwinner A733 con 12 GB, lo que permite desplegar el modelo en dispositivos ThoxMini y ThoxClip sin GPU dedicada.
- Educacion y tutoria de matematicas: los resultados en GSM8K (78,7 %) y MATH L1-4 (64,7 %) lo hacen util para resolver y explicar problemas de nivel escolar y preuniversitario en ingles.
- Generacion de codigo en pipelines de CI/CD: al soportar tool calling y formatos GGUF ligeros, puede integrarse como paso de generacion de snippets o validacion de escenas en flujos automatizados.
- Evaluacion comparativa de modelos pequenos: su publicacion de resultados con semillas fijas y conjuntos de 150 items facilita la reproducibilidad en estudios de modelos de 4B.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluacion THOX estandar, 150 items por conjunto, Ollama 0.40.17, thinking activado, semilla por item):

| Test | ThoxScene-4B-Q5 |
|---|---|
| GSM8K accuracy | 78,7 % |
| MATH L1-4 accuracy | 64,7 % |
| ARC-Challenge accuracy | 92,0 % |
| Tool calls: llamada nativa realizada | 91,8 % |
| Tool calls: coincidencia exacta | 50,7 % |
| Sin llamada cuando ninguna herramienta aplica | 94,0 % |
| GSM8K tokens medianos de respuesta | 798 |
| MATH tokens medianos de respuesta | 1.186 |
| ARC tokens medianos de respuesta | 396 |

Evaluacion de render con pesos identicos a ThoxScene-4B (segun la seccion heredada de la model card): render-valido 70,8 % frente a 20,8 % del base upstream, sintaxis-valida 91,7 %, truncamiento 4,2 %, clase THOX 5/6.

Advertencias del propio autor: los conjuntos son pequenos (±4 puntos a 150 items, ±7 a 50), medidos en un solo PC, y no existe columna base porque no se encontro un GGUF publico del modelo base. La seccion de render no fue re-medida para esta pagina.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q5_K_M ocupa 3,07 GB en disco y 9.593 MB de RAM pico medidos en contexto de 32.768 tokens; Q8_0 ocupa 4,48 GB; FP16 safetensors 9,08 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo esta orientado a CPU/on-device.
- Cabe en consumer GPU: si, en GPUs con al menos 4-6 GB de VRAM para Q5_K_M y 6-8 GB para Q8_0 (estimacion basada en el tamano de los ficheros; no confirmada por el autor).
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxscene-4b:q5_k_m`), llama.cpp (build reciente con soporte Qwen3.5), LM Studio (desactivar MTP).
- Latencia y throughput: no disponibles.
- Hardware validado: ThoxMini y ThoxClip (Allwinner A733, 12 GB RAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxScene-4B-Q5 | 4,2B | 32.768 | Apache 2.0 | GGUF + safetensors en HF | Fine-tune de Qwen3.5-4B para Three.js y tool calling |
| Qwen/Qwen3.5-4B (base) | 4,2B (aprox.) | No disponible | No disponible | HF | Modelo base; sin resultados publicados en esta ficha |
| ccore/Qwen3.5-4B-3D-Coder | No disponible | No disponible | No disponible | HF | Modelo intermedio del pipeline de fine-tune |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta entrenado para servirse con el razonamiento desactivado; con thinking activado, la salida de escena se degrada.
- Solo soporta ingles segun los metadatos; no hay evaluacion multilingue.
- La coincidencia exacta en tool calling es del 50,7 %, lo que implica que aproximadamente la mitad de las llamadas no coinciden exactamente con la referencia, aunque se realicen.
- Los benchmarks provienen de conjuntos pequenos (150 items) medidos en un unico equipo, con margen de error de ±4 a ±7 puntos; los numeros cercanos deben tratarse como empates.
- El estado del modelo se declara como "DOCUMENTED BASELINE": supera al base upstream en todas las metricas, pero no alcanzo los umbrales de promocion pre-registrados del programa.
- La seccion de evaluacion de render no fue re-medida para esta pagina y procede de una model card anterior.
- Riesgo de alucinacion en generacion de codigo Three.js: el 4,2 % de truncamiento y el 8,3 % de sintaxis invalida en la evaluacion de render indican que no todas las salidas son directamente ejecutables.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3.5-4B, no detalladas en la informacion disponible.
- El repo ocupa 34,0 GB, muy por encima del tamano de los ficheros individuales, por lo que la descarga completa no es necesaria para usar una cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxScene-4B-Q5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo intermedio: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Ollama: `ollama run Thox-ai/thoxscene-4b:q5_k_m`
