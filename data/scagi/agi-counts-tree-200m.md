# ScAGI/agi-counts-tree-200m

## Resumen

AGI Counts + Tree 200M es un checkpoint experimental publicado por ScAGI que no es un transformer en el sentido convencional, sino un modelo de lenguaje basado en conteos (count-based language model) combinado con una estructura de árbol de contextos. El modelo se entrena sobre 350 millones de tokens de FineWeb-Edu usando el tokenizador `o200k_base`, y el checkpoint resultante contiene exactamente 200.000.000 de entradas de conteo retenidas y 388.746.233 identidades de contexto. No emplea pesos neuronales ni atención; la "inferencia" consiste en consultar tablas de conteos empaquetadas en binario.

El repositorio ocupa 7,1 GB y contiene únicamente dos ficheros binarios nativos (`counts.u64_u32` y `contexts.u32x3`), no un checkpoint de Transformers. Para decodificar es necesario el runtime específico de AGI Counts + Tree del autor. La model card advierte explícitamente de que se trata de una copia final de checkpoint, no de una instantánea reanudable de entrenamiento ni de un endpoint de inferencia alojado.

Su relevancia es principalmente de investigación: explora una vía alternativa a los modelos neuronales para modelado de lenguaje, con una relación declarada de 1,75 tokens de entrenamiento por entrada retenida (que el autor señala como ajuste del run, no como óptimo validado a gran escala). No se reclaman resultados de calidad en held-out para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje basado en conteos con estructura de árbol de contextos (no transformer) |
| Parametros totales | No aplica en sentido neuronal; 200.000.000 entradas de conteo retenidas y 388.746.233 identidades de contexto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la estructura de contextos se indexa por ID, sin ventana declarada) |
| Tipos de cuantizacion | No disponible (ficheros binarios nativos empaquetados, no cuantizables al uso) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Binario nativo empaquetado little-endian: `counts.u64_u32` (`<QI`) y `contexts.u32x3` (`<QI`); no es safetensors ni GGUF |
| Tamano del repositorio | 7,1 GB |
| Tokenizador | `o200k_base` |
| Tokens de entrenamiento | 350.000.000 (FineWeb-Edu) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un SSM: es un modelo de lenguaje de conteos que asocia claves compuestas (contexto + acción) a recuentos observados. El fichero `counts.u64_u32` almacena filas empaquetadas `<QI` de 12 bytes cada una (clave de 64 bits y conteo de 32 bits); la clave codifica el ID de contexto en los bits altos (desplazado 18 bits a la derecha) y el ID de acción en los 18 bits bajos. Las filas no están ordenadas. El fichero `contexts.u32x3` contiene firmas de contexto empaquetadas e indexadas por ID de contexto basado en cero.

El entrenamiento se realizó sobre 350 millones de tokens de FineWeb-Edu con el tokenizador `o200k_base`, con enrutamiento en GPU y ajuste de conteos en CPU, y una relación de 1,75 tokens de entrenamiento por entrada retenida. El autor indica que esa proporción es el ajuste del run y no un óptimo validado a gran escala. No se documentan fases de RLHF, DPO ni ajuste por preferencias, ni innovaciones como decodificación especulativa o atención lineal, porque el paradigma es distinto: la generación se resuelve por consulta a las tablas de conteos mediante el runtime correspondiente.

## Capacidades

- Generación de texto: la pipeline declarada es `text-generation`, aunque la generación depende del runtime de AGI Counts + Tree y no de un motor de inferencia estándar.
- Modelado de lenguaje basado en conteos: predice la siguiente acción (token) a partir de la distribución de conteos asociada al contexto.
- Estructura de árbol de contextos: permite resolver contextos mediante identidades indexadas (388.746.233 firmas de contexto).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- No se declaran capacidades de código, matemáticas ni visión.

## Casos de uso

- Investigación en modelado de lenguaje no neuronal: usar el checkpoint como referencia para estudiar hasta qué punto los conteos con estructura de árbol capturan regularidades del lenguaje frente a transformers de tamaño comparable.
- Reproducción de experimentos de escalado: el autor enlaza un estudio de escalado (`merged-scaling-20261213`) que permite contrastar la relación tokens/entradas retenidas en distintos tamaños.
- Análisis de distribuciones de siguiente token: inspeccionar las tablas `counts.u64_u32` para estudiar frecuencias condicionales sobre FineWeb-Edu.
- Benchmarking de runtimes: comparar el rendimiento del runtime de AGI Counts + Tree frente a motores de inferencia neuronales en tareas de generación.
- Estudio de tokenización: analizar el efecto de `o200k_base` sobre la cobertura de contextos y la retención de entradas.
- Docencia y divulgación: ilustrar enfoques alternativos a la arquitectura transformer con un artefacto binario concreto y verificable mediante `sha256sum -c SHA256SUMS`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclaman nuevos resultados de calidad en held-out para este checkpoint.

## Requisitos de hardware

- Almacenamiento: 7,1 GB para el repositorio completo (2,4 GB de conteos y 4,66 GB de contextos).
- VRAM para inferencia: no disponible; el entrenamiento usó enrutamiento en GPU y ajuste de conteos en CPU, pero no se documentan requisitos de inferencia.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No se especifica; el runtime puede requerir carga de tablas en memoria, pero no hay datos de VRAM.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere el runtime específico de AGI Counts + Tree.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (modelos de lenguaje basados en conteos con estructura de árbol) ni alternativas neuronales con las que el autor establezca comparación directa.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no se puede cargar con `from_pretrained` ni con motores de inferencia estándar.
- Requiere el runtime específico de AGI Counts + Tree; sin él, los ficheros binarios no son decodificables.
- Es una copia final de checkpoint, no una instantánea reanudable de entrenamiento.
- La relación de 1,75 tokens por entrada retenida es un ajuste del run, no un óptimo validado a gran escala.
- No se reclaman resultados de calidad en held-out; el rendimiento real no está caracterizado.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas soportados no declarados.
- Riesgo de sesgos y alucinación no evaluado en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- Las filas de conteos no están ordenadas, lo que puede afectar al rendimiento de consultas si el runtime no construye índices.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/agi-counts-tree-200m
- Estudio de escalado: https://zqx.lat/agi-counts-100m/experiments/merged-scaling-20261213/
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
