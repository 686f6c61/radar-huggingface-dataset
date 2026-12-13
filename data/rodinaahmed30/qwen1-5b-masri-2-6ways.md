# rodinaahmed30/qwen1.5b-masri-2-6ways

## Resumen

qwen1.5b-masri-2-6ways es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, orientado a traduccion automatica. Lo publica el usuario rodinaahmed30 en Hugging Face y se distribuye como un adaptador PEFT (LoRA) sobre el modelo base, con licencia Apache 2.0. El nombre sugiere un enfoque de traduccion al arabe egipcio (masri) con "6ways", posiblemente seis pares o direcciones de traduccion, aunque la model card no lo documenta.

El modelo resuelve una tarea concreta: traduccion de un idioma origen (no especificado) hacia o desde arabe egipcio, entrenado sobre el dataset masri_mt_train. Es relevante para quien necesite un traductor ligero (1.500 millones de parametros) desplegable en hardware modesto, pero la documentacion es practicamente inexistente: la model card esta generada automaticamente y deja como "More information needed" la descripcion, los usos previstos y los datos de entrenamiento.

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con 1.500 millones de parametros y 32.768 tokens de contexto. El ajuste se hizo con PEFT 0.18.1, Transformers 5.6.0 y PyTorch 2.11.0, en 2 epocas y 5.322 pasos, con una perdida de validacion final de 0,7265.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no los declara; el nombre sugiere arabe egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el modelo base Qwen2.5-1.5B-Instruct) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal, RoPE, GQA (grouped-query attention) y contexto nativo de 32.768 tokens. El ajuste se realiza mediante LoRA con PEFT, por lo que el repositorio contiene unicamente los pesos del adaptador y no el modelo completo; para usarlo hay que cargar primero Qwen/Qwen2.5-1.5B-Instruct y aplicar despues el adaptador.

Los hiperparametros documentados son: learning rate 2e-4, batch efectivo de 32 (batch 4 x 4 pasos de acumulacion de gradiente x 2 GPUs), optimizador AdamW fused con betas (0,9; 0,999), scheduler cosine con warmup del 5 %, 2 epocas y precision mixta nativa (AMP). El entrenamiento duro 5.322 pasos sobre el dataset masri_mt_train. La perdida de validacion bajo de 1,1137 en el paso 400 a 0,7265 en el paso 5.322, sin signos claros de sobreajuste en la curva reportada. No se documenta composicion del dataset, numero de tokens, ni si hubo RLHF o DPO adicionales.

## Capacidades

- Traduccion automatica: es la unica capacidad declarada en el pipeline tag (translation) y para la que fue entrenado.
- Traduccion hacia o desde arabe egipcio (masri): inferido del nombre del modelo y del dataset, no confirmado en la model card.
- Generacion de texto instructiva: hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct, aunque el ajuste puede haber degradado parte de ellas.
- Soporte multilingue: no documentado; probablemente limitado a los pares de idiomas presentes en masri_mt_train.
- Tool calling, function calling y razonamiento multi-paso: no documentados para este ajuste; el modelo base los soporta parcialmente, pero no se garantizan tras el fine-tuning.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion de contenido web o de aplicaciones al arabe egipcio: el modelo puede traducir cadenas de texto de interfaz o articulos hacia masri, con un coste de inferencia bajo gracias a sus 1.500 millones de parametros.
- Localizacion de documentacion tecnica: integrado en un pipeline de traduccion por lotes, permite procesar ficheros Markdown o HTML y generar versiones en arabe egipcio con revision humana posterior.
- Preprocesado de datos multilingues: util para normalizar o traducir corpus en tareas de NLP (clasificacion, analisis de sentimiento) donde se necesite una version en masri.
- Prototipado rapido de asistentes conversacionales en arabe egipcio: al estar basado en un modelo instruct, puede mantener conversaciones multi-turno en el idioma de entrenamiento, aunque no hay garantias documentadas.
- Traduccion de subtitulos o transcripciones: para contenido audiovisual de bajo presupuesto, con contexto suficiente (32.768 tokens) para procesar dialogos largos en una sola pasada.
- Investigacion en traduccion de bajo recurso: como punto de partida para experimentos con LoRA sobre dialectos arabes, dado que el adaptador es ligero y la licencia Apache 2.0 permite modificarlo.
- Despliegue en hardware de consumo: al caber en GPUs de 8-12 GB en cuantizacion de 8 o 4 bits, sirve para demos locales o entornos sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion final (0,7265) sobre el conjunto de evaluacion del dataset masri_mt_train. No hay BLEU, chrF, MMLU, HumanEval ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo completo en fp16): aproximadamente 3 GB de pesos mas overhead de activaciones y cache KV; en la practica, 4-6 GB para contexto moderado.
- Cuantizacion de 8 bits: alrededor de 1,6 GB de pesos; 4 bits: alrededor de 0,9 GB. Cabe en GPUs de consumo de 6-8 GB.
- GPUs recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para fp16 con contexto largo; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM (soporte de adaptadores LoRA), llama.cpp/Ollama (requiere convertir a GGUF, no incluido en el repo), TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen1.5b-masri-2-6ways | 1.500 M | 32.768 | Traduccion a masri | Apache 2.0 | Hugging Face (57 descargas) |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face (oficial) |
| NLLB-200-distilled-600M | 600 M | 512 | Traduccion multilingue (200 idiomas) | CC-BY-NC 4.0 | Hugging Face (Meta) |
| Helsinki-NLP opus-mt-ar-en | ~77 M | 512 | Traduccion ar-en | CC-BY 4.0 | Hugging Face |

Frente a NLLB o Helsinki-NLP, este modelo ofrece contexto mucho mayor y capacidad instruct, pero carece de evaluacion publica de calidad de traduccion y su cobertura de idiomas no esta documentada. Frente al Qwen2.5-1.5B-Instruct original, sacrifica generalidad a cambio de especializacion en masri, sin datos que cuantifiquen la mejora.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card esta generada automaticamente y no describe usos previstos, datos ni limitaciones.
- Idiomas no declarados: se desconoce que pares de traduccion cubre exactamente y con que calidad.
- Riesgo de alucinacion y de traduccion infiel: al ser un ajuste LoRA sobre un modelo instruct pequeno, puede generar contenido plausible pero incorrecto, especialmente fuera del dominio de entrenamiento.
- Sesgos desconocidos: no se documenta la composicion del dataset masri_mt_train, por lo que no se pueden evaluar sesgos de genero, dialecto o religion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del dataset de entrenamiento, no disponible.
- Requiere el modelo base: el repositorio solo contiene el adaptador; hay que descargar Qwen/Qwen2.5-1.5B-Instruct por separado.
- Sin benchmarks: no hay evidencia publica de calidad de traduccion (BLEU, chrF) que respalde su uso en produccion.
- Fecha de creacion futura (2026-12-09): dato anomalo que sugiere posible error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/rodinaahmed30/qwen1.5b-masri-2-6ways
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- No se han encontrado papers, blogs, demos ni repositorios adicionales especificos de este modelo en la informacion disponible.
