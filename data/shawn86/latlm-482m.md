# Shawn86/LatLM-482M

## Resumen

LatLM-482M es un modelo de lenguaje de 482 millones de parametros desarrollado por Shawn86 (proyecto LatLM) que propone una aproximacion distinta a la generacion autoregresiva clasica: la prediccion en paralelo por lineas con compromiso diferido (line-parallel language models with deferred commitment). En lugar de generar token a token, el modelo dispone las predicciones sobre una rejilla bidimensional (6 filas x 66 columnas) y un unico transformer puntua todas las posiciones elegibles a la vez, aceptando un subconjunto de predicciones en cada ronda segun la politica de decodificacion.

La arquitectura es un transformer de 24 capas, tamano oculto 1.280, 16 cabezas de atencion y tamano feed-forward 5.120, con embeddings rotatorios de dos ejes y embeddings de entrada y salida compartidos. El tokenizador es BPE a nivel de byte con 8.192 entradas (cuatro de ellas tokens estructurales). El contexto util de salida esta acotado por la rejilla de 6 filas y 66 columnas, y la entrada del prompt ocupa el inicio de la primera fila con un maximo de 64 tokens.

Es relevante ahora porque explora una via alternativa a la decodificacion especulativa y a la generacion no autoregresiva dura: cambia la programacion de decodificacion para variar cuantas predicciones se aceptan por ronda, lo que abre la puerta a nuevos compromisos entre latencia, diversidad y consistencia global del documento. Es un checkpoint preentrenado, sin ajuste por instrucciones ni plantilla de chat, orientado a completar documentos a partir de una frase inicial breve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 24 capas con decodificacion en rejilla bidimensional (line-parallel con compromiso diferido); embeddings rotatorios de dos ejes y embeddings de entrada/salida compartidos |
| Parametros totales | 482.481.920 (~482M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prompt de hasta 64 tokens en la primera fila; salida acotada a una rejilla de 6 filas x 66 columnas (incluye posiciones estructurales) |
| Tipos de cuantizacion | No disponible en la documentacion oficial; los pesos se publican en FP32 Safetensors |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP32), con `custom_code` en transformers |

## Arquitectura y entrenamiento

LatLM-482M sustituye la generacion secuencial por un esquema de rejilla: cada posicion de la rejilla se vuelve elegible cuando las posiciones situadas por encima y a su izquierda han sido comprometidas. Un unico transformer puntua todas las posiciones elegibles en cada ronda y el decodificador decide que predicciones acepta. Las politicas disponibles son `raster` (compromete la primera posicion legal en orden de fila), `fixed` (acepta hasta `width` posiciones legales en orden de fila) y `defer` (acepta posiciones con entropia igual o inferior a un umbral en nats; si ninguna cumple, toma los candidatos de menor entropia hasta el limite de `width`). La arquitectura cuenta con 24 capas, hidden size 1.280, 16 cabezas de atencion, tamano feed-forward 5.120, RoPE de dos ejes y pesos de embedding compartidos entre entrada y salida. El tokenizador es BPE a nivel de byte con 8.192 entradas, cuatro de ellas tokens estructurales de la rejilla.

El preentrenamiento se realizo sobre ClimbMix con aproximadamente 13,1 miles de millones de exposiciones muestreadas a tokens de contenido, y el checkpoint corresponde al paso 589.687. La model card no documenta fases de RLHF, DPO u otros ajustes por preferencias; de hecho indica explicitamente que los resultados especificos de tareas de razonamiento requieren fine-tuning separado. Una innovacion tecnica destacable es la traza de compromiso (`return_trace=True`), que registra candidatos, entropia y decisiones por ronda, lo que permite auditar el comportamiento del decodificador y experimentar con programaciones de decodificacion.

## Capacidades

