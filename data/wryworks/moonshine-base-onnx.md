# wryworks/moonshine-base-ONNX

## Resumen

Moonshine Base (8-bit ONNX) es una réplica del modelo de reconocimiento automático del habla (ASR) Moonshine Base de Moonshine AI (Useful Sensors, Inc.), convertido a formato ONNX y cuantizado a 8 bits por la comunidad onnx-community. El repositorio wryworks/moonshine-base-ONNX publica esa conversión sin modificaciones, con licencia MIT, un tamaño de 0,1 GB y la etiqueta de pipeline automatic-speech-recognition.

El modelo resuelve el problema de la transcripción de voz a texto en entornos donde el coste de cómputo y el tamaño del artefacto importan: la variante ONNX de 8 bits permite ejecutar inferencia en CPU, navegador (con ONNX Runtime Web) o dispositivos de borde sin necesidad de GPU dedicada, y con un peso en disco mínimo en comparación con los pesos originales.

Su relevancia ahora es de tipo práctico: a diferencia de otros repositorios de la familia, este es una copia literal (0 descargas y 0 likes en el momento del registro), por lo que su valor está en ofrecer un artefacto ONNX int8 listo para despliegue y no en aportar mejoras técnicas propias. La información pública disponible no detalla parámetros, contexto ni idiomas soportados más allá de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: moonshine-ai/moonshine-base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ONNX int8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantizado a 8 bits) |

## Arquitectura y entrenamiento

La información proporcionada no incluye detalles sobre la arquitectura interna del modelo base Moonshine Base, ni sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Lo único documentado es el pipeline declarado (automatic-speech-recognition) y que el artefacto publicado es una conversión a ONNX con cuantización de 8 bits realizada por onnx-community.

Tampoco se documentan innovaciones técnicas específicas de esta variante: se trata de una copia sin modificar ("an unmodified copy") del modelo convertido por onnx-community, por lo que cualquier detalle arquitectónico debe consultarse en el repositorio del modelo base.

## Capacidades

- Reconocimiento automático del habla (speech-to-text): transcripción de audio a texto.
- Ejecución en formato ONNX: compatible con runtime de ONNX (CPU, GPU o aceleradores habilitados por el proveedor de ejecución).
- Modelo cuantizado a 8 bits: reduce el tamaño y el coste computacional de la inferencia.
- No disponible en la información proporcionada: soporte de tool calling, capacidades de agente, razonamiento multi-paso, visión, audio de salida ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información del repositorio (el campo de idiomas figura como no disponible).
- No se documentan capacidades especiales (streaming, diarización, timestamps) en el material disponible.

## Casos de uso

- Transcripción en el navegador: el modelo ONNX int8 puede ejecutarse con ONNX Runtime Web para convertir voz a texto localmente, sin enviar audio a servidores, lo que es adecuado para aplicaciones de dictado o subtitulado en el cliente.
- Dictado y accesibilidad en escritorio: integración en aplicaciones de escritorio con ONNX Runtime en CPU para capturar voz y generar texto, aprovechando el tamaño reducido (0,1 GB) del artefacto.
- Despliegue en dispositivos de borde: el formato int8 y el peso del repo facilitan la ejecución en Raspberry Pi o dispositivos embebidos con recursos limitados, siempre que exista un runtime ONNX compatible.
- Prototipado de pipelines ASR: punto de partida rápido para probar un modelo ASR en Python con ONNX Runtime antes de evaluar la versión original o el modelo base.
- Transcripción por lotes en CPU: procesar grabaciones pregrabadas en servidores sin GPU usando inferencia cuantizada, útil en escenarios de bajo presupuesto de cómputo.
- Integración en aplicaciones móviles multiplataforma: al ser ONNX un formato portable, puede incrustarse en apps que usen runtimes ONNX para Android o iOS y ofrecer reconocimiento de voz offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma exacta; con 0,1 GB de tamaño de repositorio en formato ONNX int8, el requisito de memoria es muy reducido (del orden de cientos de MB incluyendo el runtime), pero el dato no está documentado.
- GPU recomendadas: no disponibles; el formato ONNX permite ejecución tanto en CPU como en GPU mediante los proveedores de ejecución de ONNX Runtime.
- Compatibilidad con GPU de consumo: alta probabilidad de que quepa en cualquier GPU de consumo o incluso en CPU, dado el tamaño reducido del artefacto, aunque no se documentan requisitos concretos.
- Opciones de despliegue: ONNX Runtime (Python, C++, web, móvil). No hay indicios de que este repositorio incluya binarios para llama.cpp, vLLM, Ollama o TGI, que son ecosistemas orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| wryworks/moonshine-base-ONNX | ONNX | 8 bits | MIT | Repositorio HF (0 descargas, 0 likes en el registro) |
| moonshine-ai/moonshine-base | pesos originales del modelo base | no disponible | no disponible en la información | Repositorio HF del autor original |
| onnx-community/moonshine-base-ONNX | ONNX | 8 bits | no disponible en la información | Repositorio HF de la comunidad onnx-community |

Este repositorio es una copia sin modificar de la conversión de onnx-community, de modo que su rendimiento y sus licencias asociadas dependen de los dos repositorios anteriores. La información disponible no permite comparar con otras alternativas ASR (como Whisper) por ausencia de datos de benchmarks y especificaciones.

## Limitaciones y advertencias

- Alucinación y errores de transcripción: como cualquier modelo ASR, puede producir transcripciones incorrectas, especialmente en audio ruidoso, con acentos o en idiomas distintos de los de entrenamiento; no se documentan tasas de error.
- Idiomas soportados: el repositorio no declara idiomas, por lo que no puede asumirse cobertura multilingüe.
- Licencia: MIT en el repositorio (copyright de Useful Sensors, Inc., dba Moonshine AI, 2025), permisiva para uso comercial, pero la licencia de la conversión original de onnx-community no figura en la información disponible.
- Advertencia de uso: se trata de una réplica publicada sin cambios por un tercero (wryworks), no del repositorio oficial; para producción es preferible revisar el repositorio de onnx-community y el del modelo base.
- Sin benchmarks ni documentación de arquitectura: no hay datos para estimar calidad, latencia o comportamiento en casos límite.
- Sin garantía de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el registro del 2026-12-28, lo que sugiere poca difusión.
- No se documentan restricciones adicionales de uso ni soporte de streaming en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wryworks/moonshine-base-ONNX
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-base
- Conversión original ONNX: https://huggingface.co/onnx-community/moonshine-base-ONNX
- No se encontraron otros enlaces (papers, blogs, demos) en la información proporcionada.
