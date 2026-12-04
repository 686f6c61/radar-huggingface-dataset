# ryusei-46/pocket-tts-onnx-int8

## Resumen
Pocket TTS ONNX int8 es una distribucion del modelo de sintesis de voz Pocket TTS desarrollado por Kyutai, exportado a formato ONNX y cuantizado a int8 por KevinAHM, y reempaquetado por ryusei-46 para servir como fuente de descarga fija de una herramienta de lectura en navegador. El repositorio contiene exclusivamente los pesos int8, los metadatos de bundle y los tokenizadores de cuatro idiomas: aleman, espanol, portugues e italiano. No incluye los pesos fp32, ni las variantes en ingles y frances, ni el codificador de clonacion de voz mimi_encoder.

El modelo resuelve el problema de ejecutar sintesis de voz multilingue directamente en el navegador mediante onnxruntime-web, sin depender de infraestructura de servidor. Su relevancia radica en que permite desplegar TTS en el cliente con un peso total de repositorio de aproximadamente 0,5 GB para los cuatro idiomas combinados, lo que facilita aplicaciones web de lectura en voz alta con requisitos de privacidad y latencia bajos.

La ficha describe un artefacto de inferencia, no un modelo entrenado desde cero: la autoria intelectual del modelo subyacente corresponde a Kyutai, la exportacion a ONNX a KevinAHM y este repositorio es una copia byte a byte sin modificaciones. La licencia es CC BY 4.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en flow matching con decoder Mimi (componentes flow_lm_main, flow_lm_flow, mimi_decoder y text_conditioner) |
| Parametros totales | no disponible (el repositorio solo distribuye pesos int8; el tamano agregado de los ficheros ONNX por idioma es de aproximadamente 125 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unica variante incluida) |
| Idiomas soportados | aleman, espanol, portugues, italiano |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (int8), tokenizador SentencePiece (tokenizer.model) y metadatos bundle.json |

## Arquitectura y entrenamiento
El modelo subyacente, Pocket TTS de Kyutai, es un sistema de sintesis de voz que combina un modelo de lenguaje de flujo (flow_lm_main y flow_lm_flow) con un decoder neuronal Mimi para generar audio, y un modulo text_conditioner que transforma el texto en representaciones condicionantes. La exportacion a ONNX separa estos componentes en ficheros independientes por idioma, lo que permite cargarlos de forma modular en onnxruntime y onnxruntime-web. La cuantizacion a int8 reduce el peso de cada componente: flow_lm_main ocupa unos 76,3 MB, mimi_decoder unos 22,7 MB, text_conditioner unos 16,4 MB y flow_lm_flow unos 10,0 MB por idioma.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion practica del artefacto es la exportacion a ONNX con cuantizacion int8 y la separacion por idioma, que habilita inferencia en el navegador con descargas parciales y un peso contenido por lengua.

## Capacidades
- Sintesis de voz (text-to-speech) en aleman, espanol, portugues e italiano.
- Generacion de audio a partir de texto mediante los componentes flow_lm y mimi_decoder.
- Ejecucion en navegador mediante onnxruntime-web, sin backend de servidor.
- Carga modular por idioma: solo se descargan los ficheros del idioma necesario.
- No incluye clonacion de voz: el codificador mimi_encoder no esta presente en el repositorio.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidades multilingues limitadas a los cuatro idiomas incluidos; no hay version en ingles ni frances en este repositorio.

## Casos de uso
- Lectura en voz alta en aplicaciones web: el modelo se carga con onnxruntime-web y genera audio en el cliente, lo que evita enviar texto a un servidor y reduce la latencia percibida en textos de longitud moderada.
- Accesibilidad para personas con discapacidad visual: integrado en un navegador, permite convertir contenido web en audio en espanol, aleman, portugues o italiano sin instalar software adicional.
- Herramientas de aprendizaje de idiomas: la disponibilidad de cuatro lenguas con pesos separados permite seleccionar el idioma del alumno y generar pronunciaciones bajo demanda en el navegador.
- Asistentes de lectura de documentos: dado el peso contenido por idioma (unos 125 MB en int8), es viable cargar el modelo en dispositivos con recursos limitados para leer articulos o informes.
- Prototipado rapido de interfaces de voz: al ejecutarse en onnxruntime-web, se puede integrar en demos y pruebas de concepto sin aprovisionar GPU ni servicios de inferencia.
- Generacion de audio para contenido editorial multilingue: permite producir locuciones en cuatro idiomas desde un mismo pipeline, manteniendo la licencia CC BY 4.0 para su redistribucion con atribucion.
- Aplicaciones con requisitos de privacidad: al no requerir envio de texto a la nube, encaja en entornos donde el contenido no puede salir del dispositivo del usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; el peso int8 por idioma es de aproximadamente 125 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el modelo esta orientado a ejecucion en CPU y navegador mediante onnxruntime-web.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el reducido tamano de los pesos int8, aunque no se aportan mediciones oficiales.
- Opciones de despliegue: onnxruntime (Python/C++), onnxruntime-web (navegador) y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ryusei-46/pocket-tts-onnx-int8 | no disponible (pesos int8 de ~125 MB por idioma) | no disponible | de, es, pt, it | CC BY 4.0 | ONNX int8 |
| kyutai/pocket-tts (original) | no disponible | no disponible | no disponible en la informacion | CC BY 4.0 | no disponible |
| KevinAHM/pocket-tts-onnx (exportacion) | no disponible | no disponible | incluye mas idiomas y variantes fp32 | CC BY 4.0 | ONNX (fp32 e int8) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias
- El repositorio no incluye mimi_encoder, por lo que no es posible la clonacion de voz con estos ficheros.
- Solo contiene cuatro idiomas (aleman, espanol, portugues e italiano); no hay pesos en ingles ni frances.
- No incluye pesos fp32, lo que impide evaluar la calidad en precision completa desde este repositorio.
- El uso del modelo debe respetar las restricciones de Kyutai: prohibida la suplantacion o clonacion de voz sin consentimiento explicito y legal, la desinformacion, el fraude y la generacion de contenido ilegal, difamatorio o que invada la privacidad.
- Licencia CC BY 4.0: permite uso comercial con atribucion a Kyutai y a KevinAHM; no se han realizado modificaciones sobre los ficheros originales.
- Al ser una copia byte a byte sin cambios, cualquier limitacion del modelo original (sesgos, alucinaciones en la pronunciacion, calidad variable segun el texto) se hereda sin correccion.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones de contexto del modelo original en la informacion proporcionada.
- Para produccion, conviene verificar la integridad de los ficheros mediante los hashes sha256 publicados en la model card.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ryusei-46/pocket-tts-onnx-int8
- Modelo original de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Exportacion a ONNX de KevinAHM: https://huggingface.co/KevinAHM/pocket-tts-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Herramienta de lectura en voz alta del autor: https://media.tools.ryusei.io/audio/text-to-speech
