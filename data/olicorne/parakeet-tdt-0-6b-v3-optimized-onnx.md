# Olicorne/parakeet-tdt-0.6b-v3-optimized-onnx

## Resumen

Parakeet TDT 0.6B v3 (multilingual) es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA, basado en la arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer). Esta ficha describe la exportación a ONNX realizada por el usuario Olicorne, que parte directamente del checkpoint `.nemo` original de NVIDIA y genera grafos optimizados para inferencia en navegador y CPU, con varias precisiones empaquetadas en un mismo repositorio. El modelo cubre 25 idiomas europeos, incluido el castellano, y está pensado para transcripción de voz a texto de alta calidad.

La aportación principal de esta exportación no es el modelo en sí, sino el proceso de conversión: un grafo de encoder sin máscaras de atención (eliminando 72 operaciones `Where` y la construcción O(T²) de máscaras), codificación posicional calculada en tiempo de ejecución (lo que elimina el límite de aproximadamente 400 segundos de audio por pasada que imponía la tabla precalculada de 41 MB) y un plegado de constantes que reduce el grafo de 4682 a 2110 nodos (-55%) verificado bit a bit. El resultado es un modelo adecuado para despliegue en el cliente (navegador) sin que el audio salga del dispositivo.

El repositorio tiene 30,8 GB e incluye múltiples precisiones (fp32, int8 y variantes cuantizadas con MatMulNBits). Es relevante ahora porque demuestra una ruta viable para llevar ASR multilingüe de calidad a entornos sin GPU y con privacidad por diseño, aunque el propio autor advierte que probablemente esté superado por `Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx` y que la validación de precisión a gran escala aún es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer + decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sin límite fijo tras la eliminación de la tabla posicional; validado en pasadas de hasta 10 minutos (600 s) |
| Tipos de cuantizacion | fp32, int8, MatMulNBits (varias precisiones en carpetas separadas) |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (grafos con pesos externos en `.onnx.data`, incluido encoder fp32 dividido en dos shards) |

## Arquitectura y entrenamiento

El modelo subyacente es un Conformer (transformer convolucional) con un decodificador TDT, una variante de transducer que predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y mejora la eficiencia frente a CTC o transducers clásicos. NVIDIA entrenó el modelo original para ASR multilingüe en 25 idiomas europeos; los detalles concretos sobre volumen de tokens de entrenamiento, composición del dataset y si hubo RLHF o ajuste supervisado no están disponibles en la información proporcionada.

La innovación de esta exportación es de ingeniería de inferencia: grafo de encoder sin máscaras (las máscaras de atención y padding se eliminan en tiempo de exportación, algo imposible de hacer de forma segura mediante cirugía posterior del grafo), codificación posicional calculada en runtime (elimina la tabla de 41 MB y el tope de ~400 s de audio por pasada), plegado de constantes verificado bit a bit y salidas adicionales en los decodificadores para evitar que una búsqueda por haces recalcule en JavaScript. Además se incluye una "tripwire" NaN para batches con padding, de modo que el grafo sin máscaras falla de forma explícita en lugar de devolver salida degradada.

## Capacidades

- Transcripción de voz a texto (ASR) en 25 idiomas europeos, incluido castellano.
- Reconocimiento multilingüe sin cambio explícito de idioma por parte del usuario.
- Procesamiento de audio largo en una sola pasada (validado hasta 600 s con VoxPopuli en francés).
- Inferencia en navegador completamente en el cliente mediante onnx-asr y la app Parakeet Web.
- Ejecución en CPU con grafos optimizados y plegado de constantes.
- Varias precisiones seleccionables (fp32, int8, MatMulNBits) según el equilibrio precisión/rendimiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en el navegador: la app Parakeet Web descarga los ONNX y transcribe localmente, de modo que el audio no abandona el dispositivo; adecuado para entornos con requisitos de privacidad.
- Subtitulado multilingüe de contenido audiovisual: al cubrir 25 idiomas europeos, permite generar subtítulos en castellano, francés, alemán, italiano, etc. desde una única instalación.
- Dictado por voz en aplicaciones web: integración mediante onnx-asr en editores o formularios, con inferencia en CPU y sin dependencia de servicios en la nube.
- Transcripción de audio largo (entrevistas, ponencias, podcasts): la eliminación del tope de ~400 s permite procesar pasadas de hasta 10 minutos, útil para archivos que antes requerían troceado.
- Despliegue en entornos sin GPU: los grafos optimizados y las precisiones int8/MatMulNBits permiten ejecutar en servidores CPU o portátiles, reduciendo coste de infraestructura.
- Investigación en ASR y evaluación de cuantización: el repositorio incluye varias precisiones y scripts de verificación, útil para estudiar el impacto de la cuantización en WER y latencia.
- Procesamiento por lotes con padding: posible, pero requiere respetar la restricción de batch con padding documentada (tripwire NaN) para evitar salidas degradadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. El autor documenta únicamente una validación preliminar de WER sobre 80 clips de validación de FLEURS (solo francés e inglés), insuficiente para clasificar las precisiones. Las puertas de corrección del build (plegado del encoder bit-exacto, cirugía del decodificador fp32 e int8) sí constan como superadas, con diferencias máximas de LSE de 2,063e-05 y 1,709e-05 respectivamente.

