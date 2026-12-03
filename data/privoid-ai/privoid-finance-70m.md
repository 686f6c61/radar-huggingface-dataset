# Privoid-ai/Privoid-Finance-70M

## Resumen

Privoid-Finance-70M es un modelo de lenguaje de dominio financiero con 69.975.680 parámetros, desarrollado por Privoid-ai y entrenado completamente desde cero sobre informes anuales estadounidenses (Form 10-K) del corpus EDGAR. A diferencia de los ajustes finos sobre modelos generalistas, el autor construyó su propio tokenizador SentencePiece, su propia implementación de transformer estilo Llama y su propio bucle de entrenamiento, partiendo de pesos aleatorios y entrenando durante 323 minutos en una única GPU NVIDIA L4. El resultado es un modelo especializado en el registro lingüístico de las memorias anuales: descripciones de negocio, factores de riesgo y discusión y análisis de la dirección.

La relevancia del modelo no radica en su tamaño, sino en la eficiencia de la especialización: con unos 70 millones de parámetros supera en perplejidad (medida en bits por byte) a modelos generalistas de hasta 360 millones de parámetros en su dominio. Esto lo convierte en un caso de estudio útil para investigar hasta qué punto un modelo pequeño y entrenado exclusivamente con datos financieros puede modelar mejor ese subdominio que modelos mucho mayores entrenados con texto web y de libros.

