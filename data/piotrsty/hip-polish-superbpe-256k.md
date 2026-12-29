# PiotrSty/HIP-polish-superbpe-256k

## Resumen

HIP-polish-superbpe-256k es un tokenizador byte-level de dos etapas basado en SuperBPE (variante sin pérdidas de Byte Pair Encoding), publicado por el usuario PiotrSty en Hugging Face. No es un modelo de lenguaje sino un componente de tokenización: un vocabulario de 262 089 entradas compuesto por 196 352 tokens BPE de primera etapa más 65 536 tokens multi-palabra y tokens de byte de segunda etapa. Su objetivo es ofrecer una segmentación eficiente y reversible al 100 % para textos en polaco y otros idiomas, manteniendo compatibilidad con código, matemáticas y contenido multilingüe.

El tokenizador está entrenado con una receta v2 cuya composición de datos es 41 % polaco (FineWeb-2 polaco y Wikipedia), 20 % inglés (FineWeb-Edu), 19 % código, 9 % datos de agentes, 3 % cada uno de alemán, español y francés, y 2 % matemáticas. La métrica de fertilitas (tokens por palabra) en conjunto de validación ponderado es de 6,50 en polaco, 6,67 en inglés, 5,20 en código, 5,23 en alemán, 5,51 en español y 5,46 en francés.

