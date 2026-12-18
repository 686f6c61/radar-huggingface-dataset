# superbird-labs/l-42-galaxy-guide

## Resumen

Drifter (identificador `superbird-labs/l-42-galaxy-guide`) es un modelo de lenguaje de 0,8 mil millones de parametros desarrollado por Superbird Labs, obtenido mediante ajuste fino (LoRA) del modelo base `unsloth/Qwen3.5-0.8B`. Su proposito es especializarse en explicaciones estructuradas de cualquier tema en cinco apartados fijos (que es, por que importa, como funciona, ejemplo sencillo y conclusion clave), disenado para funcionar en local sin conexion en dispositivos de gama baja.

El modelo hereda la arquitectura hibrida de Qwen3.5, con 18 capas de DeltaNet con compuerta y 6 capas de atencion completa en proporcion 3:1, lo que reduce el coste computacional frente a un transformer de atencion completa. Con pesos publicados en Apache-2.0, cuantizaciones GGUF desde 493 MB y soporte para MLX en Apple Silicon, esta orientado a despliegues en portatiles, moviles y Raspberry Pi.

Su relevancia actual radica en ser un ejemplo de ajuste fino de bajo coste con receta y prompt publicos, pensado para integrarse como componente de explicacion dentro de aplicaciones sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 18 capas gated DeltaNet + 6 capas de atencion completa (proporcion 3:1), base Qwen3.5 |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 (GGUF); BF16 (safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M, Q8_0, F16) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-0.8B` y se ajusta mediante LoRA sobre el dataset `cetusian/atlas-pages`. La arquitectura base combina capas de DeltaNet con compuerta (un mecanismo de estado lineal con compuerta) y capas de atencion completa en proporcion 3:1, lo que permite una inferencia mas eficiente en memoria que un transformer clasico de atencion completa. El ajuste se realizo con la libreria Unsloth, y los pesos finales se distribuyen tanto en safetensors (BF16) como en GGUF en tres niveles de cuantizacion.

La model card no detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO. Si se documenta que el prompt de sistema exacto y la receta de entrenamiento son publicos, y que el modelo se entrena para responder siempre con una estructura de cinco apartados. En la evaluacion de campo del 4 de diciembre de 2026, con prompt de sistema identico y decodificacion greedy, el modelo ajustado corrigio errores de definicion del modelo base (por ejemplo, en la explicacion del entrelazamiento cuantico).

## Capacidades

- Generacion de texto en ingles con estructura fija de cinco apartados: definicion, importancia, mecanismo, ejemplo y conclusion.
- Explicaciones adaptadas a distintos modos: "explicar como a un nino", "que se suele entender mal sobre..." y "solo con una analogia".
- Razonamiento basico y sintesis de conceptos cientificos, tecnicos y generales.
- Capacidad de seguir prompts de sistema que definen el formato de salida.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Monolingue en ingles; no se documenta soporte multilingue.
- No dispone de vision, audio ni modo de razonamiento extendido (la model card indica `enable_thinking=False` en el ejemplo de MLX).

## Casos de uso

- Tutor sin conexion en portatil o movil: el modelo genera explicaciones de cinco apartados sobre cualquier tema sin cuenta ni internet, con cuantizacion Q4_K_M de 493 MB apta para dispositivos con poca RAM.
- Integracion como explicador dentro de una aplicacion: se distribuye como GGUF junto al contenido de la app para que los lectores pregunten sobre terminos o conceptos, con un coste de almacenamiento inferior a 500 MB.
- Companero de estudio: responde en modos predefinidos ("explicar como a un nino", "que se suele entender mal", "solo una analogia") utiles para repasar conceptos antes de un examen.
- Generacion de fichas divulgativas: produce resumenes estructurados en cinco bloques que pueden servir como borrador para articulos, guiones o material didactico.
- Prototipado en Raspberry Pi o dispositivos edge: el modelo cabe en un entorno con recursos muy limitados y permite validar flujos de explicacion sin infraestructura de servidor.
- Base para ajuste fino adicional: al estar bajo Apache-2.0 y con receta publica, un equipo puede reentrenarlo con LoRA sobre su propio corpus de divulgacion tecnica.
- Evaluacion de calidad de explicaciones: el formato fijo facilita comparar salidas de distintos modelos o versiones mediante metricas de estructura y cobertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion documentada es una prueba de campo cualitativa del 4 de diciembre de 2026, con decodificacion greedy y prompt de sistema identico, que compara el modelo base con Drifter en la pregunta "Explain quantum entanglement like I'm 5". El modelo base describio una caja de bolas magicas (sin explicar el entrelazamiento) y Drifter ofrecio una definicion correcta seguida de los cinco apartados. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q4_K_M, 0,8 GB en Q8_0, 1,5 GB en F16 y 1,7 GB en BF16 (safetensors), segun los tamanos de archivo publicados.
- GPU recomendadas: no se documentan GPU especificas; el modelo esta pensado para Apple Silicon mediante MLX y para CPU en dispositivos edge.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM para BF16 o 1 GB para Q4_K_M; tambien en CPU.
- Opciones de despliegue: MLX (`mlx-lm`) en Apple Silicon, `transformers` con PyTorch, llama.cpp y Ollama mediante los GGUF, y el Space de Hugging Face para pruebas.
- Latencia y throughput estimados: no disponibles. La model card menciona ejecucion en MacBook, iPhone a traves de Ollama y Raspberry Pi, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Drifter (este modelo) | 0,8B | no disponible | Apache-2.0 | safetensors, GGUF, MLX | Ajuste LoRA de Qwen3.5-0.8B, especializado en explicaciones en cinco apartados, solo ingles |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible en esta ficha | safetensors | Modelo base sin ajuste; no sigue el formato de cinco apartados |
| Alternativas de 0,5-1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de que el modelo puede equivocarse con confianza; en una prueba llamo "purposeful" a la evolucion. No debe usarse como oraculo en temas donde la precision sea critica.
- Solo ingles: el modelo no soporta castellano ni otros idiomas, lo que limita su uso en productos dirigidos a usuarios hispanohablantes.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que impide planificar conversaciones largas o documentos extensos.
- Sin soporte documentado de tool calling ni de agentes: no es adecuado para flujos automatizados que requieran llamadas a funciones.
- Licencia Apache-2.0: permite uso comercial y redistribucion, pero conviene verificar las obligaciones de atribucion y el aviso de cambios.
- Modelo muy pequeno (0,8B): su capacidad de razonamiento y de conocimiento factual es limitada en comparacion con modelos de mayor tamano; el ajuste optimiza el formato de explicacion, no la profundidad del conocimiento.
- El identificador del repositorio (`l-42-galaxy-guide`) y el nombre comercial de la model card (Drifter) no coinciden, lo que puede generar confusion al localizar los archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/l-42-galaxy-guide
- Space de demostracion: https://huggingface.co/spaces/cetusian/pocket-atlas
- Documentacion y receta completa: https://docs.superbirdlabs.com/models/l-42/
- Guia para ejecucion offline: https://docs.superbirdlabs.com/models/l-42/#run-it
- Lista de modelos de Superbird Labs: https://superbirdlabs.com/releases
- Modelos personalizados para empresas: https://superbirdlabs.com/business
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/cetusian/atlas-pages
- Imagen de portada: https://huggingface.co/superbird-labs/drifter/resolve/main/cover.png
