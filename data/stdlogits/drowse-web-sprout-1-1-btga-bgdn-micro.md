# stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro

## Resumen
drowse-web-sprout-1.1-btga-bgdn-micro es un artefacto de inferencia en navegador derivado de stdlogits/sprout-1.1 (variante micro-DBC-s1), cuantizado a 4 bits y empaquetado para ejecutarse en el motor WebGPU melatonin. Lo publica stdlogits para su aplicacion drowse.ai, que carga los pesos en el dispositivo del usuario y permite leer y dirigir el modelo durante la generacion mediante instrumentos de interpretabilidad (lentes R y S distribuidas en un repositorio aparte).

Es un modelo base de completado de texto sin ajuste conversacional, con ventanas de contexto de 2048 y 4096 tokens y pesos en 4 bits con computo en float32. Su interes practico no es el rendimiento bruto, sino que cubre la necesidad de ejecutar un modelo pequeno dentro del navegador con capacidad de inspeccion y control geometrico del espacio de activaciones.

El repositorio ocupa 0,5 GB e incluye pesos, tokenizador y un paquete de geometria base (estadisticas neutras y variedades de concepto por defecto para cada contexto). Las descargas y likes registrados son 0 en el momento de la consulta, lo que indica un artefacto recien publicado y sin adopcion publica verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere familia lineal/DeltaNet por la mencion de DeltaNet y mapas bilineales en el proceso de cuantizacion; no se detalla en la model card) |
| Parametros totales | no disponible (variante `micro-DBC-s1`; repo de 0,5 GB con cuantizacion de 4 bits) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | `q4f32_1`: pesos en 4 bits con computo float32; GPTQ en grupos de 32 con escala float16; `a_proj` y `b_proj` de la DeltaNet y mapas bilineales en float16 |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-artifact-licenses (por componente, ver LICENSES.md) |
| Formato de pesos | artefactos de navegador para el motor WebGPU melatonin (formato propio, no safetensors ni GGUF) |
| Modelo base | stdlogits/sprout-1.1 (revision a292f078a01273756c7f90c229b0d27e14bf69e3) |
| Relacion con el base | cuantizado |
| Motor de ejecucion | melatonin (WebGPU) |
| Repositorio complementario | stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments (lentes R y S) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura completa del modelo. Los detalles tecnicos que si aparecen indican la presencia de capas DeltaNet con proyecciones `a_proj` y `b_proj`, mapas bilineales y un paquete de geometria base con estadisticas neutras y variedades de concepto por ventana de contexto. La cuantizacion se aplica con GPTQ en grupos de 32 con una escala float16 por grupo, manteniendo en float16 las proyecciones de la DeltaNet y los mapas bilineales, una eleccion coherente con la sensibilidad de esas proyecciones a la cuantizacion.

No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre fases de RLHF, DPO o ajuste por instrucciones. El modelo se etiqueta explicitamente como base-model de completado bruto (raw-completion), sin alineamiento conversacional declarado. La reproducibilidad se deja en scripts externos: `browser-runtime/convert_q4_artifacts.py` en stdlogits/drowse.ai para la conversion a 4 bits y `webui/scripts/build-hosted-whitener.mjs` para el ajuste de las variedades del paquete de geometria.

