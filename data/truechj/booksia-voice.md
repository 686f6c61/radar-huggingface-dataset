# truechj/booksia-voice

## Resumen

booksia-voice es un repositorio de distribución de pesos y estilos de voz para la aplicación de lectura BOOKSIA, que los descarga cuando el usuario pulsa la opción de instalación de voces. No es un modelo entrenado por el autor del repositorio: contiene copias sin modificar de los seis archivos ONNX del modelo Supertonic 3 y de cuatro estilos de voz predefinidos (F1, F5, M1 y M5), tomados de la revisión `724fb5abbf5502583fb520898d45929e62f02c0b` del repositorio original de Supertone.

El modelo subyacente, Supertonic 3, es un sistema de síntesis de voz (text-to-speech) desarrollado por Supertone Inc. y liberado bajo licencia BigScience Open RAIL-M. Está orientado a la lectura en voz alta de texto en coreano, que es el único idioma declarado en la model card, y se distribuye en formato ONNX para inferencia local sin dependencia de frameworks de deep learning pesados.

Su relevancia práctica es acotada: sirve como espejo de distribución para una app concreta y como ejemplo de empaquetado de un TTS ONNX con estilos de voz en JSON. Para cualquier uso distinto de la integración en BOOKSIA, la referencia canónica es el repositorio original de Supertonic 3, que incluye la model card completa, la documentación y el resto de voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS empaquetado en ONNX; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen archivos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | BigScience Open RAIL-M (openrail) |
| Formato de pesos | ONNX (seis archivos en `onnx/`) más estilos de voz en JSON (`voice_styles/`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de Supertonic 3: la model card de este repositorio es únicamente una nota de redistribución y remite al repositorio original para la documentación técnica. Lo que sí se puede afirmar es que el artefacto desplegable es un conjunto de seis archivos ONNX, lo que implica un grafo de inferencia exportado y ejecutable con ONNX Runtime, y que la identidad de voz se separa del modelo en forma de estilos almacenados en JSON (`F1.json`, `F5.json`, `M1.json`, `M5.json`), un esquema típico de TTS condicionado por un embedding de hablante.

No se dispone de datos sobre volumen de entrenamiento, composición del corpus, idiomas de entrenamiento más allá del coreano declarado, ni sobre etapas de ajuste (RLHF, DPO u otras). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Cualquier afirmación al respecto requeriría consultar la documentación de Supertone, que no forma parte de la información proporcionada.

## Capacidades

- Síntesis de voz a partir de texto (pipeline `text-to-speech`) en coreano.
- Cuatro voces predefinidas incluidas: dos femeninas (F1, F5) y dos masculinas (M1, M5), seleccionables mediante archivos de estilo JSON.
- Inferencia local mediante ONNX Runtime, sin necesidad de servicios en la nube.
- Integración pensada para descarga bajo demanda desde una aplicación cliente (flujo de instalación de voces de BOOKSIA).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento explícito; son capacidades ajenas al propósito de un modelo TTS.
- No se documenta clonación de voz, control de prosodia por marcas ni SSML.

## Casos de uso

- Lectura en voz alta dentro de la app BOOKSIA: el caso de uso original; la aplicación descarga los archivos ONNX y los estilos de voz y sintetiza el texto del libro en coreano con una de las cuatro voces.
- Audiolibros y contenido editorial en coreano: el modelo permite convertir capítulos de texto en audio con voces consistentes, eligiendo el estilo F o M según el narrador deseado.
- Accesibilidad para usuarios con discapacidad visual: integración en aplicaciones de lectura que necesitan TTS local en coreano sin enviar el texto a un servicio externo.
- Aplicaciones sin conectividad: al ejecutarse sobre ONNX Runtime, el modelo puede empaquetarse en clientes de escritorio o móvil que sinteticen voz sin red.
- Prototipado de interfaces de voz en coreano: usar los cuatro estilos como base para probar flujos de lectura, avisos o narración antes de invertir en un TTS comercial.
- Distribución interna de recursos de voz: el patrón de este repositorio (pesos ONNX más estilos JSON versionados) sirve para servir actualizaciones de voces a una flota de clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no publica el tamaño de los tensores ni los requisitos de memoria. El repositorio completo ocupa 0,4 GB, lo que da una cota superior aproximada del espacio en disco necesario para pesos y voces.
- GPU recomendadas: no disponibles. Al ser un modelo ONNX, puede ejecutarse en CPU mediante ONNX Runtime; el rendimiento en GPU no está documentado.
- Viabilidad en GPU de consumo: no confirmada por el autor; el tamaño del repositorio sugiere que el modelo es ligero, pero no se aportan cifras de memoria en inferencia.
- Opciones de despliegue: ONNX Runtime con la librería `supertonic` (declarada como librería del repositorio); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas de Supertonic 3 en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable con otros sistemas TTS. Como referencia cualitativa de la categoría:

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| booksia-voice (Supertonic 3) | TTS | coreano | ONNX + JSON | OpenRAIL-M | Hugging Face |
| Alternativas TTS open source (p. ej. Piper, Coqui XTTS) | TTS | múltiples | ONNX / varios | variable | Hugging Face / GitHub |

Los datos de las alternativas no forman parte de la información proporcionada y no se aportan cifras comparativas.

## Limitaciones y advertencias

- El repositorio no es un modelo original: son copias sin modificar de Supertonic 3, por lo que cualquier corrección, actualización o soporte debe buscarse en el repositorio de Supertone.
- Idioma limitado al coreano según la model card; no se garantiza un comportamiento correcto con texto en otros idiomas.
- Licencia OpenRAIL-M: incluye restricciones de uso (cláusulas de uso responsable) que deben revisarse en el archivo `LICENSE` antes de cualquier despliegue comercial; no es una licencia permisiva sin condiciones.
- Solo se incluyen cuatro de las voces predefinidas; el resto debe obtenerse del repositorio original.
- No se documentan sesgos, tasa de alucinación ni métricas de calidad de síntesis; en TTS el riesgo relevante es la pronunciación incorrecta y la prosodia inadecuada, que no están evaluadas en la información disponible.
- Sin datos de latencia, memoria ni rendimiento, no es posible garantizar requisitos de producción en tiempo real.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica que no ha pasado por validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/truechj/booksia-voice
- Repositorio original del modelo: https://huggingface.co/Supertone/supertonic-3
- Revisión de referencia citada: `724fb5abbf5502583fb520898d45929e62f02c0b`
