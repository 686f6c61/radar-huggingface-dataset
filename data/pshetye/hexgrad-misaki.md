# pshetye/hexgrad-misaki

## Resumen

`pshetye/hexgrad-misaki` no es un modelo de lenguaje, sino un espejo (mirror) de ficheros de datos del proyecto Misaki, publicado por el usuario pshetye bajo la etiqueta `tinybench-mirror`. Contiene una copia sin modificar de los ficheros del repositorio original `hexgrad/misaki` en la revisión `fba1236595f2d2bf21d414ba6e57d25256afada3`, alojados aquí para que la herramienta TinyBench.Tools pueda descargarlos de forma fiable y verificar su integridad mediante SHA-256.

Los ficheros incluidos son cuatro diccionarios JSON de datos (`us_gold.json`, `us_silver.json`, `gb_gold.json`, `gb_silver.json`) que suman aproximadamente 12,6 MB y que forman parte del lexicón de Misaki, el motor de conversión de grafemas a fonemas (G2P) para inglés usado en el ecosistema de síntesis de voz de Kokoro y otros proyectos relacionados. El repositorio incluye además un tag `onnx`, lo que sugiere que el paquete original puede distribuir modelos en formato ONNX, aunque la copia aquí alojada solo contiene los ficheros de datos listados.

Es relevante únicamente como artefacto de infraestructura reproducible: no tiene pesos de red neuronal, no se puede ejecutar como modelo generativo y no dispone de pipeline, idiomas declarados ni tarjeta de modelo convencional. Cualquier evaluación de capacidades lingüísticas o de razonamiento debe hacerse sobre el proyecto original, no sobre este espejo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un paquete de datos JSON del proyecto Misaki) |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica; el tag `onnx` sugiere artefactos ONNX en el proyecto original) |
| Idiomas soportados | no disponible (los ficheros `us_*` y `gb_*` corresponden a inglés estadounidense y británico, aunque la model card no lo declara formalmente) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (no hay pesos; cuatro ficheros de datos de ~2,8-3,7 MB cada uno) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no contiene un modelo entrenado, sino una copia byte a byte de ficheros de datos del proyecto Misaki. Los cuatro JSON (`us_gold.json` 3.000.469 bytes, `us_silver.json` 3.099.517 bytes, `gb_gold.json` 2.838.552 bytes, `gb_silver.json` 3.663.898 bytes) son lexicones o tablas de mapeo grafema-fonema organizadas por variante dialectal (US y GB) y por nivel de calidad (gold y silver). El proyecto original Misaki es un motor G2P para inglés que se apoya en estos datos para producir transcripciones fonémicas.

No hay información sobre proceso de entrenamiento, número de tokens, composición del dataset, RLHF ni DPO, porque no existe un modelo entrenado en este repositorio. La única garantía técnica documentada es la verificación de integridad: la model card indica que TinyBench comprueba cada fichero con SHA-256 antes de usarlo, y proporciona los hashes de los cuatro ficheros.

## Capacidades

- No es un modelo generativo: no produce texto, código, matemáticas ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas; los datos son de inglés (US/GB).
- No tiene modo thinking, visión ni audio.
- Su función es servir como fuente de datos reproducible para el motor G2P Misaki y para la herramienta TinyBench.Tools.
- El tag `onnx` indica que el proyecto original puede distribuir artefactos ONNX, pero esta copia no los incluye.

## Casos de uso

- Verificación de integridad en pipelines de CI: descargar los cuatro JSON y comprobar sus hashes SHA-256 contra los publicados en la model card para garantizar que los datos de G2P no han sido alterados.
- Reproducibilidad de experimentos TTS: fijar la revisión `fba1236595f2d2bf21d414ba6e57d25256afada3` como fuente de lexicón para que una evaluación de síntesis de voz sea repetible en el tiempo.
- Espejo de respaldo ante caídas del repositorio original: usar esta copia como fallback cuando GitHub no esté accesible en un entorno de producción de TTS.
- Auditoría de licencias: consultar la carpeta `original/` para revisar la licencia Apache-2.0, el aviso y el README del proyecto Misaki antes de redistribuir.
- Construcción de un motor G2P para inglés: alimentar una implementación de Misaki con los ficheros `us_gold.json` y `gb_gold.json` para obtener transcripciones fonémicas de mayor calidad y con los `*_silver.json` como complemento.
- Docencia o experimentación con lexicones fonémicos: analizar la estructura de los JSON para estudiar mapeos grafema-fonema del inglés estadounidense y británico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al no tratarse de un modelo neuronal, no procede evaluar MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos de red neuronal que cargar en GPU.
- GPU recomendadas: no aplica; el procesamiento es de ficheros JSON en CPU.
- Cabe en cualquier consumer GPU y en cualquier CPU: el conjunto total de datos ronda los 12,6 MB.
- Opciones de despliegue: descarga directa desde Hugging Face, `huggingface_hub` (Python) o cualquier cliente HTTP; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la implementación de Misaki que consuma los ficheros, no de este repositorio.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Uso |
|---|---|---|---|---|
| `pshetye/hexgrad-misaki` (este) | Espejo de datos | 4 JSON de lexicón G2P (~12,6 MB) | Apache-2.0 | Descarga fiable para TinyBench.Tools |
| `hexgrad/misaki` (original, GitHub) | Repositorio de código y datos | Código del motor G2P y ficheros de datos | Apache-2.0 | Uso directo del motor Misaki |
| Modelos TTS como Kokoro | Modelo neuronal | Pesos de síntesis de voz | según versión | Generación de audio |

No se dispone de otros espejos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- Solo contiene cuatro ficheros de datos; no incluye código, pesos ONNX ni la implementación del motor Misaki.
- Los datos cubren únicamente inglés (US y GB); no hay soporte multilingüe declarado.
- La licencia Apache-2.0 se hereda del proyecto original; cualquier redistribución debe conservar la licencia, el aviso y el README que se encuentran en la carpeta `original/`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- La fecha de creación indicada (2026-12-08) es futura respecto a la redacción habitual de fichas; conviene verificar la vigencia del espejo antes de depender de él.
- No hay garantía de actualización: si el proyecto original cambia, este espejo permanece fijado a la revisión `fba1236595f2d2bf21d414ba6e57d25256afada3`.

## Enlaces

- Hugging Face: https://huggingface.co/pshetye/hexgrad-misaki
- Repositorio original (GitHub): https://github.com/hexgrad/misaki/tree/fba1236595f2d2bf21d414ba6e57d25256afada3
- TinyBench.Tools: https://tinybench.tools
