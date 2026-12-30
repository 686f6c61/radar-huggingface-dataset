# PiotrSty/HIP-polish-superbpe-128k

## Resumen

HIP-polish-superbpe-128k es un tokenizador byte-level de dos etapas basado en SuperBPE, desarrollado por Piotr Styla (usuario PiotrSty) y publicado en Hugging Face. No es un modelo de lenguaje sino el componente de tokenización que convierte texto en identificadores para un transformer: su relevancia radica en que está especialmente optimizado para polaco, con cobertura secundaria de inglés, alemán, español, francés, código, matemáticas y texto de tool calling.

Dispone de un vocabulario de 131 017 entradas: 98 048 correspondientes a BPE de etapa 1 y 32 768 tokens multi-palabra de etapa 2, más los tokens de byte. El entrenamiento no aplica normalización, de modo que la decodificación reconstruye el texto original byte a byte (round-trip del 100 %). La receta v2 emplea un 41 % de polaco (FineWeb-2 `pol_Latn` y Wikipedia en polaco), 20 % inglés (FineWeb-Edu), 19 % código (code-search-net permisivo), 9 % agente/tool-call (JSON sintético), 3 % cada uno de alemán, español y francés (Wikipedia) y 2 % matemáticas (open-web-math).

El tokenizador se distribuye bajo licencia Apache-2.0 con el formato nativo de la librería `tokenizers` y es compatible con los endpoints de Hugging Face. Su principal valor diferencial es la combinación de un vocabulario grande (128k) con la segmentación multi-palabra de SuperBPE, que reduce la fertilidad en polaco (5,84 en heldout ponderado) frente a tokenizadores BPE convencionales de menor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE de dos etapas (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: tokenizador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | pl, en, de, es, fr (con enfasis en polaco) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`); compatible con transformers |

## Arquitectura y entrenamiento

El componente es un tokenizador byte-level SuperBPE de dos etapas: la etapa 1 aplica BPE clásico sobre bytes y produce 98 048 entradas; la etapa 2 añade 32 768 tokens multi-palabra para capturar secuencias frecuentes de varias palabras. El vocabulario total es de 131 017 entradas. Al operar a nivel de byte sin normalización previa, garantiza una reconstrucción exacta del texto de entrada (round-trip del 100 %), incluidos caracteres diacríticos del polaco como `ż`, `ó`, `ć`, `ę`, `ś` y `ń`.

La receta de entrenamiento v2 se compone de: 41 % polaco (FineWeb-2 `pol_Latn` y Wikipedia en polaco), 20 % inglés (FineWeb-Edu), 19 % código (code-search-net permisivo), 9 % JSON sintético de agente/tool-call, 3 % alemán, 3 % español, 3 % francés (Wikipedia) y 2 % matemáticas (open-web-math). Las métricas de fertilidad en heldout, ponderadas según criterio de leaderboard, son: polaco 5,84, inglés 6,10, código 4,79, alemán 4,54, español 4,84 y francés 4,80, es decir, entre 4,5 y 6,1 tokens por palabra según el idioma o dominio.

## Capacidades

- Tokenización byte-level sin pérdida (round-trip del 100 %) con la API de `tokenizers`: `Tokenizer.from_file("tokenizer.json")`, `encode` y `decode`.
- Segmentación multi-palabra mediante SuperBPE de etapa 2, que reduce el número de tokens en texto natural y en secuencias frecuentes.
- Cobertura multilingüe de polaco, inglés, alemán, español y francés, con énfasis en polaco.
- Cobertura específica de código (19 % del corpus) y matemáticas (2 %), con fertilidad medida de 4,79 en código.
- Soporte de texto de tool calling / JSON sintético (9 % del corpus), útil para formatos de función y agentes.
- Compatibilidad con la librería `transformers` y con los endpoints de Hugging Face.
- No incluye capacidades de generación, razonamiento, visión, audio ni tool calling: al ser un tokenizador, estas dependen del modelo que lo utilice.

## Casos de uso

- Entrenamiento de LLM en polaco: su vocabulario de 128k y la segmentación multi-palabra reducen la fertilidad a 5,84 en polaco, lo que disminuye el coste de secuencia y mejora la eficiencia de entrenamiento para modelos polacos o multilingües.
- Ajuste de modelos multilingües europeos: la cobertura de pl, en, de, es y fr con fertilidades entre 4,54 y 6,10 permite un tokenizador único para pipelines de cinco idiomas sin penalizar severamente ninguno.
- Modelos de código: con un 19 % del corpus en code-search-net y fertilidad de 4,79, es adecuado para tokenizar repositorios y completar código en entornos de desarrollo.
- Agentes y function calling: el 9 % de JSON sintético de agente/tool-call hace que las estructuras de llamadas a herramientas se compacten en menos tokens.
- Modelos matemáticos o de razonamiento: el 2 % de open-web-math facilita la tokenización de expresiones y notación matemática.
- Tokenización de Wikipedia y corpus web: la mezcla de FineWeb-2, FineWeb-Edu y Wikipedia permite reutilizar el tokenizador en tareas de clasificación y modelado de lenguaje sobre corpus web.
- Integración en endpoints de Hugging Face: al ser compatible con endpoints, puede desplegarse directamente en servicios de inferencia gestionados sin conversión adicional.

## Benchmarks y rendimiento

El autor publica únicamente métricas de fertilidad en heldout (ponderadas como en leaderboard):

| Dominio | Fertilidad (heldout) |
|---|---|
| Polaco (PL) | 5,84 |
| Inglés (EN) | 6,10 |
| Código | 4,79 |
| Alemán (DE) | 4,54 |
| Español (ES) | 4,84 |
| Francés (FR) | 4,80 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el componente es un tokenizador y no un modelo generativo. Tampoco se ofrece comparación numérica frente a tokenizadores de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el tokenizador. El archivo `tokenizer.json` con 131 017 entradas ocupa del orden de unos pocos megabytes; la memoria requerida por el modelo que lo utilice depende de su tamaño, no del tokenizador.
- GPU recomendadas: no aplica al tokenizador; el modelo asociado determina los requisitos.
- Cabe en GPU consumer: sí, tanto el tokenizador como los archivos asociados caben en cualquier GPU consumer (e incluso en CPU), ya que la carga es trivial.
- Opciones de despliegue: librería `tokenizers` y `transformers` (Python), endpoints de Hugging Face y cualquier runtime que cargue `tokenizer.json` (por ejemplo, vLLM o llama.cpp cuando se integra en un modelo compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Estrategia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIP-polish-superbpe-128k | 131 017 | SuperBPE de 2 etapas | pl, en, de, es, fr | Apache-2.0 | Hugging Face (transforms/tokenizers) |
| Comparativa con tokenizadores de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparación frente a tokenizadores similares (por ejemplo, los empleados por modelos polacos o multilingües abiertos) en la información proporcionada.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto, no razona, no ejecuta tool calling y no tiene ventana de contexto propia.
- La cobertura no polaca es minoritaria (de, es y fr con un 3 % cada uno en el corpus), por lo que la fertilidad en esos idiomas puede ser inferior a la de tokenizadores dedicados.
- La fertilidad en inglés (6,10) es la más alta del conjunto medido, lo que puede penalizar en modelos predominantemente ingleses.
- Al no aplicar normalización, cualquier error de formato o byte inesperado se tokeniza literalmente; es necesario validar el pipeline de entrada.
- No se han publicado benchmarks de tareas ni evaluación de sesgos: el riesgo de sesgo o alucinación no es aplicable directamente al tokenizador, pero sí al modelo que lo utilice.
- La licencia Apache-2.0 exige conservar el archivo `NOTICE` y la atribución en caso de redistribución.
- El repositorio no presenta descargas ni likes en la información disponible; madurez y uso comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-polish-superbpe-128k
- DOI: https://doi.org/10.57967/hf/12882
- Fabryka AI (proyecto Slayer y benchmarks de tokenizadores): https://fabryka.ai/
