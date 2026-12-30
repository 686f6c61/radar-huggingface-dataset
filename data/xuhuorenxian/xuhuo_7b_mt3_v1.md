# XuhuoRenxian/Xuhuo_7b_mt3_v1

## Resumen

Xuhuo 7B · mt3 · v1 es un modelo de traduccion automatica especializado en japones a chino simplificado, orientado a la localizacion de videojuegos del tipo RPG Maker y galgame. Lo publica el usuario XuhuoRenxian en Hugging Face como una adaptacion (fine-tuning) del modelo base tencent/Hy-MT3-7B, y se distribuye unicamente en formato GGUF cuantizado Q6_K (5,74 GB) para su uso con llama.cpp.

El modelo resuelve un problema concreto: traducir texto de juego que contiene codigos de control propios del motor, como las secuencias de escape estilo \C[27] o \N[1], manteniendolos intactos y respetando una terminologia predefinida. Para ello utiliza un formato de prompt en tres bloques: contexto previo (pares japones/zh), glosario de terminos y texto a traducir, con un token de parada propio (<|extra_0|>).

Su relevancia es util para proyectos de traduccion fan y pipelines de localizacion que necesitan un modelo pequeno (7.500 millones de parametros) ejecutable en hardware de consumo. La licencia CC BY-NC-SA 4.0 restringe su uso comercial, lo que limita su aplicabilidad fuera de ambitos comunitarios o no comerciales. La publicacion data del 25 de noviembre de 2026, con ultima actualizacion el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT3-7B; pesos cuantizados para llama.cpp) |
| Parametros totales | 7.504.568.320 (segun metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (5,74 GB; tamano del repo 6,2 GB) |
| Idiomas soportados | ja, zh (japones a chino simplificado) |
| Licencia | cc-by-nc-sa-4.0 (modelo base Apache-2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se han detallado en la informacion disponible ni la arquitectura interna ni los datos de entrenamiento. El modelo se presenta como una cuantizacion Q6_K de un fine-tuning sobre tencent/Hy-MT3-7B, en concreto una vuelta de ajuste especializada en japones hacia chino simplificado para texto de juegos RPG Maker y galgame.

El autor indica que el entrenamiento incluyo "gram infinito cantidad de texto con codigos de control" (texto con codigos de control de motor y contenido de juegos para adultos), y que para obtener una calidad aceptable es necesario aportar contexto previo y glosario. La model card recomienda decodificacion con temperatura 1,3, top-p 0,8, top-k 50 y min-p 0,05, con las tres penalizaciones (repeat, frequency, presence) desactivadas por defecto, ya que su activacion degrada sustancialmente la calidad.

## Capacidades

- Traduccion japones -> chino simplificado de texto de juego, con conservacion de secuencias de control (\C[n], \N[n], \. etc.).
- Formato de prompt con contexto previo: hasta 3-5 pares japones/zh por linea.
- Soporte de glosario externo con formato termino japones/termino chino para fijar terminologia.
- Prompt instructivo y modo conversacional (pipeline: translation).
- Capacidad de generar texto largo con token de parada propio (<|extra_0|>).
- No consta soporte de tool calling, agentes, vision, audio ni "thinking mode".

## Casos de uso

- Localizacion de RPG Maker: traducir lineas de dialogo con codigos de control intactos (por ejemplo \C[27]kyoka\C[0] respetando los escapes), usando el prompt con ficha de contexto y glosario.
- Traduccion de galgame: incorporar los tres a cinco turnos previos de conversacion para mantener coherencia de tono y referentes.
- Glosarios de personajes: forzar nombres propios mediante el bloque de terminos (p. ej. Kyouta -> Gong Tai) para evitar variaciones entre escenas.
- Integracion con llama-server: exponer el modelo como endpoint HTTP y llamarlo desde un script de localizacion en lotes, fijando temperature, top_p, top_k, min_p y stop tokens.
- Traduccion incremental en pipelines de build: procesar archivos de texto del juego por lotes y revisar humnamente las salidas donde se detecte perdida de codigos.
- Proyectos comunitarios sin animo de lucro: publicar traducciones fan con licencia no comercial, respetando la clausula CC BY-NC-SA 4.0 (atribucion, misma licencia, mencion obligatoria de "traduccion por IA").
- Aprendizaje y evaluacion de MT: banco de pruebas para comparar calidad de traduccion con y sin glosario/contexto en un dominio muy especifico.

## Benchmarks y rendimiento

La model card incluye evaluaciones internas (no benchmarks estandar como MMLU o HumanEval):

| Evaluacion | v1 | v1.3 | Descripcion |
|---|---|---|---|
| Escenario base (600 items): naturalidad | 4,331 | 4,464 | Escala 1-5 segun el autor |
| Escenario base (600 items): fidelidad | 4,421 | 4,589 | Escala 1-5 segun el autor |
| Escenario base (600 items): riqueza | 3,682 | 3,801 | Escala 1-5 segun el autor |
| Escenario base: victorias / empates | 126 / 223 | 251 / 223 | Comparativa ciega |
| Escenario de prompts enriquecidos (300 items) | 18 / 46 | 236 / 46 | Victorias / empates |
| Escenario "no enriquecer prompt" (100 items) | 22 / 46 | 32 / 46 | Victorias / empates |

Segun el autor, la version v1.3 se obtuvo ajustando sobre v1. La evaluacion se realizo con un juicio ciego asistido por DeepSeek y Google (modelo 3.7, segun la model card) y posterior tabulacion por Qwen; la escala exacta y el protocolo no se detallan.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,74 GB de pesos Q6_K en disco; el consumo en GPU/VRAM depende del backend y de la ventana de contexto (no disponible).
- GPU recomendadas: no disponible. Cualquier GPU con 8 GB o mas de memoria unificada o dedicada que permita cargar 5,74 GB de pesos es candidata estaria fuera de lo documentado; no hay pruebas corroboradas.
- Uso en GPU de consumo: el tamano del archivo Q6_K permite, a priori, cargar el modelo en GPUs de 8 GB, pero el modelo esta publicado para llama.cpp y la model card solo documenta llamadas a llama-server.
- Opciones de despliegue: llama.cpp / llama-server. No consta soporte documentado para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xuhuo 7B · mt3 · v1 | 7.504.568.320 | no disponible | CC BY-NC-SA 4.0 | GGUF (Q6_K) | 214 descargas, 1 me gusta |
| tencent/Hy-MT3-7B (base) | no disponible | no disponible | Apache-2.0 | no disponible (original) | no disponible en los datos |
| Xuhuo 7B · mt3 · v1.3 | no disponible | no disponible | no disponible en la card | no disponible en los datos | referenciado en la card |

No se dispone de comparativas con otros modelos de traduccion ja-zh de 7B en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial, requiere atribucion y compartir las obras derivadas con la misma licencia.
- El autor pide explicitar que la traduccion es realizada por IA.
- Requiere obligatoriamente glosario y contexto (3-5 pares previos) para calidad aceptable; sin ellos el rendimiento se degrada.
- Las penalizaciones (repeat, frequency, presence) deben desactivarse; activarlas degrada gravemente la calidad.
- Riesgo documentado de perdida de codigos de control y traducciones anomalas; el autor solicita reportes con texto original, traduccion, contexto de 5 lineas y parametros usados.
- Solo se documenta el par japones -> chino simplificado; no hay evidencia de otras direcciones o idiomas.
- Contexto maximo no especificado: dependera de la ventana del modelo base y del archivo GGUF.
- No hay datos de sesgo, toxicidad ni protocolo de alineacion.
- La evaluacion de calidad se ha hecho con un protocolo no estandar y sin comparacion contra referencias externas; tomar los numeros con cautela.
- El modelo se distribuye unicamente en un unico GGUF Q6_K; no constan otras cuantizaciones ni pesos en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/XuhuoRenxian/Xuhuo_7b_mt3_v1
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
