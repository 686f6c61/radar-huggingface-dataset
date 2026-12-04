# NeuR0mancR/Neural-v1.1-24B

## Resumen

Neural-v1.1-24B es un modelo de lenguaje de 23.572 millones de parámetros desarrollado por NeuR0mancR, concebido como base maleable para escritura creativa y roleplay (RP). Se trata de un fine-tuning mediante LoRA (rango 32) y DPO sobre Neural v1, que a su vez es un multi-merge construido sobre Mistral Small 3.2 (24B) en su conversión text-only. La actualización v1.1 no cambia la voz del modelo, sino que pule el comportamiento posterior al merge, restaura el uso de herramientas al nivel del modelo base y mejora la gestión de respuestas fuera de personaje.

El modelo es explícitamente text-only (sin codificador de visión) y está pensado para ser re-fine-tuneado hacia una voz especializada, no para encarnar una ya existente. Su contexto recomendado es de 16k a 32k tokens, con pruebas hasta 64k, aunque el autor advierte que más allá de 32k la capacidad de conectar información relevante se degrada. La licencia es Apache 2.0 y los idiomas declarados son inglés y francés.

Es relevante ahora por su enfoque declaradamente "unaligned": prioriza el realismo narrativo sobre la seguridad o la utilidad, y se distribuye como artefacto de investigación sin alineamiento de seguridad añadido. Esto lo sitúa en un nicho muy concreto de la comunidad de escritura y RP, con advertencias claras sobre moderación y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral Small 3.2, conversión text-only, multi-merge) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16k-32k recomendado; probado hasta 64k (base preentrenada a 32k, extendida a 131k) |
| Tipos de cuantizacion | GGUF disponible (p. ej. Q6_K citado en la model card) |
| Idiomas soportados | Inglés (en), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repo separado |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mistral Small 3.2 de 24B, convertido a text-only por anthracite-core y posteriormente sometido a un multi-merge que da lugar a Neural v1. Sobre esa base, Neural v1.1 aplica un fine-tuning LoRA de rango 32 seguido de DPO con un término de imitación sobre las respuestas elegidas, durante una época, y se fusiona de vuelta en Neural v1. Las respuestas elegidas para el DPO son, siempre que es posible, las del propio Neural, de modo que la voz del modelo se preserva.

El modelo base original fue preentrenado con una ventana de 32k y posteriormente extendido a 131k; el autor recomienda no operar por encima de ~32k porque la deducción de relevancia entre tokens se degrada con la longitud, aunque la localización de hechos concretos no sea problemática. La plantilla de chat es Mistral Tekken, e incluye los tokens de tool-call reparados, que deben conservarse para que el uso de herramientas funcione. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto creativo y narrativo, con foco en escritura de ficción y roleplay.
- Gestión de respuestas fuera de personaje (out-of-character) adecuada al contexto.
- Uso de herramientas restaurado al nivel del modelo base en modo de llamada única de llama.cpp.
- Soporte de tool calling mediante la plantilla Mistral Tekken con tokens reparados.
- Capacidades multilingües limitadas a inglés y francés.
- Modo de razonamiento: no disponible.
- Visión: no disponible (modelo text-only, sin codificador visual).
- Audio: no disponible.
- Agentes multi-paso: no es su propósito; el autor indica que la arquitectura Mistral Small 3 es "más bien promedio" para fines agénticos y de código.

## Casos de uso