- Generacion de texto orientada a completar documentos a partir de una frase inicial breve (hasta 64 tokens de prompt).
- Decodificacion en paralelo por lineas con tres politicas seleccionables (`raster`, `fixed`, `defer`) y control de umbral de entropia y ancho de compromiso (`width`).
- Muestreo con temperatura y semilla fija para reproducibilidad; temperatura 0 para seleccion voraz.
- Trazabilidad del proceso de decodificacion: tokens candidatos, entropia y decisiones de compromiso (contadas en rondas, celdas y rondas).
- Capacidad de salida parcial de la rejilla mediante `max_rounds`.
- Generacion condicionada a partir de prefijos en ingles.
- No dispone de plantilla de chat ni de ajuste por instrucciones; no incorpora tool calling, function calling ni soporte de agentes documentado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- **Completado de documentacion tecnica:** a partir de un encabezado o frase inicial breve (por ejemplo, una seccion de guia), el modelo rellena varias lineas simultaneamente de forma coherente dentro de la rejilla de 6 x 66, util para generar borradores de parrafos explicativos donde la consistencia entre lineas importa.
- **Investigacion sobre decodificacion en paralelo:** el checkpoint sirve como banco de pruebas reproducible (semilla fija, traza de compromiso) para estudiar el impacto de las politicas `raster`, `fixed` y `defer` en aceptacion de predicciones, entropia y calidad del texto.
- **Generacion de texto con presupuesto de latencia estricto:** la aceptacion de hasta `width` posiciones por ronda reduce el numero de rondas frente a decodificacion token a token, adecuado para prototipos donde se prioriza el throughput en entornos con GPU modesta.
- **Fine-tuning para tareas de dominio especifico:** al ser un modelo preentrenado sin instrucciones, puede usarse como base para ajustar tareas como clasificacion de texto, extraccion de entidades o resumen de secciones cortas, aprovechando sus ~482M de parametros y su licencia MIT.
- **Prototipado de rellenado de formularios o fichas estructuradas:** la rejilla bidimensional se adapta a documentos con estructura en filas y columnas (tablas, fichas, registros), donde las celdas pueden comprometerse en orden parcial.
- **Educacion e interpretabilidad:** la traza por ronda permite visualizar decisiones de prediccion y entropia por posicion, util en cursos de modelos de lenguaje para explicar como se forma la salida y donde el modelo esta mas o menos seguro.
- **Experimentacion con decodificadores en codigo abierto:** al incluir `demo.py` y un espacio interactivo, sirve para validar integraciones propias en transformers y para comparar frente a decodificacion especulativa clasica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** con pesos en FP32 (~482M parametros, ~1,9 GB de repo), la inferencia en precision completa requiere aproximadamente 2,5-3 GB de VRAM incluyendo activaciones y cache de la rejilla; con cast a FP16/BF16 el peso baja a ~1 GB y la VRAM total estimada ronda 1,5-2 GB. La model card no documenta requisitos de memoria medidos.
- **GPU recomendadas:** cualquier GPU con al menos 4 GB de VRAM para FP32; una GPU consumer tipo RTX 3060/4060/4090 es suficiente. En entornos de servidor, A100/H100 no aportan ventaja practica para un modelo de este tamano.
- **Cabe en GPU consumer:** si, en cualquier GPU NVIDIA moderna con 4 GB o mas de memoria; incluso puede ejecutarse en CPU, aunque la model card indica que usar GPU acelera la generacion.
- **Opciones de despliegue:** la model card documenta uso con `transformers` (probado con PyTorch 2.8 y Transformers 4.57.3 y 5.5.0), `safetensors` y una demo local en Gradio (`demo.py`) mas un Space interactivo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; ademas la model card advierte que los pipelines estandar de generacion causal de texto esperan un formato de entrada distinto y que debe usarse `generate_lines`.
- **Latencia y throughput:** no se proporcionan cifras oficiales; la model card indica que el decodificador incluido prioriza la legibilidad de la implementacion y no implementa las optimizaciones con CUDA graphs usadas en los experimentos de medicion, por lo que el rendimiento real puede diferir.

## Comparativa con modelos similares

No hay comparativa directa disponible en la informacion proporcionada. Como referencia de categoria (modelos preentrenados de ~400-500M en transformers), el modelo se situa en el rango de GPT-2 Large (774M) o de modelos tipo Qwen2.5-0.5B, pero la model card no aporta datos de benchmarks ni condiciones de comparacion, y la arquitectura de decodificacion en rejilla no es directamente comparable con modelos autoregresivos clasicos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LatLM-482M | 482M | Prompt hasta 64 tokens; rejilla 6x66 | MIT | Hugging Face, custom_code | Decodificacion en paralelo por lineas con compromiso diferido |
| Alternativas directas | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- **Sin ajuste por instrucciones:** es un modelo preentrenado de completado; no tiene plantilla de chat y no seguira instrucciones ni mantendra dialogos sin fine-tuning.
- **Longitud acotada por la rejilla:** la salida maxima esta limitada a 6 filas x 66 columnas (incluyendo posiciones estructurales); una linea puede cortarse a mitad de frase al alcanzar su limite.
- **Inconsistencias entre lineas paralelas:** el propio autor advierte que las lineas generadas en paralelo pueden contradecirse entre si.
- **Confianza mal calibrada:** la model card senala que la confianza puede estar mal situada; seleccionar por entropia no garantiza correccion.
- **Sesgos y contenido nocivo:** el texto generado puede contener material inexacto, sesgado u ofensivo; no se documentan medidas de mitigacion especificas.
- **Idioma:** solo se haya documentado el ingles.
- **Riesgo de alucinacion:** al ser un modelo preentrenado sobre ClimbMix (datos web), puede generar afirmaciones factuelles incorrectas sin aviso.
- **Licencia MIT:** permite uso comercial y modificacion, con atribucion; aun asi, no hay garantias de idoneidad ni soporte del autor.
- **Codigo personalizado (`custom_code`):** el uso requiere `trust_remote_code=True`; el autor recomienda revisar el codigo del repositorio y fijar una revision concreta con `revision` para reproducibilidad.
- **Compatibilidad:** los pipelines estandar de `transformers` para generacion causal no son compatibles directamente con la rejilla; hay que usar `generate_lines`.
- **Rendimiento no optimizado:** el decodificador publicado no incluye optimizaciones con CUDA graphs, por lo que las latencias de produccion no deben extrapolarse a partir de las mediciones de laboratorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shawn86/LatLM-482M
- Pagina del proyecto: https://szhan311.github.io/latlm-page/
- Codigo en GitHub: https://github.com/szhan311/latlm
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/Shawn86/LatLM-Demo
- Script de demo local: https://huggingface.co/Shawn86/LatLM-482M/resolve/main/demo.py
