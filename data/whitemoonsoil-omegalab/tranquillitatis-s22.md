# WhiteMoonsoil-OmegaLab/tranquillitatis-s22

## Resumen

Tranquillitatis S22 (también denominado Omega 2.55M · S22) es un checkpoint experimental de un modelo de lenguaje recurrente de 2.552.960 parámetros entrenables publicado por WhiteMoonsoil Ω-Lab (吉林省白月壤科技有限公司) bajo licencia Apache-2.0. No es un transformer con atención completa, sino una arquitectura recurrente orientada a streaming que mantiene un estado de 512 bytes por flujo (32 + 32 + 64 elementos FP32), lo que permite procesar secuencias de forma incremental con un coste de memoria constante.

El modelo se distribuye con pesos sintéticos de demostración y no con pesos entrenados en datos reales: el único corpus de entrenamiento son 6.400 informes sintéticos de estaciones en chino e inglés (156.802 tokens con BOS y EOS) generados por scripts del propio proyecto, y se ejecutaron 512 actualizaciones × 8 ventanas × 128 objetivos = 524.288 predicciones (semilla 2201). Su interés no está en el rendimiento lingüístico, sino en servir como referencia reproducible para estudiar transferencia de estado recurrente, verificación de integridad de checkpoints y diseño de implementaciones de streaming en CPU.

Es relevante ahora porque el artículo asociado Omega-1B (arXiv:2612.29956) evalúa un modelo separado de 2 KiB por flujo y 1B de parámetros cuyos pesos no forman parte de esta publicación; S22 es el artefacto pequeño que permite reproducir y auditar el mecanismo en CPU con un solo hilo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente con estado por flujo (afine scan / recurrencia serial); no es un transformer con atención completa |
| Parametros totales | 2.552.960 parámetros entrenables (+ 524.288 coordenadas de fila de salida congeladas en FP32 y 8.192 priors de logits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el estado recurrente es constante (512 bytes por flujo) y el autor no declara una ventana máxima |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en safetensors con búferes FP32 |
| Idiomas soportados | Chino (zh) e inglés (en) en los datos sintéticos de entrenamiento; el tokenizer es byte-level BPE con 8.192 entradas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`omega-2.55m.safetensors`, 12.344.784 bytes, SHA-256 `8f163150f4a559eb269e7d3c4eb158b9a903c8973b7848a1c2567f46b6508206`) |

Especificaciones adicionales declaradas por el autor:

| Parametro | Valor |
|---|---|
| Ancho de trabajo | 128 |
| Carga de estado por flujo | 32 + 32 + 64 elementos FP32 = 512 bytes |
| Cabeza de salida | 8.192 logits, proyección directa más residuo de rango cuatro |
| Tokenizer | Byte-level BPE, 8.192 entradas; PAD 0, BOS 1, EOS 2, UNK 3; SHA-256 `98fcecbac5d0f3d66a8ff3287aaf6ed9494560fd38380ab0d7c77dc90d4320ab` |
| Corpus de entrenamiento | 6.400 informes sintéticos; 156.802 tokens; SHA-256 `822e4c35d23d1b6a65f1f5c3dc54d3e82cbb9a74d8138761294d33d1f9b59b0c` |
| Semilla y presupuesto de entrenamiento | Semilla 2201; 512 actualizaciones × 8 ventanas × 128 objetivos = 524.288 predicciones |
| Entorno de referencia | CPU con un hilo, fragmentos de 256 tokens, 32 tokens de continuación por corte |
| Tamaño del repo en Hugging Face | 0.0 GB (los dos activos se descargan por separado o desde el ZIP del proyecto) |

## Arquitectura y entrenamiento

S22 implementa una arquitectura recurrente con un estado explícito por flujo de 512 bytes, sin mecanismo de atención sobre un historial creciente. El estado se descompone en tres bloques FP32 (32 + 32 + 64 elementos) y se actualiza mediante un afin scan documentado en `docs/architecture.md`. La cabeza de salida proyecta hacia 8.192 logits mediante una proyección directa más un residuo de rango cuatro, y el checkpoint incorpora un "output anchor" junto con un prior de frecuencia aprendido. El ancho de trabajo es 128. Los pesos compartidos en FP32 incluyen 524.288 coordenadas de filas de salida congeladas y 8.192 priors de logits.

