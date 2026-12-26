# webmp3/Sakura-Agent-Venus-35BA3B-BF16-GGUF

## Resumen

Sakura-Agent-Venus-35BA3B-BF16-GGUF es la conversion a GGUF en precision completa (BF16, sin cuantizar) del modelo Agent-Venus-35BA3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Venus de Ant Group (inclusionAI) y afinado a partir de Qwen4-35B-A3B. El modelo esta orientado a tareas de agente: uso de herramientas, manejo de archivos, navegadores y aplicaciones de escritorio. La conversion la realiza el usuario de la comunidad webmp3 de forma independiente, no inclusionAI, leyendo los safetensors originales con el `convert_hf_to_gguf.py` oficial de llama.cpp.

El interes de esta publicacion reside en que preserva los pesos sin perdida de cuantizacion, lo que la hace util para generar cuantizaciones propias (Q4, Q8, etc.) o para ejecutar el modelo en precision completa. El repositorio ocupa 112,8 GB repartidos en tres archivos: dos de pesos (el segundo incluye la cabeza de prediccion multi-token) y un tercero con la tabla de n-gramas por capa, que llama.cpp puede leer desde SSD en lugar de cargarla en memoria.

La arquitectura es Qwen4 MoE con 35B parametros totales y 3B activos, y una ventana de contexto declarada de hasta 1.048.576 tokens. El repositorio es solo texto: no incluye proyector de vision, aunque el modelo original si puede leer imagenes. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 35B (56.376.690.560 parametros segun metadatos del Hub) |
| Parametros activos | 3B (35B-A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | Este repositorio es BF16 sin cuantizar; no incluye variantes cuantizadas |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16, tres archivos divisibles: 47,5 GB + 24,3 GB + 41,0 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos basada en Qwen4-35B-A3B. El checkpoint GGUF se compone de tres archivos: el primero y el segundo contienen los pesos del modelo (el segundo incluye una cabeza de prediccion multi-token), y el tercero contiene una tabla de n-gramas por capa, un componente adicional que llama.cpp puede leer directamente desde disco (versiones b12973 o posteriores), de modo que solo unos 72 GB de pesos deben residir en RAM y memoria grafica, mas el espacio del contexto. La conversion se realizo con el script `convert_hf_to_gguf.py` sin modificar de la revision `b580dc116e822c85138c7dfcfc396ec60645cb23` de llama.cpp, a partir del commit original `f24ab44072b4ab86b52c4c4ea2d2571aaf64b403`.

No se detallan en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas concretas de RLHF o DPO. La model card solo indica que Agent-Venus esta afinado a partir de Qwen4-35B-A3B y orientado a operar con herramientas, archivos, navegadores y aplicaciones de escritorio. Tampoco se documenta el mecanismo exacto de incluso de la cabeza de prediccion multi-token ni de la tabla de n-gramas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Uso de herramientas (tool-use) y llamada a funciones, segun los tags del repositorio.
- Comportamiento de agente: operacion con herramientas, archivos, navegadores y aplicaciones de escritorio.
- Contexto muy largo, de hasta 1.048.576 tokens, adecuado para tareas con muchos documentos o historial extenso.
- Prediccion multi-token mediante la cabeza incluida en el segundo archivo.
- Soporte de contexto extendido mediante tabla de n-gramas por capa (componente auxiliar del GGUF).
- Entrada solo texto en este repositorio; el modelo original admite imagenes, pero aqui no hay proyector de vision.
- Compatible con endpoints y con llama-server mediante `--jinja`.

## Casos de uso

- Generacion de cuantizaciones propias: al estar en BF16 sin perdida, se puede usar como fuente para producir versiones Q4/Q5/Q8 con llama.cpp o tools de cuantizacion, sin partir de pesos ya degradados.
- Ejecucion en precision completa en entornos con memoria amplia: alrededor de 72 GB de pesos residentes permiten servir el modelo con calidad de referencia en un servidor con GPU de gran capacidad.
- Agente de automatizacion de escritorio: el modelo esta afinado para operar aplicaciones y archivos, por lo que encaja en asistentes que ejecutan acciones sobre el sistema mediante tool calling.
- Navegacion web asistida: con tool use y contexto de hasta 1M tokens, puede mantener el historial de sesiones de navegacion y documentos consultados dentro de una misma ventana.
- Procesado de repositorios y archivos grandes: la ventana de 1M tokens permite introducir arboles de directorios, ficheros completos o logs extensos para tareas de analisis o edicion asistida.
- Atencion al cliente multilingue (en/zh): conversaciones multi-turno con historial largo para usuarios angloparlantes y sinofonos.
- Evaluacion comparativa de calidad: al ser BF16, sirve como referencia contra la que medir la degradacion de cuantizaciones de Agent-Venus-35BA3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card muestra una imagen con resultados de seguridad y capacidad publicados por inclusionAI para el modelo original, pero advierte explicitamente de que describen el modelo original y no se han medido sobre estos archivos GGUF. No hay datos de velocidad, latencia ni consumo de memoria medidos por el conversor.

## Requisitos de hardware

- VRAM/RAM: los pesos BF16 suman aproximadamente 72 GB si la tabla de n-gramas se lee desde SSD (llama.cpp b12973 o posterior). Hay que anadir el espacio del contexto, que crece con la longitud de la ventana solicitada.
- Sin la lectura desde SSD de la tabla de n-gramas, la memoria necesaria se acerca a los 112,8 GB totales del repositorio.
- GPU recomendadas: configuraciones con 80 GB o mas por dispositivo (H100, A100 80GB) para cargar los pesos; en practica, varias GPU para cubrir los 72 GB de pesos mas contexto.
- GPU de consumo (RTX 4090, 24 GB): no cabe en precision completa; encaja solo si se generan cuantizaciones de menor precision a partir de este repositorio.
- Despliegue: llama.cpp / llama-server con soporte reciente de Qwen4 MoE; no se documentan instrucciones para vLLM, Ollama o TGI en la informacion disponible.
- Parametros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20` con `--jinja`.
- Latencia y throughput: no disponibles; el autor indica que no ha medido el uso de memoria ni la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Agent-Venus-35BA3B-BF16 (este repo) | 35B totales / 3B activos | 1.048.576 tokens | Apache 2.0 | GGUF BF16, 3 archivos | Repo comunitario; 518 descargas |
| Agent-Venus-35BA3B (inclusionAI) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original; admite tambien imagenes |
| Qwen4-35B-A3B (Qwen) | 35B totales / 3B activos | no disponible | no disponible | safetensors | Modelo base sobre el que se afino Agent-Venus |

No hay en la informacion proporcionada datos de rendimiento comparado entre estos modelos ni de otros alternativas de la misma categoria. La diferencia principal documentada entre el modelo original y esta version es el formato y que aqui falta el proyector de vision.

## Limitaciones y advertencias

- El conversor no ha ejecutado la generacion de texto con estos archivos ni ha medido su calidad; no hay garantia empirica de que la salida sea equivalente al original.
- La comparacion byte a byte contra un run local y un GGUF de terceros solo se hizo con un modelo de referencia distinto (Qwen2.5-0.5B-Instruct) y con otra revision de llama.cpp, no con este modelo ni con esta revision del conversor.
- Requiere una build reciente de llama.cpp con soporte de Qwen4 MoE; versiones antiguas no cargaran los archivos.
- Los tres archivos GGUF son obligatorios y deben estar en la misma carpeta; cargar solo el primero sin los demas no es suficiente.
- Sin vision: este repositorio no incluye proyector de imagenes, aunque el modelo original puede procesar imagenes.
- La tabla de n-gramas puede inflar el uso de memoria si no se usa la lectura desde SSD de llama.cpp b12973 o posterior.
- Idiomas: solo ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion y sesgos: no hay datos publicados en la informacion disponible; al ser un modelo de agente con tool calling, conviene validar acciones antes de ejecutarlas sobre sistemas reales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una conversion comunitaria no oficial de inclusionAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Agent-Venus-35BA3B-BF16-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: README_zh.md (dentro del repositorio)
- Hashes SHA-256 y revisiones del conversor: detalles tecnicos en la model card del repositorio
