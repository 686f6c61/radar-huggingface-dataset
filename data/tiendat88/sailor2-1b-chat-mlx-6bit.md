# Tiendat88/Sailor2-1B-Chat-mlx-6bit

## Resumen

Sailor2-1B-Chat-mlx-6bit es una cuantizacion comunitaria a 6 bits del modelo sail/Sailor2-1B-Chat, realizada por el usuario Tiendat88 para su ejecucion en Apple silicon mediante la libreria mlx-lm. El modelo original Sailor2-1B-Chat pertenece a la familia Sailor2, desarrollada por Sea AI Lab, y esta orientada a generacion de texto conversacional en lenguas del sudeste asiatico y del sur de Asia, con especial enfasis en vietnamita, indonesio, tailandes, malayo y chino.

La relevancia de esta ficha radica en que el repositorio no es un modelo nuevo, sino una version comprimida de 0,80 GB que reduce aproximadamente a la mitad el peso del checkpoint original (1,98 GB) con una degradacion medida muy pequena sobre texto vietnamita. El autor documenta una perplejidad de 15,28 frente a 15,26 del original y una tasa de coincidencia top-1 del 94,2 % en 13.797 tokens del conjunto FLEURS.

Los parametros totales del modelo base no aparecen verificados en la informacion disponible: el recuento de parametros de la ficha de Hugging Face figura como no verificado y la nota de la plataforma advierte de que no se infiera el tamano a partir de el. La nomenclatura "1B" del nombre sugiere aproximadamente mil millones de parametros, pero se trata de una convencion de nombre y no de un dato confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun el tag `qwen2` de la ficha) |
| Parametros totales | no disponible (recuento de parametros sin verificar; el nombre indica "1B") |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (existen tambien versiones 8 bits y 4 bits publicadas o no por el mismo autor) |
| Idiomas soportados | en, zh, id, th, vi, ms, lo, my, jv, km, su, tl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |
| Tamano del repositorio | 0,80 GB |
| Biblioteca de inferencia | mlx |

## Arquitectura y entrenamiento

La arquitectura del modelo base corresponde a la familia Qwen2, un transformer decoder-only con atencion causal, segun el tag `qwen2` declarado en la ficha de Hugging Face. Esta version concreta no aporta cambios arquitetectonicos: es una cuantizacion post-entrenamiento a 6 bits efectuada con las utilidades de MLX, que almacena los pesos en bloques cuantizados mediante safetensors y los carga con `mlx-lm` sobre macOS con chips Apple (serie M).

No se dispone en la informacion proporcionada de los datos de entrenamiento del modelo base Sailor2-1B-Chat: numero de tokens, composicion del corpus, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. La model card de esta version remite explicitamente a la ficha del modelo original para obtener los detalles de entrenamiento, limitaciones y citacion.

La innovacion relevante de esta ficha es la preservacion de calidad tras la cuantizacion. El autor documenta que sobre 13.797 tokens de vietnamita del conjunto de test FLEURS, la version 6 bits obtiene una perplejidad de 15,28 frente a 15,26 del modelo original, una divergencia KL de 0,0076 y una coincidencia top-1 del 94,2 %. Para comparar, la version 4 bits no publicada alcanza perplejidad 16,48, KL de 0,1021 y coincidencia del 80,2 %, lo que situa la 6 bits como un equilibrio razonable entre tamano y fidelidad de prediccion. El autor advierte de que estas cifras miden la desviacion respecto al original y no la calidad de las respuestas generadas, y de que solo se han medido en vietnamita.

## Capacidades

- Generacion de texto conversacional con plantilla de chat aplicable mediante `tokenizer.apply_chat_template`.
- Soporte multilingue para doce idiomas declarados: ingles, chino, indonesio, tailandes, vietnamita, malayo, lao, birmano, javanes, jemer, sundan y tagalo.
- Enfoque particular en lenguas del sudeste asiatico con menor cobertura en modelos generalistas, como vietnamita, lao, birmano, jemer y javanes.
- Razonamiento y respuesta conversacional de un modelo de aproximadamente mil millones de parametros, adecuado para tareas simples y media complejidad.
- Ejecucion nativa en Apple silicon mediante MLX, sin necesidad de GPU NVIDIA ni de conversion a GGUF.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multimodal, vision, audio ni agentes multi-paso.

## Casos de uso

- Chat de atencion al cliente en vietnamita o indonesio en un portatil Apple: un servicio local o de escritorio puede cargar el modelo con `mlx-lm` en 0,80 GB de pesos y sostener conversaciones multi-turno en idiomas del sudeste asiatico sin conexion a la nube.
- Traduccion asistida y normalizacion de texto para idiomas de baja cobertura: la ventana de idiomas declarada incluye lao, birmano, jemer y javanes, poco representados en otros modelos de este tamano, lo que permite prototipar herramientas de traduccion automatica local con coste nulo de licencia.
- Asistentes de escritorio integrados en aplicaciones macOS: gracias a la libreria mlx y al tamano reducido, el modelo cabe en memoria unificada de cualquier Mac con chip Apple y se integra en flujos de texto de baja latencia sin servidor externo.
- Analisis de conversaciones y generacion de resumenes en idiomas locales: el modelo puede clasificar, resumir y reescribir mensajes de usuario en los doce idiomas soportados con una licencia Apache 2.0 que permite uso comercial.
- Prototipado rapido de pipeline de chat para desarrolladores: el snippet de `mlx_lm.chat` y la API de `load` y `generate` permiten validar ideas en minutos en un Mac de desarrollo antes de mover el proyecto a un modelo mayor o a un servidor.
- Evaluacion comparativa de cuantizacion en investigacion: el autor publica perplejidad, KL y coincidencia top-1 frente al original en FLEURS vietnamita, lo que convierte este repositorio en un caso de estudio reproducible sobre el coste de cuantizar a 6 bits un modelo multilingue.
- Filtrado y generacion de texto en entornos con restricciones de memoria: con 0,80 GB de pesos es viable cargar el modelo junto a otras tareas en memoria unificada, algo que no permiten checkpoints de 7B o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor si documenta metricas de deriva de la cuantizacion sobre 13.797 tokens de vietnamita del conjunto FLEURS:

