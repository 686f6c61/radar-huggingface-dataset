# romainkh14/RWKV-7-G1a-0.4B_BRIK

## Resumen

RWKV-7 G1a 0.4B BRIK es una conversión al formato BRIK del modelo RWKV-7 G1a de 0,4 mil millones de parámetros desarrollado por BlinkDL, publicada por el usuario romainkh14 dentro del catálogo de Brimkern. El objetivo no es ofrecer un modelo de propósito general, sino un modelo de generación de texto que se ejecuta íntegramente en el navegador del visitante mediante WebGPU, sin servidor de inferencia y sin coste por token. Los pesos van pre-cuantizados a int4 y el tokenizador viaja embebido en el propio fichero.

La arquitectura es la de RWKV-7, un modelo recurrente con 24 bloques, dimensión de modelo 1024 y vocabulario de 65 536 tokens, derivado del checkpoint base `fla-hub/rwkv7-0.4B-g1a`. Al ser recurrente, sustituye la caché KV por un estado de tamaño fijo de aproximadamente 1 MB, de modo que el consumo de memoria no crece con la longitud de la conversación. Esa propiedad es la que hace viable la inferencia en el navegador con un fichero de 304 MB.

Su relevancia actual es doble: por un lado, demuestra el despliegue on-device de un modelo Apache-2.0 sin restricciones de uso comercial; por otro, se publica explícitamente como alternativa al widget por defecto del catálogo (LFM2.5-230M, 149 MB, licencia LFM 1.0), asumiendo un coste de descarga doble y una pérdida medible en lectura de tablas. El modelo está pensado para inglés y francés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 recurrente, 24 bloques, d=1024 |
| Parámetros totales | 0,4B (aproximadamente 400 millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (pre-cuantizado en el layout que leen los kernels) |
| Idiomas soportados | inglés, francés |
| Licencia | Apache-2.0 (pesos); motor Brimkern bajo MIT |
| Formato de pesos | `.brik` (contenedor autodescriptivo, 304 MB); convertido desde GGUF F16 |

## Arquitectura y entrenamiento

RWKV-7 es un modelo recurrente con 24 bloques y dimensión 1024, con un vocabulario de 65 536 tokens (RWKV World). A diferencia de un transformer con atención completa, mantiene un estado recurrente de tamaño fijo (aproximadamente 1 MB) en lugar de una caché KV que crece linealmente con el contexto. El checkpoint base es `fla-hub/rwkv7-0.4B-g1a`, del linaje G1a de BlinkDL, publicado bajo Apache-2.0.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. La conversión a BRIK parte de un GGUF en F16 y aplica cuantización int4 en el layout exacto que consumen los kernels WGSL escritos a mano del motor Brimkern, de forma que no hay desquantización en tiempo de carga. El contenedor `.brik` incluye arquitectura, tokenizador y configuración, y organiza cada capa en un rango HTTP contiguo, lo que permite carga parcial, reanudación tras una caída y uso offline posterior.

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Respuesta a preguntas sobre documentos dentro de un widget con recuperación (RAG), evaluada en el conjunto `sdk-rag.mjs`.
- Manejo de saludos, rechazos y desambiguación entre dos números en el contexto de una consulta.
- Lectura de tablas simple, con fallo documentado en al menos un caso de lectura de fila.
- Ejecución on-device en WebGPU dentro del navegador, sin envío de prompts ni de generaciones a un servidor.
- Reutilización offline tras la primera descarga, gracias a la caché del navegador.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, matemáticas avanzadas, código, visión ni audio.

## Casos de uso

- Asistente embebido en un sitio web: mediante el SDK de Brimkern se inserta un widget que descarga los 304 MB solo si el visitante lo abre y ejecuta la inferencia en su GPU, sin coste por token ni límite de peticiones en el servidor del operador.
- Preguntas sobre documentación de producto: el modelo se evaluó específicamente en Q&A sobre documentos con recuperación (10/12 en inglés y francés), por lo que encaja en asistentes de ayuda que responden sobre manuales o fichas técnicas breves.
- Chat de atención al cliente en francés e inglés: el estado recurrente de tamaño fijo evita que la memoria crezca con conversaciones multi-turno, lo que permite sesiones largas en hardware de cliente sin degradación del consumo de VRAM.
- Despliegue con requisitos de privacidad: al no salir el prompt del equipo del usuario, es adecuado para entornos donde no se permite enviar texto a un servidor de terceros, como herramientas internas o formularios sensibles.
- Demostraciones y prototipos sin infraestructura: un equipo puede publicar un asistente funcional en una página estática sin aprovisionar GPUs ni contenedores, apoyándose en la carga por rangos HTTP y la caché del navegador.
- Sustitución de un widget existente por motivos de licencia: al ser Apache-2.0, sirve como reemplazo del modelo por defecto del catálogo (LFM2.5-230M, licencia LFM 1.0) cuando el uso comercial sin restricciones es un requisito, aceptando el doble de descarga y la pérdida en lectura de tablas.
- Aplicaciones offline tras la primera visita: una vez cacheado el fichero, el asistente sigue operativo sin conexión, útil en quioscos, ferias o entornos con conectividad intermitente.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones de despliegue y a una evaluación funcional propia, no a benchmarks académicos estándar.

| Métrica | Resultado | Condiciones |
|---|---|---|
| Decodificación | 33-36 tok/s | Chrome, portátil Apple Silicon, build de producción |
| Carga en frío, perfil nuevo | listo en 286 s (304 MB por streaming) | Posteriormente instantáneo desde caché |
| Q&A de documentos en widget (`sdk-rag.mjs`, EN + FR) | 10/12 | Los dos fallos son el mismo caso en ambos idiomas: lectura de una fila de tabla (26,0/26,5 cm en lugar de 27,0) |
| Comparación con LFM2.5-230M (por defecto en ese momento) | 12/12, 149 MB, licencia LFM 1.0 | La opción Apache cuesta el doble de descarga y pierde la lectura de tabla |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero de pesos ocupa 304 MB en int4 y el estado recurrente ronda 1 MB, por lo que el grueso del consumo es el de los pesos más los buffers de activación del motor.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador; las mediciones publicadas se hicieron en un portátil Apple Silicon con Chrome.
- Cabe en GPU de consumo: sí, por el tamaño del fichero; el límite práctico es el soporte de WebGPU del navegador y la memoria de la GPU integrada o dedicada, no el tamaño del modelo.
- Opciones de despliegue: motor Brimkern con kernels WGSL, SDK `brimkern@0.3.0` o superior (la versión que añadió el dispatch de RWKV-7), y el visor alojado en brimkern.com. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en formato `.brik`.
- Latencia y throughput: 33-36 tok/s en decodificación; carga en frío de 286 s con perfil nuevo y 304 MB transmitidos, instantánea después desde caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamaño | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| RWKV-7 G1a 0.4B BRIK | 0,4B | no disponible | `.brik` int4, 304 MB | Apache-2.0 | 33-36 tok/s; 10/12 en Q&A de widget |
| LFM2.5-230M BRIK | 230M | no disponible | `.brik`, 149 MB | LFM 1.0 | 12/12 en Q&A de widget |
| Qwen3-0.6B Shop EN/FR BRIK | 0,6B | no disponible | `.brik`, 290 MB | Apache-2.0 | no disponible (es el valor por defecto del catálogo desde el SDK 0.8.0) |

La comparación relevante es de licencia y de coste de descarga: RWKV-7 ofrece Apache-2.0 con 304 MB y una puntuación de 10/12, frente a los 149 MB y 12/12 de LFM2.5-230M bajo licencia LFM 1.0. Qwen3-0.6B Shop ocupa 290 MB con Apache-2.0 y es el modelo por defecto actual del catálogo, aunque no se publican métricas suyas en la información disponible.

## Limitaciones y advertencias

- Fallo documentado en lectura de tablas: en la evaluación de Q&A de widget falla el mismo caso en inglés y en francés, leyendo 26,0/26,5 cm en lugar de 27,0.
- Idiomas limitados a inglés y francés; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no especificada en la model card; no debe asumirse una ventana concreta para documentos largos.
- No se documentan capacidades de tool calling, agentes, código, matemáticas o visión, por lo que no es adecuado para flujos agénticos.
- Riesgo de alucinación inherente a un modelo de 0,4B: la propia evaluación muestra errores de lectura precisa de datos numéricos.
- Dependencia del navegador: requiere WebGPU y el motor Brimkern; el rendimiento medido corresponde a Chrome sobre Apple Silicon y puede diferir en otras combinaciones.
- Carga en frío lenta (286 s con 304 MB) en perfiles nuevos; la experiencia depende de la caché del navegador.
- Licencia Apache-2.0 en los pesos, sin restricción conocida para uso comercial; el motor Brimkern es MIT. Verificar los términos del SDK y del servicio de alojamiento si se usa el visor de brimkern.com.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/romainkh14/RWKV-7-G1a-0.4B_BRIK
- Fichero de pesos: https://huggingface.co/romainkh14/RWKV-7-G1a-0.4B_BRIK/resolve/main/rwkv7-g1a-0.4b-q4.brik
- Modelo base: https://huggingface.co/fla-hub/rwkv7-0.4B-g1a
- Demo de un clic: https://brimkern.com/chat?model=romainkh14/RWKV-7-G1a-0.4B_BRIK
- Motor Brimkern: https://brimkern.com
- Repositorio del motor y scripts de evaluación: https://github.com/RomainKH/Brimkern/tree/main/scripts/e2e
- Especificación del formato BRIK: https://github.com/RomainKH/Brimkern/blob/main/BRIK_FORMAT.md
- Modelo de comparación LFM2.5-230M BRIK: https://huggingface.co/romainkh14/LFM2.5-230M_BRIK
- Modelo por defecto del catálogo Qwen3-0.6B Shop EN/FR BRIK: https://huggingface.co/romainkh14/Qwen3-0.6B-Shop-ENFR_BRIK
