# su2b/whisper-large-v3-turbo

## Resumen

`su2b/whisper-large-v3-turbo` no es un modelo nuevo: es una copia sin modificar de un subconjunto de ficheros publicados en `onnx-community/whisper-large-v3-turbo` (commit `20ccdf3fb3c2a33b7f66a4da0ce50b4b1c2db0c0`), que a su vez es la exportacion a ONNX para navegador del modelo `openai/whisper-large-v3-turbo` de OpenAI. El repositorio lo mantiene el usuario `su2b` y existe unicamente para fijar la version exacta de los ficheros que Su2b tiene probados en su producto.

Se trata por tanto de un artefacto de reconocimiento automatico del habla (ASR) derivado de Whisper large-v3-turbo, la variante depurada del Whisper large-v3 en la que se recortan las capas de descodificador para reducir el coste de inferencia manteniendo la calidad de transcripcion. El formato ONNX y la libreria `transformers.js` habilitan la ejecucion en el navegador y en entornos JavaScript sin servidor.

Su relevancia es de trazabilidad y reproducibilidad: permite a otros desarrolladores reproducir la misma salida con los mismos ficheros que Su2b, con licencia MIT y una huella de version inmutable (commit fijado). Los datos se publican de hecho el 2026-12-31 sin descargas ni likes por el momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (modelo base: openai/whisper-large-v3-turbo), exportado a ONNX |
| Parametros totales | no disponible en la informacion proporcionada (corresponde a whisper-large-v3-turbo, ~800M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo es una copia de los ficheros ONNX usados por Su2b) |
| Idiomas soportados | no disponible (etiqueta `languages` vacia en el repo) |
| Licencia | mit |
| Formato de pesos | ONNX (build para navegador via transformers.js) |

## Arquitectura y entrenamiento

El repositorio no contiene informacion propia sobre arquitectura ni entrenamiento: hereda la del modelo base `openai/whisper-large-v3-turbo`, una arquitectura Whisper encoder-decoder para ASR, y la del build ONNX de `onnx-community`. La innovacion respecto a Whisper large-v3 es la reduccion de capas del decodificador para abaratar la inferencia; el detalle de datos de entrenamiento, volumen de tokens, composicion del dataset y si hubo RLHF/DPO no esta disponible en la informacion proporcionada.

El valor tecnico anadido de este repo es su empaquetado: ficheros ONNX + `transformers.js` que ejecutan la inferencia completamente en cliente (navegador), sin necesidad de backend. El autor indica expresamente que no ha entrenado ni construido el modelo, y que la copia conserva la version con la que Su2b fue probada.

## Capacidades

- Transcripcion automatica de voz (ASR) sobre audio en formato Whisper (16 kHz).
- Ejecucion en el navegador y en runtimes JavaScript mediante `transformers.js` y ONNX.
- Descarga fijada a un commit concreto, lo que permite reproducibilidad binaria.
- Sin modelo propio entrenado por el autor: capacidades idénticas a las del build `onnx-community/whisper-large-v3-turbo`.
- Soporte multilingüe: no disponible en la informacion proporcionada (etiqueta `languages` vacia).
- Deteccion de idioma / tareas adicionales de Whisper (traduccion a ingles, timestamps): no disponible en la informacion proporcionada para este repo concreto.
- Tool calling, agentes, razonamiento multi-paso y thinking mode: no aplica (modelo ASR).

## Casos de uso

- **Transcripcion en el navegador sin backend**: integrable en aplicaciones web con `transformers.js` para transcribir audio del usuario localmente, reduciendo costes de servidor y mejorando la privacidad de los datos.
- **Reproducibilidad de pipelines de produccion**: al fijar el commit exacto, equipos que usen los mismos ficheros pueden evitar regresiones cuando el repo `onnx-community` cambie.
- **Prototipos de subtitulado en cliente**: util para demos y herramientas de accesibilidad que transcriben grabaciones cortas sin enviar audio a terceros.
- **Tareas de investigacion sobre ASR en edge**: comparar calidad de Whisper large-v3-turbo en ONNX frente a cuantizaciones o versiones servidor, usando una version "congelada".
- **Aplicaciones educativas o demos offline**: uso en notebooks o paginas web que necesitan ASR sin infraestructura de inferencia.
- **Verificacion de conformidad**: como referencia que un equipo puede usar para confirmar que su version desplegada coincide byte a byte con la evaluada por Su2b.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye ejecuciones propias, y no se han consultado resultados del modelo base.

## Requisitos de hardware

- No hay datos de VRAM ni latencia en la informacion proporcionada.
- Al ser un build ONNX de whisper-large-v3-turbo, se espera ejecucion en CPU/GPU del cliente via WebGPU/WebGL (transformers.js), o en servidor con ONNX Runtime; sin datos concretos no es posible dar cifras de VRAM.
- Modelos tipo whisro large (~800M) cuantizados en int8 suelen requerir del orden de ~1 GB de memoria, pero la informacion del repo no indica los ficheros concretos; considerese **no verificado**.
- Opciones de despliegue compatibles: `transformers.js` (navegador/Node), ONNX Runtime. vLLM, llama.cpp, Ollama y TGI no aplican al formato ONNX de Whisper.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Contexto | Estado en este repo |
|---|---|---|---|---|---|
| `su2b/whisper-large-v3-turbo` (este) | Copia ONNX de whisper-large-v3-turbo | MIT | ONNX | no disponible | 2026-12-31, 0 descargas |
| `onnx-community/whisper-large-v3-turbo` | Build ONNX oficial para navegadores | MIT (upstream) | ONNX | no disponible | Fuente de la copia (commit fijado) |
| `openai/whisper-large-v3-turbo` | Modelo base ASR de OpenAI | MIT | PyTorch | no disponible | Modelo original |
| `openai/whisper-large-v3` | Variante sin recorte del decodificador | MIT | PyTorch | no disponible | Alternativa con mayor coste |

La comparativa se limita a las referencias indicadas en el propio repositorio; no hay resultados de benchmarks ni metricas de calidad en la informacion disponible.

## Limitaciones y advertencias

- Es una copia: el autor no ha entrenado ni construido el modelo ni el build ONNX; problemas o mejoras deben reportarse upstream.
- La huella tecnica depende del commit fijado (20ccdf3f); no incorpora actualizaciones del repo `onnx-community`.
- Sin etiqueta de idiomas: no se puede confirmar por el repo que idiomas soporta el artefacto.
- No hay informacion sobre sesgos, alucinacion o calidad de transcripcion en la informacion proporcionada; estos riesgos son los propios del modelo base y deben evaluarse alli.
- Licencia MIT: compatible con uso comercial, pero conviene conservar los avisos de licencia de las fuentes originales.
- Sin benchmarks publicados: no usar este repo para justificar cifras de calidad; usar los del modelo base.
- 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Repositorio: https://huggingface.co/su2b/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Build ONNX: https://huggingface.co/onnx-community/whisper-large-v3-turbo
- Commit fijado: https://huggingface.co/onnx-community/whisper-large-v3-turbo/tree/20ccdf3fb3c2a33b7f66a4da0ce50b4b1c2db0c0
- Su2b: https://su2b.com
