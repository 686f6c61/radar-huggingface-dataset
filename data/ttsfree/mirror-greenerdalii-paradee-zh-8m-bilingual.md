# ttsfree/mirror-greenerdalii-paradee-zh-8m-bilingual

## Resumen

Espejo sin modificaciones del modelo de sintesis de voz greenerdalii/paradee-zh-8m-bilingual, publicado por el usuario ttsfree para garantizar la continuidad del servicio TTSFree4U. El modelo original es un sistema text-to-speech bilingue (chino-ingles) de aproximadamente 8 millones de parametros, destilado a partir de Kokoro-82M-v1.1-zh y asociado a la voz zf_023.

El repositorio contiene un unico archivo ONNX cuantizado a int8 (paradee_int8.onnx, 8.462.409 bytes) verificado por SHA-256 contra la revision fijada del repositorio origen. No es un modelo de lenguaje, sino un modelo acustico de TTS de tamano muy reducido pensado para inferencia en CPU o en dispositivos con recursos limitados dentro de una arquitectura de sintesis por fonemas.

Su relevancia practica radica en el reducido peso del artefacto, la licencia Apache-2.0 heredada del modelo origen y su uso como capa de "fast tier" en una pipeline TTS que combina un diccionario G2P (misaki/pypinyin/jieba) con el modelo acustico. El espejo no anade licencia ni caracteristicas nuevas: solo replica los ficheros de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico de sintesis de voz (familia Kokoro), inferencia via ONNX |
| Parametros totales | Aproximadamente 8M (segun el nombre del repositorio origen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS, no de lenguaje); longitud de utterance no disponible |
| Tipos de cuantizacion | ONNX int8 (unico artefacto incluido) |
| Idiomas soportados | Chino e ingles (bilingue, segun el nombre del repo origen; no detallado en la card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (paradee_int8.onnx, 8.462.409 bytes) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Kokoro, concretamente es una destilacion de Kokoro-82M-v1.1-zh a un modelo de unos 8 millones de parametros, tal y como indica la nota de licencias de TTSFree4U ("Paradee-zh weights Apache-2.0, greenerdalii/paradee-zh-8m-bilingual, distilled from Kokoro-82M-v1.1-zh; voice zf_023"). El artefacto publicado es exclusivamente la representacion ONNX cuantizada a int8, sin pesos en safetensors ni scripts de entrenamiento.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens o horas de audio, la composicion del dataset, ni el uso de tecnicas de alineamiento o refinamiento (RLHF/DPO no aplica en un modelo acustico de TTS). La model card del espejo no documenta detalles de arquitectura interna ni innovaciones tecnicas del modelo original.

El flujo de ejecucion documentado en las notas del espejo combina el modelo acustico con un bundle diccionario G2P de linaje misaki/pypinyin/jieba (MIT/Apache-2.0) y, para el "quality tier", con el modelo Kokoro-82M y el fonemizador eSpeak-NG (GPL-3.0-or-later).

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en chino e ingles, segun la denominacion bilingue del repositorio origen.
- Produccion de la voz identificada como zf_023 en el ecosistema de voces de Kokoro-gh.
- Inferencia via ONNX Runtime con pesos cuantizados a int8, orientada a CPU y entornos de bajos recursos.
- Integracion en una pipeline TTS de dos niveles ("fast tier" con este modelo de 8M y "quality tier" con Kokoro-82M).
- Dependencia de un diccionario G2P externo (misaki/pypinyin/jieba) para la conversion grafema-fonema en chino e ingles.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Lectura de notificaciones y avisos en aplicaciones moviles: el modelo cabe en un unico archivo ONNX de 8 MB, por lo que puede empaquetarse dentro de una app y ejecutarse localmente en el dispositivo sin conexion a red.
- Sintesis de voz para asistentes de bajo consumo en edge computing: con unos 8M de parametros cuantizados a int8, es viable en CPUs ARM y dispositivos embebidos donde Kokoro-82M resultaria demasiado pesado.
- Generacion de locuciones en chino e ingles para interfaces web y demos de TTSFree4U: la pipeline combina el diccionario G2P con este modelo como nivel rapido y delega en Kokoro-82M cuando se requiere mayor calidad.
- Accesibilidad: lectura en voz alta de contenido en pantalla para usuarios con discapacidad visual, en aplicaciones multicadena con un unico fichero de pesos verificable por SHA-256.
- Pre-generacion de audios cortos en lote (avisos, menus telefonicos, prompts de IVR): la inferencia en CPU con ONNX permite procesar frases cortas sin GPU y sin dependencias de servidores de terceros.
- Prototipado de investigacion en TTS y destilacion de modelos: serviria como punto de partida para comparar un modelo acustico de 8M destilado frente al modelo base de 82M en terminos de calidad percibida y coste computacional.
- Continuidad operativa y replicabilidad: el espejo, con revision fijada y hash SHA-256, permite reproducir exactamente la voz ejecutada por TTSFree4U en caso de que el repositorio origen cambie o desaparezca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MOS, WER, CER, latencia ni throughput en la model card del espejo ni en las notas proporcionadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; el unico fichero ONNX pesa 8.462.409 bytes (aproximadamente 8,5 MB), por lo que la huella en memoria es muy pequena (inferior a 1 GB contando runtime y buffers).
- GPUs recomendadas: no se indica ninguna; por el tamano, puede ejecutarse en CPU y tambien en cualquier GPU consumer (incluidas las integradas).
- Cabida en GPU consumer: si, en practicamente cualquier GPU consumer o iGPU; exigencia de VRAM minima no disponible.
- Opciones de despliegue: ONNX Runtime (unica documentada por el formato del artefacto). No hay indicios de soporte en vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM. El ecosistema TTSFree4U anade el diccionario G2P (misaki/pypinyin/jieba) y, para el nivel de calidad, eSpeak-NG.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| paradee-zh-8m-bilingual (este espejo) | ~8M | ONNX int8 | Chino, ingles | Apache-2.0 | Destilado de Kokoro-82M-v1.1-zh; voz zf_023; unico fichero de 8,5 MB |
| Kokoro-82M-v1.1-zh (greenerdalii) | 82M | No disponible en esta informacion | Chino, ingles | Apache-2.0 | Modelo base del que se destila el anterior; nivel de calidad superior |
| Kokoro-82M (hexgrad) | 82M | No disponible en esta informacion | Multilingue (segun familia) | Apache-2.0 | Modelo de referencia de la familia Kokoro en el que se basa v1.1-zh |
| eSpeak-NG (fonemizador) | No aplica | Componente software | Multiples idiomas | GPL-3.0-or-later | No es un modelo acustico; se usa como fonemizador en el "quality tier" |

No se dispone de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede responder preguntas, razonar ni ejecutar herramientas; solo convierte texto en audio.
- La calidad de la sintesis depende del diccionario G2P externo (misaki/pypinyin/jieba); errores en la conversion grafema-fonema degradaran la salida.
- Solo se distribuye la cuantizacion int8: no hay pesos en precision completa ni en otros formatos para reproducir fielmente el modelo original.
- La cuantizacion int8 puede introducir artefactos acusticos frente a los pesos en float; no hay metricas publicadas para cuantificar la perdida.
- La informacion sobre idiomas y su cobertura exacta no esta detallada en la model card del espejo.
- Restricciones de licencia para uso comercial: el modelo se distribuye bajo Apache-2.0, que permite uso comercial con atribucion; no obstante, el componente eSpeak-NG del "quality tier" es GPL-3.0-or-later, y sus condiciones de copyleft deben revisarse si se integra en productos propietarios.
- El espejo no anade licencia nueva: los derechos pertenecen a los autores del repositorio origen greenerdalii/paradee-zh-8m-bilingual.
- La continuidad futura del espejo no esta garantizada; el autor original puede modificar o retirar su repositorio.
- No se dispone de informacion sobre sesgos, calidad por idioma ni evaluacion subjetiva (MOS) del modelo.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-greenerdalii-paradee-zh-8m-bilingual
- Repositorio origen: https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual
- Revision fijada del origen: https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual/tree/83924123dce1ec45a890738c9e907a6bc136014a
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
