# RabiatS/soprano-1.1-web

## Resumen

Soprano 1.1 web es una réplica optimizada para navegador de los ficheros ONNX del modelo de síntesis de voz (text-to-speech) Soprano 1.1 80M, desarrollado originalmente por Eugene Kwek. El repositorio, publicado por el usuario RabiatS bajo la organización personal, contiene únicamente un subconjunto recortado de los ficheros que carga la demo web de rabiatsadiq.com/lab, con el objetivo de que esa página tenga una fuente estable e inmutable de los pesos cuantizados.

El modelo subyacente es un TTS compacto de 80 millones de parámetros, exportado a ONNX y preparado para ejecutarse mediante transformers.js directamente en el navegador del usuario (inferencia local, sin servidor). El repo ocupa aproximadamente 0,2 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base, lo que permite uso comercial y redistribución.

Es relevante porque ejemplifica el patrón de despliegue de TTS en cliente: modelos pequeños cuantizados a ONNX que se ejecutan con WebAssembly/WebGPU dentro de la página, eliminando la necesidad de infraestructura de inferencia y reduciendo la latencia de red a cero. Sirve como referencia práctica para desarrolladores que quieran replicar una demo de voz en el navegador o integrar TTS local en aplicaciones web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de sintesis de voz, pesos exportados a ONNX; el modelo base es Soprano 1.1 80M) |
| Parametros totales | 80M (segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (version `quantized` del modelo base; detalles de bits no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (para transformers.js) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo Soprano 1.1 80M: no se indica si es un transformer, un modelo tipo VITS, un flow-matching o una arquitectura híbrida. Solo se conoce que el modelo original fue desarrollado por Eugene Kwek y publicado en el repositorio de GitHub ekwek1/soprano, y que los pesos aquí presentes son una exportación a ONNX del modelo base, cuantizados y recortados a los ficheros requeridos por la demo de navegador.

Tampoco se proporcionan datos sobre el conjunto de entrenamiento (número de tokens, horas de audio, composición del dataset) ni sobre si se aplicó RLHF, DPO u otra fase de alineamiento. La información disponible se limita a la procedencia de los ficheros: copia del repositorio KevinAHM/soprano-1.1-onnx en el commit `ad2dfcc6948048555906085b7efd159c169dbded`.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante el pipeline `text-to-speech`.
- Ejecución local en el navegador a través de transformers.js sobre ONNX, sin servidor de inferencia.
- Compatible con cuantización ONNX para reducir el tamaño y el coste de cómputo en cliente.
- Soporte de WebGPU/WebAssembly (implícito en transformers.js, aunque no se detalla en la model card).
- Capacidad de control de voz (clonación, reproductores, marcas de hablante): no disponible.
- Multilingüismo: no disponible.
- Tool calling, agentes o razonamiento: no aplicable (modelo de voz, no de lenguaje general).

## Casos de uso

- Demos de TTS en páginas web estáticas: el modelo se carga directamente en el navegador mediante transformers.js y permite reproducir texto a voz sin backend ni API de terceros, lo que reduce costes y mantiene los datos del usuario en el cliente.
- Aplicaciones de accesibilidad: lectura en voz alta de contenido seleccionado por el usuario (artículos, formularios, mensajes) sin depender de servicios externos ni de límites de cuota.
- Integración en documentación técnica: narrar tutoriales o guías de forma dinámica en el navegador, delegando el cómputo al dispositivo.
- Prototipado de interfaces conversacionales: usar el modelo para generar respuestas habladas en pruebas de UX sin infraestructura adicional.
- Herramientas educativas: reproducir texto de ejercicios o explicaciones con la voz del modelo en entornos escolares sin acceso a APIs externas.
- Sistemas offline o con restricción de red: aplicaciones donde la privacidad impide enviar texto a servidores (sintetizadores de voz para dispositivos personales, lectores de transcripciones).
- Evaluación y benchmarking de modelos TTS en el navegador: comparar el modelo con otros de la misma categoría sin desplegar infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo tiene 80M parámetros en el modelo base y el repo ocupa ~0,2 GB, por lo que se ejecuta en CPU en tiempos razonables y con consumo moderado de memoria (estimo <1 GB de RAM para los ficheros ONNX cuantizados; no confirmado en la model card).
- GPU recomendadas: no aplica estrictamente; al ser inferencia en navegador, el hardware objetivo es el cliente final. Puede beneficiarse de WebGPU en portátiles modernos con GPU integrada o RTX 30/40, y de Apple Silicon (M1/M2/M3) mediante WebGPU en Safari/Chrome.
- Cabe en cualquier GPU de consumidor actual, aunque también funciona solo con CPU.
- Opciones de despliegue: transformers.js (navegador), también podría ejecutarse en Node.js con ONNX Runtime; no es un modelo pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM.
- Latencia y throughput: no disponibles; dependen del dispositivo cliente y del navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soprano 1.1 web (este repo) | 80M (base) | no disponible | no publicado | Apache 2.0 | ONNX, transformers.js |
| Soprano 1.1 80M (original, ekwek) | 80M | no disponible | no publicado | Apache 2.0 | Hugging Face / GitHub |
| Soprano 1.1 ONNX (KevinAHM) | 80M | no disponible | no publicado | Apache 2.0 | Hugging Face, ONNX |
| Otros TTS ligeros (Piper, Kokoro, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Repositorio de copia personal: creado y mantenido por RabiatS con 0 descargas y 0 likes, no procede de una organización oficial. La fuente autoritativa del modelo es ekwek/Soprano-1.1-80M y KevinAHM/soprano-1.1-onnx.
- No se documenta en la model card la arquitectura interna, la composición del dataset de entrenamiento ni el idioma de entrenamiento, lo que dificulta evaluar la calidad y cobertura lingüística del modelo.
- Riesgo de sesgos y de alucinaciones en la voz generada (articulación incorrecta de nombres propios, números o extranjerismos) no mitigado ni documentado.
- Licencia Apache 2.0: permisiva y compatible con uso comercial, pero sin garantías explícitas de calidad ni soporte del autor original.
- El commit de origen (`ad2dfcc6948048555906085b7efd159c169dbded`) está fijado: si el repositorio base se actualiza, estos pesos quedan desactualizados.
- No es un modelo de lenguaje: no debe usarse para razonamiento, tool calling ni generación de texto; cualquier uso cruzado queda fuera de sus especificaciones.
- La inferencia en navegador implica dependencia directa del rendimiento del dispositivo cliente; no hay garantías de latencia en dispositivos antiguos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RabiatS/soprano-1.1-web
- Modelo base: https://huggingface.co/ekwek/Soprano-1.1-80M
- Repositorio ONNX de origen: https://huggingface.co/KevinAHM/soprano-1.1-onnx
- Código original: https://github.com/ekwek1/soprano
- Demo en navegador: https://www.rabiatsadiq.com/lab/soprano/
