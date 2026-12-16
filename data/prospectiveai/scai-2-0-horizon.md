# ProspectiveAI/SCAI-2.0-Horizon

## Resumen

SCAI 2.0 Horizon es un modelo de generacion de texto desarrollado por ProspectiveAI (tambien referida en la model card como Prospective Labs), una laboratorio independiente. Se presenta como la segunda generacion de su familia de "arquitecturas cognitivas", sucesora de un modelo previo denominado Inception, y su principal novedad declarada es una ventana de contexto ampliada que, segun el autor, permite recordar conversaciones de hasta 50 mensajes atras.

El modelo se distribuye en formato GGUF y esta etiquetado como BitNet / 1-bit-LLM, lo que indica pesos de muy baja precision (del orden de 1,58 bits) orientados a inferencia local en hardware de consumo. Los metadatos del Hub registran 2.412.820.480 parametros totales y un tamano de repositorio de 0,9 GB, coherente con pesos extremadamente comprimidos. Soporta ingles y ruso, y su propuesta de valor se centra en privacidad (inferencia 100 % local) y eficiencia energetica.

Es relevante ahora porque representa una tendencia creciente de modelos de baja precision pensados para ejecutarse en portatiles y equipos sin GPU dedicada, aunque la informacion publicada por el autor es escasa y la licencia restringe severamente el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evolucion de BitNet (transformer con pesos de baja precision, segun el autor) |
| Parametros totales | 2.412.820.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en cifras; el autor indica "ventana de atencion ampliada" y memoria de hasta 50 mensajes |
| Tipos de cuantizacion | 1,58-bit (BitNet) y GGUF; no se detallan otras variantes |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | other (propietaria, solo uso personal; requiere contrato escrito para uso comercial) |
| Formato de pesos | GGUF (repositorio de 0,9 GB) |

## Arquitectura y entrenamiento

El autor describe la arquitectura como una "evolucion de BitNet", es decir, un transformer con pesos cuantizados a muy baja precision (1,58 bits), disenado para reducir el consumo energetico y el espacio en disco frente a modelos de precision completa. No se publican detalles sobre el numero de capas, dimensiones del modelo, mecanismo de atencion concreto ni si se emplea atencion lineal o alguna variante especifica para lograr el contexto extendido.

Tampoco hay informacion sobre el corpus de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion supervisada. La model card menciona que la generacion de esta familia se apoya en bibliotecas con soporte de cuantizacion BitNet (forks de `transformers` o `llama.cpp` con soporte de 1,58-bit), pero no aporta informacion sobre el proceso de entrenamiento ni sobre innovaciones tecnicas verificables.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Conversaciones multi-turno con memoria de hasta 50 mensajes atras, segun el autor.
- Procesamiento de documentos largos y dialogos extensos gracias a la ventana de contexto ampliada (sin cifra concreta publicada).
- Inferencia 100 % local, sin envio de datos a la nube.
- Etiquetado como `conversational` y `text-generation` en el Hub.
- No dispone de capacidades multimodales: el autor indica explicitamente que solo procesa texto y que imagen, voz y archivos estan "en planes".
- No se menciona soporte de tool calling, function calling, agentes autonomos ni modo de razonamiento extendido; el autor indica que los agentes autonomos pertenecen a una generacion posterior (Apex).

## Casos de uso

- Asistente conversacional local en portatil: el modelo cabe en 0,9 GB de pesos GGUF y puede ejecutarse sin GPU dedicada, lo que lo hace adecuado para un asistente personal que no envia datos a la nube.
- Procesamiento de documentos largos en ruso o ingles: la ventana de contexto ampliada permite resumir o consultar documentos extensos en local, util en entornos con requisitos de confidencialidad.
- Investigacion personal y experimentacion con modelos de baja precision: util para estudiar el comportamiento de arquitecturas BitNet y comparar calidad frente a modelos de mayor precision.
- Prototipado de chatbots en entornos aislados (air-gapped): al ser completamente local y no requerir conexion, encaja en escenarios de laboratorio o entornos sin acceso a internet.
- Educacion y demostraciones de eficiencia energetica: su bajo consumo lo hace adecuado para mostrar inferencia en hardware modesto en contextos docentes.
- Analisis de conversaciones con requisitos de privacidad: el autor enfatiza que los datos no salen del dispositivo, lo que resulta relevante para prototipos de analisis de texto sensible.
- Nota: el uso comercial, la integracion en SaaS o API de pago y el fine-tuning o destilacion estan prohibidos sin contrato escrito con Prospective Labs, por lo que estos casos quedan restringidos a uso personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en cifras; el repositorio GGUF ocupa 0,9 GB, por lo que la huella de memoria deberia situarse en el orden de 1-2 GB segun la cuantizacion y el contexto usado.
- GPU recomendadas: no se especifican modelos concretos. El autor afirma que funciona en "hardware de consumo" y en portatiles.
- Compatibilidad con GPU de consumo: si, segun el autor, al estar disenado para equipos de consumo; no se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `llama.cpp` con soporte de 1,58-bit y forks de `transformers` con soporte BitNet; el ejemplo de la model card usa `AutoModelForCausalLM` con `trust_remote_code=True`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables publicadas por el autor, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria (modelos BitNet de baja precision como BitNet b1.58 o modelos GGUF de ~2B parametros). Los datos disponibles se limitan al tamano de parametros (2.412.820.480) y al formato GGUF, sin cifras de rendimiento que permitan comparacion.

## Limitaciones y advertencias

- Licencia propietaria restringida a uso personal: prohibido el uso comercial, la integracion en SaaS o API de pago, el fine-tuning, la destilacion y la redistribucion de pesos sin contrato escrito con Prospective Labs.
- Solo soporta ingles y ruso; no hay soporte declarado de castellano ni de otros idiomas.
- No hay datos publicados de entrenamiento, composicion del dataset ni alineacion, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks ni evaluaciones publicadas, no se puede estimar su fiabilidad factual.
- La ventana de contexto ampliada no se cuantifica en tokens; la referencia a "50 mensajes" es cualitativa y dependiente de la longitud de cada mensaje.
- Modelo sin capacidades multimodales (solo texto).
- Sin soporte declarado de tool calling ni de agentes autonomos.
- La model card contiene afirmaciones no verificables y un tono informal; los datos tecnicos son escasos y no hay paper ni evaluacion independiente asociada.
- El numero de descargas (338) y la ausencia de likes sugieren una adopcion muy limitada, lo que reduce la probabilidad de encontrar soporte comunitario o correcciones.

## Enlaces

- Hugging Face: https://huggingface.co/ProspectiveAI/SCAI-2.0-Horizon
- Contacto comercial indicado en la model card: prospectivealabs@gmail.com
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