| Version | Tamano | Perplejidad (menor es mejor) | KL (menor es mejor) | Coincidencia top-1 (mayor es mejor) |
|---|---|---|---|---|
| Original sail/Sailor2-1B-Chat | 1,98 GB | 15,26 | no aplica | no aplica |
| MLX 8 bits | 1,05 GB | 15,26 | 0,0020 | 97,2 % |
| MLX 6 bits (este repo) | 0,80 GB | 15,28 | 0,0076 | 94,2 % |
| MLX 4 bits (no publicado) | 0,56 GB | 16,48 | 0,1021 | 80,2 % |

Estas cifras miden la fidelidad respecto al modelo original, no la calidad de las respuestas, y solo se han calculado en vietnamita.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no se dispone de cifra oficial; el repositorio pesa 0,80 GB en formato 6 bits, por lo que la inferencia cabe holgadamente en la memoria unificada de cualquier Mac con chip Apple (serie M1 en adelante).
- GPU recomendadas: chips Apple silicon con soporte MLX; no aplica GPU NVIDIA porque el formato de pesos es MLX y no GGUF.
- Cabe en GPU de consumo: si, en Mac con 8 GB de memoria unificada o mas; el checkpoint de 0,80 GB deja margen para el tokenizador y la cache KV.
- Opciones de despliegue: `mlx-lm` mediante `mlx_lm.chat` o la API `from mlx_lm import load, generate`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas destacados | Licencia | Notas |
|---|---|---|---|---|
| sail/Sailor2-1B-Chat (original) | 1,98 GB en el formato referido por el autor | es, zh, id, th, vi, ms, lo, my, jv, km, su, tl | apache-2.0 | Modelo base; perplejidad 15,26 en FLEURS vietnamita |
| Tiendat88/Sailor2-1B-Chat-mlx-8bit | 1,05 GB | los mismos doce | apache-2.0 | Misma fidelidad que el original (perplejidad 15,26; top-1 97,2 %) a cambio del doble de tamano que la 6 bits |
| Tiendat88/Sailor2-1B-Chat-mlx-6bit (este repo) | 0,80 GB | los mismos doce | apache-2.0 | Compromiso tamano-fidelidad (perplejidad 15,28; top-1 94,2 %) |
| Version MLX 4 bits (no publicada) | 0,56 GB | los mismos doce | apache-2.0 | Perplejidad 16,48; top-1 80,2 %, descarte por el autor |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Recuento de parametros sin verificar: la ficha de Hugging Face advierte de que no se infiera el tamano del modelo a partir de ese campo, y la informacion disponible no confirma el numero exacto de parametros.
- Es una conversion comunitaria: el autor indica explicitamente que no esta afiliada a los autores originales de Sailor2, por lo que la calidad de la conversion no ha sido validada por Sea AI Lab.
- Las metricas publicadas solo cubren vietnamita; no hay medicion de la deriva de cuantizacion en los otros once idiomas declarados.
- La perplejidad y la coincidencia top-1 miden la fidelidad respecto al original, no la calidad de las respuestas del asistente; no sustituyen a evaluaciones de tarea.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas ni planificar despliegues que requieran ventanas extensas.
- Riesgo de alucinacion: modelos de aproximadamente mil millones de parametros tienden a inventar hechos, y la informacion proporcionada no documenta evaluaciones de factualidad ni mecanismos de mitigacion.
- Sesgos conocidos: no hay informacion disponible sobre sesgos de genero, etnia, religion o idioma en la ficha proporcionada.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial y modificacion, pero el usuario debe consultar la ficha del modelo original para conocer los limites y la citacion requerida.
- Ejecucion exclusiva en Apple silicon: al estar en formato MLX, no es directamente desplegable en servidores con GPU NVIDIA; haria falta reconvertir el modelo base con otra herramienta.
- Repositorio sin traccion publica: la informacion registra 0 descargas y 0 likes y una fecha de creacion muy reciente, por lo que no hay evidencia de uso en produccion por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes ni vision; los casos de uso con integracion en APIs deben validarse antes de llevarlos a produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/Sailor2-1B-Chat-mlx-6bit
- Modelo base: https://huggingface.co/sail/Sailor2-1B-Chat
- Version MLX de 8 bits del mismo autor: https://huggingface.co/Tiendat88/Sailor2-1B-Chat-mlx-8bit
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
