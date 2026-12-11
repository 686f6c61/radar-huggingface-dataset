# shibatch/tinygemma4moe3m

## Resumen

Tiny Gemma 4 MoE 3M es un modelo de lenguaje de juguete publicado por el desarrollador shibatch, diseñado para probar las rutas de inferencia de la arquitectura Gemma 4 y la decodificación especulativa basada en predicción multi-token (MTP). No es un modelo de propósito general: es una herramienta de validación técnica de 3,17 millones de parámetros en su variante base y 271.572 parámetros en su variante asistente, entrenada exclusivamente con el dataset TinyStories para continuar historias cortas en inglés.

El modelo se distribuye en dos componentes emparejados: una base MoE y un asistente (assistant) que propone tokens candidatos que la base verifica, siguiendo el esquema de decodificación especulativa. Ambos se entrenaron desde cero durante una época sobre TinyStories y comparten vocabulario. El repositorio incluye pesos en safetensors y GGUF, con soporte para Transformers 5.14.1 y llama.cpp.

Su relevancia es acotada pero concreta: sirve como banco de pruebas reproducible para desarrolladores que quieran validar implementaciones de Gemma 4, del mecanismo MTP o de la integración de asistentes de decodificación especulativa en llama.cpp, sin necesidad de infraestructura pesada. No debe confundirse con los modelos Gemma de Google de escala real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), con asistente emparejado para decodificacion especulativa MTP |
| Parametros totales | 271.572 (asistente); 3.176.744 (base, segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (valor usado en la configuracion de llama-server de ejemplo) |
| Tipos de cuantizacion | F16 y Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 en configuracion MoE para la base, con un asistente de cuatro capas que propone tokens para que la base los verifique (decodificacion especulativa MTP, con tres pasos de borrador). La base y el asistente se entrenaron conjuntamente desde cero durante una epoca sobre el dataset roneneldan/TinyStories, con 2.119.719 historias procesadas en 2.465.698 bloques empaquetados de 256 tokens, 77.054 actualizaciones del optimizador y un tamano de lote efectivo de 32. El entrenamiento se realizo en FP32 con una tasa de aprendizaje de 0,0002.

La innovacion tecnica destacable es la integracion del mecanismo MTP en un modelo de escala minima, lo que permite validar el flujo completo de propuesta-verificacion de tokens con recursos triviales. El asistente propone tokens que la base verifica, y la aceptacion del borrador varia segun el prompt y los ajustes de decodificacion. Los dos formatos GGUF de la base coincidieron con la salida greedy no asistida en las cinco pruebas registradas en validation.json.

## Capacidades

- Continuacion de historias cortas en ingles, entrenado especificamente sobre TinyStories.
- Generacion de texto con decodificacion greedy y con decodificacion especulativa MTP.
- Soporte de asistente de borrador (draft model) para acelerar la decodificacion en llama.cpp mediante `--spec-type draft-mtp`.
- Integracion con Transformers 5.14.1 mediante `Gemma4ForCausalLM` y `Gemma4AssistantForCausalLM`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Validacion de la ruta de inferencia de Gemma 4 en Transformers: sirve para comprobar que la version 5.14.1 carga y ejecuta correctamente `Gemma4ForCausalLM` sin necesidad de pesos de gran escala.
- Prueba de decodificacion especulativa MTP en llama.cpp: permite verificar que una build con soporte de asistentes Gemma 4 y `--spec-type draft-mtp` funciona de extremo a extremo con un modelo minimo.
- Benchmark de aceptacion de borradores: util para medir la tasa de aceptacion del asistente bajo distintas configuraciones de `--spec-draft-n-max` y prompts, comparando con la salida greedy no asistida.
- Educacion y demostracion de arquitecturas MoE: su tamano permite inspeccionar pesos, capas y flujo de tokens en un entorno controlado.
- Pruebas de integracion en CI/CD para pipelines de inferencia: al ocupar pocos recursos, puede ejecutarse en cualquier maquina para validar que un despliegue de llama-server arranca y responde en el endpoint `/completion`.
- Generacion de historias sinteticas para pruebas de sistemas de continuacion de texto: util como generador de datos de baja calidad para tests de formateo y tokenizacion.
- Verificacion de compatibilidad de tokenizadores: al compartir vocabulario base y asistente, sirve para probar la coherencia del tokenizer entre ambos componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo registra que ambos formatos GGUF de la base coincidieron con la salida greedy no asistida en las cinco pruebas incluidas en validation.json, y que la aceptacion del borrador varia segun el prompt y los ajustes de decodificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (3,17 M de parametros base mas 0,27 M del asistente); menos de 0,5 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU consumer moderna; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con suficiente memoria compartida; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (llama-server con soporte de asistentes Gemma 4), Transformers 5.14.1, y presumiblemente Ollama si se convierte el GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles de forma numerica; al ser un modelo de millones de parametros, la latencia es despreciable y el cuello de botella es el propio proceso de decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiny Gemma 4 MoE 3M | 3,17 M (base) + 0,27 M (asistente) | 512 | MIT | Hugging Face |
| TinyStories-1M (varios autores) | ~1 M | variable | variable | Hugging Face |
| Modelos Gemma de Google (2B, 7B) | 2-7 B | 8K o mas | Gemma license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de juguete: no es adecuado para produccion ni para tareas de proposito general.
- Entrenado solo con TinyStories, por lo que genera texto simple de historias cortas y puede producir repeticiones e incoherencias.
- Solo soporta ingles.
- Contexto limitado a 512 tokens en la configuracion documentada.
- Riesgo de alucinacion alto por la naturaleza y el tamano del modelo.
- La aceptacion del borrador del asistente varia segun el prompt y los ajustes de decodificacion, por lo que la aceleracion no es garantizada.
- Requiere una build de llama.cpp que soporte asistentes Gemma 4 y `--spec-type draft-mtp`; las builds estandar pueden no funcionar.
- Licencia MIT permite uso comercial, pero el modelo no es funcionalmente util para ello.
- No se han documentado sesgos especificos; al entrenarse solo con TinyStories, hereda las caracteristicas de ese corpus sintetico.

## Enlaces

- Hugging Face: https://huggingface.co/shibatch/tinygemma4moe3m
- Dataset de entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
- Metadata de entrenamiento: artifact_metadata.json (en el repositorio)
- Muestras de generacion: eval_text_generation.json (en el repositorio)
- Configuracion de entrenamiento MTP: mtp/training_args.json (en el repositorio)
- Validacion MTP: mtp/validation.json (en el repositorio)
