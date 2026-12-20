# oli-mebberson/lattice-quark-2.5b

## Resumen

Lattice Quark 2.5B Base es un modelo de lenguaje de tipo base (no ajustado para seguir instrucciones) entrenado desde pesos aleatorios por Oli Mebberson para el proyecto Lattice. Se trata de un checkpoint final de la fase de preentrenamiento, correspondiente al paso 1.379, con aproximadamente 2.560 millones de parametros. El modelo emplea una arquitectura Transformer decoder-only personalizada dentro del ecosistema nanochat, con 36 capas, un vocabulario de 32.768 tokens y una longitud de contexto de entrenamiento de 2.048 tokens.

El preentrenamiento se realizo sobre aproximadamente 2.890 millones de tokens, un volumen muy reducido en comparacion con modelos base de escala similar, lo que sitúa al modelo en la categoría de experimento de investigación y reproduccion a pequena escala mas que en la de modelo listo para produccion. Su relevancia radica en que documenta de forma transparente el proceso completo (codigo de entrenamiento, evaluacion y comparativa con el checkpoint Quark 1.5B) y en que su licencia MIT permite reutilizar pesos y codigo sin restricciones para investigación o desarrollo posterior.

Al ser un checkpoint base, no ha recibido ajuste por instrucciones ni evaluacion como modelo conversacional, por lo que su uso esperado es la investigación, la continuacion de texto y el punto de partida para ajustes finos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizada (nanochat) |
| Parametros totales | Aproximadamente 2,56 mil millones (2.56B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (usada durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (el release solo incluye pesos en formato nativo nanochat `.pt`; no hay exportaciones GGUF, MLX ni Transformers) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Checkpoint nativo nanochat `.pt` (8,02 GB decimales) acompanado de `meta_001379.json` y tokenizador propio (`tokenizer.pkl`, `token_bytes.pt`) |

Otros datos de configuracion: 36 capas, vocabulario de 32.768 tokens, preentrenamiento de aproximadamente 2,89 mil millones de tokens en 1.379 pasos.

## Arquitectura y entrenamiento

Quark 2.5B es un Transformer decoder-only con una implementacion propia del stack nanochat, de 36 capas y aproximadamente 2,56B de parametros. El tokenizador es propio del proyecto, con un vocabulario de 32.768 tokens. El contexto de entrenamiento se limito a 2.048 tokens, lo que condiciona tanto la ventana efectiva como la capacidad de razonamiento de largo alcance del checkpoint.

El entrenamiento partio de pesos aleatorios ("from-scratch") y consumio unos 2,89 mil millones de tokens repartidos en 1.379 pasos. No se documenta en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones, ni la composicion exacta del dataset de preentrenamiento. El checkpoint final alcanzo 0,533312 bits por byte en validacion sobre su conjunto retenido. La release no incluye el estado del optimizador, solo los pesos del modelo, los metadatos y los ficheros del tokenizador.

## Capacidades

- Generacion de texto y continuacion de secuencias en ingles (modelo base, sin alineacion conversacional).
- Razonamiento y codigo solo de forma emergente y no garantizada: al no estar ajustado por instrucciones, no se ha evaluado su rendimiento en tareas de chat, codigo o matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se reportan evaluaciones en otros idiomas.
- No dispone de modo de pensamiento (thinking), vision, audio ni otras modalidades.
- El paquete incluye tokenizador propio, lo que permite reproducir la tokenizacion exacta usada en entrenamiento.

## Casos de uso

- Investigacion sobre entrenamiento from-scratch: el modelo sirve como referencia reproducible para estudiar el efecto del tamano, los pasos de entrenamiento y la tokenizacion en un presupuesto de computo pequeno, dado que el codigo de entrenamiento y evaluacion esta publicado.
- Punto de partida para ajuste fino: al ser un checkpoint base con licencia MIT, puede usarse como inicializacion para SFT o DPO en tareas concretas de dominio en ingles, siempre que se acepte su ventana de 2.048 tokens.
- Experimentos de escalado y comparativas: la publicacion incluye una comparativa directa con Quark 1.5B en el bundle CORE de 22 tareas, lo que lo hace util como punto de control en estudios de escalado a baja escala.
- Generacion de texto de completado en pipelines de investigacion: puede integrarse en scripts de evaluacion de perplejidad o bits por byte para validar implementaciones de tokenizadores y kernels de atencion.
- Docencia y formacion tecnica: su arquitectura sencilla (36 capas, contexto corto, tokenizador propio) y su licencia permisiva lo hacen adecuado para explicar el ciclo completo de preentrenamiento de un LLM.
- Pruebas de infraestructura de inferencia: sirve para validar el despliegue de checkpoints nativos nanochat y medir el coste de carga de un modelo de 2,56B en un solo acelerador antes de pasar a modelos mayores.

## Benchmarks y rendimiento

| Checkpoint base | CORE |
|---|---:|
| Quark 2.5B, paso 1.379 | 0,2148 |
| Quark 1.5B, paso 1.500 | 0,1720 |

Ambos checkpoints se evaluaron con la misma version del evaluador de nanochat y el mismo bundle CORE completo de 22 tareas, cada modelo con su propio tokenizador. La diferencia es de +0,0428 en CORE. El run de 2.5B termino en 0,533312 bits por byte de validacion sobre su conjunto retenido; el autor indica que esa cifra no es una comparacion emparejada con el modelo de 1.5B. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (fp32, dado el formato `.pt` de 8,02 GB): en torno a 10-12 GB incluyendo activaciones y overhead; en fp16/bf16 el peso baja a unos 5,1 GB y el total estimado a 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para fp32 o 8 GB para bf16; una RTX 4090 (24 GB), A100 (40/80 GB) o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (por ejemplo RTX 3070/4060 Ti en adelante) y en tarjetas de 12 GB o mas en fp32.
- Opciones de despliegue: no hay exportaciones GGUF, MLX ni Transformers, por lo que no es directamente compatible con llama.cpp, Ollama, vLLM ni TGI. El despliegue previsto es mediante el codigo nanochat fijado por el autor, con `NANOCHAT_BASE_DIR` apuntando al directorio descargado, modelo `quark-2.5b` y paso `1379`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lattice Quark 2.5B Base | ~2,56B | 2.048 tokens | CORE 0,2148 (paso 1.379) | MIT | Checkpoint nativo nanochat en Hugging Face |
| Lattice Quark 1.5B Base | ~1,5B | No disponible | CORE 0,1720 (paso 1.500) | No disponible en la informacion | Mismo proyecto nanochat |
| Alternativas de ~2-3B con ajuste por instrucciones | ~2-3B | Habitualmente 4K-32K | No disponible en la informacion | Variables | Formatos Transformers/GGUF habituales |

La unica comparativa documentada por el autor es frente a Quark 1.5B en el bundle CORE. No se dispone de datos comparativos con modelos externos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no debe usarse como asistente directo ni como chatbot; puede producir respuestas incorrectas o incoherentes.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Entrenado con solo ~2,89B de tokens, muy por debajo de lo habitual en modelos de su escala, lo que limita su conocimiento factual y su calidad general.
- Solo soporta ingles; no hay evaluacion en castellano ni en otros idiomas.
- No se ha medido su seguridad ni su fiabilidad para uso en produccion, segun el propio autor.
- Riesgo de alucinacion elevado por el bajo volumen de entrenamiento y la ausencia de alineacion.
- Sesgos desconocidos: no se documenta analisis de sesgos ni composicion del dataset.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de alineacion y de evaluacion de seguridad traslada al usuario toda la responsabilidad sobre el despliegue.
- Compatibilidad limitada: al no existir exportaciones a GGUF, MLX ni Transformers, la integracion exige usar el codigo nanochat fijado por el autor y su tokenizador propio.
- El estado del optimizador no se incluye, por lo que no es posible reanudar el entrenamiento exactamente desde el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oli-mebberson/lattice-quark-2.5b
- Configuracion de benchmarks: https://lattice.mebbo.cloud/benchmarks/quark-2-5b.html
- Articulo comparativo: https://lattice.mebbo.cloud/blog/quark-2-5b.html
- Codigo de entrenamiento y evaluacion: https://github.com/olii-dev/quark-5090-q2/tree/ffd3383757fbe22e35dc8dde9d8756d0127af53a