## Capacidades
- Generacion de texto en modo completado bruto (raw completion), sin plantilla de chat declarada.
- Procesamiento de contextos de 2048 y 4096 tokens, con paquetes de geometria distintos para cada uno.
- Inspeccion de activaciones y direccion de la generacion mediante las lentes R y S del repositorio de instrumentos.
- Ejecucion en el dispositivo a traves de WebGPU con el motor melatonin, sin servidor ni API remota.
- Control del espacio de conceptos mediante variedades de concepto por defecto incluidas en el paquete de geometria.
- Verificacion de integridad de descargas: el catalogo de drowse.ai fija cada descarga a una revision inmutable y comprueba el SHA-256 de cada fichero.
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso
- Demostraciones de interpretabilidad en navegador: cargar los pesos y las lentes R y S para visualizar y modular direcciones en el espacio de activaciones sin instalar entorno local, aprovechando que el paquete de geometria base ya viene precalculado para 2048 y 4096 tokens.
- Aplicaciones educativas de mecanistica de modelos: usar el modelo como sujeto de estudio con instrumentos ya empaquetados, evitando que el alumno tenga que entrenar sus propias variedades de concepto.
- Prototipado de aplicaciones de texto 100 % en cliente: ejecutar completado de texto en WebGPU sin enviar datos a un servidor, adecuado para casos con requisitos de privacidad donde el usuario no quiere salir del navegador.
- Experimentos de direccion de conceptos: aplicar las variedades de concepto incluidas para inducir o suprimir topicos en la generacion y medir el efecto, algo que requiere acceso a las activaciones y que este artefacto expone por diseno.
- Investigacion reproducible sobre cuantizacion de 4 bits: reejecutar `convert_q4_artifacts.py` sobre stdlogits/sprout-1.1 y comparar los artefactos con los publicados, ya que el repositorio documenta grupos de 32 y escalas float16.
- Integracion en el catalogo de aplicaciones WebGPU propias: consumir los ficheros con verificación SHA-256 y fijado de revision desde un cliente basado en melatonin, en lugar de gestionar pesos desnudos.
- Evaluacion de modelos base en tareas de completado: usar un modelo pequeno, cuantizado y determinista en formato de artefacto para pruebas de tuberias de evaluacion de completado de texto (la calidad del modelo base no esta documentada en esta ficha).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en el dispositivo via WebGPU, con pesos en 4 bits y computo en float32; el repositorio ocupa 0,5 GB, por lo que la memoria de video necesaria es del orden de unos cientos de MB para los pesos mas las activaciones y el paquete de geometria (valor exacto no disponible).
- GPU recomendadas: no disponibles. El requisito operativo es que el navegador y la GPU expongan WebGPU; no se especifican modelos concretos compatibles.
- Compatibilidad con GPU de consumo: no hay lista de GPU verificadas en la model card. Cualquier GPU con soporte WebGPU estable en el navegador es candidata, pero no hay confirmacion publicada de pruebas sobre RTX 4090, RTX 30xx ni GPUs integradas.
- Opciones de despliegue: exclusivamente el motor melatonin sobre WebGPU a traves de drowse.ai o de una integracion propia que consuma los artefactos con fijado de revision y verificacion SHA-256. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es safetensors ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Ejecucion | Observaciones |
|---|---|---|---|---|---|---|
| drowse-web-sprout-1.1-btga-bgdn-micro | no disponible (variante `micro-DBC-s1`) | 2048 y 4096 | 4 bits GPTQ (grupos de 32, escala float16), computo float32 | other / mixed-artifact-licenses | WebGPU (melatonin) en navegador | Bruto de completado; incluye paquete de geometria e instrumentos de interpretabilidad |
| stdlogits/sprout-1.1 | no disponible | no disponible en la informacion proporcionada | pesos fuente, sin cuantizacion de navegador | no disponible | fuente o transformacion local | Modelo base del que deriva este artefacto |
| Alternativas WebGPU de perfil equivalente | no disponible | no disponible | no disponible | no disponible | WebGPU | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de un conjunto de resultados comparativos publicados para situar este modelo frente a alternativas en terminos de puntuacion de benchmarks (MMLU, HumanEval, GSM8K u otros), licencia comparable y disponibilidad; los datos de parametros y rendimiento de las alternativas no estan en la informacion disponible.

## Limitaciones y advertencias
- Es un modelo base de completado bruto: no esta ajustado para instrucciones ni dialogo, por lo que produce continuaciones y no respuestas alineadas.
- Riesgo de alucinacion: no hay documentacion sobre mitigaciones; como modelo base y pequeno (`micro`), la coherencia en tareas factuales debe asumirse limitada.
- Idiomas soportados: no disponibles. No hay datos sobre cobertura multilingue ni sobre calidad en castellano.
- Licencia: `mixed-artifact-licenses`, con aplicacion por componente segun LICENSES.md. Es necesario revisar ese documento antes de cualquier uso comercial o redistribucion, porque las condiciones pueden diferir entre pesos, tokenizador y paquete de geometria.
- Es un artefacto de navegador, no un checkpoint portable: la conversion a 4 bits y el formato de los ficheros estan atados al motor melatonin, y no hay ruta documentada a safetensors, GGUF o vLLM.
- Las dependencias externas son necesarias: las lentes R y S viven en otro repositorio (stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments); sin el, la funcionalidad de lectura y direccion queda incompleta.
- El paquete de geometria es especifico por ventana de contexto (2048 y 4096); usar una ventana distinta sin recalcular variedades puede invalidar las direcciones de concepto.
- Proveedor de WebGPU: no se indican versiones minimas de navegador ni de drivers, ni pruebas de estabilidad fuera de drowse.ai.
- Sin senales de adopcion publica (0 descargas, 0 likes en el momento de la consulta): no existe retroalimentacion de la comunidad sobre calidad o fallos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro/blob/main/LICENSES.md
- Instrumentos (lentes R y S): https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments
- Modelo base stdlogits/sprout-1.1 (revision citada): https://huggingface.co/stdlogits/sprout-1.1/tree/a292f078a01273756c7f90c229b0d27e14bf69e3
- Aplicacion drowse.ai: https://drowse.ai
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