Es relevante ahora porque demuestra una receta de tokenización SuperBPE aplicada específicamente a un idioma de recursos medios como el polaco sin sacrificar el rendimiento multilingüe ni la cobertura de código. Sin normalización previa, garantiza un round-trip exacto, algo crítico en pipelines de producción que requieren reconstruir el texto original byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE en dos etapas (Stage-1 BPE + Stage-2 multi-word) |
| Parametros totales | No aplica (tokenizador; 262 089 entradas de vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | pl, en, de, es, fr (con cobertura de código, matemáticas y datos de agentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (librería `tokenizers` / `transformers`) |

## Arquitectura y entrenamiento

Se trata de un tokenizador byte-level SuperBPE, una variante de BPE que aplica dos fases de fusión: una primera etapa BPE clásica que genera 196 352 tokens, y una segunda etapa que añade 65 536 tokens multi-palabra junto con los tokens de byte. El resultado es un vocabulario total de 262 089 entradas. La tokenización es lossless: no aplica normalización y garantiza que `decode(encode(texto)) == texto` en el 100 % de los casos, algo verificable en la model card con la cadena de prueba polaca "Zażółć gęślą jaźń".

La receta de entrenamiento (v2) combina 41 % polaco (FineWeb-2 y Wikipedia en polaco), 20 % inglés (FineWeb-Edu), 19 % código, 9 % datos orientados a agentes, 3 % cada uno de alemán, español y francés, y 2 % matemáticas. Las métricas de fertilitas reportadas en validación ponderada son: 6,50 (pl), 6,67 (en), 5,20 (código), 5,23 (de), 5,51 (es) y 5,46 (fr). No se han publicado detalles sobre el número total de tokens procesados ni sobre hiperparámetros del entrenamiento en la información disponible.

## Capacidades

- Tokenización byte-level sin pérdidas con round-trip exacto del 100 %.
- Segmentación en dos etapas SuperBPE con tokens multi-palabra, útil para reducir el número de tokens en textos polacos y multilingües.
- Cobertura de polaco, inglés, alemán, español y francés.
- Soporte de código (19 % de la mezcla de entrenamiento) y matemáticas (2 %).
- Inclusión de datos de agentes (9 %) con vocabulario orientado a instrucciones y tool calling.
- Sin normalización previa: preserva mayúsculas, diacríticos y caracteres especiales.
- Compatible con la librería `tokenizers` de Hugging Face mediante `Tokenizer.from_file("tokenizer.json")`.
- Etiqueta `endpoints_compatible` para inferencia gestionada en Hugging Face.

## Casos de uso

- Entrenamiento de modelos de lenguaje en polaco: el tokenizador reduce la longitud de secuencia gracias a su fertilitas de 6,50, lo que permite entrenar con ventanas efectivas mayores a igual presupuesto de cómputo.
- Modelos multilingües europeos: cubre pl, en, de, es y fr con fertilitas consistentes (5,23-6,67), adecuado para un modelo que deba servir a varios mercados con un único vocabulario.
- Modelos orientados a agentes: el 9 % de datos de agentes en la receta incorpora vocabulario para instrucciones, nombres de herramientas y formatos estructurados, útil en sistemas de tool calling.
- Modelos de código en pipelines de CI/CD: los tokens específicos de código (fertilitas 5,20) reducen el coste de tokenización de diffs, logs y parches generados automáticamente.
- Preprocesado de corpus jurídicos o administrativos en polaco: al no normalizar, el round-trip exacto garantiza que los documentos reconstruidos mantengan diacríticos y formato legal íntegros.
- Indexación y búsqueda semántica sobre textos multilingües: la segmentación byte-level sin pérdidas permite almacenar tokens y reconstruir el texto original al mostrar resultados.
- Tareas de matemáticas simbólicas: los tokens dedicados a la mezcla de math reducen la fragmentación de expresiones numéricas y notación matemática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas reportadas son las de fertilitas en validación ponderada:

| Idioma / dominio | Fertilitas (tokens por palabra) |
|---|---|
| Polaco (pl) | 6,50 |
| Inglés (en) | 6,67 |
| Código | 5,20 |
| Alemán (de) | 5,23 |
| Español (es) | 5,51 |
| Francés (fr) | 5,46 |

## Requisitos de hardware

- VRAM: no aplica directamente, al ser un tokenizador. El coste en memoria del vocabulario (262 089 entradas) es del orden de decenas de MB en formato `tokenizer.json`.
- GPU: no requiere GPU; la tokenización se ejecuta sobre CPU en microsegundos por cadena con la implementación Rust de `tokenizers`.
- Consumer GPU: irrelevante para el tokenizador; la VRAM relevante vendrá del modelo de lenguaje que lo use.
- Opciones de despliegue: el propio tokenizador con `tokenizers` o `transformers`; como componente de servidores de inferencia (vLLM, TGI) o runtimes locales (llama.cpp, Ollama) cuando se empaqueta con el modelo asociado.
- Latencia y throughput: no se han publicado cifras específicas; con la implementación Rust de `tokenizers` se sitúa típicamente en el rango de microsegundos por frase corta, aunque no hay dato oficial en la información disponible.

## Comparativa con modelos similares

No hay datos suficientes en la información disponible para comparar con otros tokenizadores SuperBPE o BPE multilingües concretos (por ejemplo, los tokenizadores de Llama, Qwen o Mistral) sin introducir valores no documentados.

| Tokenizador | Vocabulario | Enfoque | Idiomas principales | Licencia |
|---|---|---|---|---|
| HIP-polish-superbpe-256k | 262 089 | SuperBPE byte-level en 2 etapas | pl, en, de, es, fr + código/math | Apache 2.0 |
| Alternativas genéricas BPE multilingües | No disponible | BPE de una etapa | No disponible | No disponible |

## Limitaciones y advertencias

- Es un tokenizador, no un modelo generativo: no produce texto ni tiene conocimiento propio; cualquier evaluación de calidad depende del modelo que lo utilice.
- Los tokens multi-palabra de la segunda etapa pueden no ser compatibles con todos los frameworks de inferencia optimizados (por ejemplo, kernels que asumen un vocabulario BPE plano); conviene validarlo con el stack de despliegue antes de usarlo en producción.
- Aunque la receta es multilingüe, el polaco domina con un 41 %, por lo que los idiomas minoritarios (de, es, fr con 3 % cada uno) pueden tener una segmentación menos óptima que en tokenizadores nativos de esos idiomas.
- El proyecto tiene 0 descargas y 1 like en la fecha de la ficha; no hay evidencia pública de uso en producción ni revisiones por terceros.
- La licencia Apache 2.0 permite uso comercial sin restricciones conocidas, pero conviene revisar que los datasets de entrenamiento (FineWeb-2, FineWeb-Edu, Wikipedia) no impongan condiciones adicionales sobre el tokenizador derivado.
- No se han publicado evaluaciones independientes de fertilitas, cobertura o desequilibrios de segmentación por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PiotrSty/HIP-polish-superbpe-256k
- Repositorio de la librería `tokenizers`: https://github.com/huggingface/tokenizers