Está publicado bajo licencia Apache 2.0, en formato compatible con `transformers` (safetensors) y con una versión GGUF para llama.cpp, lo que facilita su despliegue en entornos con recursos limitados. Su ámbito es el inglés estadounidense corporativo-financiero; no es un modelo conversacional ni un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (implementación propia desde cero) |
| Parametros totales | 69.975.680 (~70M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (variantes concretas no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Llama) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de estilo Llama, con código de modelo propio en lugar de una arquitectura importada de un modelo preentrenado. El autor entrenó un tokenizador SentencePiece específico y partió de pesos inicializados aleatoriamente, sin destilación ni inicialización desde pesos existentes. El entrenamiento se realizó en una única GPU NVIDIA L4 durante 323 minutos, sobre informes 10-K de los años 2015 a 2019 del corpus `eloukas/edgar-corpus`. Un 5 % de las empresas fue retenido por completo, de modo que ninguna presentación suya en ningún año entró en el conjunto de entrenamiento.

La evaluación se diseñó para medir generalización real: el Test A usa presentaciones de 2020 de esas empresas no vistas, y el Test B usa presentaciones de 2020 de empresas que sí aparecían en años anteriores. La métrica empleada es bits por byte, que es independiente del tokenizador y permite comparar modelos con vocabularios distintos de forma justa. No se documentan en la información disponible detalles sobre número total de tokens de entrenamiento, composición exacta del dataset más allá del corpus EDGAR, ni fases de ajuste (RLHF, DPO o instrucción).

## Capacidades

- Modelado de lenguaje y continuación de texto en el registro de informes 10-K: descripciones de negocio (Item 1), factores de riesgo (Item 1A) y MD&A (Item 7).
- Generación de texto financiero corporativo con estructura y fórmulas propias de las memorias anuales (avisos de forward-looking statements, encabezados de sección, lenguaje legal).
- Modelado de secciones específicas con rendimiento diferencial: destaca especialmente en factores de riesgo y secciones menores.
- Capacidad multilingüe: únicamente inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio.
- No es un modelo ajustado por instrucciones: no se debe esperar comportamiento de asistente conversacional.

## Casos de uso

- Puntuación de perplejidad en pipelines de datos financieros: el modelo puede usarse como filtro o detector de anomalías para puntuar la probabilidad de pasajes extraídos de presentaciones 10-K, descartando fragmentos corruptos, mal parseados o generados artificialmente antes de indexarlos.
- Generación de datos sintéticos de dominio: útil para aumentar corpus de entrenamiento o pruebas en sistemas de extracción de información financiera, generando texto con la estructura de un 10-K (siempre con revisión humana, dado el riesgo de cifras inventadas).
- Prototipado de clasificación y segmentación de secciones: al modelar bien los encabezados y el estilo de cada ítem, sirve como base para tareas de etiquetado de secciones en documentos EDGAR en entornos con pocos recursos de cómputo.
- Investigación sobre especialización frente a escala: banco de pruebas controlado para estudiar cuánto gana un modelo pequeño al restringir su dominio, con una comparación ya publicada contra GPT-2, Pythia y SmolLM2.
- Despliegue en dispositivos con recursos mínimos: con ~70M de parámetros y versión GGUF, puede ejecutarse en CPU o en GPUs de consumo muy modestas para demos, docencia o pruebas de integración.
- Generación de borradores de texto financiero boilerplate: plantillas de avisos legales y secciones estándar que luego se revisan y completan manualmente, aprovechando su familiaridad con el lenguaje de las memorias anuales.
- Evaluación de tokenizadores de dominio: su tokenizador SentencePiece propio permite comparar el impacto del vocabulario en la eficiencia de compresión y en bits por byte frente a tokenizadores generalistas.

## Benchmarks y rendimiento

Resultados declarados por el autor (bits por byte, menor es mejor). Test A: presentaciones de 2020 de empresas no vistas; Test B: presentaciones de 2020 de empresas vistas en años anteriores.

| Modelo | Parámetros | Test A | Test B |
|---|---|---|---|
| Privoid Finance 70M | 70,0M | 0,505 | 0,520 |
| SmolLM2-360M | 361,8M | 0,725 | 0,730 |
| GPT-2 Medium | 354,8M | 0,725 | 0,731 |
| SmolLM2-135M | 134,5M | 0,801 | 0,807 |
| GPT-2 | 124,4M | 0,815 | 0,820 |
| Pythia-160M | 162,3M | 0,828 | 0,838 |

Desglose por sección (Test A):

| Modelo | Business (Item 1) | Risk factors (Item 1A) | MD&A (Item 7) | Otras secciones |
|---|---|---|---|---|
| Privoid Finance 70M | 0,685 | 0,448 | 0,582 | 0,434 |
| SmolLM2-360M | 0,742 | 0,675 | 0,736 | 0,744 |
| GPT-2 Medium | 0,794 | 0,678 | 0,738 | 0,721 |
| SmolLM2-135M | 0,810 | 0,741 | 0,815 | 0,831 |
| GPT-2 | 0,871 | 0,759 | 0,825 | 0,825 |
| Pythia-160M | 0,856 | 0,775 | 0,845 | 0,844 |

El autor advierte que los modelos de comparación son generalistas y que parte de sus datos de entrenamiento podría incluir presentaciones SEC descargadas de la web; la comparación mide la ventaja de la especialización, no una superioridad en lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, unos 0,28 GB de pesos; en FP16/BF16, unos 0,14 GB; en cuantizaciones GGUF de 4 bits, por debajo de 0,1 GB. El consumo real lo dominan el contexto y el runtime, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el entrenamiento se realizó en una NVIDIA L4. Funciona igualmente en A100, H100 o RTX 4090, aunque están sobredimensionadas para este tamaño.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, etc.) e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: `transformers` (formato Llama), llama.cpp y Ollama mediante los ficheros GGUF del repositorio `Privoid-ai/Privoid-Finance-70M-GGUF`, y text-generation-inference por los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bits por byte (Test A) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Privoid-Finance-70M | 70,0M | No disponible | 0,505 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| SmolLM2-135M | 134,5M | No disponible | 0,801 | Apache 2.0 | Hugging Face |
| GPT-2 (124M) | 124,4M | 1.024 tokens | 0,815 | MIT (pesos publicados por OpenAI) | Hugging Face |
| Pythia-160M | 162,3M | 2.048 tokens | 0,828 | Apache 2.0 | Hugging Face |

La comparación es de dominio específico: Privoid-Finance-70M gana en modelado de texto 10-K, pero los modelos generalistas conservan capacidades conversacionales, multilingües y de instrucción que este modelo no tiene.

## Limitaciones y advertencias

- No es un modelo de instrucciones ni un asistente: no sigue órdenes ni mantiene conversaciones; está diseñado para continuación de texto.
- Riesgo alto de alucinación de cifras y hechos: el propio autor advierte que inventa datos plausibles que no son reales. No debe usarse como fuente de información financiera.
- Sesgos derivados del corpus: solo refleja el lenguaje de empresas estadounidenses que presentan 10-K entre 2015 y 2019; el vocabulario, las prácticas y el contexto regulatorio posteriores no están cubiertos.
- Idioma único (inglés) y registro único (financiero-corporativo); su rendimiento fuera de ese dominio no está evaluado y previsiblemente será pobre.
- Longitud de contexto no documentada; conviene no asumir ventanas largas sin verificarlo empíricamente.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero la licencia no exime de la responsabilidad sobre el contenido generado.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El repositorio tiene muy poca tracción (130 descargas, 0 likes) y fue creado recientemente; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Finance-70M
- Versión GGUF: https://huggingface.co/Privoid-ai/Privoid-Finance-70M-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/eloukas/edgar-corpus
