# NeuR0mancR/Neural-v1.1-24B

## Resumen

Neural-v1.1-24B es un modelo de lenguaje de 24 mil millones de parametros desarrollado por NeuR0mancR, orientado a escritura creativa y roleplay. Se trata de un finetune de Neural-v1-24B, que a su vez es un multi-merge sobre Mistral Small 3.2 (24B) en su conversion text-only. La version 1.1 aplica un LoRA de rango 32 con DPO (con termino de imitacion sobre las respuestas elegidas) durante una epoca, y luego fusiona los pesos de vuelta en el modelo base.

El objetivo declarado de esta actualizacion es triple: suavizar los artefactos introducidos por el multi-merge sin alterar la "voz" del modelo, restaurar la capacidad de uso de herramientas (tool calling) al nivel del modelo base, y mejorar la gestion de respuestas fuera de personaje (out-of-character). Es relevante porque demuestra un flujo de trabajo reproducible de post-entrenamiento (merge + LoRA + DPO) sobre un modelo de 24B, con pesos abiertos y cuantizaciones GGUF publicadas.

Arquitectura transformer densa derivada de Mistral Small 3.2, ventana de contexto recomendada de 16k a 32k tokens (probada hasta 64k, aunque el modelo original soporta 131k). Solo texto, sin codificador de vision. Idiomas soportados: ingles y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Mistral Small 3.2, conversion text-only, multi-merge) |
| Parametros totales | 24B (segun la denominacion del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16k-32k recomendado; probado hasta 64k; ventana original de 131k |
| Tipos de cuantizacion | GGUF (Q6_K mencionado en la documentacion); otras variantes en el repo GGUF |
| Idiomas soportados | Ingles, frances |
| Licencia | other (mixed-lineage); uso comunitario y de investigacion, revisar licencias de los componentes |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Mistral Small 3.2 (24B), una transformer densa que fue convertida a text-only por anthracite-core y posteriormente sometida a un multi-merge que combina contribuciones de Cydonia (TheDrummer), The Omega Directive (ReadyArt) y Pai (zerofata), entre otros componentes listados en la pagina de Neural v1. Sobre esa base, la version 1.1 aplica un LoRA de rango 32 entrenado con DPO y un termino de imitacion sobre las respuestas elegidas, durante una epoca, y se fusiona de nuevo en Neural v1.

Las respuestas elegidas para el DPO son, siempre que sea posible, generaciones del propio Neural v1, de modo que la voz del modelo se preserva durante el ajuste. La plantilla de chat es Mistral Tekken, con los tokens de tool calling reparados. No se documenta el volumen de tokens de entrenamiento ni la composicion exacta del dataset. No hay codificador de vision ni capacidades multimodales.

## Capacidades

- Generacion de texto creativo: narrativa, ficcion, dialogos y prosa en ingles y frances.
- Roleplay multi-turno con gestion de personajes y respuestas fuera de personaje (out-of-character) mejorada respecto a v1.
- Tool calling / function calling a nivel del modelo base, en modo de llamada unica por defecto (llama.cpp).
- Razonamiento narrativo y mantenimiento de coherencia dentro de ventanas de 16k-32k tokens.
- Capacidad multilingue limitada a ingles y frances.
- No dispone de vision, audio ni modo de pensamiento explicito.
- No esta disenado para uso agentico ni para generacion de codigo.

## Casos de uso

- Escritura creativa asistida: el modelo sirve como base "renacentista" para generar prosa, dialogos y escenas narrativas en ingles o frances dentro de ventanas de 16k-32k tokens, manteniendo un estilo versatil que el usuario puede ajustar con prompting o un finetune posterior.
- Roleplay interactivo: gracias a la mejora en la gestion out-of-character y a la ventana recomendada de 16k-32k tokens, puede sostener conversaciones multi-turno con personajes consistentes en aplicaciones de entretenimiento.
- Base para finetunes especializados: el autor lo plantea explicitamente como un modelo maleable de 24B sobre el que aplicar LoRA/DPO adicionales para fijar una voz o un dominio concreto.
- Generacion aumentada con herramientas en flujos de escritura: tool calling permite conectar un MCP de busqueda de informacion o una aplicacion de notas para enriquecer el contexto sin superar el limite de atencion recomendado.
- Investigacion sobre post-entrenamiento: la receta publicada (multi-merge + LoRA rank 32 + DPO con termino de imitacion) es un caso de estudio reproducible para investigadores que estudian fusiones y alineacion ligera.
- Aplicaciones de narrativa interactiva con RAG: combinando sumarizacion y notas para extender la base de conocimiento manteniendo un contexto de inferencia de 16k, se puede usar en motores de historia ramificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP16/BF16, aproximadamente 48 GB para los 24B de parametros mas overhead (el repo ocupa 47,2 GB). En Q6_K, entorno a 20-22 GB; en Q4_K, aproximadamente 14-15 GB (estimaciones estandar para un modelo denso de 24B, no datos proporcionados por el autor).
- GPU recomendadas: A100 80 GB o H100 para FP16 y ventanas largas; una RTX 4090 (24 GB) puede ejecutar cuantizaciones Q6_K/Q5/Q4 con ventanas cortas.
- Cabe en GPU de consumo: si, en cuantizaciones GGUF de 4-6 bits en tarjetas de 24 GB; en tarjetas de 12-16 GB solo cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: transformers, text-generation-inference (el repo es endpoints-compatible), llama.cpp / llama-server (la model card incluye un ejemplo con `--jinja -c 32768 --temp 1 --min-p 0.02`), Ollama a partir de los GGUF, vLLM presumiblemente por compatibilidad con Mistral Small, aunque no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Neural-v1.1-24B | 24B denso | 32k recomendado, probado 64k | Escritura creativa y roleplay | other (mixed-lineage) | Finetune DPO de Neural v1; solo en y fr |
| Neural-v1-24B | 24B denso | 32k recomendado | Escritura creativa y roleplay | other (mixed-lineage) | Modelo base directo de esta version |
| Mistral Small 3.2 | 24B denso | 131k | Proposito general, text-only | Apache 2.0 (segun el autor original) | Referencia arquitectonica; no incluye ajuste para roleplay |
| Cydonia (TheDrummer) | 24B denso | variable | Roleplay y creativo | revisar repositorio | Componente integrado en el merge de Neural |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- Modelo sin alineacion de seguridad: hereda de componentes poco o nada censurados y prioriza el realismo narrativo sobre la utilidad o la seguridad. No evita temas de violencia, terror, sexualidad o tension psicologica.
- Riesgo de alucinacion: no se han publicado evaluaciones; al ser un modelo de escritura, la fidelidad factica no es su prioridad.
- Ventana de atencion: usar por encima de 32k degrada la capacidad de relacionar informacion entre escenas; se documentan filtraciones de informacion entre personajes ("mindreading") al crecer la ventana.
- Idiomas: solo ingles y frances; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Uso agentico y codigo: el propio autor advierte que esta arquitectura es "media" para agentes y programacion; no debe esperarse un rendimiento competitivo en esas tareas.
- Tool calling: con llamadas paralelas activadas, las herramientas sin argumentos pueden bloquearse; conviene desactivar las llamadas paralelas. Si se reemplaza el tokenizador o la plantilla de chat de la release, el tool calling se rompe.
- Licencia: `other` (mixed-lineage). Algunos modelos fusionados no tienen licencia explicita; cualquier despliegue comercial requiere revisar los repositorios de origen.
- Produccion: el autor recomienda implementar moderacion o un finetune propio antes de exponer el modelo en herramientas publicas; se distribuye "as-is" sin garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B
- Modelo base (Neural v1): https://huggingface.co/NeuR0mancR/Neural-v1-24B
- Cuantizaciones GGUF: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B-GGUF
- Mistral AI (modelo de origen): https://huggingface.co/mistralai
- anthracite-core (conversion text-only): https://huggingface.co/anthracite-core
- TheDrummer (Cydonia): https://huggingface.co/TheDrummer
- ReadyArt (The Omega Directive): https://huggingface.co/ReadyArt
- zerofata (Pai): https://huggingface.co/zerofata
