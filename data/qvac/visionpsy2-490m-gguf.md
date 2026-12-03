# qvac/VisionPsy2-490M-GGUF

## Resumen

VisionPsy2-490M-GGUF es la distribucion en formato GGUF del modelo vision-lenguaje VisionPsy2-490M, desarrollado por Tether AI Research (Tether Data, S.A. de C.V.). Se trata de un modelo compacto de aproximadamente 490 millones de parametros (unos 390M en el modulo de lenguaje y unos 100M en el codificador visual) obtenido mediante poda de Qwen/Qwen3.5-0.8B (menos capas en el LM, FFN mas estrecha y vocabulario reducido) y posterior ajuste fino. Esta version GGUF esta pensada para inferencia multimodal rapida con llama.cpp y el SDK QVAC.

El modelo resuelve el problema de ejecutar comprension de imagen y texto en hardware de borde: portatiles, telefonos y dispositivos con recursos limitados. La build mas pequena publicada ocupa unos 358 MB en total (LM de 244 MB en Q4_K_M con imatrix mas el proyector visual Q8_0 de 114 MB), lo que lo hace viable en entornos donde un VLM convencional no cabria.

Es relevante ahora porque ofrece un stack completo de cuantizaciones (desde BF16 de referencia hasta 4 bits) con calibracion por matriz de importancia, todas evaluadas con el mismo arnes (VLMEvalKit) y decodificacion greedy, lo que permite elegir el compromiso calidad/tamano con datos medidos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM hibrido Qwen3.5 (podado) + codificador visual y merger estilo Qwen3-VL |
| Parametros totales | 397.891.136 (dato real de safetensors); ~490M segun el autor (~390M LM + ~100M vision) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F32, Q8_0, Q5_K_M (con y sin imatrix), Q4_K_M (imat), IQ4_XS (imat), IQ4_NL (imat), Q4_0; codificador visual fijo en Q8_0 |
| Idiomas soportados | principalmente ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint original en HF esta en safetensors |

## Arquitectura y entrenamiento

El modelo combina un modulo de lenguaje hibrido basado en Qwen3.5, al que se le han eliminado capas, se le ha estrechado la FFN y se le ha reducido el vocabulario, con un codificador visual y un merger de estilo Qwen3-VL. Tras la poda, el modelo fue sometido a un ajuste fino para recuperar capacidades. El resultado ronda los 490M de parametros totales, con el codificador visual fijado en Q8_0 en todas las variantes GGUF publicadas.

Las cuantizaciones sub-8 bits con sufijo `-imat` emplean calibracion mediante matriz de importancia (imatrix) con llama.cpp. BF16 es la referencia sin cuantizar (misma precision que la exportacion del checkpoint HF) y F32 su version ascendida sin perdida. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline image-text-to-text).
- Comprension de imagenes combinada con dialogo conversacional.
- Cuantizacion optimizada para llama.cpp y el SDK QVAC, con builds especificos para latencia en dispositivo.
- Soporte de despliegue en hardware de borde (portatiles, telefonos).
- Idiomas: principalmente ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia visual en movil: el modelo puede procesar una imagen capturada por la camara y responder preguntas sobre ella en el propio dispositivo, gracias a que la build Q4_K_M-imat ocupa unos 358 MB en total y cabe en memoria de telefono.
- Descripcion de imagenes en aplicaciones de accesibilidad: generar texto alternativo o descripciones habladas de fotografias en tiempo real sin enviar datos a la nube, lo que reduce latencia y preserva privacidad.
- Moderacion de contenido visual en el borde: clasificar o etiquetar imagenes subidas por usuarios en un cliente ligero antes de reenviarlas a un servidor, usando la variante Q5_K_M-imat casi sin perdida de calidad.
- Asistentes conversacionales con contexto visual: dialogos multi-turno en los que el usuario intercala imagenes y preguntas, aprovechando el pipeline image-text-to-text y la naturaleza conversacional del modelo.
- Prototipado rapido con llama.cpp: integrar el modelo en scripts de investigacion o demos mediante el repositorio qvac-visionpsy2, que incluye scripts de descarga e inferencia, sin necesidad de GPU dedicada.
- Evaluacion comparativa de cuantizaciones: usar las distintas builds (BF16, Q8_0, Q5_K_M, Q4_K_M, IQ4) para medir el impacto de la cuantizacion en tareas visuales concretas con el mismo arnes VLMEvalKit.
- Aplicaciones offline en dispositivos empotrados: desplegar comprension de imagen en entornos sin conectividad usando la build mas pequena y el proyector Q8_0 compartido.

