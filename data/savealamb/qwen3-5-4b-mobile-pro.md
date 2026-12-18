# savealamb/Qwen3.5-4B-Mobile-Pro

## Resumen

Qwen3.5-4B-Mobile-Pro es una cuantizacion GGUF en formato Q4_K_M del modelo Qwen3.5-4B, publicada por el usuario independiente savealamb. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es una conversion derivada del checkpoint original de Qwen, en la que se ha eliminado el codificador de vision y la capa auxiliar de prediccion multi-token, y se ha aplicado cuantizacion de 4 bits con el tensor de embeddings de tokens cuantizado explicitamente a Q4_K.

El objetivo declarado es ofrecer una variante ligera, de un solo archivo (2,58 GB), pensada para ejecutarse en telefonos moviles mediante llama.cpp. El modelo conserva los pesos del modelo de lenguaje original sin ablacion ni ajuste adicional, junto con el tokenizer y la plantilla de chat. Es relevante porque reduce un modelo de 4.205.751.296 parametros a un tamano manejable en dispositivos con memoria limitada, manteniendo la licencia Apache 2.0 del modelo base.

La ficha documenta una verificacion funcional minima (carga con comprobacion de tensores en llama.cpp build 12870, formato de chat con y sin mensaje de sistema, aritmetica simple y una pregunta de capitales) y una evaluacion reducida sobre 100 preguntas de ARC-Challenge con resultado 91/100. No hay mediciones de velocidad, consumo de memoria ni autonomia en telefono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B; no se detalla en la informacion disponible) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens recomendados como punto de partida por el autor; maxima no disponible |
| Tipos de cuantizacion | Q4_K_M, con el tensor de embeddings de tokens cuantizado a Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 2,58 GB) |

## Arquitectura y entrenamiento

El modelo es una conversion text-only de Qwen3.5-4B. Segun la model card, se omitieron el codificador de vision y la capa auxiliar de prediccion multi-token del checkpoint base, de modo que el archivo resultante contiene unicamente los pesos del modelo de lenguaje. No se aplico fine-tuning ni ablacion: los pesos provienen directamente del checkpoint Qwen/Qwen3.5-4B (revision 851bf6e8).

La cuantizacion se realizo con Q4_K_M y con el tensor de embeddings de tokens forzado a Q4_K. Para decidir que pesos preservar con mayor precision durante la cuantizacion se usaron 20 fragmentos de calibracion de 512 tokens cada uno; los metadatos de calibracion se eliminaron del archivo final. El autor verifico que la limpieza de metadatos conservo los 378 tensores, el tokenizer y la plantilla de chat byte a byte, y que el archivo carga con comprobacion de tensores activada en llama.cpp build 12870 sobre CPU Linux. No se documentan detalles sobre datos de entrenamiento, tokens vistos, RLHF, DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional en un unico archivo GGUF con tokenizer y plantilla de chat incluidos.
- Modo de razonamiento desactivable: la model card muestra el uso de la opcion `--reasoning off` en llama.cpp, lo que indica soporte de etiquetas think en el modelo base.
- Formato de chat con y sin mensaje de sistema, verificado por el autor.
- Razonamiento basico y conocimiento general: se comprobaron aritmetica simple y una pregunta de capitales.
- Capacidad de respuesta a preguntas de opcion multiple: 91/100 en las primeras 100 preguntas de ARC-Challenge con thinking desactivado y respuesta restringida a una letra.
- Capacidades de vision: no disponibles (el codificador de vision fue eliminado en esta conversion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se especifican idiomas).

## Casos de uso

