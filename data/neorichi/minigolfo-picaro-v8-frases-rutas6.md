# neorichi/minigolfo-picaro-v8-frases-rutas6

## Resumen

minigolfo-picaro-v8-frases-rutas6 es una variante de inferencia del modelo de lenguaje causal picaro-v8 (de ArthurOstapenko), publicada por el usuario neorichi dentro del proyecto Parámetro Golfo/Minigolfo. No se ha reentrenado ni ajustado ningún parámetro: los pesos y el tokenizador son los de V8 byte a byte en los cinco puntos de control (`ck_010` a `ck_100`), y solo se modifican en `ck_100` el `config.json` y el script `modeling_picaro_v8.py` para añadir dos bloques de inferencia: `inner6` (mezcla interna de 6 rutas de expertos) y `frases` (capa de frases con 1.024 huecos por cubo aplicada a la distribución final).

El modelo es de arquitectura MoE (etiqueta `moe`, `causal-lm`) orientado a las lenguas ibéricas: castellano (es), catalán (ca), gallego (gl) y euskera (eu). El objetivo declarado es reducir la perplejidad (medida en mBPB) en las cuatro lenguas sin reentrenamiento, mediante cambios puramente de decodificación. Los resultados del examen común (lm-eval 0.4.13, FP32) muestran mejoras de entre 0,177 y 0,303 mBPB según la lengua, con una mejora ponderada de 0,206 mBPB.

Es relevante ahora porque demuestra que técnicas de mezcla de rutas y capas de frases aplicadas solo en inferencia pueden mejorar métricas de lenguaje regionales sin coste de entrenamiento, y porque el repositorio publica el código, el prerregistro y las comprobaciones de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE causal (etiquetas `moe`, `causal-lm`); detalles de capas y dimensión no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 40,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal de tipo Mixture of Experts (MoE) según las etiquetas del repositorio. Sobre él se aplican dos cambios de inferencia en `ck_100`:

