# reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking

## Resumen

Dualmind-Qwen-1.7B-Thinking es un modelo de lenguaje de 1.700 millones de parametros efectivos (2.031.739.904 parametros totales segun los metadatos del Hub) desarrollado por reaperdoesntknow, dentro de la division de investigacion de Convergent Intelligence LLC. Se trata de un ajuste fino por supervisado (SFT) del modelo base reaperdoesntknow/DualMinded-Qwen3-1.7B, a su vez derivado de la familia Qwen3-1.7B, entrenado sobre aproximadamente 2,5 millones de tokens de trazas de razonamiento de Claude Opus 4.6 procedentes del dataset nohurry/Opus-4.6-Reasoning-3000x-filtered.

El modelo busca trasladar a un tamano de 1,7B los patrones de deliberacion de un modelo frontera: cadenas de razonamiento mas largas, autocorreccion, retroceso cuando una linea de pensamiento se debilita y sintesis entre enfoques alternativos. La propuesta metodologica, denominada DualMind, sostiene que el bucle cognitivo (explorar, examinar, responder) puede absorberse como senal de entrenamiento mediante SFT estandar, sin cambios arquitectonicos.

Es relevante ahora porque representa una linea de trabajo de destilacion de trazas de razonamiento hacia modelos pequenos desplegables en hardware de consumo, con licencia Apache 2.0 y compatibilidad con text-generation-inference y endpoints. El modelo esta orientado exclusivamente al ingles y su contexto maximo declarado es de 40.960 tokens, aunque el entrenamiento se realizo con una longitud maxima de secuencia de 4.096.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (posicion maxima); entrenado con 4.096 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,1 GB |
| Dimension oculta | 2.048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension intermedia | 6.144 |
| Dimension de cabeza | 128 |
| Vocabulario | 151.936 |
| Precision | BF16 |
| Funcion de activacion | SiLU |
| Modelo base | reaperdoesntknow/DualMinded-Qwen3-1.7B |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Qwen3 (Qwen3ForCausalLM), con 28 capas, dimension oculta de 2.048, 16 cabezas de consulta y 8 de clave/valor mediante atencion con consultas agrupadas (GQA), dimension de cabeza de 128, capa intermedia de 6.144, activacion SiLU y un vocabulario de 151.936 tokens. Los pesos se publican en BF16 en formato safetensors.

