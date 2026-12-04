# suzinkrbyk/gemma-3-270m-sz-gunluk-karsilastirma

## Resumen

Este repositorio contiene un experimento de investigación sobre extensión de vocabulario aplicado a Gemma 3 270M, el modelo base compacto de Google DeepMind. El autor, suzinkrbyk (equipo Magibu), parte del checkpoint original `google/gemma-3-270m` y le añade tokens correspondientes a palabras frecuentes del turco coloquial, midiendo en qué medida el modelo aprende a utilizarlos de forma efectiva. El experimento se replica con tres configuraciones independientes: 5, 20 y 50 palabras, cada una entrenada desde cero a partir del modelo original.

El problema que aborda es concreto: los tokenizers multilingües genéricos fragmentan palabras cotidianas del turco en múltiples subtokens, lo que penaliza la eficiencia y la coherencia en la generación. La propuesta consiste en añadir esos términos como tokens únicos, inicializar sus embeddings a partir de la media de los fragmentos que sustituyen y entrenar exclusivamente las filas correspondientes a los nuevos tokens, manteniendo congelado el resto del modelo.

La relevancia del trabajo es metodológica más que de producto: cuantifica el equilibrio entre adopción de los nuevos tokens, sobreutilización y degradación del rendimiento en inglés y código. Los resultados muestran que entre 5 y 20 palabras se logra el compromiso más razonable, mientras que con 50 palabras aparece una sobreutilización notable y una pérdida de calidad en inglés del 7,1 % en BPC. No se trata de un modelo listo para producción, sino de un artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), con vocabulario extendido y embeddings de tokens nuevos entrenados |
| Parametros totales | 270 millones (modelo base Gemma 3 270M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Turco (tr); el modelo base soporta multilingüe, pero el ajuste se centra en turco |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 270M, un transformer decoder-only de pequeño tamaño. La modificación consiste en una extensión del vocabulario: se añaden tokens para palabras turcas frecuentes junto con los fragmentos intermedios necesarios para formarlas. El número total de tokens nuevos es de 11 para la variante de 5 palabras, 52 para la de 20 y 136 para la de 50. Las reglas de merge se añaden al final de las existentes en el tokenizer de Gemma, preservando los identificadores de los tokens especiales y garantizando una decodificación sin pérdidas.

El proceso de entrenamiento sigue una estrategia de "token teaching": se congelan todos los parámetros del modelo y solo se entrenan las filas de embedding correspondientes a los nuevos tokens, durante 2.000 pasos con learning rate 5e-3. La inicialización de cada vector nuevo (FVT, o inicialización por media de fragmentos) se calcula como la media de los embeddings de los subtokens que la palabra sustituye. Los datos provienen de un corpus de lenguaje cotidiano (foros, Ekşi Sözlük, YouTube y Twitter), dividido en 30 % para selección de palabras, 50 % para entrenamiento y 20 % para test. La mitad de los lotes de entrenamiento contiene textos con los nuevos tokens y la otra mitad no, para evitar el olvido catastrófico. No se ha realizado SFT con datos de instrucciones.

## Capacidades

- Generación de texto en turco coloquial, con uso preferente de los tokens añadidos cuando aparecen las palabras correspondientes.
- Continuación de texto a partir de un prefijo, evaluada sobre 200 documentos de test no vistos.
- Uso efectivo de los nuevos tokens: entre el 76 % y el 85 % de las veces que el modelo escribe esas palabras, selecciona el token único en lugar de la secuencia de fragmentos.
- Capacidad reducida de predicción en contexto: la tasa de acierto cuando la palabra "debería" aparecer es del 17 % (5 palabras), 11 % (20 palabras) y 8 % (50 palabras).
- No incluye tool calling ni function calling.
- No incluye modo de razonamiento extendido ni etiquetas think.
- No incluye visión, audio ni otras modalidades.
- Capacidades multilingües limitadas al comportamiento heredado del modelo base; el ajuste degrada ligeramente el inglés y el código.

## Casos de uso

- Investigación sobre tokenizers: permite reproducir y extender el experimento de extensión de vocabulario para medir adopción de tokens nuevos, sobreutilización y olvido catastrófico en modelos pequeños. Es adecuado porque el repositorio incluye las tres configuraciones y el fichero `sonuclar.json` con todas las métricas.
- Evaluación de estrategias de inicialización de embeddings: sirve para comparar la inicialización por media de fragmentos (FVT) frente a alternativas como inicialización aleatoria o media ponderada por frecuencia, usando el pipeline de test ya definido.
- Estudio de eficiencia de tokenización en turco: útil para cuantificar cuántos subtokens ahorra cada palabra añadida y priorizar futuras extensiones de vocabulario en dominios concretos (tecnología, finanzas, lenguaje informal).
- Prototipado de modelos de lenguaje para turco coloquial en entornos con recursos limitados: el tamaño de 270 M permite ejecución en CPU o GPU de gama baja para pruebas de concepto sobre lenguaje informal de foros y redes sociales.
- Análisis de olvido catastrófico: el diseño congelado del resto del modelo y la medición de BPC en inglés y código lo convierten en un banco de pruebas para estudiar cómo la extensión de vocabulario afecta a dominios no objetivo.
- Docencia y divulgación: el repositorio documenta paso a paso el método (selección de palabras, reglas de merge, inicialización, entrenamiento), lo que lo hace útil como material práctico en cursos sobre tokenizers y ajuste fino selectivo.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 200 documentos de test no vistos, generando la continuación a partir del inicio de cada documento:

| Metrica | 5 palabras | 20 palabras | 50 palabras |
|---|---:|---:|---:|
| Tasa de selección del nuevo token al escribir esas palabras | 85 % | 76 % | 80 % |
| Veces que el modelo usó los nuevos tokens | 33 | 108 | 260 |
| Veces que aparecen en el texto real | 27 | 60 | 128 |
| Acierto cuando la palabra debería aparecer | 18 / 109 (17 %) | 28 / 252 (11 %) | 38 / 498 (8 %) |
| Degradación en inglés (incremento de BPC) | 1,4 % | 2,0 % | 7,1 % |
| Degradación en código (incremento de BPC) | 0,2 % | 1,9 % | 2,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 1,7 GB en safetensors, lo que corresponde a unos 0,5-1 GB en fp16 para 270 M de parámetros, más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo está muy por debajo de su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (carga directa desde safetensors), llama.cpp y Ollama si se convierte a GGUF (no se proporcionan conversiones oficiales), vLLM y TGI para servir en producción de baja latencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suzinkrbyk/gemma-3-270m-sz-gunluk-karsilastirma | 270 M | no disponible | Extensión de vocabulario turco sobre Gemma 3 270M | Gemma | Hugging Face (repo del autor) |
| google/gemma-3-270m | 270 M | no disponible | Modelo base multilingüe | Gemma | Hugging Face |
| suzinkrbyk/gemma-3-270m-sz-gunluk-20tok | 270 M | no disponible | Primera iteración del mismo experimento (20 tokens) | Gemma | Hugging Face |
| suzinkrbyk/sz-turkce-bpe-128k | no aplica (tokenizer) | no aplica | Tokenizer BPE turco de 128k entradas | no disponible | Hugging Face |

La comparación relevante es contra el modelo base y la iteración previa del mismo autor; no se dispone de datos de benchmarks cruzados con otros modelos de 270 M en la información proporcionada.

## Limitaciones y advertencias

- Cada configuración (5, 20 y 50 palabras) se ejecutó una sola vez con una única semilla, por lo que la variabilidad estadística no está caracterizada.
- El modelo sobreutiliza los nuevos tokens a medida que crece el vocabulario añadido: con 50 palabras los usa aproximadamente el doble de lo que aparecen en el texto real (por ejemplo, "yazılım" 47 veces).
- La tasa de acierto en contexto es baja (17 %, 11 % y 8 % según configuración), lo que indica que el modelo no predice bien cuándo debe usar esas palabras.
- Se observa degradación en inglés y código, creciente con el número de palabras añadidas (hasta 7,1 % y 2,5 % de incremento en BPC respectivamente).
- El modelo usa ocasionalmente fragmentos intermedios de forma autónoma (por ejemplo, `sıf` en la configuración de 50 palabras).
- No se ha realizado SFT con datos de instrucciones, por lo que no es adecuado como asistente conversacional ni para seguir instrucciones complejas.
- Solo se entrenaron las filas de embedding de los nuevos tokens; el resto del modelo permanece congelado, lo que limita la adaptación al dominio.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google, con restricciones y obligaciones específicas que deben revisarse antes de un despliegue en producción.
- Riesgo de alucinación inherente a un modelo de 270 M sin ajuste por instrucciones; no debe usarse en aplicaciones donde la fidelidad factual sea crítica sin validación adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha pasado por validación comunitaria.

## Enlaces

- Repositorio principal: https://huggingface.co/suzinkrbyk/gemma-3-270m-sz-gunluk-karsilastirma
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Iteración previa del experimento: https://huggingface.co/suzinkrbyk/gemma-3-270m-sz-gunluk-20tok
- Tokenizer turco BPE 128k del autor: https://huggingface.co/suzinkrbyk/sz-turkce-bpe-128k