- Asistente conversacional en telefono movil: el archivo de 2,58 GB cabe en la memoria de un dispositivo moderno y puede ejecutarse con llama.cpp o una app compatible; el autor recomienda empezar con 2.048 tokens de contexto y reservar memoria adicional para el runtime y la cache.
- Respuesta a preguntas de opcion multiple en el dispositivo: el resultado de 91/100 en ARC-Challenge con respuestas de una sola letra sugiere su uso en cuestionarios, tests de conocimiento o juegos de trivia sin conexion.
- Generacion de texto sin conexion en entornos con conectividad limitada: al ser un GGUF autocontenido con tokenizer y plantilla de chat, permite generar texto en dispositivos aislados sin depender de una API externa.
- Prototipado rapido de aplicaciones de chat: la inclusion de la plantilla de chat y la verificacion con y sin mensaje de sistema facilitan integrar el modelo en demos y pruebas de concepto locales.
- Evaluacion de cuantizacion Q4_K_M en hardware modesto: util como referencia practica para medir el impacto de la cuantizacion en calidad de respuesta frente al checkpoint original, aunque el autor advierte que la cuantizacion puede cambiar las respuestas.
- Ejecucion en CPU Linux para pruebas automatizadas: el autor valido la carga con comprobacion de tensores en llama.cpp build 12870 sobre CPU, lo que sirve para pipelines de verificacion de integridad (SHA-256) y pruebas de formato de chat.
- Tareas de razonamiento ligero con thinking desactivado: la opcion `--reasoning off` permite respuestas directas en escenarios donde se prioriza la latencia sobre el razonamiento extendido, aunque no se han medido tiempos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ARC-Challenge (primeras 100 preguntas, test split, 4 opciones) | 91/100 | llama.cpp sobre CPU Linux, thinking desactivado, respuesta restringida a una letra |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El propio autor advierte que la muestra de 100 preguntas mide unicamente rendimiento en opcion multiple y que no se han medido velocidad en telefono, uso de memoria ni autonomia de bateria.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa 2,58 GB; el autor recomienda anadir memoria adicional para el runtime y la cache, partiendo de 2.048 tokens de contexto. No se da una cifra cerrada de memoria total.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor solo documenta ejecucion en CPU Linux.
- Opciones de despliegue: llama.cpp (version reciente; validado en build 12870) y aplicaciones compatibles con GGUF. El tag `endpoints_compatible` aparece en los metadatos del Hub, pero no se detalla el endpoint.
- Latencia y throughput estimados: no disponibles; el autor indica explicitamente que no se han medido velocidad en telefono, memoria ni bateria.
- Integridad del archivo: SHA-256 `9071e8e4f121ab6442b73a0221354057bb78920ae4cd16828abbe56ae2ca4490`, verificable con `sha256sum`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Mobile-Pro (Q4_K_M) | 4.205.751.296 | 2.048 recomendados | GGUF, 2,58 GB | Apache 2.0 | Conversion text-only cuantizada; ARC-Challenge 91/100 en 100 preguntas |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | safetensors (checkpoint original) | Apache 2.0 | Modelo original con vision y capa de prediccion multi-token; sin datos de benchmarks en esta ficha |
| Otras cuantizaciones GGUF de Qwen3.5-4B | no disponible | no disponible | GGUF | Apache 2.0 (heredada) | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoria; se indica "no disponible".

## Limitaciones y advertencias

- La cuantizacion Q4_K_M puede alterar las respuestas respecto al checkpoint original; el autor lo advierte explicitamente y senala que las respuestas pueden ser inexactas.
- La evaluacion se limita a 100 preguntas de ARC-Challenge en opcion multiple con respuesta de una letra; no hay datos de MMLU, HumanEval, GSM8K ni de tareas generativas abiertas.
- No se han medido velocidad, uso de memoria ni consumo de bateria en telefono, que es el caso de uso declarado.
- El codificador de vision y la capa auxiliar de prediccion multi-token fueron eliminados: el modelo no procesa imagenes.
- No se especifican idiomas soportados; la evaluacion documentada es en ingles (ARC-Challenge).
- La ventana de contexto recomendada es de 2.048 tokens; no se documenta la maxima del modelo base ni el comportamiento mas alla de ese punto.
- El modelo tiene 0 descargas y 0 likes en el Hub, y fue publicado por un autor independiente: no hay validacion de la comunidad ni historial de uso en produccion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de cambios de la propia licencia; el autor incluye el texto completo en la model card.
- Los metadatos de calibracion fueron eliminados del archivo; no es posible reproducir la calibracion a partir del GGUF descargado.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; aplican las limitaciones generales de un modelo de 4B cuantizado a 4 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/savealamb/Qwen3.5-4B-Mobile-Pro
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
