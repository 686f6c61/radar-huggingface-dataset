# PiotrSty/HIP-tokenizer-128k

## Resumen

HIP-tokenizer-128k es un tokenizador multilingüe desarrollado por PiotrSty que emplea una arquitectura de vocabulario en dos etapas basada en SuperBPE, combinada con un decodificador shortest-path (Unigram/Viterbi con puntuaciones uniformes). No se trata de un modelo de lenguaje completo, sino de un componente de tokenización diseñado para alimentar modelos transformer con un vocabulario de 131 017 entradas, orientado a cargas de trabajo que mezclan polaco, inglés, código, matemáticas y contenido de agentes.

La relevancia del componente radica en su receta de entrenamiento v2, que prioriza el polaco (41 % del corpus, combinando FineWeb-2 y Wikipedia en polaco) frente al inglés (20 %), el código (19 %) y datos sintéticos de agentes en formato JSON (9 %). Esta distribución busca corregir el sesgo anglófono habitual en tokenizadores generalistas y mejorar la eficiencia de compresión en textos eslavos, sin descuidar dominios técnicos como programación y matemáticas.

El tokenizador garantiza round-trip sin pérdidas (decodificar los IDs devuelve exactamente el texto original) y se distribuye bajo licencia Apache 2.0, con compatibilidad declarada para la librería transformers y los endpoints de Hugging Face. Su naturaleza de componente aislado implica que no genera texto por sí mismo: debe integrarse en un pipeline con un modelo de lenguaje que comparta o adapte su vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE de dos etapas (Stage-2 multi-palabra) con decodificador shortest-path (Unigram/Viterbi) |
| Parametros totales | No aplica (no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | pl, en, de, es, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (formato nativo de la libreria tokenizers) |

## Arquitectura y entrenamiento

El tokenizador combina un vocabulario SuperBPE en dos etapas: la primera etapa opera a nivel de subpalabra convencional, mientras que la segunda incorpora tokens multi-palabra, lo que permite representar secuencias frecuentes como unidades únicas y reducir el número de tokens por documento. La decodificación se realiza mediante un algoritmo shortest-path sobre un grafo de segmentaciones, equivalente a la decodificación Unigram/Viterbi, pero con puntuaciones uniformes entre candidatos, lo que prioriza la segmentación de menor longitud en tokens.

La receta de entrenamiento v2 declara la siguiente composición del corpus: polaco 41 % (FineWeb-2 más Wikipedia en polaco), inglés 20 % (FineWeb-Edu), código 19 %, datos de agentes 9 % (JSON sintético), alemán, español y francés 3 % cada uno, y matemáticas 2 %. El vocabulario resultante contiene 131 017 entradas. No se especifican en la información disponible el número total de tokens de entrenamiento, la presencia de RLHF/DPO (no aplicable a un tokenizador) ni detalles sobre el algoritmo de merges más allá de la denominación SuperBPE.

## Capacidades

- Tokenización y detokenización sin pérdidas (round-trip del 100 % verificado por el autor).
- Segmentación multi-palabra mediante Stage-2 de SuperBPE, orientada a comprimir secuencias frecuentes.
- Cobertura multilingüe para polaco, inglés, alemán, español y francés.
- Soporte de contenido de código (19 % del corpus de entrenamiento).
- Soporte de expresiones matemáticas (2 % del corpus).
- Soporte de estructuras JSON sintéticas orientadas a agentes (9 % del corpus).
- Compatibilidad con la librería transformers y con los endpoints de Hugging Face.
- Decodificación determinista mediante shortest-path con puntuaciones uniformes.

## Casos de uso

- Procesamiento de corpus en polaco: el 41 % del entrenamiento se dedicó a este idioma, por lo que la compresión de tokens en textos polacos debería ser más eficiente que en tokenizadores anglófonos, reduciendo el coste por documento en pipelines de preentrenamiento o fine-tuning.
- Tokenización de repositorios de código: con un 19 % de código en la receta, el vocabulario cubre patrones habituales de lenguajes de programación, lo que resulta útil en herramientas de análisis estático o generación asistida que operen sobre múltiples lenguajes.
- Preprocesamiento de datos para agentes: los tokens multi-palabra y el 9 % de JSON sintético facilitan la representación compacta de trazas de agente, llamadas a herramientas y salidas estructuradas.
- Pipelines multilingües europeos: la cobertura de de, es, fr y pl permite usar un único tokenizador en sistemas que atiendan varios mercados sin cambiar de vocabulario entre idiomas.
- Normalización de expresiones matemáticas: el 2 % dedicado a matemáticas ayuda a mantener consistentes fórmulas y notación en tareas de razonamiento cuantitativo.
- Investigación en tokenización: al ser un componente aislado con round-trip garantizado, sirve como referencia para experimentos sobre compresión, fertilidad de tokens y comparación entre vocabularios SuperBPE y BPE convencional.
- Integración en modelos desde cero: equipos que entrenen un transformer pequeño o mediano con vocabulario propio pueden adoptar este tokenizador para evitar el sesgo anglófono de alternativas como los vocabularios derivados de GPT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU y se ejecuta en CPU con consumo de memoria del orden de decenas de megabytes para el tokenizer.json.
- GPU recomendadas: no aplica; cualquier CPU es suficiente para la tokenización.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: librería tokenizers (Tokenizer.from_file), integración en transformers, y uso dentro de pipelines de preprocesamiento en Python.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamaño de los documentos, aunque el algoritmo shortest-path introduce un coste mayor que un BPE voraz convencional.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas declarados | Enfoque | Licencia |
|---|---|---|---|---|
| HIP-tokenizer-128k | 131 017 | pl, en, de, es, fr | SuperBPE de dos etapas + shortest-path | Apache 2.0 |
| Tokenizador de Llama 3 | 128 256 | multilingüe amplio | BPE con tiktoken | Licencia Llama 3 |
| Tokenizador de Mistral | 32 000 (v0.1) / 131 072 (v3) | multilingüe | BPE | Apache 2.0 |
| Tokenizador de GPT-4 (cl100k) | 100 256 | multilingüe | BPE | Propietaria |

La comparación con modelos de lenguaje no es directa al tratarse de un componente; los datos de vocabulario de las alternativas se incluyen como referencia de categoría, no de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a instrucciones; solo tokeniza y detokeniza.
- El round-trip sin pérdidas está garantizado por el autor, pero no se han publicado pruebas independientes que lo verifiquen en todos los casos límite.
- La cobertura lingüística se limita a pl, en, de, es y fr; otros idiomas pueden sufrir una fertilidad de tokens elevada.
- El sesgo hacia el polaco (41 % del corpus) puede penalizar la eficiencia en textos predominantemente ingleses frente a tokenizadores anglófonos.
- El decodificador shortest-path con puntuaciones uniformes puede producir segmentaciones distintas a las de un Unigram entrenado, con impacto en la reproducibilidad respecto a otros tokenizadores.
- No se dispone de información sobre el tamaño del vocabulario efectivo tras la etapa Stage-2 ni sobre la distribución de frecuencias de los tokens multi-palabra.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar la procedencia de los corpus de entrenamiento (FineWeb-2, Wikipedia, FineWeb-Edu) para cumplir con sus respectivas condiciones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del componente.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-tokenizer-128k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
