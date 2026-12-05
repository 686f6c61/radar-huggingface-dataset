# veeravanenikarthika/swedish-grammaticality-modernbert-base

## Resumen

El modelo `swedish-grammaticality-modernbert-base` es un clasificador de texto afinado a partir de `AI-Sweden-Models/ModernBERT-base` por la usuaria veeravanenikarthika. Su tarea concreta es puntuar la correccion gramatical de texto en sueco: la salida `sigmoid(logits[0])` es un valor continuo en el rango [0, 1] donde los valores altos indican mayor gramaticalidad. Resuelve, por tanto, un problema de evaluacion automatica de calidad linguistica en sueco, un idioma con menos recursos que el ingles en el ecosistema de modelos.

Tecnicamente es un modelo de clasificacion de secuencias basado en la arquitectura ModernBERT, una evolucion del transformer encoder de BERT que incorpora attention con RoPE, alternancia entre attention global y local, y un contexto nativo mucho mayor que el de BERT clasico. El checkpoint afinado tiene 149.605.633 parametros y un tamano de repositorio de 0,6 GB, coherente con pesos en precision completa o media para esa cantidad de parametros.

Es relevante para quienes trabajan con generacion de texto en sueco y necesitan un filtro automatico de calidad: por ejemplo, para puntuar salidas de un LLM, filtrar corpus sinteticos o construir senales de recompensa en pipelines de datos. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en produccion. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no publica resultados de benchmarks, por lo que debe tratarse como un recurso experimental sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) con cabeza de clasificacion de secuencias |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ModernBERT-base soporta contexto largo, pero no se especifica la cifra en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan variantes GGUF, ONNX ni cuantizaciones) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `AI-Sweden-Models/ModernBERT-base`, un encoder de la familia ModernBERT desarrollada por Answer.AI y LightOn, adaptada al sueco por AI Sweden. ModernBERT introduce mejoras sobre el BERT original: codificacion posicional rotatoria (RoPE), atencion alternada entre capas globales y locales, y una ventana de contexto muy superior a los 512 tokens clasicos de BERT. Sobre esa base se anade una cabeza de clasificacion binaria (`AutoModelForSequenceClassification`) y se afina la red completa para producir un unico logit, transformado con sigmoid en una puntuacion de gramaticalidad.

Los datos de entrenamiento provienen del dataset `veeravanenikarthika/swedish-grammaticality-data`, publicado por la misma autora. La model card no detalla el numero de ejemplos, la composicion del corpus, la proporcion de pares gramaticales/agramaticales, ni si se aplicaron tecnicas de aumento de datos. Tampoco se documenta el uso de RLHF, DPO ni objetivos de entrenamiento adicionales; al tratarse de una tarea de clasificacion supervisada, lo esperable es un ajuste con perdida de entropia cruzada binaria, aunque esto no se confirma en la informacion disponible. El codigo de entrenamiento esta disponible en el repositorio de GitHub indicado en la model card.

## Capacidades

- Puntuacion de gramaticalidad en sueco: devuelve un score continuo en [0, 1] mediante `sigmoid(logits[0])`, donde valores altos indican mayor correccion gramatical.
- Clasificacion de secuencias de texto: procesa una o varias frases por llamada usando el tokenizador de ModernBERT.
- Deteccion de errores gramaticales: al ser una senal continua, permite umbralizar para tareas de filtrado o ranking.
- Procesamiento por lotes: al ser un encoder, admite batching eficiente en GPU para puntuar grandes volumenes de texto.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido: es exclusivamente un clasificador.
- Capacidad multilingue limitada al sueco; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Filtrado de corpus sinteticos: puntuar grandes volumenes de texto generado por LLM en sueco y descartar las muestras con score bajo antes de usarlas para entrenamiento, reduciendo ruido en el dataset.
- Evaluacion de salidas de modelos generativos: usar la puntuacion como metrica automatica de calidad gramatical en sueco para comparar versiones de un modelo o prompts.
- Control de calidad en traduccion automatica: puntuar las traducciones al sueco y marcar segmentos sospechosos para revision humana, aprovechando el bajo coste de un encoder de 149M de parametros.
- Señal de recompensa en RLHF/DPO: integrar el score como componente del reward model en pipelines de alineamiento para sueco, penalizando respuestas agramaticales.
- Cribado de contenido generado por usuarios: detectar texto de baja calidad o generado de forma descuidada en plataformas suecas antes de publicarlo o moderarlo.
- Construccion de datasets paralelos: filtrar pares de frases en sueco para tareas de correccion gramatical (GEC) o para curar corpus de entrenamiento de correctores ortograficos.
- Preprocesado en pipelines de datos: como etapa de limpieza en un pipeline mas amplio de NLP en sueco, eliminando frases malformadas antes de tareas posteriores como NER o analisis de sentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 149,6M de parametros ocupan aproximadamente 0,6 GB; en FP16/BF16, unos 0,3 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100, L40S o RTX 4090. Para uso ligero, RTX 3060, RTX 4060 o incluso T4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (referencia), vLLM (soporte de modelos de clasificacion limitado), TGI (soporte de clasificacion), ONNX Runtime, o exportacion a GGUF para llama.cpp si se generan los pesos (no publicados).
- Latencia y throughput estimados: no disponible; al ser un encoder de 149M de parametros, se espera un throughput alto (miles de frases por segundo en GPU moderna) y latencias de pocos milisegundos por frase, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veeravanenikarthika/swedish-grammaticality-modernbert-base | 149,6M | no disponible | Clasificacion de gramaticalidad en sueco | Apache 2.0 | Hugging Face (0 descargas) |
| AI-Sweden-Models/ModernBERT-base | no disponible en la informacion | no disponible | Encoder base para sueco (MLM) | no disponible en la informacion | Hugging Face |
| Modelos GEC multilingues (p. ej. variantes de mT5 o ByT5 afinadas) | variable | variable | Correccion gramatical generativa | variable | Hugging Face |
| Correctores comerciales (LanguageTool, etc.) | no aplica | no aplica | Correccion gramatical basada en reglas | propietaria | SaaS / self-hosted |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia de validacion externa: cero descargas y cero likes, sin benchmarks publicados; no hay evidencia de que generalice mas alla del dataset de entrenamiento.
- Sesgo de dominio: el modelo se entrena con un dataset concreto cuya composicion no se documenta; puede puntuar mal registros (formal, coloquial, dialectal) poco representados.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de calibracion: la puntuacion sigmoid no es una probabilidad calibrada de gramaticalidad, sino un score relativo; el umbral optimo depende del caso de uso.
- Limitacion de idioma: solo sueco; no se debe usar en otros idiomas sin validacion.
- Contexto: no se especifica la longitud maxima de entrada en la model card; conviene no asumir mas alla de lo que el tokenizador y la configuracion del checkpoint permitan.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de `AI-Sweden-Models/ModernBERT-base` conviene verificar la licencia y condiciones de ese modelo base (no confirmadas en la informacion disponible).
- Documentacion escasa: no se detallan hiperparametros, semillas, splits de evaluacion ni metricas, lo que dificulta la reproducibilidad.
- Fecha de creacion futura en los metadatos (2026-12-04), lo que sugiere que el registro puede ser reciente o no haber sido revisado; tratar con cautela en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeravanenikarthika/swedish-grammaticality-modernbert-base
- Dataset de entrenamiento: https://huggingface.co/datasets/veeravanenikarthika/swedish-grammaticality-data
- Codigo de entrenamiento: https://github.com/karthika000/swedish-grammaticality
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
