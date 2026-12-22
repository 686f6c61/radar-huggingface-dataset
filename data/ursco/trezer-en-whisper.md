# URSco/trezer-en-whisper

## Resumen

TREZER EN es un repositorio de modelos de reconocimiento automatico del habla (ASR) en ingles, empaquetados en formato ggml para su uso con whisper.cpp. Lo publica el usuario URSco bajo licencia MIT y esta pensado para dictado offline en la aplicacion TREZER EN. No es un modelo entrenado desde cero: redistribuye pesos cuantizados derivados del proyecto whisper.cpp de Georgi Gerganov, que a su vez implementa la arquitectura Whisper de OpenAI.

El repositorio incluye cuatro ficheros: variantes tiny.en, base.en y small.en cuantizadas en q5_1, mas una variante small.en en q8_0. El tamano total del repo es de aproximadamente 0,5 GB. La relevancia practica es acotada: sirve como espejo de pesos listos para descargar en despliegues de dictado sin conexion, pero no aporta entrenamiento, fine-tuning ni evaluacion propios.

Al tratarse de una redistribucion de pesos de terceros, la ficha describe las caracteristicas de la familia Whisper en ingles que estos ficheros heredan, y marca como no disponibles los datos que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), implementacion ggml |
| Parametros totales | No disponible en la model card; por familia Whisper: tiny.en ~39 M, base.en ~74 M, small.en ~244 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | q5_1 y q8_0 (formato ggml) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ggml (.bin) para whisper.cpp |

Ficheros incluidos en el repositorio:

| Fichero | Tamano (bytes) |
|---|---|
| ggml-tiny.en-q5_1.bin | 32.166.155 |
| ggml-base.en-q5_1.bin | 59.721.011 |
| ggml-small.en-q5_1.bin | 190.098.681 |
| ggml-small.en-q8_0.bin | 264.477.561 |

## Arquitectura y entrenamiento

Los pesos proceden de la familia Whisper en su variante solo-ingles (sufijo .en), un modelo encoder-decoder basado en transformer que convierte audio en log-mel spectrograms y genera texto token a token. Whisper se entreno originalmente con supervision debil sobre cientos de miles de horas de audio etiquetado de forma automatica, combinando datos de transcripcion y traduccion.

El autor del repositorio no documenta entrenamiento adicional, fine-tuning, datos propios ni proceso de alineacion. Los ficheros son conversiones cuantizadas (q5_1 y q8_0) de los pesos oficiales de Whisper para su uso con whisper.cpp, una implementacion en C/C++ que permite inferencia en CPU y en hardware modesto. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en ingles, con transcripcion de audio a texto.
- Ejecucion completamente offline mediante whisper.cpp, sin dependencia de servicios en la nube.
- Cuatro puntos de operacion en la relacion tamano/precision: tiny.en y base.en en q5_1 para entornos muy limitados, small.en en q5_1 y q8_0 para mayor precision.
- Inferencia en CPU, lo que habilita despliegue en portatiles, Raspberry Pi y dispositivos sin GPU dedicada.
- No incluye soporte de tool calling, agentes, vision ni audio generativo: es un modelo ASR puro.
- Capacidad multilingue limitada al ingles por construccion (variantes .en).

## Casos de uso

- Dictado offline en escritorio: la aplicacion TREZER EN puede transcribir voz a texto sin conexion usando ggml-small.en-q8_0.bin para maxima precision o tiny.en-q5_1.bin en equipos con poca memoria.
- Notas de reunion en local: transcribir grabaciones de reuniones en ingles con small.en-q8_0 en una CPU moderna, evitando enviar audio a servicios externos por privacidad.
- Subtitulado de videos en ingles: generar subtitulos automaticos en pipelines de postproduccion con whisper.cpp integrado en scripts de linea de comandos.
- Asistentes de voz en dispositivos embebidos: tiny.en-q5_1 (32 MB) cabe en Raspberry Pi o moviles y permite activacion por voz y comandos cortos en ingles.
- Accesibilidad para personas con movilidad reducida: entrada por voz en aplicaciones de escritorio en ingles, con latencia baja al ejecutarse en local.
- Transcripcion de llamadas o entrevistas: procesar lotes de audio en ingles en servidores sin GPU usando base.en-q5_1 como compromiso entre velocidad y calidad.
- Prototipado de pipelines ASR: usar estos ficheros como linea base reproducible en investigacion sobre post-procesado, puntuacion o diarizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni comparativas.

## Requisitos de hardware

- VRAM/RAM estimada: tiny.en-q5_1 ~32 MB de pesos, base.en-q5_1 ~60 MB, small.en-q5_1 ~190 MB, small.en-q8_0 ~264 MB; el consumo real anade buffers de inferencia (del orden de cientos de MB en small).
- GPU recomendadas: no requiere GPU; funciona en CPU. Con GPU, cualquier tarjeta con unos pocos GB de VRAM es suficiente (GTX 1660, RTX 3060, etc.).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en GPUs integradas.
- Opciones de despliegue: whisper.cpp (formato nativo ggml), bindings de whisper.cpp para Python, Node, Rust, etc.; no es compatible directamente con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del modelo elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TREZER EN (este repo) | tiny/base/small (~39-244 M) | Ingles | ggml | MIT | Hugging Face (URSco) |
| Whisper oficial (OpenAI) | tiny a large (~39 M-1,55 B) | Multilingue y .en | PyTorch, safetensors | MIT | Hugging Face (openai/whisper-*) |
| whisper.cpp (ggerganov) | Conversiones de Whisper | Multilingue y .en | ggml | MIT | GitHub |
| faster-whisper (SYSTRAN) | Conversiones de Whisper | Multilingue y .en | CTranslate2 | MIT | Hugging Face / GitHub |

La diferencia principal frente a los modelos oficiales es el empaquetado: TREZER EN solo ofrece variantes en ingles y cuantizadas en ggml, mientras que los repositorios de OpenAI y SYSTRAN cubren todos los tamanos, incluidos los multilingues y el large.

## Limitaciones y advertencias

- Solo ingles: las variantes .en no transcriben otros idiomas y pueden producir salidas degradadas con audio no ingles.
- Sin evaluacion propia: no hay WER ni pruebas publicadas por el autor; la calidad depende exclusivamente de los pesos originales de Whisper.
- Riesgo de alucinacion en ASR: Whisper puede inventar texto en silencios, ruido o audio de baja calidad, especialmente en variantes tiny y base.
- Sesgos heredados: los sesgos de Whisper en acentos, ruido y dominios especificos no estan documentados en este repositorio.
- Licencia MIT: permite uso comercial, pero conviene conservar la atribucion a whisper.cpp y a los pesos de Whisper.
- Repositorio sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta; verificar la integridad con los SHA-256 publicados antes de desplegar.
- No apto para tareas fuera de ASR: no es un modelo de chat, razonamiento ni generacion de texto libre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/URSco/trezer-en-whisper
- Proyecto whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- Pesos originales de Whisper en Hugging Face: https://huggingface.co/openai/whisper-tiny.en, https://huggingface.co/openai/whisper-base.en, https://huggingface.co/openai/whisper-small.en
