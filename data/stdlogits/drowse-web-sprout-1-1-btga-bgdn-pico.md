# stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico

## Resumen

Sprout 1.1 Pico es un artefacto de inferencia en navegador derivado de `stdlogits/sprout-1.1`, publicado por el usuario `stdlogits` en el ecosistema de drowse.ai. Se trata de un modelo base de completado de texto en crudo (sin ajuste instruccional), cuantizado a 4 bits para ejecutarse en el dispositivo del usuario mediante WebGPU a través del motor `melatonin`, y no en servidores remotos.

Su valor diferencial no es el rendimiento bruto, sino la interpretabilidad: el repositorio incluye pesos, tokenizador y un paquete de geometría que contiene estadísticas neutras y mapas de conceptos (manifolds) por contexto, además de lentes R y S y neuronas de atención que permiten leer y dirigir la generación en tiempo real. El repositorio ocupa 0,3 GB y declara ventanas de contexto de 2048 y 4096 tokens.

Es relevante ahora porque ejemplifica una tendencia concreta: modelos pequeños, cuantizados y empaquetados como artefactos de navegador con verificación de integridad (SHA-256 y revisiones inmutables), orientados a investigación de interpretabilidad y a despliegues sin backend. La información pública disponible es escasa en cuanto a parámetros, idiomas y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con capas DeltaNet y mecanismos de atención (detalles completos no disponibles); el modelo base es `pico-DBC-s1` |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos variantes de contexto) |
| Tipos de cuantizacion | `q4f32_1`: pesos en 4 bits con computo en float32; GPTQ en grupos de 32 con escala float16; `a_proj` y `b_proj` de DeltaNet y los mapas bilineales se mantienen en float16 |
| Idiomas soportados | No disponible |
| Licencia | `mixed-artifact-licenses` (licencia por componente, detallada en `LICENSES.md`) |
| Formato de pesos | Artefactos propios para el motor WebGPU `melatonin`; se incluyen pesos, tokenizador y paquete de geometría |

## Arquitectura y entrenamiento

El modelo base es `stdlogits/sprout-1.1`, en su variante `pico-DBC-s1`, y la model card menciona capas DeltaNet (con proyecciones `a_proj` y `b_proj` que se preservan en float16 durante la cuantización) junto con canales de consulta y clave de atención tratados individualmente como neuronas. No se documenta el número de capas, la dimensión oculta, el número de cabezas ni el total de parámetros.

La cuantización se realiza con GPTQ en grupos de 32 con una escala float16 por grupo (`q4f32_1`), mediante el script `browser-runtime/convert_q4_artifacts.py` del repositorio `stdlogits/drowse.ai`. El paquete de geometría (estadísticas neutras y mapas de conceptos por contexto) se ajusta en el motor `melatonin` con `webui/scripts/build-hosted-whitener.mjs`, y `hosted-pack-artifacts.json` lista los ficheros con sus digests. Las lentes R y S se ajustaron sobre activaciones del modelo usando FineWeb-Edu (`sample-10BT`, revisión `87f09149`), y las neuronas de atención se derivaron de 1.200 pasajes de 256 tokens. No se indica si hubo RLHF, DPO ni el volumen total de tokens de preentrenamiento.

## Capacidades

