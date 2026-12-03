# Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2

## Resumen

Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2 es un ajuste fino del modelo Qwen3.5-0.8B de Alibaba Qwen, publicado por el desarrollador independiente Peymandc. Se trata de una variante multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto, con 852.985.920 parametros totales (aproximadamente 0,85 mil millones) y un repositorio de 1,7 GB en formato safetensors. La modificacion principal consiste en la eliminacion parcial del comportamiento de rechazo (refusal) mediante la tecnica de ablation de rangos arbitrarios implementada en Heretic v2.1.0.

El modelo resuelve un problema concreto: los modelos alineados con RLHF tienden a rechazar peticiones que consideran sensibles, lo que limita su uso en investigacion sobre seguridad, red teaming o generacion creativa sin restricciones. Esta version reduce la tasa de rechazos del 8 % (en la v1) al 1 % en una evaluacion de 100 peticiones, manteniendo una divergencia KL de 0,0291 respecto al modelo base, lo que indica que conserva en buena medida la distribucion de salida original.

Es relevante ahora porque demuestra que las tecnicas de abliteration pueden aplicarse a modelos multimodales pequenos con una perdida de fidelidad relativamente baja (reduccion del 56,9 % en KL respecto a la version anterior) y porque el ecosistema de modelos Qwen3.5 de 0,8B ofrece una base ligera y desplegable en hardware de consumo. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen3.5-0.8B; detalles internos no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion a GGUF/AWQ mediante herramientas externas, pero no se documenta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5 orientado a tareas image-text-to-text. Sobre esa base, el autor aplico una modificacion de comportamiento de rechazo mediante Heretic v2.1.0, que implementa una tecnica denominada Arbitrary-Rank Ablation (ARA). Los parametros ARA publicados son: start_layer_index 9, end_layer_index 16, preserve_good_behavior_weight 0,5117, steer_bad_behavior_weight 0,0001, overcorrect_relative_weight 0,9860 y neighbor_count 3. Esto indica que la intervencion se aplica sobre las capas 9 a 16 del modelo, con un peso muy bajo para la direccion de "mal comportamiento" y un peso alto para preservar el comportamiento bueno.

No se documentan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones arquitectonicas propias mas alla de la ablation. La model card no menciona decodificacion especulativa, atencion lineal ni otras tecnicas. La unica innovacion destacable es el propio proceso Heretic, que reduce rechazos minimizando la divergencia KL respecto al modelo base.

## Capacidades

- Generacion de texto conversacional en formato multimodal (entrada de imagen y texto).
- Comprension de imagenes y respuesta en lenguaje natural (pipeline image-text-to-text).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-0.8B, aunque sin datos de benchmark que lo confirmen en esta variante.
- Comportamiento de rechazo reducido: 1 rechazo de cada 100 peticiones en la evaluacion del autor, frente a 93 de 100 en el modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Modo thinking: no disponible; la model card no menciona etiquetas think.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar como se comporta un modelo multimodal pequeno tras eliminar parcialmente los rechazos, comparando su distribucion de salida (KL 0,0291) con la del base y analizando que tipos de peticiones acepta.
- Red teaming y evaluacion de robustez: al reducir los rechazos al 1 %, permite generar respuestas a prompts adversarios para auditar filtros y clasificadores de contenido en pipelines propios.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles, donde el modelo base rechazaria peticiones por su alineacion conservadora.
- Prototipado multimodal en hardware de consumo: con 0,85 mil millones de parametros y 1,7 GB en safetensors, cabe en GPUs de gama media y permite experimentar con entrada de imagen y texto sin infraestructura grande.
- Educacion e investigacion academica: analisis de sesgos y de la eficacia de tecnicas de abliteration en modelos pequenos, replicando los parametros ARA publicados.
- Asistente conversacional local con vision: integracion en aplicaciones de escritorio o moviles que necesiten describir imagenes y mantener dialogo, siempre que el caso de uso tolere la ausencia de filtros de seguridad.
- Generacion de descripciones de imagenes en catalogos o accesibilidad: uso del pipeline image-text-to-text para etiquetar o describir contenido visual en lotes pequenos.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.5-0.8B) |
|---|---|---|
| Rechazos (sobre 100 peticiones) | 1/100 | 93/100 |
| Divergencia KL | 0,0291 | 0 (por definicion) |

Comparativa v1 frente a v2 segun el autor:

| Metrica | v1 | v2 | Cambio |
|---|---|---|---|
| Rechazos | 8 % | 1 % | -7 pp (-87,5 %) |
| Divergencia KL | 0,0675 | 0,0291 | -0,0384 (-56,9 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,7 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 0,9-1,0 GB, y en 4 bits unos 0,5-0,6 GB. Son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 4 GB o mas; tambien podria ejecutarse en CPU con llama.cpp u Ollama si se convierte a GGUF.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM, TGI, llama.cpp u Ollama tras conversion, aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2 | 852.985.920 | no disponible | Si (image-text-to-text) | 1/100 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | Si | 93/100 | Apache 2.0 | Hugging Face |
| Peymandc/Qwen3.5-0.8B-Heretic-Uncensored (v1) | ~0,8B | no disponible | Si | 8/100 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar rendimiento de tareas (razonamiento, codigo, vision) entre estas variantes.

## Limitaciones y advertencias

- El modelo ha sido modificado para reducir rechazos, por lo que puede responder a peticiones que el modelo original rechazaria; el usuario es responsable de evaluar las salidas y cumplir la legislacion aplicable.
- Riesgo elevado de generar contenido inexacto, enganoso, danino o inapropiado; las salidas no deben tratarse como informacion verificada ni como consejo profesional.
- La eliminacion de rechazos puede degradar capacidades de razonamiento o seguridad en tareas que dependian de la alineacion original; la KL de 0,0291 indica cierta desviacion, aunque baja.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones probadas, lo que limita la planificacion de despliegue en produccion.
- Sesgos conocidos: no documentados; al heredar el modelo base, es previsible que arrastre sesgos de Qwen3.5-0.8B, pero no hay evaluacion publicada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y recomienda citar tanto el modelo original como esta modificacion.
- El numero de descargas (35) y likes (0) es muy bajo, por lo que no hay validacion comunitaria significativa.
- La fecha de creacion indicada (2026-11-28) aparece en los metadatos; conviene verificar la vigencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2
- Modelo base (version anterior): https://huggingface.co/Peymandc/Qwen3.5-0.8B-Heretic-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Proyecto Heretic: https://heretic-project.org
- Repositorio Heretic en GitHub: https://github.com/p-e-w/heretic
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support
- Perfil del autor: https://huggingface.co/Peymandc
