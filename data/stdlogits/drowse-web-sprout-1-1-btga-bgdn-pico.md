# stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico

## Resumen

Sprout 1.1 Pico es una version cuantizada a 4 bits del modelo base `stdlogits/sprout-1.1`, publicada por el usuario stdlogits como artefacto para el motor de inferencia WebGPU `melatonin` que alimenta la aplicacion drowse.ai. Se trata de un modelo de completado de texto ("raw-completion") pensado para ejecutarse en el navegador del usuario, no para un despliegue en servidor, y viene acompanado de un "pack de geometria" con estadisticas neutras y variedades de conceptos que permiten leer y dirigir la generacion en tiempo real (interpretabilidad).

El repositorio ocupa aproximadamente 0,2 GB e incluye los pesos cuantizados (`q4f32_1`: 4 bits con computo en float32), el tokenizador y el pack de geometria principal; las lentes R y S residen en un repositorio hermano (`-instruments`). El modelo soporta ventanas de contexto de 2048 y 4096 tokens. La informacion publica disponible no detalla el numero de parametros, los idiomas ni datos de entrenamiento, por lo que esos campos se marcan como no disponibles.

La relevancia actual de este modelo reside en su enfoque: cuantizacion GPTQ en grupos de 32 con escalas float16, ejecucion 100% en cliente via WebGPU e instrumentacion para interpretabilidad, una combinacion poco habitual fuera de proyectos de investigacion sobre modelos pequenos y ejecutables en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet (se mencionan proyecciones `a_proj` y `b_proj` y mapas bilineales); detalles completos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | 4 bits (`q4f32_1`) con computo float32; GPTQ en grupos de 32 con escala float16 por grupo; `a_proj`, `b_proj` y mapas bilineales en float16 |
| Idiomas soportados | No disponible |
| Licencia | Otra (`mixed-artifact-licenses`, licencia por componente definida en LICENSES.md) |
| Formato de pesos | Artefactos propios para el motor `melatonin` (WebGPU); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo deriva de `stdlogits/sprout-1.1`, en la variante denominada `pico-DBC-s1`, y combina componentes de atencion con capas DeltaNet, un mecanismo de atencion lineal recurrente. La cuantizacion se realiza con GPTQ en grupos de 32 con una escala float16 por grupo, manteniendo en float16 las proyecciones `a_proj` y `b_proj` de DeltaNet y los mapas bilineales. El computo se ejecuta en float32 sobre el motor WebGPU `melatonin`. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El repositorio incluye ademas un pack de geometria ("neutral statistics" y variedades de conceptos por defecto para cada contexto) que se usa para leer y dirigir el modelo durante la generacion; las lentes R y S se distribuyen en el repositorio `stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments`. Los scripts de conversion y de ajuste de variedades estan en los repositorios `stdlogits/drowse.ai` (`browser-runtime/convert_q4_artifacts.py`) y en `webui/scripts/build-hosted-whitener.mjs`.

## Capacidades

- Generacion de texto en modo "raw-completion" (continuacion de texto sin plantilla de chat).
- Ejecucion en el navegador mediante WebGPU a traves del motor `melatonin`.
- Interpretabilidad: lectura y direccion de la generacion mediante el pack de geometria (estadisticas neutras y variedades de conceptos) y las lentes R y S del repositorio de instrumentos.
- Contexto de hasta 4096 tokens.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y uso como agente: no disponible.
- Modo de razonamiento explicito, vision o audio: no disponible.

## Casos de uso

- Experimentacion con interpretabilidad en el navegador: el pack de geometria y las lentes R y S permiten inspeccionar y modificar la generacion en tiempo real, lo que facilita prototipos de investigacion sin servidor.
- Aplicaciones de escritura asistida en cliente: al ejecutarse en WebGPU y ocupar unos 0,2 GB, el modelo puede integrarse en editores web para autocompletado o continuacion de texto sin enviar datos fuera del dispositivo.
- Demostraciones educativas de inferencia en dispositivo: sirve para mostrar cuantizacion a 4 bits y ejecucion WebGPU en un entorno reproducible que verifica los digests SHA-256 de cada archivo.
- Prototipos de privacidad por diseno: al no requerir servidor, encaja en casos donde el texto del usuario no debe salir del navegador, siempre que la tarea sea de continuacion de texto.
- Evaluacion de tecnicas de direccion de conceptos: los investigadores pueden comparar continuaciones con y sin direccion sobre las variedades de conceptos incluidas.
- Base para ajustes y derivados: al ser un modelo base, puede emplearse como punto de partida para experimentos de ajuste fino o cuantizacion adicional en el ecosistema drowse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa unos 0,2 GB, por lo que la huella de memoria de los pesos cuantizados a 4 bits es del orden de cientos de MB; el modelo se ejecuta en el cliente via WebGPU.
- GPU recomendadas: no disponible; al ser WebGPU, requiere un navegador y una GPU con soporte WebGPU (no se especifican modelos concretos).
- Cabida en GPU de consumo: no disponible de forma explicita; el tamano de 0,2 GB sugiere que cabe en GPU integradas y de consumo con soporte WebGPU.
- Opciones de despliegue: motor `melatonin` (WebGPU); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de modelos comparables en la misma categoria.

## Limitaciones y advertencias

- Es un modelo "raw-completion": no esta disenado para chat con plantilla ni para instrucciones conversacionales.
- La licencia es `mixed-artifact-licenses` y se aplica por componente segun LICENSES.md; es necesario revisar cada componente antes de un uso comercial.
- No se dispone de informacion sobre idiomas, sesgos ni calidad de generacion; el riesgo de alucinacion no esta evaluado.
- Los artefactos estan pensados para instalarse a traves de drowse.ai, que fija una revision inmutable y verifica los SHA-256; su uso fuera de ese flujo no esta documentado.
- No hay datos de benchmarks ni de evaluacion externa, por lo que no se puede comparar su rendimiento con alternativas.
- El contexto maximo es de 4096 tokens; tareas que requieran ventanas mayores no son viables.
- No se indica soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico
- Modelo base: https://huggingface.co/stdlogits/sprout-1.1/tree/2624abaa9bf644efb3285d2a12ea1a7ce08be4bf
- Repositorio de instrumentos (lentes R y S): https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments
- Aplicacion drowse.ai: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse.ai (scripts de conversion): https://github.com/stdlogits/drowse.ai
- Licencias del repositorio: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico/blob/main/LICENSES.md
