# pebble-labs/Pebble-25M-Chat-GGUF

## Resumen

Pebble-25M-Chat-GGUF es una cuantización en formato GGUF del modelo Pebble-25M-Chat, un modelo de lenguaje conversacional de muy pequeno tamano (24.486.710 parametros, aproximadamente 24,5 millones) desarrollado originalmente por bascilly AI y redistribuido por pebble-labs. El modelo emplea una arquitectura Mamba2, un modelo de espacio de estados (SSM) en lugar del transformer clasico, lo que en principio permite una inferencia con coste lineal respecto a la longitud de secuencia. Su reducido tamano lo situa en la categoria de modelos ultra-ligeros, pensados para entornos con recursos muy limitados.

La relevancia de este modelo reside en su caracter experimental y de nicho: con apenas 24,5 millones de parametros y una licencia Apache 2.0, es un candidato para pruebas de concepto, prototipado rapido y despliegue en dispositivos de borde, aunque su capacidad conversacional real es muy limitada en comparacion con modelos de miles de millones de parametros. La model card es extremadamente escasa y no aporta informacion sobre datos de entrenamiento, contexto o idiomas.

Cabe senalar que la busqueda web no ha devuelto informacion tecnica relevante sobre este modelo concreto: los resultados obtenidos corresponden al reloj inteligente Pebble y a definiciones de diccionario, no al modelo de IA. Por tanto, gran parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (modelo de espacio de estados, segun tag de la model card) |
| Parametros totales | 24.486.710 (aprox. 24,5 M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La unica informacion fiable sobre la arquitectura es el tag `mamba2` de la model card, que indica el uso de Mamba2, una familia de modelos de espacio de estados selectivos con decaimiento escalar, disenada como alternativa eficiente a la atencion cuadratica de los transformers. Esto implica, en teoria, un coste de inferencia y memoria lineal con la longitud de secuencia, si bien no se dispone de detalles sobre el numero de capas, la dimension del estado oculto ni la configuracion exacta del bloque SSM.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino supervisado, RLHF o DPO. El sufijo "Chat" sugiere un ajuste para conversacion, pero no hay datos que lo confirmen mas alla del nombre. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion hibridos.

## Capacidades

- Generacion de texto conversacional basica, segun el sufijo "Chat" del nombre del modelo.
- No se documentan capacidades de razonamiento avanzado, matematicas o codigo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de pipelines de inferencia GGUF: permite validar rapidamente el flujo de carga y ejecucion con llama.cpp u Ollama en un modelo de 0,1 GB, antes de escalar a modelos mayores.
- Pruebas de concepto en dispositivos de borde: su tamano de 24,5 M de parametros y su formato GGUF lo hacen apto para experimentar en hardware con memoria muy limitada (microcontroladores de gama alta, SBC).
- Evaluacion comparativa de arquitecturas SSM frente a transformers: util en investigacion para medir el comportamiento de Mamba2 a escala reducida en tareas de lenguaje.
- Generacion de respuestas cortas en demos interactivas: puede emplearse como componente de ejemplo en tutoriales o notebooks sobre despliegue de modelos GGUF.
- Filtrado o clasificacion de texto muy simple: con ajuste adicional, podria servir como base para tareas de etiquetado ligero, aunque sin garantias de calidad.
- Docencia y formacion: sirve como ejemplo didactico de un modelo conversacional minimo con licencia permisiva para explicar cuantizacion y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantizacion razonable, dado el tamano del repo (0,1 GB) y los 24,5 M de parametros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable la inferencia en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. vLLM y TGI no estan garantizados para arquitecturas Mamba2, por lo que su uso requeriria verificacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables de la misma categoria (Mamba2 de ~25 M de parametros) en la informacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia: sin datos de entrenamiento, contexto ni idiomas, lo que impide evaluar sesgos o calidad real.
- Riesgo elevado de alucinacion y respuestas incoherentes dado el reducido tamano (24,5 M de parametros).
- Capacidad conversacional muy limitada; no apto para tareas de produccion que requieran precision.
- Idiomas soportados no documentados; el rendimiento en castellano es desconocido.
- Requiere `custom_code` (segun los tags), lo que implica dependencias adicionales para cargar el modelo en algunos entornos.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias del autor sobre el comportamiento del modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pebble-labs/Pebble-25M-Chat-GGUF
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-25M-Chat-GGUF
- No se han encontrado enlaces adicionales relevantes (papers, blogs, repos o demos) en la busqueda web.
