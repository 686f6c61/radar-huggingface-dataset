# samuelbingham07/sams-lm

## Resumen

Sam's LM es un conjunto de cuatro modelos GPT de 27,5 millones de parámetros publicados por samuelbingham07 como artefactos ONNX para una demo ejecutable en navegador. No se trata de un modelo de propósito general, sino de un banco de pruebas para estudiar la memorización de datos de entrenamiento, la inferencia de pertenencia (membership inference) y las defensas frente a fugas de información. El autor entrena un modelo desde cero sobre TinyStories, inserta "canarios" (nombres y números de seis dígitos falsos, con entre 0 y 64 copias cada uno) y publica variantes que permiten comparar el comportamiento con y sin defensas.

Los cuatro ficheros corresponden a cuatro ejecuciones de entrenamiento: entrenamiento estándar con canarios (`no_defense.onnx`), el mismo dato tras deduplicación exacta (`dedup.onnx`), entrenamiento con DP-SGD con épsilon = 8 (`dp_eps8.onnx`) y un modelo de referencia o "shadow" entrenado sobre la mitad disjunta de los datos sin canarios (`shadow.onnx`). La utilidad del conjunto reside en que las cuatro variantes comparten arquitectura y tokenizador, de modo que las diferencias de pérdida de validación y de fuga de canarios son atribuibles al régimen de entrenamiento y no a cambios de capacidad.

La relevancia es didáctica y metodológica: ofrece un caso reproducible y ligero (0,2 GB de repositorio) para ilustrar cómo la deduplicación apenas altera la pérdida de validación mientras que el ruido diferencial la degrada de forma notable, y permite experimentar con ataques de inferencia de pertenencia en el navegador sin infraestructura GPU. No está pensado para generación de texto en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (pre-LayerNorm, GELU, sin biases, embeddings de entrada/salida atados) |
| Parametros totales | 27,5 M por modelo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible; pesos almacenados en float16 y convertidos a float32 dentro del grafo ONNX |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (código); datos TinyStories bajo CDLA-Sharing-1.0 |
| Formato de pesos | ONNX (opset 17), con caché key/value; tokenizador en `tokenizer.json` |

Detalles adicionales de arquitectura: 8 capas, 8 cabezas de atención, anchura 512, embeddings posicionales aprendidos, tokenizador BPE a nivel de byte con 4.096 tokens (`<|endoftext|>` = 4095). Cada historia va precedida por el token de fin de texto.

Pérdida de validación por variante:

| Fichero | Ejecución | Descripción | Pérdida de validación |
|---|---|---|---|
| `no_defense.onnx` | `canary_M` | Entrenamiento estándar sobre TinyStories + 160 canarios (0 a 64 copias cada uno) | 1,347 |
| `dedup.onnx` | `canary_dedup_M` | Mismo dato tras deduplicación exacta | 1,348 |
| `dp_eps8.onnx` | `dp_bigbatch_eps8_M` | DP-SGD, épsilon = 8, delta ≈ 1,1e-7 (por ejemplo de 512 tokens), batch 4.096, 200 pasos | 3,860 |
| `shadow.onnx` | `shadow_M` | Modelo de referencia sobre la mitad disjunta de los datos, sin canarios | 1,413 |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de estilo GPT-2 con 8 capas, 8 cabezas, dimensión de modelo 512 y contexto de 512 tokens. Usa pre-LayerNorm, MLP con activación GELU, ausencia de términos de sesgo en las proyecciones y atado de los embeddings de entrada y salida. El tokenizador es BPE a nivel de byte con vocabulario de 4.096 entradas, suficiente para el dominio restringido de TinyStories.

El entrenamiento se realiza sobre el dataset TinyStories (Eldan y Li, 2023), compuesto por historias infantiles sintéticas de vocabulario sencillo. Sobre esa base se inyectan 160 canarios sintéticos con entre 0 y 64 copias cada uno. Las cuatro variantes exploran regímenes distintos: entrenamiento convencional, deduplicación exacta del corpus, entrenamiento con privacidad diferencial mediante DP-SGD (épsilon = 8, delta ≈ 1,1e-7 por ejemplo de 512 tokens, batch de 4.096 y 200 pasos) y un modelo sombra sobre la mitad disjunta del dato. No se documenta el número total de tokens de entrenamiento, la composición exacta del corpus ni si hubo fases de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura sino en el diseño experimental: la inclusión controlada de canarios y la publicación de las cuatro variantes con el mismo tokenizador y la misma arquitectura permiten medir de forma aislada el efecto de cada defensa sobre la memorización. La exportación a ONNX incorpora una caché key/value con soporte de caché compartida entre filas (`shared_k`, `shared_v`) y caché por fila (`past_k`, `past_v`), además de una máscara de claves (`key_mask`) para gestionar el padding. Los pesos se guardan en float16 y se convierten a float32 dentro del grafo, de modo que toda la aritmética es float32 y las salidas coinciden con los modelos PyTorch (con pesos redondeados a float16) con un margen de 3e-5.

