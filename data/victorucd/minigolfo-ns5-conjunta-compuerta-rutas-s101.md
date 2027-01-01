# victorucd/minigolfo-ns5-conjunta-compuerta-rutas-s101

## Resumen

`victorucd/minigolfo-ns5-conjunta-compuerta-rutas-s101` es un repositorio de puntos de control (checkpoints) para el proyecto Minigolfo de cervanteslabs/parametro-golfo, una familia de modelos de lenguaje para lenguas peninsulares (castellano, catalán, gallego y euskera). El autor, victorucd, publica cinco cortes (`ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`) sin entrenamiento ni ajuste adicional: reutiliza pesos de `neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101` y el código de `calvoseko/minigolfo-frases-compuerta-s101`.

La única aportación nueva es una mezcla de rutas de expertos aplicada exclusivamente a `ck_100`: la salida se combina en probabilidad como 0,5 · ruta normal + 0,25 · ruta con el 6.º experto sustituido por el 7.º + 0,25 · ruta con 7 expertos, lo que implica tres pasadas de la red por documento. Según el autor, el examen v1.2 no se usó para ajustar ni seleccionar nada.

El resultado declarado en ese examen (FP32, lote 1, ventana de 1.000 tokens) mejora ligeramente a la versión previa en `ck_100` (0,937867 frente a 0,938196), mientras que los demás cortes son idénticos a los de `minigolfo-ns5-conjunta-compuerta-s101`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con compuerta de 483 valores y módulo de mezcla de rutas de expertos; detalles completos no disponibles en la información proporcionada |
| Parametros totales | No disponible (tamaño del repo: 25,1 GB en safetensors) |
| Parametros activos | No disponible |
| Longitud de contexto | Ventana de evaluación de 1.000 tokens; longitud máxima de contexto no disponible |
| Tipos de cuantizacion | No disponible (pesos en FP32 para evaluación; no se documentan cuantizaciones) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` por corte) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: distribuye checkpoints de un modelo MoE denominado `moe128g`. La arquitectura combina pesos de dos proyectos anteriores: los de `neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101` (PR #285–#287 de parametro-golfo) y el código de modelado `modeling_w7ngj.py` y configuración de `calvoseko/minigolfo-frases-compuerta-s101` (PR #283/#284), con una compuerta de 483 valores que originalmente se ajustó sobre otra red (moe128-memoria-conjunta, PR #267/#268) y que aquí no se reajusta. En `ck_100`, los pesos incorporan la interpolación 0,8·W(ck_100) + 0,2·W(ck_075).

La innovación propia es la mezcla de rutas de expertos: en `ck_100`, la distribución de salida es 0,5 · ruta normal + 0,25 · ruta con el 6.º experto sustituido por el 7.º + 0,25 · ruta con 7 expertos, calculada en probabilidad y con los mismos pesos. Esto supone tres pasadas de la red por documento y puede desactivarse con `mezcla_rutas=false` en la configuración, que devuelve la salida de una sola ruta. Los cortes `ck_010` a `ck_075` mantienen una única ruta y son idénticos a los de ns5-conjunta-compuerta. La carga requiere `trust_remote_code=True`; en la primera inferencia se reconstruye en CPU el índice de frases a partir de la partición oficial de entrenamiento (unos 32 GB de RAM) y se verifica su huella. El desarrollo es asistido por IA. No se dispone de datos sobre volumen de entrenamiento, composición del dataset ni fases de alineación (RLHF/DPO).

## Capacidades

- Generación de texto en castellano, catalán, gallego y euskera.
- Enrutamiento de expertos con compuerta de 483 valores integrada en el modelo.
- Modo de mezcla de rutas de expertos (solo en `ck_100`, tres pasadas por documento; desactivable mediante configuración).
- Punto de partida para evaluación comparativa entre cortes de entrenamiento (`ck_010` a `ck_100`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Evaluación comparativa de cortes de entrenamiento: el repositorio incluye evaluaciones por corte (`ck_010` a `ck_100`) con el examen v1.2, lo que permite medir la evolución del rendimiento a lo largo del entrenamiento sin reentrenar nada.
- Experimentos sobre mezcla de rutas en MoE: con `mezcla_rutas=false` y `true` en la configuración, un investigador puede aislar el efecto de combinar tres rutas frente a una sola en los mismos pesos.
- Investigación en lenguas minoritarias peninsulares: los idiomas declarados (ca, gl, eu) permiten estudiar el comportamiento de un modelo MoE en gallego, euskera y catalán con la misma ventana de 1.000 tokens del examen.
- Reproducción de resultados académicos: los pesos safetensors y la verificación de huella del índice de frases facilitan replicar el examen v1.2 (FP32, lote 1) en infraestructura propia.
- Integración en el pipeline de parametro-golfo: los cortes están pensados para cargarse con `trust_remote_code=True` dentro del ecosistema del proyecto, lo que sirve como banco de pruebas para nuevas variantes del modelo.
- Análisis de desequilibrio entre lenguas: las cifras por idioma de `ck_100` (ES 0,857321, CA 0,929808, GL 0,985124, EU 1,059761) permiten estudiar la asimetría entre idiomas en una misma arquitectura.

## Benchmarks y rendimiento

Resultados declarados en el examen v1.2 (FP32, lote 1, ventana de 1.000, `prefix_token_id=1`):

| Corte | Envío #295 | Este repositorio |
|---|---:|---:|
| ck_010 | 1,171922 | 1,171922 (el mismo) |
| ck_025 | 1,045259 | 1,045259 (el mismo) |
| ck_050 | 0,986367 | 0,986367 (el mismo) |
| ck_075 | 0,955900 | 0,955900 (el mismo) |
| ck_100 | 0,938196 | 0,937867 |

Desglose de `ck_100` por lengua: ES 0,857321 · CA 0,929808 · GL 0,985124 · EU 1,059761.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- Repositorio de 25,1 GB en safetensors; el conjunto de los cinco cortes o su carga individual requiere VRAM acorde al número de parámetros, que no está disponible en la documentación.
- RAM de CPU: unos 32 GB para reconstruir el índice de frases en la primera inferencia.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: carga mediante `trust_remote_code=True` con el código del repositorio (`modeling_w7ngj.py`, `config.json`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; en `ck_100` con mezcla de rutas se ejecutan tres pasadas de la red por documento frente a una en los demás cortes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en examen v1.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (`ck_100`, con mezcla de rutas) | No disponible (MoE moe128g) | No disponible (ventana de evaluación: 1.000) | 0,937867 | Apache-2.0 | Hugging Face |
| `minigolfo-ns5-conjunta-compuerta-s101` (#295) | No disponible (MoE moe128g) | No disponible (ventana de evaluación: 1.000) | 0,938196 | No disponible en la información | Hugging Face |
| `neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101` | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |
| `calvoseko/minigolfo-frases-compuerta-s101` | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Repositorio sin entrenamiento ni ajuste propio: los pesos proceden de otros envíos y la mejora en `ck_100` es marginal (0,937867 frente a 0,938196 en el examen declarado).
- La compuerta de 483 valores se ajustó sobre otra red (moe128-memoria-conjunta, PR #267/#268) y no se reajusta aquí, por lo que puede no estar óptimamente calibrada para estos pesos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio en la máquina de inferencia.
- Primera inferencia lenta y con alto consumo de RAM: reconstrucción en CPU del índice de frases con unos 32 GB de memoria.
- La mezcla de rutas triplica el coste de inferencia en `ck_100` (tres pasadas por documento) y solo está activa en ese corte.
- Las cifras de examen son un indicador propio y no equivalen a benchmarks públicos estandarizados; no hay datos de MMLU, HumanEval ni GSM8K.
- El examen v1.2 no se usó para ajustar ni seleccionar según el autor, pero las evaluaciones no proporcionan garantías sobre uso en producción.
- Datos no disponibles: número de parámetros, longitud máxima de contexto, cuantizaciones, soporte de tool calling y sesgos conocidos.
- Licencia Apache-2.0: permite uso comercial, aunque al cargar pesos de terceros conviene verificar los términos de los repositorios de origen.
- Sesgos por idioma: el rendimiento por lengua varía notablemente (ES 0,857321 frente a EU 1,059761), lo que sugiere comportamientos poco homogéneos entre idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/victorucd/minigolfo-ns5-conjunta-compuerta-rutas-s101
- Proyecto parametro-golfo: https://github.com/cervanteslabs/parametro-golfo
- Pesos base: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101
- Código de compuerta: https://huggingface.co/calvoseko/minigolfo-frases-compuerta-s101
- Versión previa: https://huggingface.co/victorucd/minigolfo-ns5-conjunta-compuerta-s101
