# zils-ai/zils-chorus-1

## Resumen

Zils Chorus 1.0 es un sistema de decisión publicado por zils-ai que combina tres modelos de decisión ya existentes sobre una única GPU y devuelve la media aritmética, con pesos iguales, de sus probabilidades para cada opción. No entrena pesos propios: reutiliza el motor REAX Engine sin modificar y sustituye una de las tres partes del ensemble REAX 1.4 (la parte d3-ultra) por el modelo tattrongvu/Jeffan-27B-1211. Las otras dos partes son utopia-lab/utopia-r2-v1 (cargado en FP8 por filas) y la copia NVFP4 de MachinePulseAI/karpo-decision-31B.

El modelo resuelve un problema concreto: responder preguntas tipadas con probabilidades calibradas en una sola pasada, agregando la señal de tres modelos de decisión heterogéneos. Es relevante porque demuestra empíricamente cuánto aporta un simple promedio de modelos publicados sobre el benchmark público Decision Index 0.3, y porque publica tanto la configuración como los resultados completos de la ejecución.

La arquitectura subyacente no es un transformer único entrenado por Zils, sino un pipeline de inferencia que orquesta tres modelos de decisión (dos de 31B y uno de 27B) con cuantizaciones mixtas FP8 y NVFP4. La ventana de contexto efectiva está limitada a 32.768 tokens por las dos partes de 31B. La licencia es Apache-2.0 y los idiomas declarados se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de inferencia sobre tres modelos de decisión (REAX Engine, sin modificar); no es un transformer único |
| Parametros totales | No disponible como cifra agregada; suma de partes: 31B (U) + 31B (K) + 27B (J) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (límite de las dos partes de 31B); las peticiones más largas se responden solo con la parte J |
| Tipos de cuantizacion | FP8 por filas (parte U), NVFP4 (parte K), FP8 (parte J) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos no rehosteados; `fetch.sh` descarga los tres repositorios upstream en revisiones fijadas (unos 150 GB) |

## Arquitectura y entrenamiento

Zils Chorus 1.0 no entrena ningún peso. Es una configuración (`chorus-1.json`) sobre el motor REAX Engine, tomado byte a byte de decisionmodels/REAX-1.4 en la revisión `5fe7ccea482bc7d63c65296eae1df5763ce04564` (licencia MIT). El motor ejecuta tres modelos de decisión publicados en una sola GPU y promedia sus probabilidades por opción con pesos iguales. Las partes U y K coinciden en revisión y precisión con las de REAX 1.4; la parte J sustituye a d3-ultra.

La selección de la tercera parte se hizo con la suite pública Decision Index: sobre una muestra de 23.510 casos de la suite 0.3, promediando offline las respuestas sin cuantizar, esta mezcla obtuvo 77,61 frente a 76,47 de la reconstrucción propia de REAX 1.4 (diferencia bootstrap emparejada de +1,14, intervalo del 95 % de +0,58 a +1,64). Fue la mejor de unas veinte mezclas comparadas en esa misma muestra, por lo que parte de la ventaja es selección. El autor declara no tener evidencia sobre las pruebas privadas.

La innovación técnica destacable es de ingeniería más que de modelado: ejecutar tres modelos grandes con cuantizaciones mixtas (FP8 y NVFP4) en una sola GPU, con un kernel de atención Triton que se desactiva en la configuración para B300 (`chorus-1-b300.json`) porque no funciona en esa tarjeta.

## Capacidades

- Respuesta a preguntas tipadas con probabilidades calibradas por opción, en una sola pasada.
- Agregación por promedio de probabilidades de tres modelos de decisión independientes.
- Ejecución de modelos de 27B y 31B con cuantización FP8 y NVFP4 sobre una única GPU.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio; el producto es un motor de decisión, no un modelo generativo de propósito general.

## Casos de uso

- Clasificación y enrutado con probabilidades calibradas: el sistema devuelve una distribución de probabilidad por opción, adecuada para decidir la ruta de una petición en un pipeline sin necesidad de umbrales heurísticos.
- Evaluación comparativa de ensembles: sirve como referencia reproducible para medir cuánto aporta sustituir una parte de un ensemble publicado, gracias a la configuración y a los resultados completos publicados.
- Moderación y triaje de contenido: la salida probabilística permite fijar umbrales de confianza y derivar los casos dudosos a revisión humana.
- Extracción de decisiones en documentación larga: con 32.768 tokens de contexto puede procesar contratos o informes extensos, aunque las peticiones que superen ese límite se responden solo con la parte J.
- Investigación sobre calibración: el par de resultados (muestra de selección y suite completa) permite estudiar el sesgo de selección en la elección de ensembles.
- Despliegue en infraestructura de gama alta: pensado para una GPU de 96 GB o superior (RTX PRO 6000 sm_120 o NVIDIA B300), no para entornos de consumo.
- Reproducción de benchmarks: la configuración fijada por revisión y los resultados publicados permiten replicar la ejecución del Decision Index 0.3.

## Benchmarks y rendimiento

