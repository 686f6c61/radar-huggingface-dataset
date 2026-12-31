# wryworks/GLiDE-0.4B-ONNX

## Resumen

GLiDE-0.4B-ONNX es la conversión a ONNX y cuantización a 4 bits de GLiDE-0.4B, un modelo de decisión de tipo "system one" desarrollado originalmente por Fastino. A diferencia de un LLM generativo, GLiDE responde una pregunta de opción múltiple en una sola pasada y devuelve una probabilidad para cada opción, lo que lo hace adecuado para tareas de clasificación y toma de decisiones cerradas. La conversión la ha realizado WryWorks Labs y no es un lanzamiento oficial de Fastino.

El modelo base emplea una arquitectura ModernBERT heredada de Ettin-encoder-400m (Johns Hopkins University CLSP) con unos 400 millones de parámetros. Esta versión ocupa 292 MB (más un tokenizador de 2 MB) y se ejecuta en CPU, móviles Android/iOS, Raspberry Pi, Windows, Linux, macOS y navegadores mediante ONNX Runtime. Su relevancia actual reside en que ofrece inferencia local de baja latencia (0,68 s por pregunta en un Samsung Galaxy S10 5G de 2019, con un uso de memoria de 528 MB en ejecución) con una fidelidad del 97,1 % respecto al modelo original en fp32 sobre 969 prompts de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base Ettin-encoder-400m) |
| Parametros totales | ~0,4B (400 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits simétrico en bloques de 32; capas QKV de atención en 8 bits; embeddings 4 bits; readout final en precisión completa |
| Idiomas soportados | inglés (en) |
| Licencia | Fastino Community License (fastino-community) |
| Formato de pesos | ONNX (292 MB) + tokenizador (2 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, construido sobre Ettin-encoder-400m (Johns Hopkins University CLSP, licencia MIT). No es un modelo generativo: recibe un prompt con una pregunta y varias opciones, y produce 255 logits de los que se usan los primeros, uno por opción; aplicando softmax sobre esos logits se obtiene una probabilidad por opción en orden.

La conversión a ONNX y cuantización se realizó sin reentrenamiento. Los pesos originales se cargaron en el modelo ModernBERT estándar y se verificaron contra las probabilidades de la model card de Fastino (diferencia máxima de 0,0044). Después se exportó a ONNX y se cuantizó con GPTQ usando 320 prompts de calibración ajenos al conjunto de test. Las capas QKV de atención mantienen 8 bits y el resto de capas lineales usan 4 bits simétrico en bloques de 32, el layout para el que ONNX Runtime tiene sus kernels más rápidos en chips Arm. En una simulación sobre los mismos 969 prompts, la cuantización plana a 4 bits retenía el 94,7 % de la respuesta top del fp32, GPTQ a 4 bits el 96,0 % y GPTQ con QKV a 8 bits el 97,3 %.

## Capacidades

- Clasificación de texto y toma de decisiones de opción múltiple en una sola pasada, devolviendo probabilidades por opción.
- Puntuación de alternativas con etiquetas arbitrarias (por ejemplo, alto/medio/bajo o nombres de cartas en un juego).
- Funciona con o sin objetivo explícito en el prompt, aunque la precisión depende críticamente de incluirlo (57 de 60 aciertos con objetivo frente a 8 de 60 sin él en el test de elecciones de cartas).
- Inferencia en CPU y dispositivos edge sin GPU, mediante ONNX Runtime.
- Ejecución en Android (onnxruntime-android), Windows, Node.js (onnxruntime-node), navegadores (onnxruntime-web), Linux, Raspberry Pi, macOS Apple Silicon e iOS (los tres últimos aún no probados por el autor).
- No es un modelo generativo: no produce texto libre, ni razonamiento multi-paso, ni tool calling, ni capacidades de visión o audio.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Triage de tickets o correos: clasificar cada mensaje en categorías predefinidas (urgente/normal/baja, facturación/soporte/ventas) en una sola pasada, con la probabilidad por clase para umbralizar y escalar casos dudosos.
- Asistentes móviles offline: elegir entre opciones de acción o respuesta en aplicaciones Android e iOS sin conexión, con 0,68 s por pregunta y 528 MB de memoria en un teléfono de 2019.
- Automatización de tareas en Raspberry Pi: filtrar y priorizar elementos de una lista de tareas o alertas en un dispositivo embebido sin GPU.
- Componentes de decisión en juegos y simuladores: seleccionar la mejor jugada entre opciones conocidas, como demuestra el ejemplo de cartas con probabilidades por carta (Shrug It Off 0,97).
- Enrutamiento de consultas en pipelines de datos: decidir a qué servicio o cola debe ir cada entrada según reglas de planificación, usando el modelo como clasificador barato previo a un LLM.
- Filtrado en el navegador con onnxruntime-web: clasificar formularios, encuestas o contenido en cliente sin enviar datos a un servidor, a costa de varios segundos por pregunta.
- Verificación de reglas de negocio: comprobar si una entrada cumple una regla de planificación o menú entre alternativas definidas, con la probabilidad como indicador de confianza.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia con la respuesta top del original en fp32 (PC) | 97,1 % sobre 969 prompts |
| Coincidencia con la respuesta top del original en fp32 (movil) | 98,8 % sobre 160 prompts |
| Precisión en el benchmark propio (969 prompts en ingles) | 78,8 % esta version; 78,3 % el original |
| Aciertos con objetivo en el prompt | 57 de 60 |
| Aciertos sin objetivo en el prompt | 8 de 60 |
| Velocidad en Samsung Galaxy S10 5G (Snapdragon 855, Android 12, ORT 1.32.0, 4 hilos) | 0,68 s por pregunta (mediana de 185 tokens) |
| Tiempo de carga y memoria en el movil | 1,2 s de carga; 528 MB en ejecucion; 771 MB de pico |
| Simulacion de cuantizacion (solo capas lineales, 969 prompts) | 4 bits plano 94,7 %; GPTQ 4 bits 96,0 %; GPTQ 4 bits + QKV 8 bits 97,3 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores proceden de la evaluación del propio conversor con prompts generados asistidamente por IA.

## Requisitos de hardware

- Disco: 294 MB en total (292 MB de modelo ONNX + 2 MB de tokenizador).
- RAM en ejecución: 528 MB en un Galaxy S10 5G con 4 hilos; pico de 771 MB.
- GPU: no requiere GPU; está diseñado para CPU. No se especifican GPU recomendadas.
- Cabe en cualquier dispositivo con ~800 MB de RAM libre, incluidos móviles de 2019, Raspberry Pi 5 (mismos núcleos Cortex-A76 que el teléfono probado) y navegadores.
- Despliegue: ONNX Runtime en sus variantes python, android, node, web, c y objc. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: 0,68 s por pregunta en el teléfono probado; en onnxruntime-web (WebAssembly) tarda varios segundos por pregunta.
- Plataformas probadas: Android 64 bits, Windows (Python y Node.js). No probadas: Linux, Raspberry Pi, macOS Apple Silicon, iOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wryworks/GLiDE-0.4B-ONNX | ~0,4B | no disponible | ONNX 4 bits (292 MB) | Fastino Community | Hugging Face |
| fastino/GLiDE-0.4B | ~0,4B | no disponible | pesos originales (fp32) | Fastino Community | Hugging Face |
| Ettin-encoder-400m | ~0,4B | no disponible | safetensors (encoder base) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativos frente a otros modelos de decisión o clasificadores de tamaño similar en la informacion disponible.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés.
- No es generativo ni razonable: no sirve para texto libre, agentes, tool calling ni razonamiento multi-paso.
- Dependencia crítica del objetivo: sin un objetivo explícito en el prompt, el acierto cae de 57/60 a 8/60 en el test de cartas; el prompt debe seguirse exactamente como aparece en `decide.py`.
- Alucinación y empates: cuando la diferencia entre la primera y la segunda opción es pequeña, el autor recomienda tratar la respuesta como un empate; los logits no son calibrados para decisiones de alto riesgo.
- El benchmark de 969 prompts fue redactado con herramientas de IA por el propio conversor, no es un conjunto externo validado.
- Licencia: Fastino Community; las organizaciones con ingresos anuales superiores a 10 millones de dólares necesitan un acuerdo propio con Fastino para uso comercial en producción, y los productos comerciales deben mostrar "Built with Fastino GLiDE".
- Telemetría: el paquete Android de ONNX Runtime envía informes de uso a Microsoft por defecto; hay que definir `ORT_DISABLE_TELEMETRY=1` antes de cargarlo y eliminar el provider `ai.onnxruntime.TelemetryInitializer` del manifiesto.
- No apto para decisiones médicas, legales, financieras ni de seguridad, según el propio autor.
- Plataformas Linux, Raspberry Pi, macOS Apple Silicon e iOS no han sido probadas por el autor.
- Solo se procesa una pregunta a la vez, sin padding.

## Enlaces

- [Hugging Face: wryworks/GLiDE-0.4B-ONNX](https://huggingface.co/wryworks/GLiDE-0.4B-ONNX)
- [Modelo base: fastino/GLiDE-0.4B](https://huggingface.co/fastino/GLiDE-0.4B)
- [Ejemplo de uso: decide.py](https://huggingface.co/wryworks/GLiDE-0.4B-ONNX/blob/main/decide.py)
- [Licencia Fastino Community](https://huggingface.co/wryworks/GLiDE-0.4B-ONNX/blob/main/LICENSE)
- [Licencia MIT de Ettin-encoder-400m](https://huggingface.co/wryworks/GLiDE-0.4B-ONNX/blob/main/licenses/Ettin-encoder-400m-LICENSE)
- [Paper original (arXiv:2611.26509)](https://arxiv.org/abs/2611.26509)
- [Kernels de CPU de ONNX Runtime](https://github.com/microsoft/onnxruntime/blob/main/docs/OperatorKernels.md)
