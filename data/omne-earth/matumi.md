# omne-earth/matumi

## Resumen

`omne-earth/matumi` no es un modelo de lenguaje único, sino un paquete de artefactos compilados que carga una página web para ejecutar un agente denominado matumi. El repositorio reúne núcleos WebAssembly (motor del mundo, renderizador, modelado sólido, terreno y avatar), dos modelos pequeños cuantizados a int8 (Kokoro para síntesis de voz y Parakeet Realtime EOU 120M para reconocimiento de voz) junto con sus runtimes, y avatares en formato glTF de Microsoft Rocketbox.

El propósito declarado es permitir que un agente conversacional con avatar en 3D funcione íntegramente en el navegador, sin servidores de inferencia: el oído transcribe, el cerebro del núcleo decide y la boca sintetiza la respuesta, mientras el renderizador WebGPU/WebGL2 y los núcleos de terreno y modelado dibujan el entorno.

Es relevante por su enfoque de despliegue en cliente (WebAssembly + modelos int8 de menos de 120 M de parámetros), pero debe tratarse como un repositorio de distribución de artefactos y no como una ficha de modelo preentrenado: no publica arquitectura propia, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de artefactos: núcleos WebAssembly (Rust) y dos modelos int8 empaquetados (Kokoro para TTS y Parakeet Realtime EOU 120M para ASR) |
| Parametros totales | Kokoro: 82 M; Parakeet Realtime EOU: 120 M; el resto de componentes no son modelos neuronales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (en ambos modelos de voz y oído); no se documentan otros formatos |
| Idiomas soportados | no disponible (la model card no declara listado de idiomas; el fonemizador espeak-ng puede soportar varios, pero no se especifican) |
| Licencia | Múltiple por componente: Apache-2.0 (pesos Kokoro), GPL-3.0 (espeak-ng), licencia NVIDIA de Parakeet Realtime EOU 120M, MIT (threers, rootcause, avatares Rocketbox), GPL-3.0-or-later (sculta), licencia propia del repositorio matumi para `cores/matumi` y `cores/rocketbox` |
| Formato de pesos | WebAssembly + JavaScript glue para los núcleos; manifiestos JSON (`mouth.json`, `ear.json`) con tamaños y SHA-256; glTF para avatares; paquetes `.clips` para gestos; `SHA256SUMS` por carpeta de núcleo |
| Tamano del repositorio | 0,5 GB |
| Pipeline declarado (Hugging Face) | text-to-speech |

## Arquitectura y entrenamiento

El repositorio es una distribución de artefactos, no un modelo entrenado por `omne-earth`. Los componentes neuronales son dos: `models/mouth`, que empaqueta los pesos de Kokoro a int8 junto con su núcleo de texto, su fonemizador (espeak-ng) y su runtime; y `models/ear`, que empaqueta Parakeet Realtime EOU 120M a int8 con su núcleo de dictado y su runtime. Ambos se ejecutan en el navegador a través de esos runtimes.

El resto son núcleos WebAssembly con su glue de JavaScript: `cores/matumi` (motor del mundo, cerebro y cálculos de la página), `cores/threers` (renderizador three.js sobre WebGPU y WebGL2, escrito en Rust), `cores/sculta` (modelado sólido), `cores/rootcause` (terreno, agua, cielos y vegetación, con su kit y su playground) y `cores/rocketbox` (rostro, mirada, caminar y almacén de gestos del avatar). Los avatares son ficheros glTF de Microsoft Rocketbox y los gestos del avatar por defecto se distribuyen en un paquete `.clips`.

No se documentan datos de entrenamiento, número de tokens, composición del dataset, ni etapas de RLHF/DPO para ninguno de los modelos empaquetados en este repositorio. La integridad se garantiza mediante `SHA256SUMS` por cada carpeta de núcleo y mediante `mouth.json` y `ear.json`, que listan tamaño y SHA-256 de cada fichero. El autor recomienda fijar un commit del repositorio al cargar desde él, para que los ficheros con los que se publicó una página no cambien bajo ella.

## Capacidades

- Síntesis de voz en el navegador mediante Kokoro cuantizado a int8, con su fonemizador espeak-ng y su runtime.
- Reconocimiento de voz y dictado mediante Parakeet Realtime EOU 120M a int8, con su núcleo de dictado y su runtime.
- Renderizado 3D en el cliente sobre WebGPU y WebGL2 con three.js compilado a WebAssembly en Rust.
- Modelado sólido para los objetos creados por el agente.
- Generación de terreno y naturaleza: tierras, agua, cielos y vegetación.
- Avatar 3D con rostro, mirada y locomoción, más un almacén de gestos en formato `.clips`.
- Integración de todos los componentes se ejecuta en el navegador (WebAssembly + JavaScript), sin backend de inferencia descrito.

## Casos de uso

