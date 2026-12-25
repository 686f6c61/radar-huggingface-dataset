# StDenys1980/gloxi-voice-mirror

## Resumen

`StDenys1980/gloxi-voice-mirror` no es un modelo de lenguaje ni una red neuronal entrenada por su autor: es un repositorio espejo que aloja copias sin modificar de artefactos de voz publicados en las releases de GitHub de `k2-fsa/sherpa-onnx`, fijados para el proyecto Gloxi (Vilna OS) con el objetivo de que el contenido anclado no pueda cambiar. El repositorio tiene 0 descargas, 0 likes, tamaño de 0.2 GB, etiqueta `onnx` y licencia declarada `other`; se creó y actualizó el 25 de diciembre de 2026.

El contenido se compone de cinco ficheros de cinco orígenes distintos: `silero_vad.onnx` (detector de actividad vocal de Silero Team, MIT), `vits-piper-uk_UA-ukrainian_tts-medium.tar.bz2` (voz ucraniana de Piper, entrenada desde cero sobre datos CC0-1.0 de NabuCasa), `kokoro-int8-multi-lang-v1_0.tar.bz2` (Kokoro-82M cuantizado a int8, Apache-2.0), `espeak-ng-69bf6927964fb042aeb827cfdf6082a30f5802eb.tar.gz` (eSpeak NG, GPL-3.0-or-later) y `COPYING.espeak-ng`. Cada entrada incluye su SHA-256 y su origen, lo que permite verificar la integridad del espejo.

Su relevancia no está en una capacidad nueva, sino en la trazabilidad de la cadena de suministro: fija hashes y licencias de componentes de voz (VAD, TTS y fonemizador) que, de otro modo, podrían cambiar en sus repositorios de origen. Para desarrolladores que integran un *pipeline* de voz offline en un sistema operativo o distribución, es un punto de referencia verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo unico: incluye un VAD (Silero VAD en ONNX), dos voces TTS (VITS Piper y Kokoro-82M int8) y un fonemizador (eSpeak NG). Las arquitecturas internas de cada componente no se detallan en la informacion disponible |
| Parametros totales | Kokoro-82M: 82 millones (segun el nombre del modelo de origen); Silero VAD, Piper y eSpeak NG: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | Kokoro en int8; el resto en el formato original de su release (ONNX para el VAD). Otros niveles de cuantizacion: no disponible |
| Idiomas soportados | No disponibles a nivel de repositorio; por componente, el espejo menciona voz ucraniana en Piper y un modelo multilingue en Kokoro |
| Licencia | `other` en el repositorio. Componentes: MIT (Silero VAD), CC0-1.0 para el dataset de la voz Piper uk_UA, Apache-2.0 (Kokoro-82M), GPL-3.0-or-later (eSpeak NG) |
| Formato de pesos | ONNX, archivos tar.bz2 y tar.gz de releases de sherpa-onnx, y texto de licencia |

## Arquitectura y entrenamiento

No hay entrenamiento propio. El repositorio es un espejo verificado de artefactos ya publicados. El único componente con arquitectura descrita es el VAD de Silero, entregado como grafo ONNX; los dos modelos TTS proceden de releases de sherpa-onnx y el tercero es el conjunto de datos foneticos de eSpeak NG compilado a partir de un commit concreto.

La innovación técnica del repositorio es de proceso, no de modelo: publica el hash SHA-256 de cada fichero junto a su origen y su licencia, y documenta la correspondencia de fuente de eSpeak NG (commit `69bf6927964fb042aeb827cfdf6082a30f5802eb`, reproducible byte a byte salvo 12 diccionarios de igual tamaño). Esto permite auditar un *pipeline* de voz sin depender de la vigencia de las releases de terceros.

## Capacidades

- Detección de actividad vocal (Silero VAD) como componente ONNX para segmentar audio.
- Síntesis de voz en ucraniano mediante la voz Piper `uk_UA-ukrainian_tts-medium`.
- Síntesis de voz multilingue con Kokoro-82M cuantizado en int8.
- Conversión de texto a fonemas y datos de pronunciación con eSpeak NG.
- Reproducibilidad forzada: los hashes publicados garantizan que el contenido anclado no cambia.
- Trazabilidad de licencias por fichero, incluida la fuente correspondiente de eSpeak NG.
- No hay generación de texto, razonamiento, código, tool calling, agentes, visión ni audio de entrada a texto en este repositorio.

