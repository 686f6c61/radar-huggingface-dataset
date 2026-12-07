# VladShash/ape-full-sft

## Resumen

ape-full-sft es un ajuste fino supervisado (SFT) completo de un modelo de la familia Qwen3, publicado por el usuario VladShash en Hugging Face. Se trata de un modelo de generacion de texto de aproximadamente 4.022 millones de parametros (4B), entrenado con la libreria LLaMA-Factory sobre el checkpoint intermedio VladShash/ape-warm-start-extended-cleaned-2ep, que a su vez actua como punto de partida de un pipeline de entrenamiento por fases.

El modelo resuelve la necesidad de disponer de un checkpoint conversacional afinado sobre una base Qwen3 de 4B, con un regimen de entrenamiento de 2 epocas, learning rate de 1e-05 y scheduler coseno con warmup del 5 por ciento, ejecutado en 8 GPUs con AdamW fused. Es relevante como pieza de un experimento reproducible de post-entrenamiento, no como modelo listo para produccion: la model card es autogenerada y no documenta datos de entrenamiento, capacidades ni evaluacion.

La informacion publica es muy limitada: cero descargas, cero likes, sin idiomas declarados, sin resultados de benchmarks y con licencia "other" sin texto de licencia visible. Cualquier evaluacion de sus capacidades reales requiere probar el checkpoint directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (texto de licencia no especificado) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,8 GB |
| Modelo base | VladShash/ape-warm-start-extended-cleaned-2ep |
| Libreria | transformers 4.57.6 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base, un transformer decoder-only de la familia Qwen3 con 4B parametros, segun los tags del repositorio. No se dispone de detalles sobre numero de capas, dimensiones ocultas, atencion (estandar o con variantes como GQA) ni longitud de contexto nativa, ya que la model card no los documenta.

El entrenamiento es un SFT completo (no LoRA) realizado con LLaMA-Factory: 2 epocas, learning rate 1e-05, scheduler coseno con warmup ratio 0,05, batch total de 8 (8 dispositivos, batch por dispositivo 1), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, semilla 42, en 8 GPUs. El conjunto de datos de SFT no se describe ("sft dataset" sin mas detalle), no se indica numero de tokens ni composicion, y no consta fase de RLHF o DPO en esta etapa. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation con formato conversational, propio de un SFT sobre instrucciones.
- Razonamiento y codigo: previsiblemente heredados de la base Qwen3, pero no verificados ni documentados por el autor.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingues: no disponible; el campo de idiomas esta vacio.
- Modo thinking: no disponible; no se confirma si conserva las etiquetas think de Qwen3.
- Vision o audio: no disponible; el pipeline es solo texto.

## Casos de uso

- Experimentacion en post-entrenamiento: usar el checkpoint como referencia de un SFT completo de 2 epocas sobre una base Qwen3 de 4B para comparar con variantes LoRA o con el warm start, midiendo deriva respecto al checkpoint intermedio.
- Evaluacion de pipelines LLaMA-Factory: reproducir la receta (lr 1e-05, coseno, warmup 0,05, AdamW fused, 8 GPUs) y contrastar resultados con este modelo como linea base.
- Generacion de texto conversacional en prototipos: al ser un modelo de 4B en safetensors (8,8 GB en fp16), cabe en una GPU consumer de 24 GB para pruebas de chat a baja concurrencia.
- Investigacion sobre calidad de datos SFT: al no documentarse el dataset, sirve para estudiar como un SFT corto (2 epocas) afecta a un modelo pequeno antes de disenar un dataset propio.
- Base para ajustes posteriores: punto de partida para DPO, RLHF o destilacion, dado que ya ha pasado por un SFT completo y conserva el formato conversacional.
- Despliegue interno de bajo coste: con cuantizacion a 8 o 4 bits (no publicada, habria que generarla) podria ejecutarse en GPUs de 12-16 GB para tareas de generacion acotadas, siempre tras validacion propia.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada para ape-full-sft con la lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para inferencia comoda con contexto moderado.
- VRAM estimada en cuantizacion 8 bits: en torno a 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (cuantizaciones no publicadas, habria que generarlas con llama.cpp o similar).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o serving de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en fp16.
- GPU consumer: si cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion 4 bits, potencialmente en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible) y, previsiblemente, vLLM; llama.cpp u Ollama requeririan convertir los pesos a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ape-full-sft | 4,0B | no disponible | other | Hugging Face, 0 descargas | SFT completo sobre base Qwen3, sin evaluacion publicada |
| Qwen3-4B (base oficial) | 4,0B | no disponible en esta ficha | Apache 2.0 (segun publicacion oficial de Qwen) | Amplia, con cuantizaciones oficiales | Referencia de la familia; benchmarks publicados por el autor original |
| Qwen2.5-3B-Instruct | 3,1B | 32K (segun model card oficial) | Apache 2.0 | Amplia | Alternativa de tamano similar con documentacion completa |

La comparacion con Qwen3-4B y Qwen2.5-3B-Instruct se ofrece como referencia de categoria; los datos de contexto y licencia de esos modelos deben verificarse en sus model cards oficiales, ya que no forman parte de la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- Model card autogenerada y sin completar: no hay descripcion, usos previstos, datos de entrenamiento ni evaluacion; el autor indica explicitamente "More information needed".
- Sin benchmarks: no es posible afirmar nada sobre su calidad frente a la base Qwen3 o frente a otros SFT.
- Licencia "other" sin texto: no se aclaran las condiciones de uso comercial; hay que contactar con el autor o asumir riesgo legal.
- Idiomas no declarados: no se puede garantizar un comportamiento correcto fuera del idioma o idiomas del dataset de SFT, que se desconoce.
- Riesgo de alucinacion y sesgos: inherente a cualquier LLM de 4B sin evaluacion; ademas, el SFT puede haber introducido sesgos del dataset no documentado.
- Deriva respecto a la base: un SFT de 2 epocas con lr 1e-05 puede degradar capacidades generales (olvido catastrofico) sin que existan metricas publicadas que lo cuantifiquen.
- Cero adopcion (0 descargas, 0 likes): no hay evidencia de uso en produccion ni reportes de terceros.
- Fecha de creacion futura en los metadatos (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VladShash/ape-full-sft
- Modelo base (warm start): https://huggingface.co/VladShash/ape-warm-start-extended-cleaned-2ep
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Familia Qwen3 (referencia de la arquitectura base): https://huggingface.co/Qwen
