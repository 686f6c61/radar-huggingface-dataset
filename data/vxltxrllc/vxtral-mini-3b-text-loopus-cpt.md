# vxltxrllc/vxtral-mini-3b-text-loopus-cpt

## Resumen

vxtral-mini-3b-text-loopus-cpt es un modelo de generacion de texto derivado de mistralai/Voxtral-Mini-3B-2507 mediante entrenamiento continuado (continued pre-training, CPT). Lo publica el usuario vxltxrllc en Hugging Face bajo licencia Apache 2.0, con acceso restringido que requiere aceptar condiciones en la plataforma. El modelo parte de la arquitectura de Voxtral (familia Mistral) e incorpora tecnicas de "recurrent-depth" (loopus) y rasgos continuos, segun las etiquetas del repositorio.

El modelo tiene 4.015.331.329 parametros reales en safetensors (pese al "3B" del nombre), un repositorio de 8,0 GB y esta pensado como base-model para generacion de texto conversacional en ocho idiomas: ingles, ruso, aleman, espanol, frances, japones, tailandes y chino. Aunque el modelo base es un modelo audio-LLM (Voxtral), esta variante se orienta a texto y conserva rasgos de audio en el dataset de entrenamiento (fleurs-multilingual-voxtral-features).

Es relevante porque explora la reutilizacion de un modelo multimodal de audio como base para texto mediante CPT, y porque introduce mecanicas de profundidad recurrente (loopus) que no son habituales en la familia Mistral. La informacion publica es escasa: no hay model card detallada ni resultados de benchmarks en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Mistral Voxtral, con profundidad recurrente (loopus) y rasgos continuos |
| Parametros totales | 4.015.331.329 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, sin confirmar) |
| Idiomas soportados | en, ru, de, es, fr, ja, th, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre mistralai/Voxtral-Mini-3B-2507, un modelo de la familia Mistral orientado originalmente a audio y texto. La variante aqui descrita aplica continued pre-training sobre ese checkpoint para especializarlo en generacion de texto. Las etiquetas del repositorio indican mecanismos de "recurrent-depth" (denominados loopus) y "continuous-features", lo que sugiere una modificacion del bloque transformer que reutiliza capas o estados latentes de forma iterativa, aunque no se detalla el numero de iteraciones ni el diseno exacto.

En cuanto a datos, se citan HuggingFaceFW/fineweb como corpus de texto y vxltxrllc/fleurs-multilingual-voxtral-features como conjunto de rasgos derivados de FLEURS, lo que apunta a un entrenamiento que combina texto web multilingue con representaciones de audio multilingue. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion (especulativa, atencion lineal) mas alla de la profundidad recurrente.

## Capacidades

- Generacion de texto conversacional en ocho idiomas (en, ru, de, es, fr, ja, th, zh).
- Modelo base (base-model): no se indica un ajuste especifico para instrucciones, por lo que el comportamiento conversacional puede requerir prompting o fine-tuning adicional.
- Razonamiento y generacion de codigo: no documentado especificamente.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: si, segun los idiomas declarados en la etiqueta.
- Capacidad especial: profundidad recurrente (loopus) y rasgos continuos, segun las etiquetas del repositorio; el modelo base Voxtral es audio-LLM, pero esta variante se etiqueta como text-generation.

## Casos de uso

- Generacion de texto multilingue en produccion: el modelo puede redactar contenido en ocho idiomas, lo que permite un unico endpoint para localizacion de textos en espanol, frances, aleman, ruso, japones, tailandes y chino.
- Investigacion sobre profundidad recurrente: al incorporar loopus, sirve como banco de pruebas para estudiar el efecto de reutilizar capas en calidad y coste computacional frente a transformers convencionales.
- Fine-tuning especifico de dominio: al ser un base-model con licencia Apache 2.0, se puede ajustar para tareas de clasificacion, resumen o extraccion sobre corpus propios sin restricciones de uso comercial.
- Prototipado de asistentes conversacionales: con contexto desconocido pero pesos de 4B, se puede desplegar en una sola GPU para iterar rapidamente en dialogos multi-turno.
- Traduccion y parafrasis entre los idiomas soportados: el entrenamiento con FLEURS y FineWeb multilingue lo hace adecuado para tareas de transformacion de texto entre pares de idiomas.
- Generacion aumentada por recuperacion (RAG): puede integrarse como generador en pipelines RAG para responder sobre documentacion interna en varios idiomas.
- Experimentacion con modelos derivados de audio-LLM: permite comparar el rendimiento en texto de un modelo originalmente multimodal frente a un LLM puramente textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los 4.015 millones de parametros ocupan aproximadamente 8 GB de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- Cuantizacion: en 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB, lo que permitiria ejecucion en GPUs de consumo con suficiente memoria.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16; RTX 4070 Ti o superiores para cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas en cuantizacion, y en 24 GB en fp16.
- Opciones de despliegue: transformers (libreria declarada), con posible uso de vLLM o TGI si la arquitectura custom es compatible; llama.cpp/Ollama requeririan conversion a GGUF, no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vxtral-mini-3b-text-loopus-cpt | 4.015 M | no disponible | Apache 2.0 | Gated en Hugging Face |
| mistralai/Voxtral-Mini-3B-2507 (base) | ~3 B (nominal) | no disponible | no disponible en la informacion | Publico en Hugging Face |
| Mistral 7B (familia Mistral) | 7.000 M | 32k (segun version) | Apache 2.0 | Publico |

La comparacion con Mistral 7B es orientativa: no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. El modelo base Voxtral-Mini-3B-2507 es la referencia directa, pero no se detallan sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado en pipelines.
- Modelo base sin ajuste de instrucciones: no se garantiza un comportamiento conversacional alineado; puede requerir fine-tuning para tareas de instrucciones.
- Informacion tecnica incompleta: no se documentan contexto, datos de entrenamiento, benchmarks ni limitaciones conocidas, lo que dificulta evaluar su calidad en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido falso, especialmente sin datos de evaluacion publicados.
- Sesgos: no documentados; el entrenamiento con FineWeb puede heredar sesgos del corpus web.
- Idiomas: aunque se declaran ocho idiomas, no hay evaluacion publica de calidad por idioma; el tailandes y el japones podrian tener menor cobertura.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated y la dependencia del modelo base Voxtral pueden imponer condiciones adicionales.
- Arquitectura custom: requiere confiar en codigo remoto (custom_code) para cargar el modelo, lo que implica riesgos de seguridad en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vxltxrllc/vxtral-mini-3b-text-loopus-cpt
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- Dataset de texto: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de rasgos de audio: https://huggingface.co/datasets/vxltxrllc/fleurs-multilingual-voxtral-features
- No se han encontrado papers, blogs o demos adicionales en la informacion disponible.