## Casos de uso

- Integración de TTS offline en un sistema operativo o distribución: fijar Kokoro-82M int8 y eSpeak NG en un build permite que el paquete de voz sea reproducible y auditable.
- Cadena de voz para un asistente local: combinar Silero VAD (detección de habla) con Piper o Kokoro (respuesta hablada) y eSpeak NG (fonemización) dentro de sherpa-onnx.
- Voz en ucraniano para una aplicación de accesibilidad: la voz Piper ucraniana, con hash fijado, sirve para lectura de pantalla sin dependencias de red.
- Verificación de suministro en CI: comprobar los SHA-256 de los cinco ficheros en un job que detecte alteraciones en las dependencias de voz.
- Cumplimiento de licencias en un producto distribuido: las fichas de licencia por componente (MIT, Apache-2.0, GPL-3.0-or-later) y el `COPYING.espeak-ng` incluidos simplifican el inventario de licencias.
- Reproducción de un entorno de pruebas de audio: los mismos binarios y modelos para todos los desarrolladores evita diferencias entre máquinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Perfil de recursos: repositorio de 0.2 GB en disco; no se indican requisitos de VRAM ni de RAM.
- El componente de TTS más pesado es Kokoro-82M en int8, cuyas necesidades concretas no figuran en la información disponible.
- Silero VAD y eSpeak NG son componentes ligeros, típicamente ejecutables en CPU; no se proporcionan cifras.
- Opciones de despliegue: los artefactos son de releases de sherpa-onnx y se distribuyen para ese *runtime* (ONNX para el VAD, archivos tar de modelos TTS). Otros *runtimes* (llama.cpp, Ollama, TGI, vLLM): no aplicables o no disponibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Elemento | Repositorio espejo | Release original de sherpa-onnx | Repositorios upstream |
|---|---|---|---|
| Contenido | Copia de 5 ficheros + hashes y licencias | Mismos ficheros sin hashes publicados en la model card | Silero VAD, Kokoro-82M, Piper, eSpeak NG por separado |
| Trazabilidad | SHA-256 por fichero y fuente de eSpeak NG | Release versionada por tag | Depende de cada proyecto |
| Licencia | `other` agregada, con detalle por componente | Por componente | MIT, Apache-2.0, CC0-1.0 y GPL-3.0-or-later |
| Disponibilidad | 0 descargas, 0 likes, creado en diciembre de 2026 | Activos | Activos |

No hay modelos comparables en la categoría de "repositorio espejo" dentro de la información disponible.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado: no hay rendimiento evaluado, ni métricas, ni parámetros de inferencia documentados.
- La licencia agregada `other` no sustituye a las licencias individuales; eSpeak NG es GPL-3.0-or-later y su distribución integrada condiciona el uso en productos.
- La reproducción byte a byte de eSpeak NG presenta una excepción declarada: 12 diccionarios de igual tamaño.
- El repositorio registra 0 descargas y 0 likes y se creó el 25 de diciembre de 2026, por lo que no hay evidencia de uso en producción ni mantenimiento continuado.
- Los idiomas a nivel de repositorio no están declarados; las coberturas reales dependen de cada componente individual.
- No consta ningún tipo de auditoría independiente más allá de los hashes publicados por el propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StDenys1980/gloxi-voice-mirror
- Silero VAD: https://github.com/snakers4/silero-vad
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Datasets de voz de Piper: https://github.com/NabuCasa/voice-datasets
- CppJieba, origen de los diccionarios de Kokoro: https://github.com/yanyiwu/cppjieba
- eSpeak NG (réplica con el commit fijado): https://github.com/csukuangfj/espeak-ng (commit `69bf6927964fb042aeb827cfdf6082a30f5802eb`)
- Releases de sherpa-onnx, origen de los artefactos: https://github.com/k2-fsa/sherpa-onnx/releases
