# sahandkhoda/swedish-grammaticality-scorer

## Resumen

Swedish-grammaticality-scorer es un artefacto publicado en Hugging Face por el usuario sahandkhoda en el marco de un trabajo de fin de master (TFM). No se trata de un modelo de lenguaje generativo, sino de un pipeline de puntuacion de gramaticalidad para sueco: recibe un texto y devuelve un unico valor entre 0 y 1, donde los textos bien escritos obtienen puntuaciones altas y los que contienen errores gramaticales o de fluidez obtienen puntuaciones bajas.

Tecnicamente, el repositorio contiene un modelo serializado en formato joblib (un regresor de vectores de soporte, SVR) que opera sobre embeddings extraidos de AI-Sweden-Models/ModernBERT-large. El texto se procesa con ModernBERT-large, se promedian los vectores de tokens para obtener un unico vector por texto y el SVR aprende a predecir la puntuacion a partir de ese vector. El tamano del repositorio es de aproximadamente 0,2 GB.

La relevancia de esta ficha es limitada: el artefacto corresponde al baseline de un enunciado de TFM, no a un modelo entrenado y evaluado de forma independiente. La model card describe la tarea del concurso, los ejemplos de entrada y salida esperados, las restricciones de entrega y los scripts de referencia, pero no documenta un entrenamiento propio con datos a gran escala ni resultados sobre un conjunto de test oculto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de embeddings (ModernBERT-large) + regresor SVR serializado en joblib |
| Parametros totales | No disponible para el artefacto joblib; el encoder subyacente ModernBERT-large ronda los 395M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; heredada del encoder ModernBERT-large (hasta 8192 tokens segun la model card del encoder, no confirmado en este repositorio) |
| Tipos de cuantizacion | No disponible (el artefacto es joblib; el encoder se usa en precision completa por defecto) |
| Idiomas soportados | Sueco (la tarea es especifica de gramaticalidad en sueco) |
| Licencia | No disponible |
| Formato de pesos | joblib (svr.joblib); el encoder se descarga aparte en formato transformers/safetensors |

## Arquitectura y entrenamiento

El pipeline de referencia descrito en la model card funciona en dos etapas. Primero, cada texto de entrada se pasa por AI-Sweden-Models/ModernBERT-large y se calcula la media de los vectores de tokens para obtener una representacion unica por texto. Segundo, un regresor de vectores de soporte (SVR) aprende a mapear esa representacion a una puntuacion entre 0 y 1. El SVR entrenado se guarda como svr.joblib, que es el artefacto principal del repositorio.

El entrenamiento documentado se realiza sobre los 478 ejemplos de data/train.jsonl del codigo de partida, un conjunto de juguete con 598 ejemplos en total (80/20 train/test). La model card advierte explicitamente de que este conjunto es demasiado pequeno para ser util como datos de entrenamiento por si solo y que la mayoria de los ejemplos malos son copias de ejemplos buenos con uno a tres errores introducidos. No se documenta en la informacion disponible ningun entrenamiento adicional, ningun uso de RLHF/DPO ni tecnicas de decodificacion especulativa; no aplica al tratarse de un regresor sobre embeddings.

## Capacidades

- Puntuacion de gramaticalidad en sueco: devuelve un float entre 0 y 1 por texto.
- Deteccion de errores de fluidez y coherencia sintactica en textos suecos, segun los ejemplos de la model card.
- Procesamiento por lotes mediante el script predict.py con interfaz --input/--output en JSONL.
- Evaluacion integrada con evaluate.py, que calcula correlacion de Spearman, ROC-AUC y muestras por minuto.
- Ejecucion en CPU: la model card indica que cada script se ejecuta en menos de un minuto en CPU tras la descarga inicial del encoder (unos 1,6 GB).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible; la tarea esta disenada para sueco.

## Casos de uso

- Filtrado de corpus suecos: puntuar grandes volumenes de texto rasurado o generado para descartar fragmentos con baja calidad gramatical antes de usarlos en el entrenamiento de otros modelos. El pipeline es ligero y puede ejecutarse en CPU.
- Control de calidad en generacion de texto: usar la puntuacion como metrica auxiliar para comparar salidas de distintos modelos o configuraciones de decodificacion en sueco, tal como se plantea en el diseno del TFM.
- Correccion y revision asistida: priorizar fragmentos de documentos suecos para revision humana, enviando a revision solo los que obtienen puntuaciones bajas.
- Investigacion academica en linguistica computacional: servir como baseline reproducible para experimentos de puntuacion de gramaticalidad, dado que el repositorio incluye train.py, predict.py y evaluate.py.
- Docencia y evaluacion de TFM: el propio repositorio funciona como plantilla de entrega para estudiantes que deban implementar y evaluar un scorer con requisitos de reproducibilidad.
- Deteccion de ruido en pipelines de datos: integrar el scorer como etapa de validacion en la ingesta de datos suecos para descartar registros corruptos o mal traducidos.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del baseline de evaluate.py sobre data/test.jsonl, ejecutado en la CPU de un portatil:

| Metrica | Valor |
|---|---|
| Spearman | 0,528 |
| ROC-AUC | 0,783 |
| Tiempo total (s) | 10,1 |
| Muestras por minuto | 714 |

No se han publicado resultados sobre el conjunto de test oculto del TFM ni comparaciones con otros sistemas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el pipeline esta disenado para ejecutarse en CPU. El encoder ModernBERT-large ocupa aproximadamente 1,6 GB en disco y puede cargarse en GPU si se desea acelerar.
- GPU recomendadas: no se especifican en la model card. Cualquier GPU consumer con al menos 4-6 GB de VRAM podria alojar el encoder en precision completa; el SVR es practicamente insignificante en memoria.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con suficiente VRAM para el encoder; el flujo de referencia ni siquiera la requiere.
- Opciones de despliegue: ejecucion directa con Python y las dependencias torch, transformers>=4.48 y scikit-learn; el artefacto joblib se carga con scikit-learn. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: 714 muestras por minuto en CPU de portatil segun el baseline, incluyendo la carga del modelo en el tiempo total medido.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros scorers de gramaticalidad, con modelos de referencia para sueco ni con sistemas comerciales de correccion gramatical.

## Limitaciones y advertencias

- El artefacto corresponde al baseline de un enunciado de TFM, no a un modelo final optimizado; los resultados publicados (Spearman 0,528) son modestos.
- El conjunto de entrenamiento documentado tiene solo 478 ejemplos y la propia model card lo califica de demasiado pequeno para ser util por si solo.
- Riesgo de sobreajuste a los patrones de corrupcion sintetica del conjunto de juguete (insercion de uno a tres errores en textos buenos), lo que puede reducir la generalizacion a errores reales.
- No hay informacion sobre sesgos, dominios de entrenamiento ni cobertura de registros (formal, coloquial, tecnico).
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue en produccion.
- El modelo solo evalua sueco; no debe usarse para otros idiomas sin validacion previa.
- No se documenta calibracion de las puntuaciones ni umbrales recomendados para clasificar textos como buenos o malos.
- No se han publicado resultados sobre el conjunto de test oculto, por lo que el rendimiento real en la tarea del TFM es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahandkhoda/swedish-grammaticality-scorer
- Encoder subyacente: https://huggingface.co/AI-Sweden-Models/ModernBERT-large
