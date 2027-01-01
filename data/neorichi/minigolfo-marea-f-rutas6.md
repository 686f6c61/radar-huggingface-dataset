# neorichi/minigolfo-marea-f-rutas6

## Resumen

marea-f-rutas6 es una variante de inferencia del modelo Iberia Marea Rutas Foco Plus F (denominado Parámetro Minigolfo) desarrollada por el usuario neorichi sobre el trabajo previo de FranciscoAndreo y VictorUceda. Se trata de un modelo de lenguaje causal de tipo mixture-of-experts (MoE) orientado a las lenguas iberorromances y al euskera (es, ca, gl, eu), con pesos derivados byte a byte de Marea F.

La innovación es puramente de inferencia: en el punto de control `ck_100`, el lector de rutas de expertos mezcla 6 rutas en lugar de 3, siguiendo la receta «todas@0,5» (una ruta top-8 con peso 0,5 y cinco rutas alternativas con peso 0,1 cada una: 8.º→9.º, 8.º→9.º con margen < 0,5, top-9, top-10 y top-7). Las seis rutas se combinan en probabilidad mediante logaddexp. No se reentrena ni se ajusta ningún parámetro.

Su relevancia radica en que mejora marginalmente las métricas de perplejidad (mBPB) en las cuatro lenguas evaluadas respecto al modelo base, sin coste de entrenamiento, y sirve como demostración reproducible de que ampliar la mezcla de rutas en la compuerta MoE produce ganancias medibles. El repositorio ocupa 29,8 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE) y lector de rutas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (referencia de evaluación); otros no disponibles |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un causal-lm con arquitectura MoE que incorpora un componente propio denominado «lector de rutas de Marea», que selecciona y combina expertos en cada paso. Respecto a Marea F, marea-f-rutas6 no introduce ningún entrenamiento nuevo: los pesos, el tokenizador, las tablas y los índices son idénticos byte a byte en los cinco cortes del repositorio (`ck_010` a `ck_100`). Los cortes `ck_010` a `ck_075` son enteros y coinciden con los de Marea F.

El único cambio se localiza en `ck_100`, donde se modifican `config.json` (claves `e5_rutas` y `e5_receta`) y `modeling_marea.py`, con tres sustituciones respecto al módulo original y la adición de las rutas 3, 4 y 5. Sin la clave `e5_rutas`, el módulo reproduce exactamente la salida publicada de Marea F. La mezcla de rutas sigue la receta «todas@0,5» de VictorUceda: una ruta top-8 con peso 0,5 y cinco rutas adicionales con peso 0,1 cada una (8.º→9.º; 8.º→9.º si el margen < 0,5; top-9; top-10; top-7), combinadas en probabilidad mediante logaddexp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto causal en español, catalán, gallego y euskera.
- Modelado de lenguaje y evaluación de perplejidad (mBPB) en las cuatro lenguas citadas.
- Mezcla dinámica de rutas de expertos configurable mediante las claves `e5_rutas` y `e5_receta`.
- Compatibilidad con la API de `transformers` mediante `trust_remote_code=True`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de investigación en mezcla de expertos: el modelo permite reproducir el experimento de receta «todas@0,5» y comparar mBPB frente a Marea F en un examen común con lm-eval 0.4.13.
- Modelado de lenguaje para lenguas minoritarias ibéricas: cubre es, ca, gl y eu, útil para tareas de scoring y generación en catalán, gallego y euskera donde los modelos generalistas tienen menor cobertura.
- Banco de pruebas de inferencia MoE: al no requerir reentrenamiento, sirve para medir el impacto de ampliar el número de rutas en la compuerta sobre latencia y perplejidad.
- Reproducibilidad de experimentos prerregistrados: el repositorio incluye código, prerregistro y comprobaciones en la rama `experimento/marea-f-rutas6`, adecuado para validación de resultados.
- Investigación sobre decodificación con múltiples lecturas: la combinación logaddexp de seis lecturas completas (red, compuerta, lector, archivo, respaldo y Foco) es un caso de estudio para técnicas de ensemble a nivel de compuerta.
- Desarrollo de variantes derivadas: como plantilla para aplicar recetas de mezcla de rutas sobre otros checkpoints de la familia Marea sin reentrenar.