- Agente conversacional embebido en una página web: el paquete permite montar un asistente con voz de entrada y salida (Parakeet + Kokoro) y un avatar 3D, ejecutando toda la inferencia en el cliente y evitando enviar audio a un servidor.
- Demo interactiva de agentes en el navegador: sirve para ilustrar un agente con cuerpo, entorno y voz sin infraestructura de GPU, útil para divulgación y prototipado rápido.
- Aplicaciones educativas o de museo con asistente guiado: el modelo de voz permite preguntas habladas y respuestas sintetizadas, y el núcleo de terreno genera el escenario 3D de la visita.
- Cuaderno de notas por dictado en cliente: `models/ear` con Parakeet Realtime EOU puede transcribir voz en el navegador, con privacidad por diseño al no salir el audio del dispositivo.
- Herramientas de accesibilidad web: lectura en voz alta de contenido y diálogo por voz para personas con limitaciones motoras o visuales, aprovechando TTS y ASR locales.
- Prototipado de documentos 3D o visores CAD ligeros: el núcleo `sculta` de modelado sólido permite manipular geometrías en la página sin servidor.
- Gestión determinista de artefactos en producción: los manifiestos `SHA256SUMS`, `mouth.json` y `ear.json` permiten verificar la integridad de los ficheros cargados y fijar versiones por commit.
- Simulaciones interactivas del mundo: `cores/rootcause` genera paisajes y vegetación para juegos o simuladores educativos dentro del navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de voz (MOS), tasa de error de palabra (WER) del reconocimiento ni latencias medidas.

## Requisitos de hardware

- El repositorio completo ocupa 0,5 GB; el tamaño de descarga efectivo depende de los núcleos y modelos que cargue la página.
- Los dos modelos neuronales son pequeños (82 M y 120 M de parámetros, cuantizados a int8), por lo que su huella de memoria está en el orden de cientos de MB o menos; la model card no publica cifras exactas.
- Al ejecutarse sobre WebGPU y WebGL2 en el navegador, el requisito principal es un navegador con soporte de WebGPU; no se detallan GPU recomendadas ni mínimas.
- La VRAM exacta para inferencia no está disponible; por el tamaño de los modelos, cabe esperar que sean aptos para GPU de consumo, aunque no hay datos publicados.
- Opciones de despliegue: carga directa desde el repositorio de Hugging Face fijando un commit, mediante los runtimes incluidos en `models/mouth` y `models/ear` y los núcleos WebAssembly; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- No hay cifras de latencia ni de throughput publicados.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Por componentes, los dos modelos neuronales incluidos son Kokoro-82M (TTS, Apache-2.0) y Parakeet Realtime EOU 120M (ASR, licencia NVIDIA), que disponen de sus propias fichas y comparativas en Hugging Face; este repositorio no las reproduce ni añade métricas propias.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no hay parámetros, contexto ni capacidades de razonamiento documentadas más allá de lo que haga el núcleo `cores/matumi`, cuya licencia y funcionamiento remiten al repositorio separado del autor.
- La licencia es múltiple y heterogénea; en particular, `cores/sculta` es GPL-3.0-or-later y el fonemizador espeak-ng es GPL-3.0, lo que impone obligaciones de copyleft si se redistribuye o se integra en productos derivados. Los pesos de Kokoro son Apache-2.0 y los de Parakeet se rigen por la licencia NVIDIA, cuyos términos deben revisarse antes de uso comercial.
- No hay lista de idiomas declarada; el comportamiento multilingüe depende de espeak-ng y no está verificado para este empaquetado.
- El autor advierte de fijar un commit al cargar desde el repositorio, porque los ficheros pueden actualizarse; sin ese pinning, una página en producción puede cambiar de comportamiento.
- No se publican benchmarks ni evaluaciones de calidad de voz o de transcripción, por lo que el rendimiento real debe medirse en el caso de uso concreto.
- Al ejecutarse en el navegador, la compatibilidad real depende del soporte de WebGPU/WebGL2 del cliente y de los límites de memoria del navegador para WebAssembly; no se documentan requisitos mínimos de versiones.
- El repositorio no incluye documentación de sesgos ni de riesgos de alucinación porque el componente de decisión reside fuera de esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omne-earth/matumi
- README con la tabla de licencias: https://huggingface.co/omne-earth/matumi/blob/main/README.md
- Renderizador threers: https://github.com/eugenehp/threers
- Núcleo de modelado sólido sculta: https://github.com/wrong-nebula/sculta
- Núcleo de terreno y naturaleza rootcause: https://github.com/wrong-nebula/rootcause
- Pesos de Kokoro: https://huggingface.co/hexgrad/Kokoro-82M
- Fonemizador espeak-ng: https://github.com/espeak-ng/espeak-ng
- Avatares Microsoft Rocketbox: https://github.com/microsoft/Microsoft-Rocketbox
- Repositorio del proyecto matumi: no disponible (se cita y se vincula en la model card sin URL explícita)
- Model card de Parakeet Realtime EOU 120M: no disponible (la model card remite a ella sin URL explícita)
- Paper, blog o demo adicionales: no disponible
