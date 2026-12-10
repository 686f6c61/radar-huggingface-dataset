# tiny-random/flung-8b

## Resumen

`tiny-random/flung-8b` es un checkpoint diminuto inicializado de forma aleatoria, publicado por el usuario `tiny-random`, que reproduce la arquitectura del modelo `black-forest-labs/flung-8b` a una escala reducida para tareas de pruebas y depuracion. No es un modelo entrenado ni utilizable en produccion: sus pesos son aleatorios y su unico proposito declarado es verificar que el codigo de modelado remoto, generacion y tokenizador del modelo original funciona correctamente en un entorno controlado.

La arquitectura es un "FLUNG language-flow TextDiT", es decir, un transformer de difusion para texto (Diffusion Transformer aplicado a generacion de lenguaje) con muestreo mediante flow-map. El checkpoint original tiene 9,03 mil millones de parametros en BF16, 34 capas, anchura de modelo de 3.584 y 56 cabezas de atencion; esta version reducida conserva la misma estructura pero con 4 capas, anchura 32 y 4 cabezas, sumando 9.975.424 parametros reales segun los safetensors.

Su relevancia es instrumental: sirve como fixture de integracion para desarrolladores que quieran validar pipelines de transformers con `trust_remote_code`, kernels personalizados o el flujo de generacion conversacional del modelo base antes de descargar los 18 GB del checkpoint completo. No aporta capacidades de lenguaje reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FLUNG language-flow TextDiT (Diffusion Transformer para texto) |
| Parametros totales | 9.975.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos serializados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

Datos adicionales de la model card: profundidad 4, anchura de modelo 32, 4 cabezas de atencion, anchura de time embedding 64, anchura de representacion 32, MLP ratio 4, vocabulario de 151.936 entradas sin embeddings atados, un unico archivo `model.safetensors` de 19,96 MB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FLUNG del checkpoint `black-forest-labs/flung-8b`: un Diffusion Transformer (DiT) adaptado a flujo de lenguaje, con condicionamiento temporal mediante time embedding y muestreo por flow-map. La model card indica que se preservan los archivos remotos de modelado, generacion y tokenizador del modelo original, por lo que la API de inferencia (`generate_chat`) replica la del modelo base, incluyendo parametros como `steps`, `max_new_tokens` y `stable_stop`.

No hay entrenamiento: el checkpoint se genera con inicializacion aleatoria y se serializa en BF16. La model card senala que las dos matrices de vocabulario no atadas dominan el tamano del checkpoint original (18,06 GB para 9,03B parametros), lo que explica que incluso con solo 9,98M de parametros el archivo resultante pese casi 20 MB. El repositorio incluye el script de creacion (`.meta/create_model.py`), el log de estructura (`.meta/model.log`) y el entorno (`.meta/env.json`), y declara haber sido generado por "GPT-6.1-Sol".

## Capacidades

- Generacion de texto mediante el pipeline `text-generation` declarado, aunque con pesos aleatorios la salida no es coherente.
- Extraccion de caracteristicas (`feature-extraction` entre los tags), heredada de la interfaz `AutoModel`.
- Generacion conversacional a traves de `generate_chat(messages, tokenizer, steps, max_new_tokens, stable_stop)`, con formato de mensajes rol/contenido.
- Ejecucion con `trust_remote_code=True` y `use_kernels=False`, lo que permite probar rutas de codigo personalizado sin kernels compilados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Pruebas de integracion de `transformers`: validar que `AutoModel.from_pretrained` con `trust_remote_code=True` carga correctamente un modelo con codigo remoto antes de usar el checkpoint real de 18 GB.
- Depuracion de pipelines de generacion: ejercitar la funcion `generate_chat` con parametros como `steps=8`, `max_new_tokens=16` y `stable_stop=0` para comprobar el contrato de salida (`text`, `n_tokens`).
- CI/CD de librerias: usar el checkpoint como fixture ligero en tests automatizados que verifiquen compatibilidad de versiones de transformers o de CUDA sin consumir ancho de banda ni VRAM.
- Desarrollo de tokenizadores: probar el tokenizador heredado con vocabulario de 151.936 entradas en escenarios de codificacion y decodificacion.
- Validacion de rutas de kernels: comprobar el comportamiento con `use_kernels=False` frente a rutas con kernels personalizados en el modelo completo.
- Formacion y demos: ilustrar la estructura interna de un TextDiT (time embedding, MLP ratio, cabezas) con un modelo que cabe en cualquier equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) careceria de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (9,98M parametros, ~20 MB de pesos mas activaciones y cache del tokenizador).
- GPU recomendadas: cualquier GPU con soporte BF16; tambien funciona en CPU para pruebas.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via verificada en la model card; vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles; con 4 capas y anchura 32 la inferencia es practicamente instantanea, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/flung-8b | 9,98M | no disponible | Fixture de pruebas de la arquitectura FLUNG | no disponible | Hugging Face |
| black-forest-labs/flung-8b | 9,03B | no disponible | Modelo base de generacion de texto (TextDiT) | no disponible | Hugging Face |
| Otros modelos "tiny-random" de Hugging Face | variable (tipicamente < 20M) | no disponible | Pruebas de carga y pipelines | variable | Hugging Face |

La comparacion relevante es con su propio modelo base: misma arquitectura y mismo codigo remoto, pero con 34 capas y 3.584 de anchura frente a 4 capas y 32 de anchura, y 18,06 GB de pesos frente a 19,96 MB.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: el modelo no produce texto coherente ni responde a instrucciones; no debe usarse en produccion.
- Licencia no disponible: no se puede asumir permiso de uso comercial; hay que consultar la licencia del modelo base `black-forest-labs/flung-8b`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar los archivos remotos antes de usarlo.
- Idiomas y contexto no declarados; no hay garantia de comportamiento multilingue ni de ventana de contexto concreta.
- La model card indica que el repositorio fue generado automaticamente, por lo que la documentacion puede contener imprecisiones.
- Riesgo de confusion: el nombre "8b" hace referencia al modelo base, no al tamano de este checkpoint (9,98M de parametros).
- Sin datos de sesgos, alucinacion o robustez; al no estar entrenado, estas evaluaciones no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiny-random/flung-8b
- Modelo base: https://huggingface.co/black-forest-labs/flung-8b
- Script de creacion: https://huggingface.co/tiny-random/flung-8b/blob/main/.meta/create_model.py
- Log de estructura: https://huggingface.co/tiny-random/flung-8b/blob/main/.meta/model.log
- Entorno de creacion: https://huggingface.co/tiny-random/flung-8b/blob/main/.meta/env.json