| Metrica | Zils Chorus 1.0 | REAX 1.4 (board, 4 dic 2026) |
|---|---|---|
| Indice publico (suite completa 0.3) | 75,83 | 75,63 |
| Peticiones respondidas / puntuadas | 140.620 / 140.178, 0 errores, `complete: true` | No disponible |
| Latencia mediana / media / p80 / p95 | 98 / 231 / 249 / 539 ms | No disponible |
| Muestra de seleccion (23.510 casos, sin cuantizar) | 77,61 | 76,47 (reconstruccion propia) |

La ejecución se realizó el 7 de diciembre de 2026 en una NVIDIA B300 con `chorus-1-b300.json`. La diferencia en la suite completa (+0,20) es mucho menor que en la muestra usada para elegir la tercera parte (+1,14), lo que indica que la muestra sobreestimó la ganancia.

## Requisitos de hardware

- VRAM estimada: unos 150 GB de pesos descargados; con PyTorch limitado a 96.000 MiB, la memoria asignada máxima fue de 85.203 MiB y la reservada de 95.412 MiB, sin errores y con respuestas idénticas byte a byte en las 1.073 peticiones más largas. Sin límite, en una tarjeta de 275 GiB, la memoria reservada alcanzó un pico de 101.520 MiB.
- GPU recomendadas: NVIDIA B300 (configuración usada en la ejecución pública) y RTX PRO 6000 sm_120 (configuración `chorus-1.json`). No se ha medido en RTX PRO 6000.
- GPU de consumo: no cabe; requiere una GPU de centro de datos con al menos 96 GB de memoria.
- Opciones de despliegue: motor REAX Engine en contenedor Docker (`reax14`), con `--network none`, `--read-only` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana 98 ms, media 231 ms, p80 249 ms y p95 539 ms sobre 140.620 peticiones. 67 peticiones superaron los 15 s (todas en BRIGHT; la más lenta, 236 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Indice publico 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zils Chorus 1.0 | 31B + 31B + 27B (ensemble) | 32.768 tokens | 75,83 | Apache-2.0 | Pesos no rehosteados; descarga por `fetch.sh` |
| REAX 1.4 | 31B + 31B + d3-ultra (ensemble) | No disponible | 75,63 | No disponible | Publicado en decisionmodels/REAX-1.4 |
| utopia-lab/utopia-r2-v1 | 31B (parte U) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| MachinePulseAI/karpo-decision-31B | 31B (parte K) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| tattrongvu/Jeffan-27B-1211 | 27B (parte J) | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Una petición que supere el límite de 32.768 tokens de las dos partes de 31B se responde solo con la parte J, con la pérdida de señal que eso implica.
- 403 de 140.620 peticiones públicas (0,29 %) fueron respondidas solo por la parte J.
- No se ha medido el rendimiento en RTX PRO 6000; la configuración `chorus-1.json` está pensada para esa tarjeta pero sin datos de latencia.
- El kernel de atención Triton del motor no funciona en B300, por lo que la ejecución pública usó una configuración con ese kernel desactivado.
- Sesgos conocidos: no documentados en la información proporcionada; al ser un promedio de tres modelos, hereda los sesgos de cada parte.
- Riesgo de alucinación: no evaluado en la información proporcionada; el sistema emite probabilidades, no texto libre, lo que limita pero no elimina el riesgo de calibración deficiente.
- Limitación de idioma: solo inglés declarado.
- La ventaja sobre REAX 1.4 en la suite completa (+0,20) es pequeña y parte de la diferencia observada en la muestra de selección se atribuye al propio proceso de selección entre unas veinte mezclas.
- Licencia Apache-2.0 en el repositorio, pero los pesos se descargan de terceros: conviene verificar las licencias de cada parte upstream antes de un uso comercial.
- No es un modelo entrenado por Zils ni se sirve a través de la API de Zils; es un experimento separado.

## Enlaces

- [Hugging Face: zils-ai/zils-chorus-1](https://huggingface.co/zils-ai/zils-chorus-1)
- [Resultados de la ejecución pública](https://huggingface.co/datasets/zils-ai/zils-chorus-1-results)
- [utopia-lab/utopia-r2-v1](https://huggingface.co/utopia-lab/utopia-r2-v1)
- [machinez/karpo-decision-31B-NVFP4](https://huggingface.co/machinez/karpo-decision-31B-NVFP4)
- [MachinePulseAI/karpo-decision-31B](https://huggingface.co/MachinePulseAI/karpo-decision-31B)
- [tattrongvu/Jeffan-27B-1211](https://huggingface.co/tattrongvu/Jeffan-27B-1211)
- [decisionmodels/REAX-1.4](https://huggingface.co/decisionmodels/REAX-1.4)
- [zils-ai/z3-mini-weekly](https://huggingface.co/zils-ai/z3-mini-weekly)
- [Documentación de Zils](https://docs.zils.ai)
- [GitHub: ooo-hq/zils](https://github.com/ooo-hq/zils)
- [Sitio de Zils](https://zils.ai)
