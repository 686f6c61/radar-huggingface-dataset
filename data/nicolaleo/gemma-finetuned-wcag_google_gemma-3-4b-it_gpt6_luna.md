# nicolaleo/gemma-finetuned-wcag_google_gemma-3-4b-it_gpt6_luna

## Resumen

Este modelo es un ajuste fino (fine-tune) de `google/gemma-3-4b-it` publicado por el usuario `nicolaleo` en Hugging Face. Segun el identificador del repositorio, el ajuste se orienta a tareas relacionadas con WCAG (Web Content Accessibility Guidelines), aunque la model card no documenta el conjunto de datos ni el procedimiento concreto mas alla de indicar que se ha entrenado con SFT mediante TRL. El modelo base es un transformer multimodal de 4.000 millones de parametros de la familia Gemma 3 de Google, en su variante instruction-tuned.

La relevancia de este repositorio es limitada: se trata de un experimento personal con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada de forma explicita y con una model card generada automaticamente por la plantilla de TRL. Resulta util como ejemplo de pipeline de ajuste fino con TRL 0.24.0 y Transformers 5.27.1, pero no hay evidencia publicada de su calidad ni de su comportamiento en tareas de accesibilidad web.

El tamano del repositorio (0,2 GB) es coherente con pesos en precision reducida o con un subconjunto de los pesos del modelo base, si bien no se especifica el formato exacto de los archivos ni la cuantizacion aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (heredada de google/gemma-3-4b-it; detalles no disponibles en la model card) |
| Parametros totales | 4.000 millones (heredados del modelo base google/gemma-3-4b-it) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/4-bit no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card declara literalmente "licence: license", sin identificar la licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-4b-it`, un transformer decoder-only multimodal de la familia Gemma 3 de Google con 4.000 millones de parametros. La model card del ajuste no detalla la arquitectura interna (atencion, capas, dimensiones de embeddings, mecanismos multimodales) mas alla de la referencia al modelo base.

Sobre el entrenamiento, la model card unicamente indica que se ha realizado un ajuste fino supervisado (SFT) mediante TRL. Las versiones de framework empleadas son TRL 0.24.0, Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni hiperparametros. Por el nombre del repositorio (`wcag...gpt6_luna`) es plausible que el dataset se relacione con WCAG y que haya sido generado o filtrado con un modelo "gpt6_luna", pero esto es una inferencia no verificada que no aparece en la model card.

## Capacidades

- Generacion de texto conversacional en formato chat, tal como muestra el ejemplo de `pipeline("text-generation", ...)` con mensajes con rol `user`.
- Hereda las capacidades del modelo base `google/gemma-3-4b-it`: razonamiento basico, generacion de codigo, matematicas elementales y comprension de imagenes (capacidades multimodales del Gemma 3 base), aunque la model card no las verifica tras el ajuste.
- Ajuste orientado, segun el nombre del repositorio, a contenidos relacionados con WCAG (accesibilidad web); no hay evaluacion publicada que confirme esta especializacion.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking o etiquetas think: no documentado.

## Casos de uso

- Evaluacion de conformidad WCAG en revisiones de codigo: si el ajuste funciona segun su nombre, el modelo podria revisar fragmentos HTML/CSS y sugerir correcciones de contraste, etiquetas ARIA o alternativas textuales. No obstante, no hay evaluacion que respalde su calidad en esta tarea.
- Prototipado de asistentes conversacionales de bajo coste: con 4.000 millones de parametros y pesos safetensors de 0,2 GB en el repositorio, puede desplegarse en una GPU consumer para pruebas de chatbot con el `pipeline` de Transformers.
- Generacion de texto y resumenes en entornos de experimentacion: util como base para comparar el efecto de un SFT con TRL frente al modelo original `google/gemma-3-4b-it`.
- Docencia y reproduccion de pipelines SFT: el repositorio documenta las versiones exactas de TRL, Transformers y PyTorch, lo que facilita reproducir el flujo de ajuste en cursos o talleres.
- Generacion de codigo asistida en herramientas internas: el modelo base Gemma 3 4B it soporta generacion de codigo; el ajuste podria integrarse en editores o scripts de CI sin garantia adicional de calidad.
- Analisis exploratorio de accesibilidad en documentacion: usando la ventana de contexto del modelo base, podria procesar paginas o documentos largos para listar posibles barreras de accesibilidad, siempre con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del modelo base de 4.000 millones de parametros, en fp16 se requieren aproximadamente 8-9 GB de VRAM; en cuantizacion 4-bit, alrededor de 3-4 GB. Estas cifras son estimaciones generales para modelos de ese tamano y no estan confirmadas para este repositorio.
- GPU recomendadas: no disponible en la model card. El ejemplo de la model card usa `device="cuda"`.
- GPU consumer: por el tamano del modelo base (4B), es plausible que quepa en GPUs consumer con 8-16 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantizacion, aunque no hay confirmacion oficial.
- Opciones de despliegue: Transformers con `pipeline` (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nicolaleo/gemma-finetuned-wcag_google_gemma-3-4b-it_gpt6_luna | 4.000 M (base) | no disponible | no disponible | Hugging Face, 0 descargas | Fine-tune SFT con TRL |
| google/gemma-3-4b-it | 4.000 M | no disponible en la informacion proporcionada | Gemma Terms of Use (segun el modelo base) | Hugging Face, ampliamente usado | Modelo base instruction-tuned multimodal |
| google/gemma-3-4b-pt | 4.000 M | no disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face | Variante preentrenada del mismo tamano |
| Otras variantes fine-tuned de Gemma 3 4B en Hugging Face | 4.000 M | variable | variable | Hugging Face | Existen numerosos fine-tunes comunitarios; no se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no declarada de forma explicita: la model card solo incluye el literal "licence: license", lo que impide conocer las condiciones de uso comercial. Ademas, al derivar de `google/gemma-3-4b-it`, se heredan las Gemma Terms of Use del modelo base, que deben revisarse antes de cualquier uso en produccion.
- Cero descargas y cero likes: no existe evidencia publica de validacion comunitaria ni de evaluacion independiente de la calidad del ajuste.
- Ausencia de datos de entrenamiento: no se documentan dataset, numero de tokens, hiperparametros ni proceso de filtrado, lo que dificulta auditar sesgos o comportamientos no deseados.
- Riesgo de alucinacion: como todos los modelos de 4B de su clase, puede generar contenido plausible pero incorrecto, especialmente en normativa tecnica como WCAG, donde las citas de criterios y niveles deben verificarse.
- Posible sobreajuste al dominio WCAG: el ajuste SFT puede degradar capacidades generales del modelo base (generacion de codigo, matematicas o conversacion abierta) respecto al original.
- Idiomas no declarados: no se puede asumir soporte multilingue mas alla de lo que ofrezca el modelo base.
- Longitud de contexto no especificada en la model card, por lo que no hay garantia documentada de comportamiento en contextos largos.
- Repositorio de 0,2 GB: conviene verificar que los pesos publicados sean completos y cargables con Transformers 5.27.1 antes de integrarlos en un pipeline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nicolaleo/gemma-finetuned-wcag_google_gemma-3-4b-it_gpt6_luna
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio TRL: https://github.com/huggingface/trl
- Paper de TRL (cita BibTeX en la model card): von Werra et al., 2020, TRL: Transformer Reinforcement Learning
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales sobre este modelo concreto.
