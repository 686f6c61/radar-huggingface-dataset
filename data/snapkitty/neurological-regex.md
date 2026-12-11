# Snapkitty/neurological-regex

## Resumen

Neurological Regex Engine es un proyecto de software publicado en Hugging Face bajo el identificador `Snapkitty/neurological-regex` por el autor Ahmad Ali Parr (Bel Esprit D'Accord Irrevocable Trust). No se trata de un modelo de lenguaje neuronal con pesos entrenados, sino de un motor de coincidencia de patrones y analisis linguistico implementado en Haskell, con un pipeline determinista que combina tokenizacion WordPiece, embeddings basados en hash, un encoder linguistico basado en reglas y un bloque denominado SALC (Sparse-Activation Linear Core). El autor lo presenta como un reemplazo de Mamba con complejidad lineal, orientado a despliegues air-gapped y auditables.

El problema que afirma resolver es la falta de determinismo y auditabilidad en pipelines de ML: segun la model card, no hay muestreo estocastico ni llamadas a APIs externas. El repositorio incluye modulos para parseo, embeddings, atencion SALC y matching, ademas de un tokenizador y un encoder POS/lema/dependencias. La libreria declarada es `custom` y los tags incluyen `code`, `compilers`, `python` y `sovereign-compute`.

Es relevante unicamente como pieza de software experimental: no hay evidencia de parametros, contexto, dataset de entrenamiento ni benchmarks publicados. La ficha se limita a reflejar lo que la model card declara, marcando como no disponible todo dato tecnico ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline determinista en Haskell: tokenizador WordPiece, embeddings hash-based, encoder linguistico basado en reglas y bloque SALC (depthwise conv + proyeccion low-rank + softmax + mascara top-k + gate) |
| Parametros totales | no disponible (no es un modelo neuronal con pesos entrenados; la model card no declara parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica: no se distribuyen pesos) |
| Idiomas soportados | en (ingles, segun metadatos de Hugging Face) |
| Licencia | snapkitty-tri-license (AGPL-3.0 para uso open source; licencia comercial propietaria disponible) |
| Formato de pesos | no disponible (el proyecto se distribuye como codigo fuente Haskell, no como pesos) |

## Arquitectura y entrenamiento

La arquitectura descrita es un pipeline de procesamiento de texto, no un transformer entrenado. El flujo es: entrada de texto o patron Base64, tokenizacion WordPiece con coincidencia codiciosa y vocabulario fijo auditable, embeddings BERT deterministas basados en hash sin pesos, un encoder linguistico con POS, lema y dependencias por reglas combinado en un embedding de 16 dimensiones, el bloque SALC, un grafo de restricciones con comprobacion de DAG mediante el algoritmo de Kahn y una invariante de resonancia H, y finalmente una salida de coincidencia o estado linguistico.

El bloque SALC se presenta como sustituto de Mamba con complejidad lineal: convolucion depthwise de tamano k, proyeccion low-rank D a r, softmax sobre r dimensiones, expansion r a D, mascara top-k y gate con salida depthwise. Con valores por defecto k=3 y r=4, el coste total es O(T·D·(k+r)). No se documenta ningun proceso de entrenamiento, numero de tokens, composicion de dataset ni fases de RLHF o DPO, lo que es coherente con un sistema basado en reglas y embeddings hash sin pesos aprendidos. La model card vincula la invariante de resonancia con el llamado Sovereign Entropy Theorem, publicado en otro repositorio del autor.

## Capacidades

- Coincidencia de patrones de texto contra entradas, incluyendo patrones codificados en Base64 (ejemplo de CLI: `cabal run neuro-regex-cli -- aGVsbG8= hello` devuelve MATCH).
- Tokenizacion WordPiece con vocabulario fijo y auditable.
- Analisis linguistico basado en reglas: etiquetado POS, lematizacion y dependencias sintacticas.
- Combinacion de rasgos linguisticos en un embedding de 16 dimensiones.
- Comprobacion de restricciones mediante grafo aciclico dirigido (DAG) con el algoritmo de Kahn.
- Ejecucion determinista sin muestreo estocastico ni APIs externas, apta para entornos air-gapped.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Validacion determinista de patrones en pipelines de datos: el motor puede comprobar coincidencias de texto o patrones Base64 con resultado reproducible, lo que encaja en entornos donde se exige auditabilidad y ausencia de aleatoriedad.
- Procesamiento en entornos air-gapped: al no depender de APIs externas ni de pesos descargados, puede desplegarse en redes aisladas para tareas de clasificacion y matching de texto.
- Preprocesamiento linguistico en ingles: el modulo `LinguisticEncoder` ofrece POS, lema y dependencias por reglas, util como paso previo en pipelines de NLP que necesiten rasgos sintacticos basicos sin modelos pesados.
- Filtrado y enrutamiento de texto en sistemas de compiladores o herramientas de desarrollo: los tags `compilers` y `code` sugieren uso en herramientas que clasifican o validan fragmentos de codigo y patrones.
- Prototipado de atencion de complejidad lineal: el bloque SALC, con coste O(T·D·(k+r)), puede servir como referencia de implementacion en Haskell para experimentos con alternativas a Mamba.
- Auditoria y docencia: al ser codigo fuente con vocabulario fijo y reglas explicitas, es adecuado para estudiar pipelines de NLP deterministas y verificar invariantes (DAG, resonancia H) paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al no distribuirse pesos de modelo, no hay requisito de VRAM por cuantizacion.
- GPU recomendadas: no disponible; el proyecto se compila con Cabal y se ejecuta como binario Haskell, sin dependencia declarada de GPU.
- Compatibilidad con GPU de consumo: no aplica segun la informacion disponible.
- Opciones de despliegue: compilacion con `cabal update` y `cabal build`; CLI mediante `cabal run neuro-regex-cli`; tests con `cabal test`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo declara complejidad asintotica lineal O(T·D·(k+r)) para el bloque SALC, sin mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snapkitty/neurological-regex | Motor de matching y analisis linguistico en Haskell, determinista | no disponible | no disponible | snapkitty-tri-license (AGPL-3.0 / comercial) | Hugging Face y GitHub |
| Mamba (referencia citada por el autor como reemplazable) | Modelo de espacio de estados | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |
| BERT (referencia citada para embeddings) | Transformer encoder | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento ni de parametros de los modelos citados en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no genera texto, codigo, matematicas ni respuestas conversacionales; sus capacidades se limitan a matching y analisis linguistico por reglas.
- Ausencia total de datos de entrenamiento, parametros, contexto y benchmarks: no es posible evaluar su calidad frente a alternativas.
- Solo declara soporte de ingles (`en`); no hay evidencia de capacidades multilingues.
- Los embeddings son hash-based y sin pesos, y el encoder linguistico es basado en reglas: la cobertura linguistica y la precision en casos ambiguos no estan documentadas.
- Riesgo de sobreajuste a la narrativa del autor: la model card incluye afirmaciones no verificadas (teorema de entropia propio, patente pendiente, invariante de resonancia) sin evidencia publica.
- La licencia es AGPL-3.0 para uso open source, con obligaciones de compartir codigo y de red; el uso comercial propietario requiere una licencia separada de Snapkitty Collective LLC, contactando con A.parr@belespritdaccord.uk.
- El identificador de Hugging Face declara `license:other` con nombre `snapkitty-tri-license`, mientras que los badges de la model card muestran BSL-1.1: existe una inconsistencia en la declaracion de licencia que conviene aclarar antes de cualquier uso en produccion.
- Cero descargas y cero likes en Hugging Face: no hay validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-09-01) es posterior a la fecha actual, lo que sugiere metadatos anomalos o de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/neurological-regex
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/neurological-regex
- Licencia: https://huggingface.co/Snapkitty/neurological-regex/blob/main/LICENSE
- Teorema de entropia del autor: https://github.com/SNAPKITTYWEST/sovereign-entropy-theorem
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
