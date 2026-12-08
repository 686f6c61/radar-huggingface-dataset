# pebble-labs/Pebble-25M-Chat-MLX

## Resumen

Pebble-25M-Chat-MLX es un modelo de lenguaje conversacional de muy pequeno tamano (24.486.710 parametros) publicado por pebble-labs en Hugging Face. Se trata de un fine-tune del modelo bascilly-ai/Pebble-25M-Chat-MLX, que a su vez pertenece a la familia "Pebble" de bascilly AI. La informacion disponible sobre el modelo es extremadamente limitada: la model card es practicamente un placeholder y los resultados de busqueda web no contienen informacion tecnica relevante sobre el modelo (los enlaces encontrados corresponden al smartwatch Pebble, sin relacion con este proyecto).

El modelo esta etiquetado con la arquitectura mamba2, lo que lo situa en la familia de modelos de espacio de estados (SSM) en lugar de los transformers clasicos. El sufijo "MLX" indica que los pesos estan preparados para el framework MLX de Apple, orientado a inferencia en hardware Apple Silicon. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Por su tamano (aproximadamente 25 millones de parametros), el modelo es adecuado para experimentacion, prototipado rapido y despliegue en dispositivos con recursos muy limitados. No debe confundirse con un modelo de proposito general: su capacidad conversacional y de razonamiento sera necesariamente limitada en comparacion con modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (modelo de espacio de estados, SSM) |
| Parametros totales | 24.486.710 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La unica informacion fiable sobre la arquitectura proviene de las etiquetas del repositorio: mamba2, pebble y custom_code. Mamba2 es una evolucion de los modelos de espacio de estados estructurados que sustituye la atencion cuadratica por recurrencias selectivas con complejidad lineal en la longitud de secuencia. Esto los hace especialmente eficientes para secuencias largas y para inferencia en dispositivos con poca memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El tag custom_code indica que el modelo requiere codigo personalizado para cargarse, probablemente implementaciones especificas de Mamba2 en MLX. El modelo base es bascilly-ai/Pebble-25M-Chat-MLX, del que tampoco hay documentacion publica accesible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (chat), segun indica el nombre del modelo.
- Arquitectura Mamba2 con complejidad lineal, potencialmente adecuada para secuencias largas.
- Compatibilidad con MLX, el framework de Apple para inferencia en chips M1/M2/M3/M4.
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponible.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Prototipado de pipelines de chat en local: por su tamano minimo (menos de 25 MB en precision completa), permite iterar rapidamente en un Mac con MLX sin necesidad de GPU dedicada.
- Experimentacion educativa con arquitecturas Mamba2: util para estudiar el comportamiento de SSM en tareas conversacionales con un coste computacional minimo.
- Pruebas de integracion en aplicaciones MLX: sirve como modelo de sustitucion (mock) para validar codigo de inferencia antes de escalar a modelos mayores.
- Despliegue en dispositivos Apple Silicon con restricciones de memoria: cabe holgadamente en cualquier Mac moderno y puede ejecutarse en CPU/GPU integrada.
- Investigacion sobre fine-tuning de modelos pequenos: su tamano permite experimentar con tecnicas de ajuste en hardware consumer.
- Generacion de respuestas simples en entornos embebidos o demos: adecuado para chatbots de baja complejidad donde la latencia y el consumo sean criticos.
- No se recomienda para tareas que requieran razonamiento complejo, codigo, matematicas o conocimiento factual extenso, dada la ausencia de benchmarks y su reducido tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en precision completa (fp32), dado que el modelo tiene ~24,5 M de parametros. En fp16 o bf16, aproximadamente 50 MB.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o superior) mediante MLX. Tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer, incluidas integradas; no requiere GPU dedicada.
- Opciones de despliegue: MLX (framework nativo para el que esta preparado). No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; el tag custom_code sugiere que la carga requiere codigo especifico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria. Los modelos Mamba2 de ~25M de parametros no son comunes en el ecosistema publico, y no se han encontrado alternativas documentadas en la informacion proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe datos de entrenamiento, contexto, idiomas ni comportamiento esperado.
- Riesgo elevado de alucinacion y respuestas incoherentes por el reducido tamano del modelo (24,5 M de parametros).
- No hay informacion sobre sesgos; a priori, un modelo de este tamano y sin documentacion puede reproducir sesgos de sus datos de entrenamiento sin filtros conocidos.
- Longitud de contexto desconocida; no se puede garantizar el manejo de conversaciones multi-turno largas.
- Requiere codigo personalizado (custom_code) para su carga, lo que anade friccion de integracion.
- Orientado a MLX: su uso fuera del ecosistema Apple puede requerir conversion de pesos no documentada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y documentacion hace desaconsejable su uso en produccion sin evaluacion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pebble-labs/Pebble-25M-Chat-MLX
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-25M-Chat-MLX
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web realizada.
