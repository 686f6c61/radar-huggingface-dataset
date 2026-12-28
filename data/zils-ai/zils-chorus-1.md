# zils-ai/zils-chorus-1

## Resumen
Zils Chorus 1.0 es un modelo de decisión publicado por zils-ai que combina tres modelos base de terceros en un único ensemble de pesos iguales: utopia-lab/utopia-r2-v1, MachinePulseAI/karpo-decision-31B (cargado en su variante NVFP4 de machinez) y tattrongvu/Jeffan-27B-1211. La creación propia de Zils se limita a la elección de la tercera parte y al fichero de configuración `chorus-1.json`; el motor de inferencia es el REAX Engine de decisionmodels/REAX-1.4, sin modificaciones, y no se rehostean pesos.

El modelo resuelve tareas de decisión tipadas: recibe una pregunta con opciones y devuelve probabilidades calibradas por opción en una sola pasada, promediando las probabilidades de los tres componentes. Dos de las tres partes tienen un límite de contexto de 32.768 tokens. La relevancia de este repositorio es principalmente de procedencia: el propio autor indica que ha sido sustituido por Zeppelin v1 (`zils-ai/zeppelin-v1`), que obtiene 77,01 en Decision Index 0.3 público frente a los 75,83 de Chorus 1.0.

Los pesos combinados ocupan aproximadamente 150 GB, por lo que el despliegue está pensado para GPUs de centro de datos (NVIDIA B300, RTX PRO 6000), no para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres modelos de decisión independientes ejecutados en paralelo por el REAX Engine; no se especifica la arquitectura interna de cada componente |
| Parametros totales | No disponible como cifra única; los componentes se identifican como modelos de 27B y 31B (dos de 31B y uno de 27B según los nombres) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens para las dos partes de 31B; las peticiones más largas las responde solo la parte J |
| Tipos de cuantizacion | Componente U en FP8 por filas; componente K en NVFP4; componente J en FP8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (los tres componentes y el repositorio) |
| Formato de pesos | No se rehostean pesos; `fetch.sh` descarga los tres repositorios upstream en revisiones fijadas (aprox. 150 GB). El motor se distribuye como imagen Docker |

## Arquitectura y entrenamiento
Zils Chorus 1.0 no entrena ningún peso nuevo. Es un ensemble de tres modelos de decisión publicados que se cargan simultáneamente en una GPU y devuelven, para cada opción de una pregunta tipada, la media con pesos iguales de las probabilidades de los tres componentes. El motor es el REAX Engine de decisionmodels/REAX-1.4 en la revisión `5fe7ccea482bc7d63c65296eae1df5763ce04564`, copiado byte a byte (licencia MIT, con avisos de atribución incluidos), y el código de cuantización procede también de REAX.

La única decisión técnica propia es la sustitución de la parte d3-ultra de REAX 1.4 por Jeffan-27B-1211. Esa elección se hizo evaluando unas veinte combinaciones sobre una muestra de 23.510 casos del suite público Decision Index 0.3, con respuestas sin cuantizar promediadas offline: la mezcla elegida obtuvo 77,61 frente a 76,47 de la reconstrucción propia de REAX 1.4 (diferencia bootstrap emparejada de +1,14, intervalo del 95 % de +0,58 a +1,64). El autor advierte que parte de esa diferencia se debe a la selección sobre la misma muestra. No hay información disponible sobre datos de entrenamiento, número de tokens ni uso de RLHF o DPO en los componentes.

## Capacidades
- Decisión tipada con probabilidades calibradas: dada una pregunta con opciones, devuelve una distribución de probabilidad por opción en una sola pasada.
- Ensemble de tres modelos con promedio de probabilidades de pesos iguales.
- Procesamiento de peticiones largas: hasta 32.768 tokens en las dos partes de 31B; por encima de ese límite responde únicamente la parte J.
- Ejecución en una sola GPU con el REAX Engine y configuración declarativa mediante `chorus-1.json`.
- Configuraciones alternativas: `chorus-1.json` para RTX PRO 6000 (sm_120) y `chorus-1-b300.json` para NVIDIA B300 con el kernel de atención Triton desactivado.
- Soporte multilingüe: solo inglés.
- No se documentan capacidades de generación libre de texto, visión, audio, tool calling ni agentes multi-paso; el modelo está orientado exclusivamente a decisión.

## Casos de uso
- Clasificación y enrutamiento de tickets de soporte: se formula cada ticket como una pregunta tipada con categorías candidatas y el modelo devuelve probabilidades por categoría, lo que permite aplicar umbrales de confianza y derivar los casos dudosos a revisión humana.
- Moderación de contenido con umbral calibrado: dado un texto y una política, el modelo puntúa la probabilidad de incumplimiento por categoría, aprovechando la calibración para fijar umbrales operativos.
- Evaluación de riesgo en procesos de decisión automatizada: peticiones con contexto largo (hasta 32.768 tokens en dos de los componentes) para analizar expedientes completos y devolver probabilidades de aprobación o rechazo.
- Puntuación de relevancia en recuperación de información: el suite público incluye BRIGHT, y el modelo puede usarse para decidir si un documento es relevante para una consulta, con latencia mediana de 98 ms.
- Selección de herramientas o rutas en pipelines internos: formular como decisión entre opciones discretas (qué endpoint, qué modelo, qué cola) y usar la probabilidad como señal para el orquestador.
- Investigación sobre ensembles y calibración: el repositorio incluye configuración, script de descarga y resultados completos del suite público, lo que permite reproducir la comparación con REAX 1.4 y estudiar el efecto de sustituir componentes.