El entrenamiento parte de inicialización aleatoria tanto del modelo como del tokenizer BPE. Los únicos datos de lenguaje son 6.400 informes sintéticos de estaciones en chino e inglés generados por `make_data.py`; el entrenamiento del BPE añade indicativos sintéticos de estación para completar el vocabulario de 8.192 entradas. El archivo contiene 156.802 tokens incluyendo BOS y EOS y el entrenador lo recorre en bucle durante 512 actualizaciones de 8 ventanas y 128 objetivos cada una (524.288 predicciones con repeticiones). Cada ventana de entrenamiento arranca desde estado cero. El autor reporta que dos ejecuciones en el entorno CPU de referencia produjeron hashes idénticos de tokenizer, corpus y checkpoint. No se menciona RLHF, DPO ni ajuste por instrucciones; el vocabulario es muy especializado y muchas entradas se usan rara vez o nunca durante el entrenamiento de siguiente token.

## Capacidades

- Generación de texto a nivel de token con vocabulario byte-level BPE de 8.192 entradas, orientada a continuación de secuencias cortas.
- Modelado autorregresivo incremental con estado recurrente de tamaño constante (512 bytes por flujo), apto para procesamiento en streaming.
- Transferencia y reanudación de estado: el flujo puede retomarse a partir de un estado guardado, siempre que los pesos, la tokenización y el layout sean compatibles.
- Continuación tras contexto aportado (`32 supplied continuation tokens per cut` en los datos de reanudación del proyecto).
- Soporte de chino e inglés únicamente en la medida en que aparecen en los 6.400 informes sintéticos; no hay cobertura multilingüe general.
- No incluye tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades de agente.
- No está ajustado para seguir instrucciones ni para mantener conversación de propósito general.

## Casos de uso

- Estudio de implementaciones de recurrencia en streaming: el modelo sirve para validar el afin scan y la contabilidad de memoria por flujo descrita en `docs/architecture.md`, ejecutando `demo.py --quick` en CPU y comparando salidas con `examples/reference.json`.
- Verificación de integridad de checkpoints: con hashes conocidos de pesos, tokenizer y corpus sintético, se puede auditar que una réplica local reproduce exactamente los artefactos publicados (hash del checkpoint y del tokenizer) antes de usarlos en experimentos de estado.
- Pruebas de reanudación de estado entre cortes: `docs/resumption.json` proporciona casos con estado entrante no nulo y 32 tokens de continuación por corte, útiles para comprobar que un pipeline de chunking de 256 tokens produce el mismo resultado que la ejecución continua.
- Pruebas de regresión numérica multiplataforma: los valores dorados de `examples/reference.json` cubren puntuaciones seleccionadas del vocabulario y el estado final completo bajo estado entrante no nulo, lo que permite detectar desviaciones de plataforma con tolerancia explícita.
- Docencia y formación en arquitecturas recurrentes: con 2,55M de parámetros y un checkpoint de 12,3 MB, el modelo se carga en CPU sin requisitos de GPU y permite explicar estado constante frente a coste cuadrático de atención.
- Validación de pipelines de tokenización BPE personalizados: al distribuir por separado el tokenizer y el checkpoint, permite comprobar que una implementación de BPE de 8.192 entradas reproduce los IDs esperados (PAD 0, BOS 1, EOS 2, UNK 3).
- Sanity check de cadenas de herramientas de despliegue: al ser un grader de 12 MB, sirve para probar la carga de safetensors y la ejecución en entornos sin GPU antes de incorporar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni ninguna otra métrica estándar, y advierte explícitamente de que los números del ejemplo bilingüe no permiten establecer calidad en documentos largos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el checkpoint pesa 12.344.784 bytes y el estado por flujo ocupa 512 bytes, por lo que la memoria dominante es la del framework.
- GPU recomendadas: no se requiere GPU. El autor documenta ejecución en CPU con un solo hilo y fragmentos de 256 tokens.
- Cabe en cualquier GPU de consumo, incluida la clase integrada, y también en CPU sin acelerador; no hay umbral de VRAM apreciable.
- Opciones de despliegue: no se citan vLLM, llama.cpp, Ollama ni TGI. El proyecto proporciona una implementación propia en PyTorch (`verify.py`, `demo.py --quick`) y el ZIP completo `Tranquillitatis-S22-v1.0.0.zip` con los activos bajo `assets/`.
- Latencia y throughput estimados: no disponibles de forma numérica; la referencia del autor es ejecución en CPU monohilo con cortes de 256 tokens y 32 tokens de continuación por corte.