- Generación de texto en modo de completado en crudo (modelo base, sin plantilla instructiva ni alineamiento conversacional documentado).
- Ejecución local en navegador mediante WebGPU con el motor `melatonin`, sin backend remoto.
- Interpretabilidad nativa: lente R (qué disposición produce un vector en la salida), lente S (qué tokens de entrada parece haber leído) y neuronas de atención por canal de consulta y clave.
- Intervención y direccionamiento de la generación ("reads and steers it as it generates") mediante los mapas de conceptos del paquete de geometría.
- Dos ventanas de contexto seleccionables: 2048 y 4096 tokens.
- Verificación de integridad de artefactos por SHA-256 con revisiones inmutables del repositorio.
- Tool calling, function calling, razonamiento multiturno, visión, audio y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación de interpretabilidad en el navegador: cargar los pesos y las lentes R/S para analizar qué canales de atención se activan ante tokens concretos y cómo un vector de activación condiciona la siguiente predicción, sin montar infraestructura de GPU.
- Experiencias educativas de mecánica interna de transformers: usar las neuronas de atención (`packs/attention`) para mostrar, pasaje a pasaje, qué tokens disparan cada canal de consulta y clave.
- Prototipado de completado de texto offline: integrar el artefacto en una aplicación web que genere continuaciones de 2048 o 4096 tokens de contexto sin enviar datos a un servidor.
- Edición controlada de estilo o tema durante la generación: aplicar los mapas de conceptos del paquete de geometría para desplazar la distribución de salida hacia un concepto objetivo mientras se completa el texto.
- Auditoría de artefactos de modelo: el repositorio sirve como caso práctico de cadena de custodia, con `hosted-pack-artifacts.json`, digests SHA-256 y revisiones fijadas, aplicable a pipelines de verificación de modelos.
- Demostración de despliegue WebGPU con cuantización GPTQ: referencia reproducible para convertir los pesos originales con `convert_q4_artifacts.py` y comparar el comportamiento del modelo en 4 bits frente al original en float16.
- Análisis de corpus y atribución: reproducir el ajuste de las lentes sobre FineWeb-Edu (`sample-10BT`) para estudiar la relación entre los datos de ajuste y las direcciones de activación resultantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,3 GB, lo que sugiere un modelo pequeño con pesos en 4 bits y escalas en float16.
- El despliegue previsto es en el navegador mediante WebGPU, no en GPU de servidor; la model card no indica requisitos concretos de GPU.
- GPU recomendadas: no disponibles. Al ejecutarse vía WebGPU, la compatibilidad depende del navegador y del backend gráfico del dispositivo, no de una lista de aceleradores.
- Opciones de despliegue: motor `melatonin` (WebGPU) a través de drowse.ai, que fija cada descarga a una revisión inmutable y verifica el SHA-256 de cada fichero. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y los artefactos no están en formato GGUF ni safetensors estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Ejecucion |
|---|---|---|---|---|---|
| stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico | No disponible | 2048 y 4096 | 4 bits (GPTQ, grupos de 32) | mixed-artifact-licenses | WebGPU en navegador (melatonin) |
| stdlogits/sprout-1.1 (`pico-DBC-s1`) | No disponible | No disponible | Original sin cuantizar | No disponible | Depende del runtime del modelo base |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones de parámetros que permitan una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base de completado en crudo: no está alineado para instrucciones ni diálogo, por lo que no debe usarse como asistente conversacional sin un ajuste posterior.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones publicadas.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del idioma o idiomas de entrenamiento del modelo base.
- Contexto limitado a 2048 o 4096 tokens según la variante elegida.
- Licencia fragmentada por componente (`mixed-artifact-licenses`): es obligatorio revisar `LICENSES.md` antes de cualquier uso comercial o redistribución, ya que los pesos, el tokenizador y el paquete de geometría pueden tener términos distintos.
- Los artefactos están diseñados para el motor `melatonin` y el catálogo de drowse.ai; usarlos fuera de ese runtime puede requerir trabajo de conversión no documentado.
- El ajuste de las lentes y de las neuronas de atención depende de un corpus concreto (FineWeb-Edu `sample-10BT`, revisión `87f09149`) y de 1.200 pasajes de 256 tokens: las conclusiones interpretativas están acotadas a esa muestra.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe evidencia comunitaria de validación en producción.
- La información pública es insuficiente para estimar latencia, throughput o consumo de memoria en dispositivos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico
- Modelo base: https://huggingface.co/stdlogits/sprout-1.1/tree/2624abaa9bf644efb3285d2a12ea1a7ce08be4bf
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico/blob/main/LICENSES.md
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Aplicación drowse.ai (repositorio): https://github.com/stdlogits/drowse.ai
- Aplicación drowse.ai (sitio): https://drowse.ai
- Corpus de ajuste de las lentes: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