## Benchmarks y rendimiento

| Metrica | Zils Chorus 1.0 | REAX 1.4 (tabla del 4 dic 2026) |
|---|---|---|
| Decision Index 0.3 público (suite completa) | 75,83 | 75,63 |
| Peticiones respondidas / puntuadas | 140.620 / 140.178, 0 errores, `complete: true` | No disponible |
| Latencia mediana / media / p80 / p95 | 98 / 231 / 249 / 539 ms | No disponible |
| Puntuación en muestra de 23.510 casos (sin cuantizar, promediado offline) | 77,61 | 76,47 (reconstrucción propia) |
| Decision Index 0.3 público de Zeppelin v1 (sucesor) | 77,01 | No aplica |

Mediciones realizadas el 7 de diciembre de 2026 en una NVIDIA B300 con `chorus-1-b300.json` y el kit `apolinario/decision-index@25c6ec7`. La diferencia de +0,20 en el suite completo es menor que la observada en la muestra usada para elegir la tercera parte (+1,14). No hay datos sobre los tests privados.

## Requisitos de hardware
- VRAM: los pesos descargados ocupan aproximadamente 150 GB. Con PyTorch limitado a 96.000 MiB, reproduciendo las 1.073 peticiones más largas, el pico asignado fue de 85.203 MiB y el reservado de 95.412 MiB; sin límite, en una tarjeta de 275 GiB, el reservado alcanzó 101.520 MiB.
- GPU recomendadas: NVIDIA B300 (configuración usada en la medición pública) y RTX PRO 6000 (sm_120, configuración `chorus-1.json`). No se ha medido en RTX PRO 6000.
- GPU de consumo: no cabe en GPUs de consumo; el requisito de memoria supera con holgura la VRAM de una RTX 4090 (24 GB).
- Despliegue: imagen Docker del REAX Engine (Dockerfile en `reax14/`), ejecutada con `--gpus device=0 --network none --read-only` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 98 ms, media de 231 ms, p80 de 249 ms y p95 de 539 ms sobre 140.620 peticiones; 67 peticiones superaron los 15 s (todas en BRIGHT, la más lenta 236 s).

## Comparativa con modelos similares

| Modelo | Componentes | Contexto | Decision Index 0.3 público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zils Chorus 1.0 | utopia-r2-v1 + karpo-decision-31B (NVFP4) + Jeffan-27B-1211 | 32.768 tokens en dos partes | 75,83 | Apache-2.0 | Repositorio público, sin pesos rehosteados |
| REAX 1.4 | utopia-r2-v1 + karpo-decision-31B (NVFP4) + d3-ultra | No disponible | 75,63 | Componentes Apache-2.0; motor MIT | decisionmodels/REAX-1.4 |
| Zeppelin v1 (zils-ai) | zils-ai/z3-weekly + Gemma-4 31B | No disponible | 77,01 | No disponible | Sucesor declarado de Chorus 1.0 |

## Limitaciones y advertencias
- Modelo marcado como sustituido por Zeppelin v1 (`zils-ai/zeppelin-v1`), que obtiene 77,01 frente a 75,83; el repositorio se mantiene público por procedencia del PR #608 de Decision Index.
- No entrena pesos propios ni aporta código de inferencia nuevo; los créditos del método corresponden a REAX y a los autores de los tres modelos.
- Las peticiones que superan los 32.768 tokens se responden solo con la parte J; en el suite público esto afectó al 0,29 % de las peticiones (403 de 140.620).
- La mejora de +1,14 observada al elegir la tercera parte está inflada por selección sobre la misma muestra; en el suite completo la diferencia frente a REAX 1.4 es de +0,20.
- No hay evidencia sobre los tests privados de Decision Index.
- Solo inglés.
- Despliegue con requisitos de memoria muy elevados (pico reservado de hasta 101.520 MiB sin límite), no apto para GPUs de consumo.
- 67 peticiones del suite público tardaron más de 15 s, con un máximo de 236 s, lo que exige timeouts amplios en producción.
- El kernel de atención Triton no funciona en NVIDIA B300; es necesario usar `chorus-1-b300.json`.
- El repositorio no rehostea pesos: la disponibilidad depende de que los tres repositorios upstream y sus revisiones fijadas sigan accesibles.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zils-ai/zils-chorus-1
- Resultados del suite público: https://huggingface.co/datasets/zils-ai/zils-chorus-1-results
- Sucesor: https://huggingface.co/zils-ai/zeppelin-v1
- PR de procedencia: https://github.com/apolinario/decision-index/pull/608
- PR del sucesor: https://github.com/apolinario/decision-index/pull/693
- Componente U: https://huggingface.co/utopia-lab/utopia-r2-v1
- Componente K (NVFP4): https://huggingface.co/machinez/karpo-decision-31B-NVFP4
- Componente K (base): https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Componente J: https://huggingface.co/tattrongvu/Jeffan-27B-1211
- REAX 1.4: https://huggingface.co/decisionmodels/REAX-1.4
- Zils: https://zils.ai
- Zils z3-weekly: https://huggingface.co/zils-ai/z3-weekly
- Zils z3-flash-weekly: https://huggingface.co/zils-ai/z3-flash-weekly
- Zils z3-mini-weekly: https://huggingface.co/zils-ai/z3-mini-weekly