## Comparativa con modelos similares

No disponible. El autor no publica comparativas frente a otros modelos, y la categoría (recurrente de streaming con 2,55M de parámetros y pesos sintéticos de demostración) no tiene alternativas documentadas en la información proporcionada.

| Modelo | Parametros | Contexto / estado | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tranquillitatis S22 | 2.552.960 entrenables | 512 bytes de estado por flujo; ventana máxima no declarada | Apache-2.0 | Hugging Face y GitHub (ZIP v1.0.0) |
| Omega-1B (referencia, no incluido) | 1B (fuera de esta release) | 2 KiB por flujo según el paper | No especificada en esta liberación | Solo paper arXiv:2612.29956; pesos no publicados aquí |
| Alternativas de misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un predictor experimental pequeño: la model card advierte de repeticiones, olvido de nombres y continuaciones plausibles pero falsas.
- No debe usarse para decisiones fácticas, recuperación exacta ni seguimiento de instrucciones; no es apto para despliegues de chat de propósito general.
- Los pesos son sintéticos de demostración; el paquete no incluye el modelo de 1B ni ninguna base de datos de hechos externa.
- El vocabulario está especializado en informes de estación: muchas de las 8.192 entradas se usan rara vez o nunca durante el entrenamiento de siguiente token, por lo que la cobertura real del lenguaje es muy reducida.
- El estado de 512 bytes solo es significativo con pesos, tokenización y layout compatibles; cualquier cadena finita de 512 bytes pasa la comprobación de forma, de modo que hay que almacenar identidad del modelo y comprobaciones de integridad junto al estado retenido.
- Quedan fuera de la contabilidad de estado por flujo el array de entrada, las salidas generadas, la metadata de versión, el tokenizer, los grafos de entrenamiento y las asignaciones del framework.
- La reproducibilidad exacta de hashes se verificó en el entorno CPU de referencia con semilla 2201; otras versiones y dispositivos pueden variar.
- Licencia Apache-2.0: permite uso comercial, pero al ser un modelo sin calidad lingüística acreditada no resulta adecuado para producción.
- El ejemplo bilingüe de humo es deliberadamente corto y periódico; sus cifras no acreditan calidad en documentos largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WhiteMoonsoil-OmegaLab/tranquillitatis-s22
- Código en GitHub: https://github.com/l2694923722-hash/tranquillitatis-s22
- Paquete completo v1.0.0 (ZIP): https://github.com/l2694923722-hash/tranquillitatis-s22/releases/download/v1.0.0/Tranquillitatis-S22-v1.0.0.zip
- Artículo Omega-1B (arXiv): https://arxiv.org/abs/2612.29956
- DOI de software (Zenodo): https://doi.org/10.5281/zenodo.25549723
- DOI del artículo relacionado (Zenodo): https://doi.org/10.5281/zenodo.25366858
- Archivo de investigación: https://github.com/l2694923722-hash/omega-streaming-results/blob/main/ARCHIVE.md
- Documentación de arquitectura: https://github.com/l2694923722-hash/tranquillitatis-s22/blob/v1.0.0/docs/architecture.md
- Datos de reanudación: https://github.com/l2694923722-hash/tranquillitatis-s22/blob/v1.0.0/docs/resumption.json
- Valores dorados: https://github.com/l2694923722-hash/tranquillitatis-s22/blob/v1.0.0/examples/reference.json
- Script de generación de datos: https://github.com/l2694923722-hash/tranquillitatis-s22/blob/v1.0.0/make_data.py
- Entrenador: https://github.com/l2694923722-hash/tranquillitatis-s22/blob/v1.0.0/train.py
- README en chino: https://github.com/l2694923722-hash/tranquillitatis-s22/blob/v1.0.0/README.md
- Licencia: https://github.com/l2694923722-hash/tranquillitatis-s22/blob/v1.0.0/LICENSE
- Sitio web del autor: https://whitemoonsoil.com/
