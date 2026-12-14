# stdlogits/drowse-web-catalog

## Resumen

`stdlogits/drowse-web-catalog` es un repositorio índice publicado por el usuario stdlogits bajo la marca "drowse", cuyo propósito no es alojar un modelo de lenguaje en sí, sino catalogar y documentar un conjunto de ocho bundles de modelos para navegador (WebGPU) más cuatro repositorios de instrumentación asociados, todos ellos publicados bajo la cuenta `logitsml`. El repositorio actúa como puerta de entrada y registro de descargas: incluye un fichero `downloads.json` con revisiones exactas, tamaños de fichero y hashes SHA-256 de cada artefacto.

Los modelos catalogados abarcan desde modelos base pequeños como Pythia 70M deduped (0,29 GB) y GPT-2 small (0,67 GB) hasta instruccionales de mayor tamaño como Gemma 3 4B Instruct (2,87 GB) y Qwen3 4B (2,59 GB), pasando por Gemma 3 1B Instruct, Qwen3 1.7B, Gemma 3 1B PT y Qwen 3.5 2B Base. El total de una copia completa de los ficheros listados asciende a 10,19 GB, aunque el usuario descarga únicamente el modelo y las herramientas que elija.

La relevancia de este repositorio es operativa más que algorítmica: documenta el estado de compatibilidad de cada bundle, distingue entre "chat mirrors" (copias de bundles previamente ensamblados, con bytes y procedencia preservados) y "base candidates" (conversiones locales para navegador, etiquetadas explícitamente como candidatas), y advierte de que la instalación desde la app sigue pendiente al no haberse publicado un `catalog.json` firmado. No se dispone de información sobre arquitectura, parámetros o contexto del propio repositorio índice, ya que no es un modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio índice, no es un modelo) |
| Parámetros totales | no disponible (agrega bundles de 70M a 4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los bundles de navegador suelen emplear cuantizaciones para WebGPU, sin detalle en la información) |
| Idiomas soportados | no disponible |
| Licencia | no disponible a nivel de repositorio; las licencias de componentes y restricciones específicas se documentan en cada repositorio |
| Formato de pesos | no disponible para el índice; los artefactos se distribuyen como bundles de navegador con ficheros Git/LFS y un `downloads.json` con SHA-256 |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado ni define una arquitectura propia. Es un catálogo de distribución: agrupa ocho bundles de modelos para ejecución en navegador mediante WebGPU y cuatro repositorios de instrumentación (J-Lens y SAE) bajo la cuenta `logitsml`. Los "chat mirrors" son copias de bundles previamente ensamblados, con los bytes originales y la procedencia preservados, y conservan sus identidades de runtime antiguas; los "base candidates" son builds de navegador convertidos localmente y etiquetados como candidatos.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) para los modelos subyacentes, más allá de sus identidades upstream (Gemma 3, Qwen3, GPT-2, Pythia). Tampoco se documentan innovaciones técnicas de decodificación o atención en el índice. El único mecanismo técnico destacable es la verificación de integridad: tamaños y hashes comprobados contra los objetos Git/LFS subidos, y descargas anónimas por rangos verificadas.

## Capacidades

- Distribución y catalogación de bundles de modelos para ejecución en navegador con WebGPU.
- Índice de descargas con revisión exacta, tamaño de fichero y SHA-256 por artefacto (`downloads.json`).
- Descarga selectiva por bundle mediante la CLI `hf download`.
- Documentación de estado de compatibilidad por artefacto: "chat mirror" frente a "base candidate".
- Empaquetado opcional de instrumentación: J-Lens + SAE para Gemma 3 1B y 4B, y J-Lens para Qwen3 1.7B y 4B.
- Preservación de identificadores técnicos históricos, símbolos binarios, nombres de fichero y atribuciones upstream para no alterar los hashes de los artefactos.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo a nivel de este repositorio índice.

## Casos de uso