- **inner6**: la mezcla interna de rutas de expertos pasa de 3 a 6 rutas, con la receta «todas@0,5» de VictorUceda (PR #304): 0,5 de peso para top-6; 0,1 para cada una de cinco variantes auxiliares (6.º→7.º; 6.º→7.º si el margen < 0,5; top-7; top-8; top-5).
- **frases**: la capa de frases de CalvoSeko (PR #283/#284) en modo fijo, con 1.024 huecos por cubo, aplicada a la distribución final de V8.

No se reentrena nada y no se ajusta ningún parámetro. Los pesos y el tokenizador son los de V8 byte a byte en los cinco cortes; `ck_010` a `ck_075` son enteros de V8, y en `ck_100` solo cambian `config.json` (con las claves `e3_inner6`, `e3_frases_slots`, `e3_receta`) y `modeling_picaro_v8.py`, que añade los dos bloques nuevos al script original.

En cuanto a datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO), no hay información disponible en la model card; el modelo reutiliza el entrenamiento de picaro-v8. La capa de frases reconstruye al cargar el índice de las 500.000 filas de entreno desde `rubenfb23/parametro-golfo-train@afaac338` y comprueba su huella SHA-256 (la de #284/#296); si se desactiva con `e3_inner6: false` y `e3_frases_slots: 0`, el modelo es V8 tal cual.

## Capacidades

- Generación de texto causal multilingüe en castellano, catalán, gallego y euskera.
- Mejora de modelado de lenguaje (perplejidad) en las cuatro lenguas mediante mezcla de rutas de expertos y capa de frases.
- Reconstrucción reproducible del índice de entrenamiento de 500.000 filas con verificación de huella SHA-256.
- Cambios de inferencia conmutables por configuración (`e3_inner6`, `e3_frases_slots`) para volver al comportamiento exacto de V8.
- Examen evaluado con lm-eval 0.4.13 en FP32 con `prefix_token_id=1`.
- No se documentan soporte de tool calling, modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Evaluación de técnicas de decodificación sin reentrenamiento: servir como banco de pruebas para medir el efecto de inner6 y de la capa de frases sobre las métricas de las cuatro lenguas ibéricas.
- Modelado y perplejidad para lenguas minoritarias: usar el modelo para medir y mejorar la calidad de modelos en catalán, gallego y euskera, lenguas con menos recursos que el castellano.
- Reproducción científica: el prerregistro, el piloto y las comprobaciones permiten replicar el examen y verificar las mejoras de ~0,2 mBPB.
- Generación de texto en aplicaciones de procesamiento de lenguaje natural peninsular: el soporte de es, ca, gl y eu lo hace adecuado para sistemas que atienden varias lenguas oficiales.
- Investigación en mezcla de rutas de expertos (MoE): la receta «todas@0,5» y las variantes top-k documentadas permiten experimentar con la combinación de expertos en inferencia.
- Validación de integridad de datos: el mecanismo de verificación SHA-256 del índice y del tokenizador puede reutilizarse como patrón de trazabilidad en despliegues reproducibles.

## Benchmarks y rendimiento

Resultados del examen común (lm-eval 0.4.13, FP32, `prefix_token_id=1`), en mBPB:

| ck_100 | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| picaro-v8 (#316) | 0,855688 | 0,928807 | 0,983170 | 1,056749 | 0,936021 |
| picaro-v8, examinado por nosotros | 0,855689 | 0,928807 | 0,983170 | 1,056749 | 0,936021 |
| E3 (inner6 + frases) | 0,855501 | 0,928630 | 0,982992 | 1,056446 | 0,935814 |
| Δ E3 − V8 (mBPB) | −0,187 | −0,177 | −0,178 | −0,303 | −0,206 |

Mejoran las cuatro lenguas. Hubo un solo examen de E3, prerregistrado: se enviaba solo si bajaba de 0,936596. Con lote 4, examinar E3 tarda aproximadamente 1 h 55 min en una RTX A6000 (V8, ~54 min).

## Requisitos de hardware

- Tamaño del repositorio: 40,4 GB (pesos en safetensors); VRAM estimada no disponible.
- Carga según la model card con `AutoModelForCausalLM.from_pretrained` y `dtype="float32"`, lo que implica requisitos de memoria elevados; no se documenta la estimación exacta.
- GPU recomendadas: RTX A6000 (usada en el examen, con ~1 h 55 min para el examen de E3 en lote 4); no se documentan otras GPU recomendadas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Transformers con `trust_remote_code=True` cargando `ck_100` desde un directorio local (la capa de frases requiere su `tokenizer.json`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica el tiempo de examen (~1 h 55 min en RTX A6000 con lote 4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (mBPB ponderado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-picaro-v8-frases-rutas6 | no disponible | no disponible | 0,935814 | Apache-2.0 | HF (0 descargas, 0 likes) |
| picaro-v8 (#316) | no disponible | no disponible | 0,936021 | Apache-2.0 (según NOTICE de V8) | HF |
| picaro-v8 examinado | no disponible | no disponible | 0,936021 | Apache-2.0 | HF |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los cambios son solo de inferencia en `ck_100`; el resto de puntos de control no se modifican y `e3_inner6: false` con `e3_frases_slots: 0` recupera V8 exacto.
- Requiere `trust_remote_code=True` y `tokenizer.json` local; la carga desde el Hub directo puede fallar por esa dependencia.
- Reconstruye el índice de entrenamiento de 500.000 filas y verifica su SHA-256 al cargar; sin el repositorio de entrenamiento disponible no se puede usar la capa de frases.
- Mejora muy pequeña: entre 0,177 y 0,303 mBPB, y ~1 h 55 min de examen frente a ~54 min de V8, es decir, mayor coste de evaluación.
- Sin datos de sesgos, alucinación ni limitaciones de contexto publicados.
- Licencia Apache-2.0 con restricciones de uso comercial según los términos estándar; no se documentan caveats adicionales.
- Repositorio sin descargas ni likes; uso en producción no validado.

## Enlaces

- Hugging Face: https://huggingface.co/neorichi/minigolfo-picaro-v8-frases-rutas6
- Mindcraft/picaro-v8: https://huggingface.co/Mindcraft/picaro-v8
- Repositorio de entrenamiento: `rubenfb23/parametro-golfo-train@afaac338`
- Código, prerregistro y comprobaciones: https://github.com/Neorichi/parametro-golfo/tree/experimento/picaro-v8-frases-rutas6/experimentos/picaro-v8-frases-rutas6
- PR de código y envío: cervanteslabs/parametro-golfo (PR #283/#284, #304, #315/#316)
