# Silverbullet24/spacie-ears

## Resumen

Spacie Ears es un repositorio empaquetado para Hugging Face que agrupa los ficheros necesarios para ejecutar transcripcion de voz en el navegador (automatic speech recognition) con modelos ONNX y voice activity detection. Lo publica el usuario Silverbullet24 y combina dos modelos Moonshine (base y tiny, en ingles y cuantizados a 8 bits) con Silero VAD y el motor WebAssembly de onnxruntime-web 1.31.0-dev. La libreria asociada es transformers.js y el tamano total del repositorio es de aproximadamente 0,1 GB.

El objetivo es que una aplicacion web pueda transcribir el audio del microfono localmente en el navegador sin enviar datos a un servidor. Los modelos no han sido alterados: el repositorio solo fija versiones concretas con checksums y agrupa dependencias ONNX que, de otro modo, contendrian en varios repositorios distintos.

Es relevante porque simplifica la integracion de un pipeline completo de reconocimiento de voz en el cliente (deteccion de actividad vocal + transcripcion) con licencia MIT y pesos ONNX listos para ejecutarse via WebAssembly, aunque la informacion disponible sobre arquitectura, datos de entrenamiento y benchmarks es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine (encoder-decoder para ASR) + Silero VAD; ficheros ONNX y WebAssembly para ejecucion en navegador |
| Parametros totales | no disponible (las variantes base y tiny de Moonshine no detallan parametros en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (cuantizacion de Moonshine base y tiny segun la model card); Silero VAD en ONNX |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX; motor onnxruntime-web 1.31.0-dev comprimido con gzip (WebAssembly) |

## Arquitectura y entrenamiento

El repositorio reune cuatro componentes de terceros, todos en formato ONNX: Moonshine Base (ingles, 8 bits), Moonshine Tiny (ingles, 8 bits), Silero VAD y el binario WebAssembly de onnxruntime-web 1.31.0-dev.20260914. Moonshine pertenece a Useful Sensors, Inc. (Moonshine AI) y la version empaquetada proviene de onnx-community/moonshine-base-ONNX, onnx-community/moonshine-tiny-ONNX y onnx-community/silero-vad en commits concretos.

Segun la model card, los modelos son copias exactas de modelos abiertos ("small copies of open models") sin modificaciones; no se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La innovacion practica del repositorio es de empaquetado: fijar versiones y checksums para que un navegador pueda descargar todos los componentes desde un unico origen y ejecutar deteccion de actividad vocal (VAD) seguida de transcripcion en WebAssembly.

## Capacidades

- Reconocimiento automatico de voz (ASR) en ingles con modelos Moonshine base y tiny.
- Deteccion de actividad vocal (voice activity detection, VAD) mediante Silero VAD para segmentar audio antes de transcribir.
- Ejecucion en navegador mediante transformers.js y onnxruntime-web (WebAssembly), sin envio de audio a servidores.
- Cuantizacion a 8 bits para reducir el tamano de los pesos.
- Repositorio autocontenido con versiones fijadas y checksums de cada componente.
- No consta soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio; es un componente especifico de ASR y VAD.

## Casos de uso

- Notas de voz en aplicaciones web: capturar audio del microfono, segmentar con Silero VAD y transcribir con Moonshine en el cliente para mostrar el texto sin subir audio a servidores.
- Formularios y entradas por voz: dictado en ingles en aplicaciones web con transcripcion local y baja dependencia de infraestructura.
- Privacidad y cumplimiento (GDPR, sanidad, banca): todo el procesamiento se ejecuta en el navegador del usuario mediante WebAssembly, evitando exportar contenido sensible.
- Subtitulacion o transcripcion offline de demos y prototipos: usar Moonshine tiny para latencias bajas en aplicaciones experimentales que deben funcionar sin backend.
- Integracion en pipelines de accesibilidad: lectura de comandos por voz ya transcritos en aplicacion web para usuarios con limitaciones motoras, en entornos en ingles.
- Extensiones de navegador: asistente de dictado o transcripcion de reuniones cortas que funciona con los pesos descargados de un unico repositorio con checksums verificables.
- Servidor de desarrollo sin GPU: ejecutar la transcripcion sobre CPU en el navegador para laboratorios de investigacion que necesitan un baseline ASR rapido de instalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card es un documento de empaquetado de ficheros y no incluye metricas de WER, latencia ni throughput de los modelos Moonshine ni de Silero VAD.

## Requisitos de hardware

- No requiere GPU dedicada: los modelos estan pensados para ejecutarse en el navegador con WebAssembly y onnxruntime-web, sobre CPU del cliente.
- La cuantizacion a 8 bits reduce el espacio en memoria y disco; el repositorio completo ocupa aproximadamente 0,1 GB.
- Opciones de despliegue: carga directa en navegador mediante transformers.js y onnxruntime-web; no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI (son modelos ONNX de ASR/VAD, no LLM).
- No se proporcionan cifras de latencia ni throughput.
- Works en navegadores modernos con soporte de WebAssembly; los requisitos exactos de memoria por variante (base frente a tiny) no estan detallados.

## Comparativa con modelos similares

| Modelo | Origen | Formato | Idiomas | Licencia | Uso principal | Notas |
|---|---|---|---|---|---|---|
| Silverbullet24/spacie-ears | Silverbullet24 (empaquetado) | ONNX + WASM | ingles | MIT | ASR + VAD en navegador | Repositorio de copias sin modificar, con checksums |
| onnx-community/moonshine-base-ONNX | onnx-community | ONNX | ingles | MIT (segun model card de este repo) | ASR | Fuente original de la variante base |
| onnx-community/moonshine-tiny-ONNX | onnx-community | ONNX | ingles | MIT (segun model card de este repo) | ASR | Fuente original de la variante tiny |
| onnx-community/silero-vad | onnx-community | ONNX | multilingue (VAD agnostico al idioma) | MIT (segun model card de este repo) | Deteccion de actividad vocal | Fuente del modulo VAD incluido |

No se dispone de comparativas de rendimiento cuantitativo ni de alternativas de ASR en navegador con datos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay cobertura de castellano ni de otros idiomas.
- Es un repositorio de empaquetado de modelos de terceros, no un modelo propio con documentacion tecnica completa: faltan datos de arquitectura, entrenamiento y rendimiento.
- No se han publicado benchmarks de precision (WER) ni de latencia; es necesario validar el comportamiento en el caso de uso concreto.
- El riesgo de alucinacion de transcripcion (texto inventado en audio ruidoso o silencioso) no esta evaluado en la informacion disponible.
- La ejecucion en navegador depende de la compatibilidad con WebAssembly y transformers.js, y puede verse limitada en dispositivos con poca memoria.
- El motor onnxruntime-web incluido es una version de desarrollo (1.31.0-dev.20260914) y debe revisarse su estabilidad antes de produccion.
- Aunque la licencia es MIT, el empaquetado agrupa componentes de Useful Sensors (Moonshine AI), Silero Team y Microsoft; conviene revisar los ficheros LICENSE incluidos para atribucion completa.
- La versatilidad es limitada a ASR y VAD: no hay capacidades de razonamiento, tool calling ni generacion de texto abierto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Silverbullet24/spacie-ears
- onnx-community/moonshine-base-ONNX: https://huggingface.co/onnx-community/moonshine-base-ONNX (commit b1e9b6aae3c3c7298f10c3798393fdf38e8fbbad)
- onnx-community/moonshine-tiny-ONNX: https://huggingface.co/onnx-community/moonshine-tiny-ONNX (commit a6da1241cd305dcd64eab1edbd615f2bb9aabb95)
- onnx-community/silero-vad: https://huggingface.co/onnx-community/silero-vad (commit e71cae966052b992a7eca6b17738916ce0eca4ec)
- Repositorio de Microsoft ONNX Runtime: https://github.com/microsoft/onnxruntime