- Evaluación de modelos en el navegador sin backend: un desarrollador puede descargar el bundle de Gemma 3 1B Instruct (0,84 GB) o Qwen3 1.7B (1,19 GB) y ejecutarlo en WebGPU para prototipos de chat locales sin infraestructura de servidor.
- Auditoría de integridad de artefactos: el `downloads.json` permite verificar revisiones y SHA-256 de cada fichero antes de desplegarlo, útil en pipelines de suministro de software con requisitos de trazabilidad.
- Investigación de interpretabilidad: los repositorios de instrumentación (J-Lens + SAE para Gemma 3, J-Lens para Qwen3) permiten analizar activaciones y representaciones internas de los modelos empaquetados.
- Comparación de checkpoints base: los "base candidates" (GPT-2 small, Pythia 70M deduped, Gemma 3 1B PT, Qwen 3.5 2B Base) sirven para experimentos de comparación de checkpoints y validación de conversiones a formato navegador.
- Selección de modelo por presupuesto de descarga: el catálogo permite elegir entre 0,29 GB (Pythia 70M) y 2,87 GB (Gemma 3 4B) según el ancho de banda y la memoria disponibles en el cliente.
- Pruebas de compatibilidad de runtime: los "chat mirrors" conservan identidades de runtime antiguas, lo que facilita reproducir comportamientos de versiones previas de la app durante tareas de depuración.
- Distribución de demos web: integración de un modelo pequeño empaquetado en una aplicación web que requiera inferencia en el cliente sin enviar datos a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de GPU en la información disponible; los bundles están orientados a ejecución en navegador mediante WebGPU.
- El tamaño de descarga por bundle oscila entre 0,29 GB (Pythia 70M deduped) y 2,87 GB (Gemma 3 4B Instruct), lo que condiciona el espacio en disco y la memoria del cliente.
- Al ejecutarse en WebGPU, el hardware dependiente es la GPU del equipo cliente; no se detallan modelos de GPU recomendados ni mínimos.
- No se documentan opciones de despliegue en servidor (vLLM, llama.cpp, Ollama, TGI) para estos bundles.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (catálogos de bundles para navegador) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio es un índice de descargas no firmado (`downloads.json`), no el catálogo de instalación firmado de la app (`catalog.json`); no debe tratarse como fuente de confianza para instalación automática.
- La instalación desde la app sigue pendiente: subir estos ficheros no habilita por sí mismo el botón de descarga de la aplicación.
- Los "chat mirrors" no constituyen una certificación de compatibilidad con la versión actual de la app; conservan identidades de runtime antiguas.
- Los "base candidates" no están promovidos a release instalable: GPT-2 y Pythia cuentan solo con evidencia estrecha de comparación de checkpoints; Gemma PT presenta una discrepancia numérica con pesos emparejados; Qwen 3.5 requiere validación con cuantización emparejada.
- La licencia no está disponible a nivel de repositorio; las licencias de componentes y restricciones específicas por modelo se documentan en cada repositorio, por lo que el uso comercial exige revisar cada bundle individualmente.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni limitaciones de contexto de los modelos subyacentes en esta fuente.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio índice: https://huggingface.co/stdlogits/drowse-web-catalog
- Gemma 3 1B Instruct: https://huggingface.co/logitsml/drowse-web-gemma3-1b
- Gemma 3 1B Instruct, instrumentación (J-Lens + SAE): https://huggingface.co/logitsml/drowse-web-gemma3-1b-instruments
- Gemma 3 4B Instruct: https://huggingface.co/logitsml/drowse-web-gemma3-4b
- Gemma 3 4B Instruct, instrumentación (J-Lens + SAE): https://huggingface.co/logitsml/drowse-web-gemma3-4b-instruments
- Qwen3 1.7B: https://huggingface.co/logitsml/drowse-web-qwen3-1.7b
- Qwen3 1.7B, instrumentación (J-Lens): https://huggingface.co/logitsml/drowse-web-qwen3-1.7b-instruments
- Qwen3 4B: https://huggingface.co/logitsml/drowse-web-qwen3-4b
- Qwen3 4B, instrumentación (J-Lens): https://huggingface.co/logitsml/drowse-web-qwen3-4b-instruments
- GPT-2 small (base candidate): https://huggingface.co/logitsml/drowse-web-gpt2-base-candidate
- Pythia 70M deduped (base candidate): https://huggingface.co/logitsml/drowse-web-pythia-70m-base-candidate
- Gemma 3 1B PT (base candidate): https://huggingface.co/logitsml/drowse-web-gemma3-1b-pt-candidate
- Qwen 3.5 2B Base (base candidate): https://huggingface.co/logitsml/drowse-web-qwen35-2b-base-candidate
