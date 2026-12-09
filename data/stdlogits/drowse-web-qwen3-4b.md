# stdlogits/drowse-web-qwen3-4b

## Resumen

drowse-web-qwen3-4b es una conversión del modelo Qwen3-4B de Alibaba Qwen preparada específicamente para ejecutarse en el navegador mediante WebGPU dentro de la plataforma drowse.ai. No es un checkpoint estándar de Transformers, sino un conjunto de artefactos compilados con MLC LLM que incluyen los pesos cuantizados, el tokenizador, una biblioteca de modelo en WebAssembly con los ganchos de instrumentación de drowse incorporados y un paquete de geometría de conceptos. El objetivo es la interpretabilidad en tiempo de generación: la aplicación lee y dirige el modelo mientras produce texto.

El modelo subyacente, Qwen3-4B, es un transformer denso de 4 mil millones de parámetros con capacidad de razonamiento y etiquetas think. La conversión mantiene dos longitudes de contexto (2048 y 4096 tokens) y emplea cuantización de 4 bits en los pesos con cómputo en float32. El repositorio ocupa 4,0 GB e incluye los packs de instrumentos (lentes R, lentes S y unidades) en un repositorio separado.

Su relevancia es acotada pero específica: demuestra un flujo completo de despliegue de un LLM de 4B en el cliente, sin servidor, con ganchos de interpretabilidad compilados en el runtime. Está pensado para la plataforma drowse.ai y no como modelo de propósito general para pipelines de producción convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), compilado con MLC LLM para WebGPU |
| Parámetros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantización | q4f32_1: pesos de 4 bits, cómputo en float32 |
| Idiomas soportados | no disponible |
| Licencia | other (mixed-artifact-licenses, ver LICENSES.md) |
| Formato de pesos | artefactos MLC LLM para navegador (WebAssembly + WebGPU), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B original: un transformer denso con atención completa, sin mezcla de expertos. Sobre esa base, el repositorio aplica una cadena de compilación de MLC LLM (con un commit base fijado) y superposiciones del compilador propias de drowse, que producen una biblioteca de modelo en WebAssembly con el ABI de ganchos `block-sites-v5` y el perfil `standard-v4`. El runtime es `drowse-web-runtime-v2`. La cuantización `q4f32_1` reduce los pesos a 4 bits manteniendo el cómputo en float32, lo que prioriza la fidelidad numérica de las activaciones frente al ahorro máximo de memoria.

No se proporcionan datos sobre el entrenamiento del modelo base en la información disponible: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de decodificación propias. La innovación del artefacto es de despliegue e instrumentación: los ganchos de lectura y dirección del modelo están compilados dentro de la biblioteca, y el repositorio incluye un paquete de geometría central con estadísticas neutras y variedades de conceptos por defecto para cada contexto. La reproducibilidad se documenta mediante `drowse-build.json` (ficheros fuente, commit de MLC LLM y hashes de las superposiciones) y `hosted-artifacts.json` / `hosted-pack-artifacts.json` (digests SHA-256 de cada fichero).

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen3-4B.
- Razonamiento con etiquetas think, según el modelo base.
- Lectura y dirección de activaciones internas durante la generación mediante los ganchos de drowse (lentes R, lentes S y unidades).
- Ejecución local en el navegador con WebGPU, sin servidor de inferencia.
- Verificación de integridad de los artefactos mediante SHA-256 y catálogo firmado.
- Soporte de dos ventanas de contexto seleccionables: 2048 y 4096 tokens.
- Tool calling, function calling y capacidades de agente: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión o audio: no disponibles.

## Casos de uso

- Interpretabilidad interactiva en el navegador: la plataforma drowse.ai usa los ganchos compilados para inspeccionar y dirigir las activaciones del modelo mientras genera, lo que permite estudiar cómo se forman los conceptos en un LLM de 4B sin infraestructura de servidor.
- Demostraciones de LLM en el cliente: al ejecutarse con WebGPU, el modelo puede integrarse en una web educativa o de investigación donde el usuario conversa con el modelo sin enviar datos a un backend.
- Experimentos de dirección de conceptos: el paquete de geometría central con variedades de conceptos por defecto permite probar intervenciones sobre representaciones internas y comparar resultados entre las ventanas de 2048 y 4096 tokens.
- Prototipado de interfaces conversacionales privadas: útil cuando el requisito es que el texto del usuario no salga del dispositivo, aunque limitado a contextos de 2-4 mil tokens.
- Reproducción de artefactos de compilación: los ficheros de build y los digests permiten a un equipo verificar que una copia local coincide exactamente con la revisión publicada, lo que sirve para auditorías de cadena de suministro de modelos.
- Formación y docencia sobre cuantización y runtimes: el par de contextos y la configuración q4f32_1 ofrecen un caso concreto para explicar el equilibrio entre memoria, precisión y latencia en inferencia en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo se ejecuta en el navegador sobre WebGPU, por lo que consume memoria de la GPU del cliente. El repositorio completo ocupa 4,0 GB, pero el peso en memoria durante la inferencia depende de la ventana de contexto seleccionada y del runtime.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable en el navegador; no se especifican modelos concretos en la información disponible.
- ¿Cabe en GPU de consumo? El diseño apunta a ello, dado que está pensado para ejecutarse en el dispositivo del usuario, pero no se documentan requisitos mínimos verificados.
- Opciones de despliegue: exclusivamente a través de drowse.ai y su runtime `drowse-web-runtime-v2`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| drowse-web-qwen3-4b | 4B | 2048 / 4096 | artefactos MLC LLM para WebGPU | other (mixed-artifact-licenses) | navegador vía drowse.ai |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | safetensors | según Qwen3-4B | servidor, vLLM, llama.cpp, etc. |
| Otros modelos de 4B para navegador (p. ej. conversiones WebLLM de MLC) | variable | variable | artefactos MLC LLM | variable | navegador |

La comparación directa con alternativas de la misma categoría (modelos de 4B ejecutables en navegador) no está disponible con datos numéricos en la información proporcionada. La diferencia principal frente al Qwen3-4B original es el formato de artefacto y la inclusión de ganchos de interpretabilidad, no el rendimiento del modelo base.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no puede cargarse con `transformers`, vLLM, llama.cpp ni Ollama. Solo funciona con el runtime de drowse.
- La ventana de contexto máxima es de 4096 tokens, insuficiente para tareas de documento largo o conversaciones extensas.
- La cuantización de 4 bits puede degradar la calidad respecto al modelo base en tareas de razonamiento y código; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Qwen3-4B.
- Riesgo de alucinación: no evaluado en esta conversión; debe asumirse el del modelo base.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe.
- Licencia mixta por componente: la licencia es `other` con nombre `mixed-artifact-licenses`; es obligatorio revisar LICENSES.md antes de cualquier uso, incluido el comercial, porque los términos pueden variar entre los pesos, el runtime y los packs de instrumentos.
- Dependencia de la plataforma: la instalación se realiza a través de drowse.ai con catálogo firmado; no se documenta un procedimiento de uso autónomo fuera de esa plataforma.
- Fecha de creación y actualización poco habituales (2026); conviene verificar la revisión concreta antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-4b
- Packs de instrumentos (lentes R, lentes S, unidades): https://huggingface.co/stdlogits/drowse-web-qwen3-4b-instruments
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Licencias: https://huggingface.co/stdlogits/drowse-web-qwen3-4b/blob/main/LICENSES.md
- Repositorio de drowse: https://github.com/stdlogits/drowse
- Repositorio de drowse.ai (receta de compilación del runtime): https://github.com/stdlogits/drowse.ai
- Plataforma drowse.ai: https://drowse.ai
