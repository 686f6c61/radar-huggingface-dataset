# nonamebard/valya-piper-tts

## Resumen

Valya Piper TTS es un paquete de modelos de sintesis de voz (texto a voz) en dos variantes de idioma, ruso y ingles, publicadas por el usuario nonamebard bajo el identificador `nonamebard/valya-piper-tts`. Se tratan de voces Piper de un solo hablante en formato VITS exportado a ONNX, con una frecuencia de muestreo de 22050 Hz y un peso de unos 63,5 MB por fichero. El objetivo declarado por el autor es la sintesis local de baja latencia en hardware muy modesto, con especial enfasis en la NPU Intel AI Boost mediante OpenVINO y en CPU, sin consumir GPU.

Ambas variantes son ajustes finos (fine-tune) de 100 epocas sobre voces base de Piper: `ru_RU-irina-medium` para el ruso y `en_US-amy-medium` para el ingles. El modelo ruso declara una sintesis de unos 8 segundos de audio en aproximadamente 0,25 s de CPU (RTF ~0,03) y el ingles de 7,72 s en 354,3 ms de CPU (RTF ~0,046). Su relevancia actual esta en que ocupa apenas decenas de megas, funciona completamente en local y permite incrustar una voz en aplicaciones de escritorio, asistentes personales o entornos sin GPU.

No es un modelo de lenguaje: no razona, no conversa ni ejecuta instrucciones. Es exclusivamente un componente TTS que convierte texto en audio; cualquier comportamiento de "asistente" que se le atribuye en la model card es una metafora de diseno de la voz, no una capacidad tecnica del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (rane-fine variational inference with adversarial learning), exportada a ONNX en formato Piper |
| Parametros totales | no disponible (peso de fichero: 63.509.601 bytes, ~63,5 MB por variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el texto de entrada se procesa fonema a fonema; no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye el ONNX sin cuantizar; no se declaran variantes cuantizadas) |
| Idiomas soportados | Ruso (`ru`) e ingles (`en`) |
| Licencia | MIT (modelo); las voces base `ru_RU-irina-medium` y `en_US-amy-medium` son CC BY 4.0 y requieren atribucion |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json` de configuracion) |
| Frecuencia de muestreo | 22050 Hz |
| Voces | 1 hablante por variante (Valya en ruso y Valya en ingles) |
| Backends previstos | Piper, OpenVINO, CPU; NPU Intel AI Boost |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS propia de Piper, un sistema end-to-end de sintesis que combina un codificador de texto, un flujo normalizador y un decodificador generativo, exportado a ONNX para inferencia ligera. La entrada se fonemiza con `espeak-ng` (voz `ru` para el ruso, `en-us` para el ingles) y el modelo produce audio a 22050 Hz en calidad media. No es un transformer de lenguaje ni un sistema MoE: no hay contexto autoregresivo, ni parametros activos, ni atencion de largo alcance.

El entrenamiento declarado es un ajuste fino de 100 epocas en ambos casos. La variante rusa parte de `ru_RU-irina-medium` y registra su mejor checkpoint en la epoca 86 con `val_mel=0,4123`. La variante inglesa parte de `en_US-amy-medium` (`epoch=1999-step=164000.ckpt`) y se entrena sobre 258 clips (20,73 minutos a 22050 Hz mono: 240 clips sinteticos de OmniVoice mas 18 clips reales extraidos de `LioraSample.mp3`), sobre una Intel Arc 140V XPU, con mejor checkpoint en la epoca 83 y `val_mel=0,3855`. No se documentan RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Sintesis de voz (texto a audio) de un solo hablante en ruso y en ingles.
- Generacion de audio a 22050 Hz en calidad media, con latencia muy baja en CPU (RTF declarado de ~0,03 en ruso y ~0,046 en ingles).
- Ejecucion local en CPU, en NPU Intel AI Boost o mediante OpenVINO, con carga de GPU declarada del 0 %.
- Entrada de texto mediante linea de comandos de Piper (`piper --model ... --output_file ...`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio de entrada (ASR), *tool calling*, function calling, planificacion de agentes ni modo de pensamiento.
- No es un asistente conversacional: la "personalidad" descrita en la model card corresponde a las caracteristicas timbricas de la voz entrenada.

## Casos de uso

- Narracion de avisos y notificaciones del sistema: el modelo convierte cadenas cortas en audio en decimas de segundo en CPU, ideal para lanzar alertas por voz en escritorio Linux o Windows sin ocupar la GPU que necesita otro proceso.
- Asistentes locales por voz: combinado con un ASR y un LLM que ya corran en otra parte del sistema, Valya actua como capa de salida hablada en ruso o ingles, con 63,5 MB de huella en disco y sin competir por memoria de video.
- Lectura de articulos y documentacion en un lector de pantalla: la baja latencia y el modelo compacto permiten sintetizar parrafos largos a velocidad en tiempo real, incluso en portatiles sin GPU dedicada.
- Automatizacion de tareas con feedback verbal en pipelines domesticos o de desarrollo: por ejemplo, leer resultados de `pytest` o de una compilacion en el altavoz mediante un pipe a `piper`.
- Sistemas embebidos y mini-PCs con NPU Intel: el destaque del autor (Intel AI Boost + OpenVINO) lo hace apropiado para dispositivos tipo mini-PC o portatil ultraligero donde no se quiere recurrir a servicios TTS en la nube por privacidad o por conectividad.
- Prototipado de interfaces de voz multilingues (ru/en): ofrece dos voces con timbre similar para pruebas de UX de voz en aplicaciones que necesiten cambiar de idioma sin reentrenar.
- Generacion de locuciones en entornos sin red: al ser totalmente local, sirve para aplicaciones offline o air-gapped que deben emitir mensajes hablados sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas objetivas aportadas por el autor son las de rendimiento en sintesis y la metrica de validacion `val_mel` (error perceptual, inferior es mejor) de los checkpoints:

| Variante | `val_mel` (mejor) | Epoca | Tiempo de sintesis | RTF | Hardware |
|---|---|---|---|---|---|
| `ru_RU-valya-medium` | 0,4123 | 86 | ~0,25 s para ~8 s de audio | ~0,03 | CPU, 0 % GPU |
| `en_US-valya-medium` | 0,3855 | 83 | 354,3 ms para 7,72 s de audio | 0,046 | CPU, 0 % GPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en terminos de VRAM, porque la ejecucion declarada es en CPU o en NPU Intel AI Boost; el autor indica explicitamente un 0 % de carga en GPU.
- Huella en disco: 63.509.601 bytes por variante (`~63,5 MB`), mas el fichero `.onnx.json` de configuracion (6.236 bytes en el ingles).
- GPU recomendadas: no aplica; no es un modelo pensado para GPU. El autor cita Intel Arc 140V XPU solo como plataforma de entrenamiento del ingles, no como requisito de inferencia.
- Cabe en cualquier equipo: al ser un ONNX de 64 MB y ejecutarse en CPU, funciona en practicamente cualquier ordenador moderno, Raspberry Pi de gama media o mini-PC; tambien en Intel AI Boost NPU via OpenVINO.
- Opciones de despliegue: Piper (`piper --model ... --output_file ...`); OpenVINO en NPU Intel AI Boost; cualquier runtime ONNX estandar.
- Latencia y throughput: ~0,25 s por cada ~8 s de audio en ruso (RTF ~0,03) y 354,3 ms por 7,72 s en ingles (RTF 0,046), ambos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nonamebard/valya-piper-tts` | Piper VITS ONNX | ~63,5 MB | ru, en | MIT (voces base CC BY 4.0) | Hugging Face |
| `ru_RU-irina-medium` (Piper) | Piper VITS | ~63 MB (categoria) | ru | CC BY 4.0 | Piper voices |
| `en_US-amy-medium` (Piper) | Piper VITS | ~63 MB (categoria) | en | CC BY 4.0 | Piper voices |