## Benchmarks y rendimiento

La model card incluye resultados medidos en casa con VLMEvalKit, decodificacion greedy (temperature=0, max_tokens=2048) y el mismo mmproj Q8_0 en todas las columnas. La puntuacion media se calcula sobre 26 benchmarks; la media de referencia BF16 es 60,94. La informacion proporcionada no incluye la tabla completa por benchmark, solo las variaciones medias respecto a BF16:

| Variante | Delta medio (pts) | Delta relativo | LM (MB) | Total (MB) |
|---|---|---|---|---|
| BF16 | 0,00 | 0,00% | 802 | 916 |
| F32 | +0,01 | +0,02% | 1597 | 1711 |
| Q8_0 | -0,03 | -0,05% | 429 | 543 |
| Q5_K_M (imat) | +0,03 | +0,05% | 307 | 421 |
| Q5_K_M (sin imat) | -0,56 | -0,92% | 307 | 421 |
| Q4_K_M (imat) | -0,41 | -0,67% | 244 | 358 |
| IQ4_XS (imat) | -0,32 | -0,53% | 271 | 385 |
| IQ4_NL (imat) | -0,23 | -0,38% | 276 | 390 |
| Q4_0 | -0,38 | -0,62% | 268 | 382 |

No se han publicado en la informacion disponible los resultados desglosados por benchmark ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: muy baja; la build Q4_K_M-imat necesita unos 358 MB en total (LM de 244 MB mas mmproj de 114 MB), y la BF16 unos 916 MB.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura; tambien es viable en CPU y en hardware integrado.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, e incluso en telefonos y dispositivos de borde segun el autor.
- Opciones de despliegue: llama.cpp y el SDK QVAC; el checkpoint original VisionPsy2-490M esta pensado para vLLM. No se mencionan Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VisionPsy2-490M-GGUF | ~490M (~398M reales) | no disponible | Apache 2.0 | GGUF en HF, llama.cpp/QVAC |
| VisionPsy2-850M-GGUF | ~850M (segun nombre) | no disponible | no disponible | GGUF en HF |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible | no disponible | HF |

El modelo base Qwen3.5-0.8B es el origen del que se podo VisionPsy2-490M; la version de 850M es una variante mayor del mismo autor. No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta pensado principalmente para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Al ser un modelo podado y de ~490M de parametros, su capacidad de razonamiento y conocimiento general es limitada en comparacion con modelos mayores; riesgo de alucinacion inherente a su tamano.
- No se detallan sesgos conocidos ni la composicion del dataset de ajuste fino, por lo que no se puede evaluar su comportamiento en dominios sensibles.
- La longitud de contexto no esta publicada; no debe asumirse una ventana amplia.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones del modelo base Qwen3.5-0.8B del que deriva.
- El codificador visual esta fijado en Q8_0 en todas las variantes, de modo que el ahorro de las cuantizaciones 4 bits solo afecta al LM.
- Para inferencia multimodal es obligatorio descargar tanto los pesos del LM como el archivo mmproj; usar solo uno de ellos no funciona.

## Enlaces

- Repositorio GGUF: https://huggingface.co/qvac/VisionPsy2-490M-GGUF
- Modelo base: https://huggingface.co/qvac/VisionPsy2-490M
- Variante mayor: https://huggingface.co/qvac/VisionPsy2-850M-GGUF
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Codigo (llama.cpp build, scripts de descarga e inferencia): https://github.com/tether-ai-research/qvac-visionpsy2
- SDK QVAC: https://github.com/tetherto/qvac
- llama.cpp: https://github.com/ggml-org/llama.cpp
- VLMEvalKit: https://github.com/open-compass/vlmevalkit
- Pagina de modelos de Tether AI Research: https://qvac.tether.io/models