| Prueba | Resultado |
|---|---|
| Plegado del encoder (tolerancia 0, longitudes mel 201/1001/3001) | superado, maxAbsDiff 0,000e+00 |
| Cirugía del decodificador fp32 | superado, originales bit-exactos, peor diff LSE 2,063e-05 |
| Cirugía del decodificador int8 | superado, originales bit-exactos, peor diff LSE 1,709e-05 |
| WER FLEURS (80 clips, fr/en) | preliminar, no concluyente |
| Audio largo (VoxPopuli, francés, 600 s) | validado en una pasada |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un modelo de 600M parámetros, la inferencia en fp32 ronda los 2,4 GB de pesos, y en int8 aproximadamente 0,6-0,8 GB, aunque el repositorio completo ocupa 30,8 GB por incluir todas las precisiones.
- GPU recomendadas: no especificadas; el objetivo declarado es CPU y navegador, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, cualquier GPU con 4 GB o más podría alojar la variante fp32; las variantes int8 caben en menos de 2 GB.
- Opciones de despliegue: onnx-asr (Python), app Parakeet Web (navegador, WebAssembly/WebGPU según implementación), ONNX Runtime.
- Latencia y throughput: no disponibles; el autor indica que los archivos están "ligeramente benchmarkeados" y que la validación de precisión a escala está pendiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/duración | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Olicorne/parakeet-tdt-0.6b-v3-optimized-onnx | 600M | sin tope fijo, validado 600 s | 25 | CC-BY-4.0 | ONNX |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 600M | limitado por tabla posicional (~400 s) | 25 | CC-BY-4.0 | NeMo (.nemo) |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 600M | limitado (~400 s) | 25 | CC-BY-4.0 | ONNX |
| Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx | 600M | sin tope fijo | 25 | CC-BY-4.0 | ONNX |

El autor recomienda migrar a `ultra-onnx`, que ofrece el mismo diseño listo para navegador y las mismas precisiones, por lo que esta variante queda como legado para enlaces y revisiones fijadas. Frente a Whisper (no incluido en la información proporcionada) no hay datos comparativos disponibles.

## Limitaciones y advertencias

- El propio autor advierte que el modelo probablemente esté superado por `Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx` y que no debería usarse en nuevos proyectos.
- La validación de precisión es preliminar: solo 80 clips de FLEURS en francés e inglés; no hay ranking fiable entre precisiones ni WER a escala en los 25 idiomas.
- El grafo sin máscaras impone una restricción de batch con padding: usarlo con batches padded provoca un fallo NaN explícito en lugar de una salida silenciosamente degradada.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados o solapamiento de hablantes; no hay datos de robustez en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos de la licencia del modelo base de NVIDIA.
- El repositorio ocupa 30,8 GB por incluir todas las precisiones; para producción conviene descargar solo la carpeta de la precisión necesaria.
- No es un modelo generativo ni de razonamiento: no admite tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-optimized-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Variante recomendada: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Exportación previa de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- App de demostración en navegador: https://parakeetweb.olicorne.org/
- Código de la app: https://github.com/thiswillbeyourgithub/parakeet_web
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Sitio del autor: https://olicorne.org
