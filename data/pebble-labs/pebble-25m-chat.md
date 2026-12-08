# pebble-labs/Pebble-25M-Chat

## Resumen

Pebble-25M-Chat es un modelo de lenguaje de muy pequeno tamano (24,49 millones de parametros) publicado por pebble-labs como un fine-tune del modelo bascilly-ai/Pebble-25M-Chat. Se distribuye bajo licencia Apache 2.0 y en formato safetensors, con un repositorio de apenas 0,1 GB. La model card es extremadamente escueta: se limita a una linea de atribucion a bascilly AI y a las etiquetas del repositorio, sin descripcion de capacidades, datos de entrenamiento ni resultados.

La etiqueta `mamba2` presente en el repositorio sugiere que el modelo se basa en una arquitectura de espacio de estados (SSM) del tipo Mamba 2 en lugar de un transformer clasico, lo que seria coherente con su tamano reducido y su orientacion a eficiencia. No obstante, la informacion proporcionada no confirma detalles de arquitectura, contexto ni composicion del dataset.

Por su escala (25M de parametros), el modelo debe entenderse como un experimento de investigacion o un componente para tareas muy acotadas, no como un asistente conversacional de proposito general. Su relevancia actual es limitada y practicamente toda la informacion tecnica relevante esta marcada como no disponible en las fuentes consultadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba 2 (segun etiqueta del repositorio; no confirmado en model card) |
| Parametros totales | 24.486.710 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica referencia arquitectonica es la etiqueta `mamba2` del repositorio, que apunta a un modelo de espacio de estados con atencion selectiva y mecanica de convolucion, disenado para inferencia lineal en la longitud de secuencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El modelo es un fine-tune declarado sobre bascilly-ai/Pebble-25M-Chat (el campo `base_model` apunta tanto a la relacion base como a la de finetune). No se detalla que datos adicionales se usaron en este ajuste ni que hiperparametros se aplicaron.

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje, aunque no documentada.
- Razonamiento y matematicas: no documentado; por escala, muy limitado.
- Generacion de codigo: no documentado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion academica con arquitecturas SSM: el modelo puede servir como banco de pruebas de bajo coste para estudiar el comportamiento de Mamba 2 a escala de 25M de parametros.
- Fine-tuning educativo: su tamano permite entrenar y ajustar en una unica GPU de consumo, util para cursos y talleres sobre entrenamiento de modelos.
- Generacion de texto acotada en dispositivos: por su reducido peso (0,1 GB), podria desplegarse en entornos con memoria muy limitada para tareas de completado simple, siempre que se valide su calidad.
- Prototipado de pipelines de inferencia: util para probar integraciones con vLLM, llama.cpp u otros runners antes de escalar a modelos mayores.
- Investigacion sobre destilacion y compresion: como modelo pequeno derivado de otro, sirve de referencia en estudios de reduccion de parametros.
- Pruebas de robustez y evaluacion de sesgos a pequena escala: permite iterar rapidamente en metodologias de evaluacion sin coste computacional significativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en precision completa (24,49M de parametros); en la practica cabe en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier modelo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: no se documentan; al usar `custom_code`, es probable que requiera cargar el codigo remoto del repositorio. La compatibilidad con vLLM, llama.cpp u Ollama no esta confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pebble-25M-Chat (pebble-labs) | 24,49M | no disponible | Apache 2.0 | Hugging Face |
| bascilly-ai/Pebble-25M-Chat | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ~25M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos, por lo que no pueden evaluarse de antemano.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el reducido tamano del modelo.
- Longitud de contexto e idiomas soportados no declarados; no debe asumirse soporte multilingue ni ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones hace desaconsejable su uso en produccion sin validacion previa.
- El uso de `custom_code` implica ejecutar codigo remoto del repositorio; conviene revisarlo antes de cargar el modelo.
- El repositorio registra 0 descargas y 0 likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- No hay informacion sobre el proceso de entrenamiento ni sobre posibles datos con derechos de autor en el dataset.

## Enlaces

- Hugging Face: https://huggingface.co/pebble-labs/Pebble-25M-Chat
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-25M-Chat