- Escritura creativa de ficción: el modelo sirve como base para generar narrativa larga y mantener una voz consistente, gracias a su contexto recomendado de 16k-32k tokens y a su entrenamiento DPO orientado a preservar el estilo.
- Roleplay conversacional multi-turno: su gestión de out-of-character y su ventana de contexto permiten mantener personajes coherentes en sesiones extensas, con la advertencia de no superar los 32k para evitar fugas de información entre personajes.
- Base para fine-tuning especializado: al ser un modelo "renaissance" versátil y no una voz cerrada, es adecuado como punto de partida para que un equipo entrene su propio estilo con LoRA o DPO.
- Asistencia a la escritura con herramientas: integrado en un entorno con MCP y una aplicación de notas, puede buscar información y anotarla durante la generación, en modo de llamada única (sin llamadas paralelas).
- Investigación sobre alineamiento y seguridad: al ser un artefacto "unaligned" declarado, sirve para estudiar comportamientos sin censura en entornos controlados de investigación.
- Generación de diálogos para prototipos de videojuegos o narrativa interactiva: su enfoque en realismo narrativo y temas oscuros lo hace útil para guiones de ficción interactiva, siempre con moderación propia en producción.
- Traducción y escritura bilingüe inglés-francés: dentro de los dos idiomas declarados, puede redactar y adaptar textos creativos en ambas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, ~47 GB (tamaño del repo en safetensors); en cuantización GGUF Q6_K, aproximadamente 20-22 GB; en Q4_K_M, en torno a 14-15 GB (estimaciones a partir del número de parámetros, no confirmadas en la model card).
- GPU recomendadas: A100 80 GB o H100 para precisión completa; RTX 4090 (24 GB) viable en cuantizaciones Q6_K o inferiores; GPUs de 16 GB solo con cuantizaciones agresivas.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q6_K y en GPUs de 16 GB con cuantizaciones Q4 o menores.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), Ollama, vLLM y TGI (el repo declara `text-generation-inference` y `endpoints_compatible`); cuantizaciones GGUF en repo separado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Neural-v1.1-24B | 23,6B | 16k-32k recomendado (probado 64k) | Apache 2.0 | Escritura creativa y RP, unaligned |
| Mistral Small 3.2 (base) | ~24B | 32k nativo (extendido a 131k) | Apache 2.0 | Propósito general, alineado |
| Neural-v1-24B (predecesor) | ~24B | 16k-32k recomendado | Apache 2.0 | Multi-merge creativo, base de v1.1 |

No se dispone de datos de benchmarks para comparar rendimiento numérico con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo "unaligned": no incorpora alineamiento de seguridad y no evita temas de violencia, terror, sexualidad o tensión psicológica oscura; prioriza el realismo narrativo sobre la seguridad.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos de este tamaño y a su uso creativo.
- Contexto: aunque soporta hasta 64k, se recomienda no superar 32k; por encima, la deducción de relevancia y la separación de información entre personajes se degrada.
- Idiomas: solo inglés y francés declarados; no hay soporte verificado de castellano.
- Uso de herramientas: las llamadas paralelas pueden bloquear herramientas sin argumentos; deben mantenerse desactivadas. Es imprescindible conservar el tokenizador y la plantilla de entrenamiento reparados, o las tool calls se rompen.
- No apto para uso agéntico ni de código: el autor lo desaconseja explícitamente por las limitaciones de la arquitectura base.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda implementar moderación y fine-tuning propios antes de exponerlo en herramientas públicas.
- Se distribuye "as-is", sin garantías sobre la seguridad o idoneidad de sus generaciones.
- Conserva "tics" y "slop" heredados del merge; no es un modelo con voz especializada pulida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B
- Versión GGUF: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B-GGUF
- Página de Neural v1 (receta del merge e inspiraciones): https://huggingface.co/NeuR0mancR/Neural-v1-24B
- Mistral AI (modelo base): https://huggingface.co/mistralai
- anthracite-core (conversión text-only): https://huggingface.co/anthracite-core
- TheDrummer (Cydonia): https://huggingface.co/TheDrummer
- ReadyArt (The Omega Directive): https://huggingface.co/ReadyArt
- zerofata (PaintedFantasy): https://huggingface.co/zerofata
- aixonlab (Eurydice): https://huggingface.co/aixonlab
- PocketDoc (Dans-PersonalityEngine): https://huggingface.co/PocketDoc
- CrucibleLab (Loki): https://huggingface.co/CrucibleLab
- Delta-Vector (Austral): https://huggingface.co/Delta-Vector
- BeaverAI: https://huggingface.co/BeaverAI