## Benchmarks y rendimiento

Evaluación con examen común, lm-eval 0.4.13, FP32, `prefix_token_id=1`, lote 1 (valores en mBPB, menores es mejor):

| ck_100 | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| Marea F (#326) | 0,853846 | 0,926605 | 0,980456 | 1,055272 | 0,934005 |
| Marea F, examinada por el autor | 0,853847 | 0,926604 | 0,980457 | 1,055271 | 0,934005 |
| marea-f-rutas6 | 0,853794 | 0,926543 | 0,980406 | 1,055184 | 0,933944 |
| Δ frente al control (mBPB) | −0,053 | −0,060 | −0,051 | −0,087 | −0,061 |

Mejoran las cuatro lenguas. El examen fue único y prerregistrado, con criterio de envío basado en superar el mínimo entre 0,9340051761 y el control.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 29,8 GB, lo que sugiere requisitos de memoria elevados en FP32 para el corte completo.
- GPU recomendadas: no disponible; la evaluación se realizó en una RTX 4070 Ti SUPER.
- Cabe en GPU de consumo: sí, según la evaluación documentada en RTX 4070 Ti SUPER (lote 1).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `dtype="float32"`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el examen con lote 1 tarda aproximadamente 41 minutos en una RTX 4070 Ti SUPER, frente a unos 21 minutos de Marea F, es decir, aproximadamente el doble de tiempo de evaluación.

## Comparativa con modelos similares

| Modelo | Relación | Idiomas | Licencia | Mezcla de rutas | Ponderado (mBPB) |
|---|---|---|---|---|---|
| Iberia Marea Rutas Foco Plus F (#326) | Modelo base | es, ca, gl, eu | Apache-2.0 | 3 rutas (0,5/0,25/0,25) | 0,934005 |
| marea-f-rutas6 | Variante de inferencia | es, ca, gl, eu | Apache-2.0 | 6 rutas («todas@0,5») | 0,933944 |
| llull-v6 (#329) | Modelo relacionado | no disponible | no disponible | Más rutas sobre Marea F | no disponible |

## Limitaciones y advertencias

- La mejora frente a Marea F es muy pequeña (Δ ponderado de −0,061 mBPB) y procede de un único examen prerregistrado; no hay validación independiente publicada.
- El tiempo de evaluación se duplica aproximadamente (41 min frente a 21 min en RTX 4070 Ti SUPER con lote 1), lo que implica mayor coste de inferencia por la lectura de seis rutas.
- Requiere `trust_remote_code=True`, lo que ejecuta código personalizado del repositorio (`modeling_marea.py`); debe auditarse antes de usarlo en producción.
- No se documentan sesgos conocidos, riesgo de alucinación ni límites de contexto; deben asumirse los del modelo base Marea F.
- La cobertura lingüística se limita a es, ca, gl y eu; no hay evidencia de rendimiento en otras lenguas.
- Los NOTICE de terceros (`NOTICE`, `NOTICE-ns5`, `NOTICE-titan5`, `NOTICE-marea-f-rutas6`) deben conservarse según la licencia Apache-2.0.
- No se dispone de datos de cuantización ni de despliegue optimizado, por lo que el uso en producción a gran escala no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/neorichi/minigolfo-marea-f-rutas6
- Modelo base: https://huggingface.co/FranJAndreo/iberia-marea-rutas-foco-plus-f-s102
- Repositorio de experimentos: https://github.com/Neorichi/parametro-golfo/tree/experimento/marea-f-rutas6/experimentos/marea-f-rutas6
- Pull requests de código y envío: cervanteslabs/parametro-golfo (PR #325/#326, #304/#305/#306, #329)
