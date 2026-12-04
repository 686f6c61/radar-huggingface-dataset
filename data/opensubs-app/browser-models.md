# opensubs-app/browser-models

## Resumen

OpenSubs browser models es un repositorio agregador publicado por el usuario opensubs-app que reúne copias byte a byte de los ficheros de modelos Whisper en formato ONNX que la aplicación OpenSubs descarga para ejecutar reconocimiento de voz (speech recognition) directamente en el navegador del usuario. No se trata de un modelo entrenado por el autor, sino de un espejo de artefactos de terceros (onnx-community) empaquetados para su uso con transformers.js. El repositorio incluye tres variantes de Whisper: whisper-tiny.en, whisper-base y whisper-small, cada una con sus 15 ficheros correspondientes y su licencia original.

La relevancia de este repositorio es práctica: permite a la aplicación OpenSubs servir los pesos desde un único origen con rutas estables y verificación de integridad mediante SHA-256 (recogida en sources.json), lo que simplifica el despliegue de transcripción en el cliente sin depender de múltiples repositorios. El tamaño total del repositorio es de 1,8 GB, aunque cada modelo se descarga de forma independiente según el que cargue la aplicación.

Al ser un repositorio de distribución y no un modelo original, no hay información sobre arquitectura propia, datos de entrenamiento ni benchmarks publicados por el autor. Los detalles técnicos de cada modelo corresponden a las implementaciones originales de Whisper de OpenAI, exportadas a ONNX por onnx-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para reconocimiento de voz), exportado a ONNX |
| Parametros totales | no disponible (depende de la variante: tiny, base, small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ficheros son exportaciones ONNX; la model card no detalla cuantizaciones) |
| Idiomas soportados | no disponible en la model card; whisper-tiny.en es solo ingles por su sufijo .en |
| Licencia | other (various); cada modelo conserva su licencia original: apache-2.0 para whisper-tiny.en, whisper-base y whisper-small |
| Formato de pesos | ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: distribuye exportaciones ONNX de los modelos Whisper de OpenAI, un transformer encoder-decoder diseñado para transcripción de audio. Las tres variantes incluidas corresponden a los tamanos tiny, base y small de la familia Whisper, con 15 ficheros por modelo (pesos, tokenizador, configuración y artefactos auxiliares). La exportación a ONNX la realiza onnx-community a partir de los pesos originales, en revisiones concretas que la model card documenta (por ejemplo, 794207fec2 para whisper-tiny.en, 27a07b4b52 para whisper-base y 36050c46d7 para whisper-small).

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esos datos pertenecen a las fichas originales de Whisper y no se reproducen aquí. La innovación técnica relevante es el empaquetado para ejecución en navegador mediante transformers.js y ONNX Runtime Web, junto con la verificación de integridad por SHA-256 de cada fichero y la conservación de rutas `<owner>/<repo>/<file>` para que la aplicación resuelva los artefactos de forma determinista.

## Capacidades

- Reconocimiento automático de voz (ASR) en el navegador mediante transformers.js y ONNX.
- Transcripción de audio a texto con las variantes tiny, base y small de Whisper.
- whisper-tiny.en está especializado en inglés; whisper-base y whisper-small son multilingües según la familia Whisper original (no confirmado en la model card).
- Ejecución local en el dispositivo del usuario, sin enviar audio a un servidor.
- Verificación de integridad de los ficheros descargados mediante SHA-256.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado en tiempo real en el navegador: la aplicación carga whisper-tiny.en o whisper-base y transcribe el audio del usuario localmente, evitando subir grabaciones a un servidor.
- Transcripción de reuniones o notas de voz en herramientas web: whisper-small ofrece mayor precisión a costa de 1,2 GB de descarga, adecuado para sesiones de trabajo con conexión estable.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos automáticos en reproductores web usando los modelos empaquetados.
- Aplicaciones de dictado en páginas web: integración de un campo de texto que convierte voz en texto con whisper-tiny.en para inglés.
- Prototipado de ASR sin backend: desarrolladores que quieran probar Whisper en el cliente pueden apuntar transformers.js a este repositorio y cargar los ficheros directamente.
- Distribución reproducible de dependencias: equipos que necesiten fijar versiones exactas de los modelos ONNX y verificar su integridad con sources.json antes de desplegar.
- Educación e investigación: uso de los modelos en entornos sin GPU ni infraestructura de servidor, aprovechando la ejecución en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; la ejecución es en el navegador mediante WebGPU o WebAssembly, con consumo de memoria del dispositivo variable según la variante.
- GPU recomendadas: no disponible; el rendimiento depende del soporte de WebGPU del navegador y del hardware del usuario.
- Cabe en GPU de consumo: sí, en la medida en que la inferencia se realiza en el cliente; whisper-tiny.en (196,1 MB) y whisper-base (371,8 MB) son los más ligeros, mientras que whisper-small (1.221,1 MB) exige más memoria y ancho de banda de descarga.
- Opciones de despliegue: transformers.js con ONNX Runtime Web; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX y el destino es el navegador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSubs browser models (whisper-tiny.en) | no disponible | no disponible | ONNX | apache-2.0 | Hugging Face, 196,1 MB |
| OpenSubs browser models (whisper-base) | no disponible | no disponible | ONNX | apache-2.0 | Hugging Face, 371,8 MB |
| OpenSubs browser models (whisper-small) | no disponible | no disponible | ONNX | apache-2.0 | Hugging Face, 1.221,1 MB |
| onnx-community/whisper-* (origen) | no disponible | no disponible | ONNX | apache-2.0 | Hugging Face, repositorios originales |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo original: es una copia de artefactos de terceros; cualquier problema de calidad o sesgo proviene de los modelos Whisper de OpenAI.
- whisper-tiny.en solo transcribe inglés; las variantes base y small heredan el comportamiento multilingüe de Whisper, pero la model card no lo confirma explícitamente.
- Riesgo de alucinación inherente a los modelos ASR, especialmente con audio ruidoso o silencios largos.
- La licencia del repositorio es "other" (various); cada modelo conserva su licencia apache-2.0, pero es responsabilidad del usuario revisar el fichero LICENSE.md y las licencias de cada carpeta.
- El uso comercial está permitido por apache-2.0 en los tres modelos, aunque conviene verificar las condiciones de la aplicación OpenSubs y de los artefactos auxiliares.
- La ejecución en navegador depende de WebGPU o WebAssembly; el rendimiento y la compatibilidad varían según el navegador y el dispositivo.
- No se documentan sesgos específicos ni limitaciones de contexto en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/opensubs-app/browser-models
- Modelo origen whisper-tiny.en: https://huggingface.co/onnx-community/whisper-tiny.en
- Modelo origen whisper-base: https://huggingface.co/onnx-community/whisper-base
- Modelo origen whisper-small: https://huggingface.co/onnx-community/whisper-small
- Repositorio original de Whisper en OpenAI: https://github.com/openai/whisper
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
