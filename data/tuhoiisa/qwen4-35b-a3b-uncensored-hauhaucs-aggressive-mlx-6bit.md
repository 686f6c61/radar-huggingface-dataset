# tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit es una cuantizacion en 6 bits para MLX de la variante sin censura "Aggressive" del modelo Qwen4-35B-A3B, publicada por el usuario tuhoiisa sobre el checkpoint BF16 de HauhauCS. Se trata de un modelo del tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos de nombre, derivado de la familia Qwen4 y adaptado para eliminar los filtros de rechazo habituales, orientado a rol conversacional, codigo y uso agentico.

El modelo es multimodal (pipeline image-text-to-text), soporta vision, capacidades conversacionales multilingues (ingles, chino y otros) y esta empaquetado en formato MLX con cuantizacion de 6 bits, lo que lo hace ejecutable en hardware Apple Silicon. El repositorio ocupa 46,1 GB y no presenta descargas ni "likes" en el momento de la consulta, lo que lo convierte en una publicacion temprana y poco validada por la comunidad.

Su relevancia actual radica en reunir tres caracteristicas poco frecuentes a la vez: una arquitectura MoE eficiente (solo 3.000 millones de parametros activos), multimodalidad con entrada de imagen y una variante sin censura con cuantizacion optimizada para el stack MLX de Apple, lo que abre la puerta a inferencia local en portatiles y equipos de escritorio con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) tipo transformer, con capacidades multimodales (image-text-to-text) y soporte de MTP |
| Parametros totales | 35.000 millones (segun denominacion del modelo; recuento de parametros sin verificar) |
| Parametros activos | 3.000 millones (segun denominacion del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX de 6 bits (6-bit); checkpoint base en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiquetada como "other") |
| Formato de pesos | safetensors, libreria mlx; tamano del repo 46,1 GB |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture-of-Experts (MoE) derivada de Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token segun la nomenclatura del modelo. Incluye soporte multimodal de vision (pipeline image-text-to-text), capacidad de procesamiento de imagen junto con texto y una componente etiquetada como MTP. El checkpoint publicado es una cuantizacion de 6 bits en el formato nativo de MLX, generada a partir del modelo base BF16 de HauhauCS (Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otros) ni las tecnicas de entrenamiento especificas. Tampoco se documenta en la informacion disponible el mecanismo exacto de la eliminacion de censura ("uncensored") ni el ajuste "Aggressive", que presumiblemente implican fine-tuning o ablacion de los comportamientos de rechazo del modelo base, aunque su metodo concreto no se especifica. La model card no aporta detalles tecnicos sobre la implementacion de atencion, la decodificacion especulativa ni otras innovaciones.

## Capacidades

- Generacion de texto y razonamiento general en ingles, chino y otros idiomas (multilingue).
- Capacidad multimodal de vision: procesamiento de entrada de imagen junto con texto (pipeline image-text-to-text).
- Generacion de codigo y asistencia en programacion, segun las etiquetas "coding" del repositorio.
- Rol conversacional y roleplay ("roleplay", "rp", "conversational"), potenciado por la variante sin censura.
- Uso agentico y razonamiento multi-paso, segun la etiqueta "agentic".
- Comportamiento sin filtros de rechazo ("uncensored", variante "Aggressive"), orientado a respuestas directas sin las negativas tipicas del modelo base.
- Soporte de la libreria MLX y de transformer/vLLM (etiquetas "vllm", "transformers"), si bien las capacidades TE de tool calling o function calling no se documentan de forma explicita en la informacion disponible.
- Soporte multilingue adicional al ingles y al chino (etiqueta "multilingual"), sin detalle del listado de idiomas.

## Casos de uso