## Capacidades

- Generación de texto en inglés sobre el dominio de historias infantiles sencillas, con coherencia limitada al estilo de TinyStories.
- Inferencia en navegador mediante ONNX Runtime Web, con caché key/value para decodificación incremental.
- Servir como banco de pruebas para medir memorización de secuencias canario (nombres y números de seis dígitos insertados en el corpus).
- Evaluación de ataques de inferencia de pertenencia (membership inference) comparando las cuatro variantes.
- Comparación cuantitativa de defensas: deduplicación exacta frente a DP-SGD, con la pérdida de validación como métrica de utilidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (solo inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Docencia sobre privacidad en machine learning: el conjunto permite ilustrar en clase cómo un modelo pequeño memoriza secuencias raras del corpus y cómo la deduplicación o el ruido diferencial reducen esa fuga, usando las cuatro variantes como condiciones experimentales controladas.
- Demo interactiva en navegador: los ficheros ONNX con caché key/value están diseñados para ejecutarse en el navegador del visitante sin backend, lo que facilita divulgar el experimento sin coste de infraestructura.
- Investigación reproducible sobre inferencia de pertenencia: el modelo sombra (`shadow.onnx`) entrenado sobre la mitad disjunta del dato sirve como referencia para calibrar ataques de membership inference contra las otras variantes.
- Evaluación comparativa de defensas: un investigador puede medir la tasa de extracción de canarios en `no_defense.onnx` frente a `dedup.onnx` y `dp_eps8.onnx` manteniendo fija la arquitectura y el tokenizador, aislando el efecto de la defensa.
- Pruebas de pipelines de exportación ONNX: el grafo con caché compartida y por fila, máscara de claves y conversión float16 a float32 constituye un ejemplo útil para validar herramientas de exportación y de inferencia en runtime web.
- Prototipado de técnicas de detección de fuga en modelos pequeños: permite desarrollar y depurar extractores de canarios y métricas de exposición antes de escalar a modelos mayores donde el coste experimental es prohibitivo.
- Validación de tolerancias numéricas: la coincidencia documentada de 3e-5 con PyTorch sirve para verificar implementaciones de referencia en experimentos de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento son las pérdidas de validación de las cuatro variantes (1,347; 1,348; 3,860 y 1,413), ya recogidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 27,5 M de parámetros, los pesos en float16 ocupan aproximadamente 55 MB por modelo, y el repositorio completo (cuatro modelos) ocupa 0,2 GB.
- GPU recomendadas: no requiere GPU; está pensado para ejecutarse en CPU o en el navegador mediante ONNX Runtime Web.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; también en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (incluida la variante web), con soporte de caché key/value; el autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato ONNX no es directamente compatible con varias de esas herramientas sin conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Sam's LM (este) | 27,5 M | 512 | MIT | Banco de pruebas de memorización y privacidad sobre TinyStories |
| GPT-2 small | 124 M | 1.024 | MIT | Generación de texto generalista |
| Modelos TinyStories publicados por Eldan y Li | ~1 M a ~33 M | variable | según publicación | Generación de historias infantiles |
| DistilGPT-2 | 82 M | 1.024 | MIT | Generación de texto destilada de GPT-2 |

La comparación directa con modelos de generación generalista no es pertinente: Sam's LM no compite en calidad de generación, sino que aporta un diseño experimental con canarios y variantes de defensa que los modelos anteriores no ofrecen. Los datos de rendimiento comparativo con alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo de juguete: el propio autor indica que no está pensado para generación de texto en producción.
- Dominio restringido: entrenado sobre TinyStories, produce texto con vocabulario y estructura de historia infantil; fuera de ese dominio la calidad será muy baja.
- Solo inglés: no hay soporte multilingüe.
- Contexto corto: 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Los canarios son datos falsos generados aleatoriamente; no hay datos personales reales, pero el modelo puede reproducir esas secuencias por memorización, que es precisamente el fenómeno que se estudia.
- La variante con DP-SGD presenta una pérdida de validación de 3,860 frente a 1,347 del modelo sin defensa, lo que refleja una degradación sustancial de la utilidad bajo épsilon = 8; no debe interpretarse como un modelo apto para uso general.
- No se documentan sesgos específicos, tasas de alucinación ni evaluaciones de seguridad; al ser un modelo entrenado sobre historias sintéticas, los riesgos de sesgo son distintos de los de modelos entrenados con datos web.
- Licencia MIT para el código; los datos TinyStories están bajo CDLA-Sharing-1.0, lo que conviene verificar si se redistribuyen derivados.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelbingham07/sams-lm
- Repositorio del proyecto: https://github.com/samuelbingham07/sams-lm
- Demo en navegador (Space): https://huggingface.co/spaces/samuelbingham07/sams-lm-demo
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
