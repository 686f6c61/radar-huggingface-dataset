# sailu4/darija-llm-lab-poc

## Resumen

Darija LLM Lab Proof of Concept es un modelo de lenguaje experimental de tipo decoder-only desarrollado por el usuario sailu4 para el dariya (arabe marroqui). Se trata de un GPT minimo entrenado desde inicializacion aleatoria, concebido como ejercicio educativo para inspeccionar el comportamiento de un transformer pequeno sobre un corpus de dariya, no como un modelo utilizable en produccion.

El modelo cuenta con 368.000 parametros totales, dos bloques transformer, anchura de embedding de 64, cuatro cabezas de atencion y una longitud de contexto de solo 64 tokens. Utiliza un tokenizador ByteLevel BPE con un vocabulario de 2.000 tokens y se publica en el checkpoint del paso 500 de entrenamiento.

Su relevancia es exclusivamente pedagogica: sirve para estudiar el pipeline completo de entrenamiento de un LM desde cero (tokenizacion, bucle de entrenamiento, evaluacion con perplejidad) sobre un idioma de bajos recursos como el dariya. El propio autor advierte que las muestras generadas siguen siendo repetitivas y no son fiablemente fluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 2 bloques |
| Parametros totales | 368.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (arabe), ary (arabe marroqui/dariya) |
| Licencia | no disponible en la model card; los datos de origen son CC BY-NC 4.0 |
| Formato de pesos | safetensors (clases PyTorch personalizadas, no cargable con `transformers.AutoModel`) |
| Anchura de embedding | 64 |
| Cabezas de atencion | 4 |
| Vocabulario | 2.000 tokens (ByteLevel BPE) |
| Checkpoint publicado | paso 500 |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only convencional de dos bloques. Cada bloque combina atencion multi-cabeza causal y una red feed-forward con conexiones residuales y normalizacion. La secuencia pasa por embeddings de token y de posicion, se procesa a traves de los bloques causales y finalmente se proyecta a una distribucion sobre el siguiente token. No incorpora innovaciones como atencion lineal, decodificacion especulativa ni mezcla de expertos.

El entrenamiento parte de pesos aleatorios y usa entropia cruzada de siguiente token con el optimizador AdamW. El checkpoint de 500 pasos agrega 200 pasos iniciales, 100 pasos reanudados y 200 pasos adicionales con decaimiento coseno del learning rate. La seleccion del checkpoint se hizo sobre datos de validacion. Los datos de entrenamiento provienen unicamente de la columna `darija` del dataset `darija_english` de AtlasIA (revision `c6468fe948155c935c7a8ce59db7df895ad1296a`), con un split de 900 documentos de entrenamiento y 100 de validacion; el tokenizador se entreno solo sobre el split de entrenamiento. No consta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto de siguiente token sobre dariya, con resultados repetitivos y no fiablemente fluidos segun el propio autor.
- Modelado de lenguaje a nivel educativo: permite inspeccionar distribuciones de siguiente token y comportamiento de atencion causal.
- Entrada y salida limitadas a contextos de 64 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ar y ary segun los metadatos, sin garantia de calidad.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Docencia sobre entrenamiento de LMs: usar el repositorio y los notebooks del proyecto para explicar tokenizacion BPE, bucle de entrenamiento y calculo de perplejidad en un caso real y de tamano manejable.
- Estudio de idiomas de bajos recursos: analizar como un vocabulario de 2.000 tokens y 900 documentos afectan a la representacion del dariya, comparando con tokenizadores mas grandes.
- Analisis de atencion causal: visualizar los mapas de atencion de las cuatro cabezas sobre secuencias cortas para ilustrar el funcionamiento de la mascara causal.
- Reproduccion de experimentos: reentrenar desde cero con los notebooks publicados y comparar curvas de perdida y checkpoints frente al publicado en el paso 500.
- Pruebas de infraestructura: validar pipelines de carga de safetensors con clases PyTorch personalizadas antes de escalar a modelos mayores.
- Demostracion de limitaciones: mostrar en clase o en un articulo por que un modelo de 368.000 parametros y 64 tokens de contexto no produce texto coherente, como contraste con modelos grandes.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de validacion sobre el split propio del proyecto, no benchmarks estandar.

| Metrica | Resultado de validacion |
|---|---:|
| Entropia cruzada (cross-entropy loss) | 6,6795 |
| Perplejidad | 795,94 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que estas metricas describen solo el split pequeno de validacion y no son un benchmark de capacidad general en dariya.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 368.000 parametros el checkpoint ocupa unos pocos megabytes en safetensors.
- GPU recomendadas: cualquier GPU, incluida CPU; no requiere acelerador dedicado.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: al no ser cargable con `transformers.AutoModel`, requiere el codigo y las clases PyTorch del repositorio GitHub del proyecto; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; por el tamano del modelo serian muy bajos en terminos absolutos, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria. El modelo es un proof of concept educativo de 368.000 parametros y 64 tokens de contexto; los modelos de dariya publicados habitualmente son ordenes de magnitud mayores y no se han proporcionado sus especificaciones en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sailu4/darija-llm-lab-poc | 368.000 | 64 | no disponible (datos de origen CC BY-NC 4.0) | Hugging Face |
| Alternativas de dariya | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El corpus y el modelo son muy pequenos; las salidas pueden ser incoherentes, repetitivas o incorrectas, segun el propio autor.
- La ortografia, el dialecto y el code-switching del dariya varian; la representacion puede ser desigual.
- El split elimina duplicados exactos, pero pueden quedar historias casi duplicadas.
- El checkpoint no tiene una puntuacion separada en un conjunto de test reservado dentro del resumen de evaluacion publicado.
- Los datos de origen declaran licencia CC BY-NC 4.0 (no comercial); la model card no concede derechos separados sobre el checkpoint derivado, por lo que debe revisarse antes de reutilizar o redistribuir datos o pesos.
- No es apto para respuestas factuales, traduccion, moderacion ni decisiones con consecuencias.
- No es directamente cargable con `transformers.AutoModel`; requiere las clases PyTorch personalizadas del proyecto.
- Riesgo de alucinacion y sesgos: no documentado de forma especifica, pero inherente a un modelo entrenado con 900 documentos y sin alineacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sailu4/darija-llm-lab-poc
- Repositorio GitHub del proyecto: https://github.com/BADR-JOULAlI/darija-llm-lab
- Dataset de origen (AtlasIA darija_english): https://huggingface.co/datasets/atlasia/darija_english
