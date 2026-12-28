# roowus/ai-text-detector-distilbert

## Resumen

`roowus/ai-text-detector-distilbert` es un clasificador binario de texto en ingles que distingue entre texto escrito por humanos y texto generado por maquinas. Lo desarrolla el usuario roowus como parte del proyecto de deteccion y humanizacion de texto alojado en GitHub (fullwizard/ai-humanizer-and-detection-test), y se publica en Hugging Face bajo licencia Apache 2.0.

El modelo parte de `distilbert-base-uncased` (66,9 millones de parametros) y se afina para clasificacion de secuencias con dos etiquetas, con una longitud maxima de entrada de 320 tokens. Su interes practico reside en que la evaluacion no se limita a una precision agregada: el autor reporta metricas a tasas fijas de falsos positivos (1 % y 5 %), desglose por genero textual y por familia de generador, y pruebas de generalizacion a un proveedor no visto durante el entrenamiento (Gemini 3.5, AUC 0,989).

Es relevante ahora porque la deteccion de texto generado por IA se ha convertido en un problema operativo para editores, plataformas educativas y equipos de moderacion, y este modelo aporta un punto de referencia reproducible con codigo y datasets publicos, aunque con un conjunto de entrenamiento pequeno (27.197 pasajes) y limitado al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, `distilbert-base-uncased`), fine-tuning para clasificacion de secuencias con 2 etiquetas |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 320 tokens de entrada maxima |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 0,3 GB) |
| Idiomas soportados | Ingles unicamente (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un encoder DistilBERT de 6 capas afinado para clasificacion binaria. El entrenamiento se realizo con longitud maxima de 320 tokens, tamano de lote 16, tasa de aprendizaje 2e-5 y 2 epocas, ejecutado en CPU. No se menciona uso de RLHF, DPO ni tecnicas de alineacion; es un fine-tuning supervisado clasico sobre etiquetas humanas/maquina.

El conjunto de entrenamiento contiene 27.197 pasajes de unas 300 palabras. La clase "IA" combina dos fuentes: pares espejo generados por seis modelos (Claude Sonnet 5, GPT-4o, GLM 4.6, Qwen 3.8 Max, Kimi K3 y DeepSeek 4.1 Flash) sobre los mismos temas que sus textos humanos emparejados, y texto de modelos base (no chat) procedente de RAID, el dataset de salidas de GPT-2 de OpenAI y generaciones locales de GPT-2 y Pythia. La clase "humano" proviene de RAID, HC3, M4, WebText, ensayos de estudiantes de ELLIPSE y 7.906 pasajes de fuentes anteriores a 2022: Project Gutenberg, una instantanea de Wikipedia del 1 de marzo de 2022, arXiv, Stack Exchange, Reddit y C4. Todo el texto de entrenamiento se deduplico frente a los conjuntos de evaluacion mediante shingles normalizados de 8 palabras, lo que reduce el riesgo de fuga de datos.

Como control de memorizacion, el autor reentreno eliminando una familia de generadores (GLM, Kimi o DeepSeek) y la AUC cambio como maximo 0,02, lo que sugiere que las puntuaciones no dependen de reconocer la lista concreta de generadores.

## Capacidades

- Clasificacion binaria de texto en ingles: humano frente a generado por maquina.
- Salida de logits y probabilidad por clase, con umbrales recomendados en espacio de logits (aproximadamente 7,13 para un 1 % de falsos positivos y 6,16 para un 5 %).
- Evaluacion desglosada por genero textual (14 generos en el benchmark) y por familia de generador (11 o mas generadores).
- Generalizacion a proveedores no vistos en entrenamiento: Gemini 3.5 obtiene AUC 0,989.
- Baja tasa de falsos positivos sobre ensayos de estudiantes de ingles como segunda lengua (0 % a 0,6 % marcados).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es exclusivamente un clasificador de secuencias.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face segun las etiquetas del repositorio.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el modelo permite puntuar articulos o comentarios y aplicar un umbral en espacio de logits para mantener la tasa de falsos positivos en el 1 % o el 5 %, con la advertencia de que un unico score no constituye prueba de autoria.
- Triaje en flujos academicos: con una tasa de falsos positivos del 0 % al 0,6 % sobre ensayos de estudiantes no nativos, sirve como primera senal para revisar entregas sospechosas, siempre acompanada de revision humana.
- Deteccion de resenas y opiniones generadas: el modelo rinde mejor en generos informativos (61 % de recall a 5 % de FPR en noticias) que en textos de tipo how-to (16 %), por lo que es mas adecuado para contenidos estructurados que para posts casuales en primera persona.
- Investigacion y benchmarking de detectores: el repositorio incluye scripts de entrenamiento, arnes de evaluacion y datasets, lo que permite reproducir la comparativa y servir de linea base frente a detectores comerciales.
- Filtrado previo en pipelines de curaccion de datos: para descartar texto sintetico antes de construir corpus de entrenamiento, usando el umbral de logits como criterio configurable.
- Auditoria de contenidos generados por modelos concretos: el desglose por familia de generador (AUC 0,956 en modelos chat, 0,87-0,96 en modelos base) permite estimar la exposicion de una plataforma a cada proveedor.
- Clasificacion por lotes en CPU: al ser un DistilBERT de 67 millones de parametros y 320 tokens de entrada, se puede ejecutar en infraestructura sin GPU para volumenes moderados de documentos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ROC-AUC agrupada (pooled) | 0,936 |
| Recall a 1 % de falsos positivos | 8,0 % (precision 88,8 %) |
| Recall a 5 % de falsos positivos | 64,0 % (precision 92,7 %) |
| AUC en generadores de tipo chat | 0,956 |
| AUC en generadores de tipo base | 0,87 a 0,96 |
| AUC frente a Gemini 3.5 (proveedor no visto) | 0,989 |
| Ensayos de estudiantes de ESL marcados como IA | 0 % a 0,6 % |
| Texto de IA "humanizado", puntuacion media (referencia humana 0,35) | 0,83 |
| Cambio de AUC al eliminar una familia de generadores | Como maximo 0,02 |

El benchmark de evaluacion cubre 14 generos y 11 o mas generadores, sin texto de entrenamiento presente. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 67 millones de parametros; en la practica cabe en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con 1-2 GB de memoria libre es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: `transformers` (libreria declarada), `text-embeddings-inference` y endpoints compatibles segun las etiquetas del Hub; tambien es viable exportarlo a ONNX o ejecutarlo con servidores de inferencia estandar de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento se ejecuto en CPU, lo que indica que la inferencia en CPU es practica.
- Tamano del repositorio: 0,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roowus/ai-text-detector-distilbert | 66,9 M | 320 tokens | Clasificador binario humano/IA en ingles | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Detectores comerciales (GPTZero, Originality.ai) | No disponible | No disponible | Deteccion de IA con API | Propietaria | Servicio de pago |
| Detectores academicos tipo RoBERTa fine-tuned | No disponible en la informacion | No disponible | Clasificacion humano/IA | Variable | Repositorios de investigacion |

No se dispone de datos comparativos publicados frente a alternativas concretas en la informacion proporcionada. La principal diferencia estructural frente a los detectores comerciales es la publicacion de codigo, datasets y metricas a tasas fijas de falsos positivos, lo que permite auditar el comportamiento; la principal desventaja es el tamano reducido del conjunto de entrenamiento (27.197 pasajes) y el soporte exclusivo de ingles.

## Limitaciones y advertencias

- Las puntuaciones se saturan cerca de 1,0; hay que seleccionar umbrales en espacio de logits (aproximadamente 7,13 para 1 % de FPR y 6,16 para 5 %) en lugar de usar probabilidades.
- La deteccion es mas debil sobre IA que imita estilo humano desordenado, como publicaciones casuales en primera persona, donde la AUC baja a 0,86-0,90.
- Los resumenes cientificos "humanizados" con citas superan el filtro aproximadamente el 31 % de las veces.
- El recall a 5 % de FPR varia mucho por genero: del 16 % en textos how-to al 61 % en noticias.
- Modelo solo en ingles; no se declaran otros idiomas.
- Entrenado con unos 27.000 pasajes, un volumen pequeno frente a sistemas de produccion.
- Uso previsto declarado: investigacion y benchmarking. Un unico score no es prueba de autoria; la literatura y los propios resultados muestran que los detectores fallan tanto con texto de IA como con escritores humanos.
- Riesgo de alucinacion no aplica como tal (no genera texto), pero si el riesgo de falsos positivos sobre escritores humanos, especialmente en generos conversacionales.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el uso previsto a investigacion y benchmarking; conviene evaluar el encaje con el caso de uso antes de desplegarlo en produccion.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roowus/ai-text-detector-distilbert
- Repositorio del proyecto (scripts de entrenamiento, arnes de evaluacion, datasets y reportes): https://github.com/fullwizard/ai-humanizer-and-detection-test
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
