# Qalarc/tulpa-diogenes-GLM-4.7-Flash-abl

## Resumen

Diogenes es un personaje de conversacion entrenado con Tulpa Studio, la aplicacion local gratuita para entrenar personajes de LLM, sobre el modelo base huihui-ai/Huihui-GLM-4.7-Flash-abliterated, una derivacion sin rechazos de zai-org/GLM-4.7-Flash (MIT). El repositorio no contiene un modelo completo, sino un adaptador LoRA de rango 16 (39 MiB) en formato GGUF junto con el Modelfile necesario para ejecutarlo en Ollama con el tag `glm-4.7-flash-abl:diogenes`.

El personaje reproduce la voz de Diogenes de Sinope, el filosofo cinico: conciso, mordaz y critico con la pretension, portando una lampara en pleno dia en busca de un hombre honesto. El entrenamiento es pequeno (41 ejemplos), por lo que, segun el propio autor, el prompt del Modelfile hace mas trabajo que los pesos del adaptador.

Su relevancia practica es acotada: sirve como ejemplo reproducible de como un adaptador LoRA de rango bajo puede modificar el estilo de un modelo grande (GLM-4.7-Flash) con muy poca huella de almacenamiento, y como caso de uso de Tulpa Studio para desplegar personajes locales en Ollama sin servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre huihui-ai/Huihui-GLM-4.7-Flash-abliterated; no se especifica la arquitectura del modelo base |
| Parametros totales | No disponible (el adaptador tiene 39 MiB; el modelo base GGUF ocupa 16,9 GiB, segun el README) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en GGUF; el modelo base se descarga en GGUF) |
| Idiomas soportados | No disponibles (la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador `diogenes_t1_abl.gguf`, 39 MiB, SHA-256 `0549a84601d14ba98ec9653b4e94c8cfd407f6c8498aa7fcdefc116ba2c7af69`) mas `Modelfile` |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA de rango 16 sobre el modelo base huihui-ai/Huihui-GLM-4.7-Flash-abliterated, una variante abliterada (sin rechazos) de zai-org/GLM-4.7-Flash con licencia MIT. El adaptador se empaqueta en GGUF y se aplica en tiempo de carga mediante un `Modelfile` de Ollama que define el modelo base, el adaptador, la plantilla de chat y el prompt del personaje. No se especifican en la informacion disponible detalles de la arquitectura del modelo base (transformer, MoE u otra), ni su numero de parametros, ni su ventana de contexto.

El entrenamiento se realizo con Tulpa Studio sobre 41 ejemplos, un conjunto muy reducido que el autor reconoce como una primera iteracion y que implica que el comportamiento del personaje depende en gran medida del prompt. Los datos de entrenamiento no estan publicados. No se indica el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el efecto de estilo proviene del LoRA y del prompt del Modelfile.

## Capacidades

- Generacion de texto en el estilo de Diogenes de Sinope: respuestas concisas, sentenciosas, ironicas y criticas con la pretension.
- Interpretacion de personaje (rol) con una voz filosofica cinica consistente, reforzada mediante el prompt del Modelfile.
- Hereda las capacidades del modelo base GLM-4.7-Flash en su version abliterada, aunque la model card no enumera capacidades concretas.
- Ejecucion local en Ollama mediante el tag `glm-4.7-flash-abl:diogenes`.
- Integracion con Tulpa Studio mediante el comando `python3 scripts/get_models.py install diogenes --ollama`.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Personajes filosoficos en aplicaciones de chat local: el modelo responde con la voz de Diogenes dentro de Ollama, util para proyectos educativos o de entretenimiento que requieren un interlocutor con estilo reconocible sin depender de APIs externas.
- Experimentos de investigacion sobre LoRA de bajo rango: el adaptador de 39 MiB y rango 16 sobre un modelo base de 16,9 GiB es un caso reproducible para estudiar cuanto estilo puede inducirse con 41 ejemplos.
- Desarrollo y evaluacion de pipelines de personajes con Tulpa Studio: el repositorio sirve como referencia para crear, empaquetar y desplegar adaptadores de personaje en un mismo flujo.
- Generacion de respuestas concisas y mordaces para bots de debate o divulgacion filosofica: la voz del personaje es adecuada cuando se busca brevedad y critica de la pretension.
- Pruebas de despliegue de modelos GGUF con adaptadores LoRA en Ollama: el `Modelfile` demuestra como combinar base, adaptador, plantilla de chat y prompt en un unico artefacto.
- Investigacion sobre modelos abliterados: construir sobre una variante sin rechazos permite estudiar el comportamiento de personajes sin restricciones de negativa, con las precauciones de seguridad pertinentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el README indica que se necesitan aproximadamente 23 GB de RAM libre para ejecutar el personaje con Ollama.
- Modelo base: se descarga en GGUF con un tamano de 16,9 GiB.
- Adaptador: `diogenes_t1_abl.gguf`, 39 MiB.
- GPU recomendadas: no disponible (la model card no especifica GPU).
- Compatibilidad con GPU de consumo: no disponible; los 23 GB de RAM libre indicados sugieren ejecucion en CPU o en GPU con suficiente memoria unificada o VRAM, pero no se detalla.
- Despliegue: Ollama (`ollama create glm-4.7-flash-abl:diogenes -f Modelfile` y `ollama run glm-4.7-flash-abl:diogenes`), descarga previa via `hf download Qalarc/tulpa-diogenes-GLM-4.7-Flash-abl --local-dir diogenes`, o instalacion con Tulpa Studio (`python3 scripts/get_models.py install diogenes --ollama`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni характеристик de modelos comparables.

## Limitaciones y advertencias

- Adaptador, no modelo completo: requiere descargar el modelo base huihui-ai/Huihui-GLM-4.7-Flash-abliterated (16,9 GiB) y aplicar el LoRA mediante el `Modelfile`.
- Entrenamiento muy pequeno: 41 ejemplos; el autor indica explicitamente que el prompt del Modelfile hace mas trabajo que los pesos y que se trata de un primer entrenamiento.
- Datos de entrenamiento no publicados: no es posible auditar la composicion ni la calidad de los ejemplos.
- Modelo base abliterado: el modelo sobre el que se aplica el adaptador es una derivacion sin rechazos de GLM-4.7-Flash, lo que implica que no aplica filtros de seguridad estandar. Requiere revision de contenido antes de su uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones; por el tamano del entrenamiento y el caracter del personaje, las respuestas pueden contener afirmaciones ficticias o inexactas sobre la figura historica.
- Idiomas, contexto y cuantizaciones: no disponibles en la model card; no se puede garantizar el multilingue ni un comportamientorobusto con contextos largos.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre las implicaciones del modelo base abliterado recae en el usuario.
- Cero descargas y cero likes en el momento de la ficha: sin evidencia de uso o validacion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qalarc/tulpa-diogenes-GLM-4.7-Flash-abl
- Modelo base: https://huggingface.co/huihui-ai/Huihui-GLM-4.7-Flash-abliterated
- Modelo original: https://huggingface.co/zai-org/GLM-4.7-Flash
- Tulpa Studio (repositorio publico): https://github.com/qalarc/tulpa-studio-public
- Proyecto Goetica: https://goetica.ai/
- Ollama: https://ollama.com
