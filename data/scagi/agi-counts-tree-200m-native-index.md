# ScAGI/agi-counts-tree-200m-native-index

## Resumen

`ScAGI/agi-counts-tree-200m-native-index` es un artefacto de servicio publicado por ScAGI, no un modelo entrenado de forma independiente. Se trata de un índice de inferencia precompilado, ordenado y sin pérdida, que representa el checkpoint del modelo publicado `ScAGI/agi-counts-tree-200m` (revisión `d1b81d757ce92e9e176165a95fe899833dc49d2d`). Su función es permitir que el Space gratuito del autor ejecute ese mismo checkpoint sin tener que construir el índice en el arranque, lo que reduce el tiempo de inicialización y el coste de cómputo asociado.

El repositorio ocupa 4,0 GB y contiene tres ficheros: `table.bin` (4.000.000.000 bytes), `offsets.bin` (2.056 bytes) y `receipt.json` (119 bytes), cada uno con su hash SHA-256 documentado. El nombre sugiere un modelo basado en conteos (count-based language model) con una estructura de árbol y un tamaño nominal de 200M, aunque la model card no detalla la arquitectura interna, el vocabulario ni el esquema de la tabla.

Es relevante para desarrolladores que quieran reproducir exactamente el comportamiento del modelo original en un entorno de servicio, ya que el índice garantiza una representación determinista del checkpoint. No debe confundirse con un modelo listo para fine-tuning: el propio autor indica explícitamente que no está pensado para reanudar entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo basado en conteos, estructura de árbol, según tags) |
| Parametros totales | 200M (según el nombre del checkpoint referenciado) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | índice binario propio: `table.bin`, `offsets.bin`, `receipt.json` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo subyacente. Los tags del repositorio (`agi-counts`, `count-based-language-model`) apuntan a un paradigma de modelado lingüístico basado en conteos, con una estructura de árbol que probablemente organiza las secuencias o los n-gramas en una tabla ordenada. El fichero `table.bin` de 4.000.000.000 bytes es la representación serializada de esa tabla, y `offsets.bin` contiene los desplazamientos necesarios para indexarla.

No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. El repositorio es un artefacto de servicio derivado del checkpoint `d1b81d757ce92e9e176165a95fe899833dc49d2d` del modelo `ScAGI/agi-counts-tree-200m`; cualquier detalle de entrenamiento debe consultarse en la model card de ese checkpoint original, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto mediante el modelo subyacente `agi-counts-tree-200m`, aunque las capacidades concretas no están documentadas en este repositorio.
- Servicio de inferencia reproducible: el índice permite ejecutar el checkpoint exacto sin reconstruirlo en cada arranque.
- Verificación de integridad mediante hashes SHA-256 publicados para los tres ficheros.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documentan capacidades multilingües ni un conjunto de idiomas soportados.

## Casos de uso

- Despliegue del Space oficial: el caso de uso principal es alimentar el Space gratuito de ScAGI con el índice precompilado, evitando el coste de construir la tabla en el arranque y reduciendo el tiempo hasta la primera inferencia.
- Reproducción de resultados: un investigador puede cargar `table.bin` y `offsets.bin` junto con el checkpoint original para verificar que las salidas coinciden exactamente con las del servicio publicado, gracias al hash SHA-256 documentado.
- Auditoría de integridad: el fichero `receipt.json` y los hashes permiten comprobar que el índice no ha sido alterado antes de usarlo en un pipeline de evaluación.
- Servicio de bajo coste en CPU: al tratarse de una representación tabular ordenada de un modelo de 200M, es adecuado para entornos sin GPU donde se prioriza la latencia de arranque sobre la calidad generativa.
- Benchmarking de modelos basados en conteos: sirve como referencia fija para comparar el comportamiento del modelo `agi-counts-tree-200m` frente a alternativas neuronales en tareas de lenguaje acotadas.
- Docencia y demostraciones: permite montar una demo ligera del modelo sin necesidad de infraestructura de entrenamiento ni de reconstrucción de índices.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 4,0 GB en disco, por lo que se necesita al menos ese espacio libre para cargar el índice.
- GPU recomendadas: no disponible. Al no documentarse la arquitectura ni el runtime, no puede estimarse el perfil de memoria de GPU.
- ¿Cabe en GPU de consumo? No disponible. El tamaño del índice (4 GB) sugiere que podría residir en GPUs con 8 GB o más de VRAM si el runtime lo permite, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: el autor menciona un Space gratuito de Hugging Face como entorno de ejecución; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (modelos basados en conteos con índice precompilado) ni alternativas neuronales de 200M con las que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo independiente: es un índice de servicio del checkpoint `agi-counts-tree-200m`; no debe tratarse como un modelo nuevo ni como base para fine-tuning.
- El autor indica explícitamente que no está pensado para reanudar entrenamiento.
- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribución.
- Idiomas soportados no disponibles: no puede garantizarse cobertura multilingüe.
- Arquitectura y contexto no documentados: dificulta estimar calidad, sesgos y riesgos de alucinación.
- Riesgo de desalineación con el checkpoint: si el checkpoint original cambia de revisión, el índice deja de ser válido; el autor fija la revisión `d1b81d757ce92e9e176165a95fe899833dc49d2d`.
- Dependencia de formato propietario: `table.bin` y `offsets.bin` requieren el runtime de ScAGI; no son pesos estándar en safetensors ni GGUF.
- Sin descargas ni likes registrados en el momento de la consulta, lo que limita la evidencia comunitaria sobre su funcionamiento en producción.

## Enlaces

- Repositorio del índice: https://huggingface.co/ScAGI/agi-counts-tree-200m-native-index
- Modelo original referenciado: https://huggingface.co/ScAGI/agi-counts-tree-200m
- Revisión del checkpoint: `d1b81d757ce92e9e176165a95fe899833dc49d2d`
