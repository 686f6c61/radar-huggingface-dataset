# victorucd/minigolfo-ns5-conjunta-frases-s101

## Resumen

minigolfo-ns5-conjunta-frases-s101 es un repositorio de "cortes" (checkpoints parciales) para el proyecto Minigolfo de cervanteslabs/parametro-golfo, publicado por el usuario victorucd. No se trata de un modelo entrenado de forma convencional: el autor indica explicitamente que "no se ha entrenado ni ajustado nada" y que los artefactos se cargan con `trust_remote_code=True`. Los cortes combinan la red, compuerta y tablas de n-gramas del checkpoint moe128g-ns5-memoria-conjunta de Neorichi, una interpolacion de pesos en `ck_100` (0,8·W(ck_100) + 0,2·W(ck_075)) y la memoria de frases de Baciyelmo v2 de fj-blanco aplicada a la salida.

El identificador y el nombre apuntan a una variante MoE ("moe128g") con memoria de n-gramas y soporte para las cuatro lenguas ibericas oficiales: espanol, catalan, gallego y euskera. El repositorio ocupa 14,1 GB en formato safetensors con licencia Apache 2.0. Es relevante ahora por su caracter comunitario y experimental: participa del ecosistema de experimentos publicos del proyecto parametro-golfo, donde distintas contribuciones (PRs de Neorichi, pablosanchezcontento-afk, fj-blanco) se ensamblan para explorar decodificacion asistida por memoria y mezclas de pesos entre checkpoints.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | MoE con memoria conjunta de n-gramas y memoria de frases (según nomenclatura del repositorio; detalles internos no disponibles) |
| Parametros totales | no disponible (el nombre sugiere "128g", sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos describen un modelo de tipo MoE (por el sufijo "moe128g") con dos mecanismos adicionales: una tabla de n-gramas de "memoria conjunta" (procedente de la contribución de pablosanchezcontento-afk, PR #267/#268) y una "memoria de frases" aplicada a la salida (indice y codigo de Baciyelmo v2 de fj-blanco, PR #264/#265). En la capa `ck_100` los pesos resultan de una interpolacion lineal entre dos checkpoints: 0,8·W(ck_100) + 0,2·W(ck_075), idea atribuida a fj-blanco (PR #254), equivalente a la PR #287 de Neorichi.

El autor declara explicitamente que este repositorio no contiene entrenamiento ni ajuste adicional, que el "examen" no se ha empleado para ajustar ni para elegir nada y que el desarrollo conto con asistencia por IA. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO en el modelo base. La dependencia de `trust_remote_code=True` implica que los cortes incorporan codigo Python propio que debe ejecutarse para cargar la red, la compuerta y los modulos de memoria.

## Capacidades

- Generacion de texto en espanol, catalan, gallego y euskera.
- Uso de memoria de n-gramas conjunta y memoria de frases para modular la salida durante la generacion.
- Carga como cortes parciales dentro del framework parametro-golfo (no como modelo autonomo en pipelines estandar).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en decodificacion asistida por memoria: el repositorio permite replicar experimentos sobre como una tabla de n-gramas conjunta y una memoria de frases de Baciyelmo v2 afectan a la generacion, cargando los cortes con `trust_remote_code=True`.
- Estudio de interpolacion de pesos entre checkpoints: la mezcla 0,8/0,2 en `ck_100` sirve para analizar el efecto de promediar pesos entre dos fases de entrenamiento dentro de un mismo proyecto.
- Experimentacion multilingue en lenguas ibericas: los tags es, ca, gl y eu permiten probar la cobertura del modelo en las cuatro lenguas con un unico checkpoint.
- Reproducibilidad de contribuciones comunitarias: al referenciar PRs concretas (#254, #264, #265, #267, #268, #285, #286, #287), facilita reproducir o auditar cada aporte por separado.
- Benchmark interno del proyecto parametro-golfo: el autor menciona un "examen" que no se ha usado para ajustar, lo que sugiere evaluaciones comparativas internas entre checkpoints; el repositorio sirve como pieza de ese conjunto de pruebas.
- Educacion y formacion en arquitecturas MoE con memorias externas: util como ejemplo real de como se ensamblan modulos (red, compuerta, n-gramas, memoria de frases) mediante codigo remoto en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona un "examen" interno que no se ha empleado para ajustar ni elegir, pero no aporta metricas.

## Requisitos de hardware

- Tamano del repositorio: 14,1 GB en safetensors; la VRAM necesaria depende del formato de carga real y de si se descomprime en bf16/fp32, dato no disponible.
- Con 14,1 GB de pesos, cabria en GPU de 24 GB (RTX 3090/4090) en formato de precision reducida, aunque no se confirma el tamano real del modelo ni la sobrecarga de la memoria de frases.
- GPU recomendadas: no disponibles; por tamano del repo, GPUs de 24 GB o superiores (A10, L4, A100, H100) son el rango razonable, sin datos de rendimiento.
- Opciones de despliegue: carga directa con `trust_remote_code=True` desde Hugging Face; no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, ni sobre GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| victorucd/minigolfo-ns5-conjunta-frases-s101 (este) | no disponible | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, requiere trust_remote_code |
| neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101 | no disponible | no disponible | sin datos en la ficha | no disponible | Hugging Face |
| fj-blanco/baciyelmo-v2 | no disponible | no disponible | sin datos en la ficha | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor indica explicitamente que no se ha entrenado ni ajustado nada en este repositorio; se trata de un ensamblado de checkpoints y modulos de terceros.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python arbitrario del repositorio: riesgo de seguridad a considerar en produccion.
- 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la calidad de los cortes.
- Licencia Apache 2.0 declarada, sin restricciones comerciales explicitas en la model card, pero el codigo remoto y los componentes de terceros (Neorichi, fj-blanco, pablosanchezcontento-afk) podrian tener condiciones propias no documentadas aqui.
- No hay informacion sobre sesgos, riesgo de alucinacion ni sobre el contexto maximo o el comportamiento en lengua vasca.
- Desarrollo asistido por IA segun el propio autor; sin evaluacion independiente publicada.
- El nombre del repositorio no especifica parametros totales ni activos, lo que dificulta la planificacion de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/victorucd/minigolfo-ns5-conjunta-frases-s101
- Repositorio del proyecto: https://github.com/cervanteslabs/parametro-golfo
- Checkpoint base (Neorichi): https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101
- Memoria de frases (Baciyelmo v2): https://huggingface.co/fj-blanco/baciyelmo-v2