No se dispone de comparativas con TTS neurales mas pesados (por ejemplo, de la familia XTTS, Bark o Tortoise) en la informacion proporcionada; sus tamaños e infraestructura de ejecucion son ordos de magnitud superiores. En su nicho (TTS ligero para CPU/NPU con Piper), las voces base de Piper son las alternativas directas y de hecho las fuentes de las que derivan las variantes de Valya.

## Limitaciones y advertencias

- Es un modelo TTS, no un LLM: no mantiene conversaciones, no comprende el texto de entrada ni responde preguntas; solo lo pronuncia.
- Calidad "medium" y 22050 Hz: la model card no publica evaluaciones subjetivas (MOS) ni comparativas auditivas con las voces base; el unico indicador es `val_mel`.
- El dataset de entrenamiento del ingles es muy pequeño (258 clips, 20,73 min) y en su mayoria sintetico (240 clips OmniVoice), lo que puede limitar la cobertura prosodica y fonetica en dominios no representados.
- Riesgo de artefactos auditivos en textos muy largos o con caracteres fuera del alfabeto del idioma; la model card no documenta pruebas con entradas adversariales.
- Restricciones de licencia: el modelo es MIT, pero las voces base `ru_RU-irina-medium` y `en_US-amy-medium` son CC BY 4.0; en uso comercial hay que conservar la atribucion correspondiente segun los terminos de la licencia.
- La model card incluye contenido reflejando un tono personal del autor y textos soeces; no afecta a la funcionalidad tecnica pero puede ser relevante si se cita el fichero en entornos corporativos.
- La dependencia de `espeak-ng` con voces `ru` y `en-us` implica que la fonetizacion y la pronunciacion pueden requerir ajustes para terminos tecnicos o extranjerismos.
- No se publican evaluaciones de robustez, sesgo ni de seguridad; en un despliegue en produccion, conviene validar la sintesis con un corpus propio antes de su uso en atencion al publico.
- El repo no tiene likes ni uso documentado (324 descargas en la fecha de consulta); es una publicacion reciente (25 de diciembre de 2026) sin comunidad establecida ni soporte garantizado.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/nonamebard/valya-piper-tts
- Repositorio Piper (proyecto base, MIT): https://github.com/rhasspy/piper
- Voces base citadas: `ru_RU-irina-medium` y `en_US-amy-medium` (Piper voices, CC BY 4.0); sin URL directa en la informacion proporcionada.
- Paper o blog tecnico adicional del autor: no disponible.
- Demo o espacio interactivo: no disponible.
