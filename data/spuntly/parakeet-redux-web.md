# spuntly/parakeet-redux-web

## Resumen

Parakeet Redux Web es un empaquetado del modelo de reconocimiento automático del habla (ASR) `moondream/parakeet-redux` orientado a su ejecución en el navegador mediante WebAssembly. El modelo original deriva de `nvidia/parakeet-tdt-0.6b-v3`, un modelo ASR de aproximadamente 0,6 mil millones de parámetros con arquitectura FastConformer y decodificación TDT (Token-and-Duration Transducer), que Moondream convirtió a pesos ternarios para reducir drásticamente el tamaño y el coste de inferencia. Este repositorio, publicado por el usuario `spuntly`, reorganiza esos pesos ternarios para que un motor WebAssembly los lea de forma directa.

El propósito es habilitar transcripción de audio y vídeo completamente local en el cliente: el archivo se procesa dentro del navegador y nunca se sube a un servidor. Para ello se reordenan los pesos ternarios, se reducen las pocas matrices densas de 16 a 8 bits por valor, se pliega la normalización por lotes en las convoluciones depthwise y se trocea el archivo en porciones de 8 MB. El repositorio ocupa aproximadamente 0,2 GB y se distribuye bajo licencia CC BY 4.0.

Su relevancia radica en que demuestra un caso real de despliegue de un modelo ASR de calidad dentro del navegador sin dependencia de la nube, lo que resulta útil para aplicaciones de privacidad, transcripción offline y procesamiento en el borde. No obstante, se trata de un artefacto de empaquetado con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion TDT (heredada de nvidia/parakeet-tdt-0.6b-v3); pesos ternarios con matrices densas en 8 bits |
| Parametros totales | aproximadamente 0,6 mil millones (modelo base parakeet-tdt-0.6b-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; la ventana depende del motor y del audio de entrada) |
| Tipos de cuantizacion | pesos ternarios para las matrices principales; matrices densas en 8 bits por valor; normalizacion por lotes plegada en convoluciones depthwise |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | CC BY 4.0 |
| Formato de pesos | archivo troceado en porciones de 8 MB, con orden de pesos adaptado al motor WebAssembly de spuntly; no se indica formato estandar (safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un sistema ASR basado en FastConformer (una variante de Conformer con atencion eficiente) acoplado a una cabeza de decodificacion TDT, que predice de forma conjunta el token y su duracion. Sobre ese modelo, Moondream aplico una cuantizacion ternaria para obtener `parakeet-redux`, reduciendo la huella de memoria a costa de una posible perdida de precision en la transcripcion.

El repositorio `spuntly/parakeet-redux-web` no reentrena el modelo: solo reempaqueta los pesos ternarios reordenandolos para el motor WebAssembly propio, convierte las escasas matrices densas de 16 a 8 bits, pliega la normalizacion por lotes en las convoluciones depthwise y divide el archivo en trozos de 8 MB para su carga progresiva en el navegador. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens utilizados ni si hubo etapas de ajuste fino o RLHF; esos datos corresponden al modelo de NVIDIA y no se detallan en la model card proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio y video a texto).
- Ejecucion local en el navegador mediante WebAssembly, sin subida de archivos a servidor.
- Carga por porciones de 8 MB, adecuada para entornos web con memoria limitada.
- Procesamiento de archivos de audio y video seleccionados por el usuario en la pagina de spuntly.
- No se documentan capacidades de traduccion, diarizacion, puntuacion, marcas de tiempo ni tool calling en la informacion disponible.
- No se documenta soporte multilingue explicito; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Transcripcion privada en el navegador: integracion en una pagina web que convierte audio o video en texto sin enviar el archivo a ningun servidor, gracias a que los pesos se ejecutan en WebAssembly y el archivo permanece en el cliente.
- Herramientas de accesibilidad para subtitulado: generacion de subtitulos a partir de grabaciones de reuniones o clases directamente en el navegador del usuario, evitando costes de infraestructura y problemas de privacidad.
- Procesamiento en el borde para entornos con conectividad limitada: transcripcion de notas de voz o grabaciones en dispositivos donde no se puede depender de una API en la nube.
- Aplicaciones de periodismo o investigacion con material sensible: transcripcion de entrevistas que no deben salir del equipo del usuario, aprovechando el caracter local del modelo.
- Prototipado de pipelines ASR sin backend: desarrolladores que quieren probar un modelo ASR de tamano moderado (0,6 B de parametros) en una demo web sin desplegar servidores GPU.
- Educacion y demos tecnicas: ejemplo de referencia para mostrar como empaquetar pesos ternarios y trocearlos para un motor WebAssembly, util en cursos de despliegue de modelos en el cliente.
- Integracion en aplicaciones de notas por voz: transcripcion de grabaciones cortas dentro de una PWA, con carga progresiva de los trozos de 8 MB segun se necesiten.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,2 GB en disco y los pesos son ternarios con matrices densas en 8 bits, lo que sugiere una huella de memoria muy reducida, pero no se proporcionan cifras de VRAM ni de RAM.
- GPU recomendadas: no disponible; el objetivo declarado es la ejecucion en el navegador mediante WebAssembly, por lo que no se especifican GPU.
- Compatibilidad con GPU de consumo: no disponible; el diseno apunta a CPU del cliente a traves del navegador, no a GPU dedicada.
- Opciones de despliegue: motor WebAssembly propio de spuntly (la model card menciona "our WebAssembly engine"); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spuntly/parakeet-redux-web | aproximadamente 0,6 B (base) | no disponible | sin benchmarks publicados | CC BY 4.0 | Hugging Face, 0 descargas |
| moondream/parakeet-redux | aproximadamente 0,6 B (base) | no disponible | no disponible en la informacion | CC BY 4.0 | Hugging Face (modelo base) |
| nvidia/parakeet-tdt-0.6b-v3 | aproximadamente 0,6 B | no disponible | no disponible en la informacion | CC BY 4.0 | Hugging Face (modelo original) |

Los tres modelos comparten origen y licencia; la diferencia principal es el nivel de empaquetado: NVIDIA publica el modelo ASR original, Moondream lo convierte a pesos ternarios y spuntly lo reordena y trocea para WebAssembly. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de empaquetado, no un modelo entrenado: cualquier mejora o degradacion de precision respecto al original depende de la cuantizacion ternaria de Moondream y de la conversion a 8 bits de las matrices densas.
- Sin benchmarks publicados: no hay evidencia en la informacion disponible sobre la tasa de error (WER) tras la cuantizacion ternaria ni tras el reempaquetado.
- Idiomas soportados no disponibles: no se puede confirmar que cubra castellano ni que idiomas reconoce.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion a NVIDIA y Moondream y no implica aval de ninguno de los dos (la model card lo indica explicitamente).
- Dependencia de un motor propietario: los pesos estan reordenados para el motor WebAssembly de spuntly, por lo que no son directamente utilizables en frameworks estandar sin reconvertirlos.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede producir texto plausible pero incorrecto en audio ruidoso o con acentos no vistos; no se documentan medidas de mitigacion.
- Sin informacion sobre diarizacion, puntuacion ni marcas de tiempo: si la aplicacion las requiere, habra que anadirlas en postprocesado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spuntly/parakeet-redux-web
- Modelo base (Moondream): https://huggingface.co/moondream/parakeet-redux
- Modelo original (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Pagina de demostracion: https://spuntly.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