El entrenamiento consistio en un SFT con TRL SFTTrainer sobre aproximadamente 2,5 millones de tokens adicionales del dataset nohurry/Opus-4.6-Reasoning-3000x-filtered, con una longitud maxima de secuencia de 4.096, 512 pasos totales y unas 7,4 epocas, ejecutado en NVIDIA H100 en BF16. La perdida de entrenamiento paso de 1,744 a 1,455 y la perdida de evaluacion final fue de 1,406, por debajo de la perdida de entrenamiento final, lo que el autor interpreta como ausencia de sobreajuste. La precision por token paso del 61,0 % al 67,8 %. La model card menciona tambien el dataset zai-org/LongWriter-6k en las etiquetas, aunque no detalla su peso en la mezcla. No se documenta una fase de RLHF ni de DPO. La innovacion declarada es metodologica: destilar la "forma de la deliberacion" de las trazas de un modelo frontera mediante SFT, en lugar de datos sinteticos de inferencia logica.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (apply_chat_template).
- Razonamiento extendido con cadenas de deliberacion largas, autocorreccion y retroceso, aprendidas de trazas de Opus 4.6.
- Razonamiento multifase emergente: exploracion, reconsideracion y conclusion dentro de una misma respuesta.
- Generacion de codigo y resolucion de problemas tecnicos, como capacidad heredada de Qwen3 y reforzada por el dataset de trazas.
- Ventana de contexto nominal de 40.960 tokens, aunque el entrenamiento se limito a 4.096, por lo que el rendimiento mas alla de esa longitud no esta validado.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito con etiquetas dedicadas.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: el modelo puede ejecutarse en una GPU de consumo y generar cadenas de razonamiento extendidas para depuracion de logica, analisis de algoritmos o explicacion paso a paso de fragmentos de codigo, aprovechando la senal de deliberacion absorbida del profesor.
- Prototipado de agentes de un solo paso con autoverificacion: aunque no se documenta tool calling, la tendencia del modelo a reconsiderar y autocorregirse permite usarlo en bucles externos de critica y refinamiento orquestados por el desarrollador.
- Generacion de explicaciones tecnicas largas: con ventanas de generacion de 1.024 a 2.048 tokens y temperatura de 0,6 a 0,8, es adecuado para producir articulos explicativos, documentacion razonada o tutoriales donde interesa mostrar el proceso de pensamiento.
- Educacion y tutoria automatizada en ingles: el modelo puede desglosar problemas de fisica, matematicas o informatica mostrando alternativas y corrigiendo hipotesis intermedias, util en plataformas de aprendizaje con presupuesto de computo reducido.
- Investigacion en destilacion de razonamiento: sirve como caso de estudio reproducible para comparar la absorcion de trazas de un modelo frontera frente a datos sinteticos, gracias a que se publican curvas de perdida y precision por token.
- Evaluacion de modelos pequenos en entornos edge: con 2,03B parametros en BF16 y cuantizacion posterior, puede desplegarse en estaciones de trabajo o portatiles con GPU para tareas de generacion de texto en ingles sin dependencia de la nube.
- Generacion de borradores con autocritica en pipelines de contenido: el modelo produce de forma natural fases de exploracion y revision, lo que permite usarlo como generador de primeros borradores que luego se filtran o revisan automaticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de entrenamiento de 1,744 a 1,455, perdida de evaluacion de 1,406 y precision por token del 61,0 % al 67,8 %. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 4,1 GB de VRAM solo para pesos (2,03B parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para secuencias moderadas.
- Inferencia cuantizada a 8 bits: alrededor de 2,5 a 3 GB de VRAM; a 4 bits, en torno a 1,5 a 2 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H100; para inferencia son suficientes GPU de consumo como RTX 4090, RTX 4080, RTX 3090 o RTX 4070 Ti, y cabe en GPU de 8 GB con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en BF16 con contexto moderado, y en tarjetas de 6 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference y endpoints compatibles; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un Qwen3 estandar en safetensors deberian ser compatibles con conversiones adicionales.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota sobre contexto: aunque la posicion maxima es de 40.960 tokens, el entrenamiento se hizo a 4.096, por lo que el uso con contextos muy largos puede degradar la calidad y aumentar el consumo de cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dualmind-Qwen-1.7B-Thinking | ~2,03B (1,7B efectivos) | 40.960 (entrenado a 4.096) | SFT sobre trazas de razonamiento de Opus 4.6 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base original) | ~2,03B | 32.768 en la familia Qwen3 | Modelo generalista con modo thinking nativo | Apache 2.0 | Hugging Face |
| DualMind (variante LogicInference) | ~1,7B | no disponible | SFT sobre datos de inferencia logica | Apache 2.0 | Hugging Face |
| TopologicalQwen | no disponible | no disponible | Destilacion de conocimiento topologico desde un modelo de 30B | no disponible | Hugging Face |

La comparativa se limita a la propia familia DualMind y al Qwen3 base, ya que la informacion proporcionada no incluye datos de rendimiento de terceros. Frente a Qwen3-1.7B, este modelo sustituye el entrenamiento generalista por una senal especifica de deliberacion; frente a la variante LogicInference de DualMind, el autor describe un comportamiento menos mecanico y mas orientado a la autocorreccion. No hay datos de benchmarks que permitan afirmar superioridad numerica en ninguna tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al derivar de Qwen3 y de trazas de un modelo frontera en ingles, es esperable sesgo linguistico hacia el ingles y sesgos heredados de los datos de entrenamiento.
- Riesgo de alucinacion: no se ha evaluado; las cadenas de razonamiento largas pueden producir justificaciones plausibles pero incorrectas, especialmente en dominios fuera de la distribucion de entrenamiento.
- Limitacion de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Limitacion de contexto: el entrenamiento se realizo a 4.096 tokens pese a la ventana nominal de 40.960; el uso con contextos largos puede degradar la coherencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (Opus-4.6-Reasoning-3000x-filtered y LongWriter-6k) y las implicaciones de destilar trazas de un modelo de terceros.
- Caveat de produccion: el modelo tiene 2.114 descargas y 1 like en el Hub, con una madurez baja y sin evaluaciones independientes; el autor recomienda temperatura de 0,6 a 0,8 y penalizacion de repeticion de 1,1 a 1,2 para evitar bucles en cadenas largas.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones que lo requieran.
- El repositorio ocupa 8,1 GB, lo que sugiere la presencia de artefactos adicionales (checkpoints o ficheros de entrenamiento) mas alla de los pesos en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Modelo base: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Modelo Disctil-Qwen3-1.7B: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante DualMind (LogicInference): https://huggingface.co/reaperdoesntknow/DualMind
- Variante TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