- Rol conversacional y escritura creativa: el modelo incorpora la variante sin censura ("Aggressive") que elimina los filtros de rechazo, lo que lo hace adecuado para ficcion, personajes y dialogos sin cortes de seguridad. La cuantizacion MLX de 6 bits permite ejecutarlo en portatiles Apple Silicon para sesiones de escritura.
- Asistencia de codigo en local: con 3.000 millones de parametros activos, el coste computacional por token es bajo frente a un modelo denso de 35B, lo que permite generar codigo y refactorizar en maquinas con Memoria Unificada de Apple. La etiqueta "coding" respalda esta aplicacion.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text, puede extraer texto de capturas de pantalla, formularios o diagramas y razonar sobre ellos, integrado en un flujo de automatizacion documental.
- Prototipado de agentes: la etiqueta "agentic" y la ventana de contexto no verificada indican uso en cadenas de razonamiento multi-paso, pruebas de funcionalidad de agentes en local y tareas que requieren varias llamadas encadenadas.
- Investigacion de seguridad y alineacion: el contraste entre este modelo sin censura y su checkpoint BF16 base (el original de HauhauCS) lo convierte en material para estudiar como el fine-tuning afecta a los comportamientos de rechazo y a la tasa de alucinacion.
- Atencion al cliente interna o chat de producto en empresas con hardware Apple: al ejecutarse localmente via MLX, permite desplegar un asistente conversacional sin depender de APIs en la nube, con conversaciones en ingles y chino.
- Investigacion multilingue: con soporte de ingles, chino y otros idiomas, puede usarse para tareas de traduccion o generacion controlada en entornos de investigacion, aunque la calidad por idioma no esta verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aunque el repositorio ocupa 46,1 GB, la cuantizacion de 6 bits del checkpoint BF16 debe reducir el peso real; no obstante, el tamano exacto de pesos no se proporciona en la informacion disponible. Como referencia, un MoE con 35B totales en 6 bits ronda los 26–30 GB de memoria de pesos, mas overhead de KV cache y activaciones (estimacion orientativa, no oficial).
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips M1/M2/M3/M4 con memoria unificada); no se documentan GPU NVIDIA/AMD soportadas. Las etiquetas "vllm" y "transformers" sugieren compatibilidad con inferencia en GPU CUDA, pero no se confirma.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 32–64 GB de memoria unificada (por ejemplo Mac Studio o MacBook Pro con M3/M4 Max). En GPU consumer NVIDIA (RTX 4090, 24 GB) seria muy justo y no esta documentado.
- Opciones de despliegue: MLX (libreria nativa), transformers y vLLM segun las etiquetas del repositorio. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit | 35B totales / 3B activos (segun nombre) | no disponible | Si (image-text-to-text) | apache-2.0-with-hauhaucs-attribution | Hugging Face (repo MLX, 0 descargas) |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 (base) | 35B totales / 3B activos (segun nombre) | no disponible | Si (segundo pipeline) | no disponible explicitamente en esta ficha | Hugging Face (modelo base) |
| Qwen4-35B-A3B (version oficial) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria (MoE de ~35B con ~3B activos y equivalente multimodal) no esta respaldada por datos de benchmarks ni de contexto en la informacion proporcionada. Las diferencias conocidas entre este modelo y su base BF16 son el formato (MLX 6-bit frente a BF16) y el repositorio de origen (tuhoiisa frente a HauhauCS); el comportamiento de calidad no se puede comparar sin benchmark.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante "uncensored" obtenida tras eliminar los filtros del modelo base, puede reproducir contenido danino, sesgos sociales o informacion insegura que el modelo original filtraria. No hay documentacion de mitigaciones.
- Riesgo de alucinacion: no se han publicado benchmarks ni evaluaciones que cuantifiquen la tasa de alucinacion; la condicion de cuantizacion de 6 bits anade un riesgo extra de degradacion de calidad frente al BF16.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; los idiomas principales son ingles y chino, y la calidad en otros idiomas multilingues no esta verificada.
- Restricciones de licencia: la licencia "apache-2.0-with-hauhaucs-attribution" exige dar atribucion a HauhauCS. Es una licencia personalizada etiquetada como "other", por lo que el uso comercial exige revisar el archivo LICENSE del repositorio; no se garantiza compatibilidad con licencias permisivas estandar.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 "likes" y fue creado en diciembre de 2026, sin validacion de la comunidad; el recuento de parametros no esta verificado; el formato MLX limita el despliegue a Apple Silicon salvo que se reconvierta; y el modelo no documenta soporte explicito de tool calling ni de thinking mode.
- Condicion de contenido "Aggressive": termino no definido tecnicamente en la model card; su comportamiento real no esta caracterizado, lo que exige validacion previa antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit
- Modelo base BF16: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Licencia: archivo LICENSE del repositorio (no se proporciona URL directa en la informacion)
