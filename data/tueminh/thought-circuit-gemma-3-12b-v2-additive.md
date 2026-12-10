# tueminh/thought-circuit-gemma-3-12b-v2-additive

## Resumen

Thought-circuit-gemma-3-12b-v2-additive es un artefacto de investigación en interpretabilidad mecánica construido sobre Google Gemma-3-12B-it. No es un modelo de propósito general: es un autoencoder en lenguaje natural (NLA) aumentado con un reconstructor aditivo que descompone las activaciones del modelo base en afirmaciones en inglés ("claims") con vectores asociados en el espacio de activación, de forma que cada claim puede sumarse o restarse de manera atribuible, análoga a una característica de un SAE. Lo desarrolla el usuario tueminh y se publica como handoff note fechada el 10 de diciembre de 2026.

El sistema cubre las capas 24 a 32 de Gemma-3-12B-it (48 bloques transformer, anchura residual 3840). El verbalizador (AV) lee 9 vectores de activación inyectados y escribe entre 1 y 4 claims; el reconstructor aditivo (AR) convierte cada claim en un vector por capa y los suma para reconstruir la activación original. Ambos componentes se entrenaron con SFT sobre explicaciones de profesor generadas por gpt-oss-120b y después con 275 pasos de RL (GRPO).

La relevancia es metodológica: el autor reporta que el RL elevó la reconstrucción de ida y vuelta en posiciones held-out de 0,264 a 0,472 FVE, que la estimación lineal del efecto de un claim correlaciona 0,96-0,97 con la eliminación real, y que la atribución sigue siendo débil frente a la computación propia de Gemma. El repositorio pesa 81,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder en lenguaje natural (AV + AR aditivo) sobre Gemma-3-12B-it; el modelo base es un transformer denso de 48 bloques con anchura residual 3840 |
| Parametros totales | no disponible (el repositorio incluye pesos del NLA y del modelo base; el tamaño del repo es de 81,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el NLA; el modelo base Gemma-3-12B-it soporta contexto largo, pero la ficha no cuantifica la ventana usada en el NLA |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | no disponible (los claims se generan en inglés y el corpus de entrenamiento son documentos web en inglés de Ultra-FineWeb) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El NLA se compone de dos modelos de lenguaje. El verbalizador (AV) recibe 9 vectores de activación correspondientes a las capas 24-32 en una posición de token y produce entre 1 y 4 claims separados por párrafos. El reconstructor (AR) procesa cada claim de forma independiente y emite un vector por capa, u_{j,l}; la reconstrucción es una suma con normalización por capa: R_l = μ_l + σ_l(B_l + Σ_j u_{j,l}), donde μ_l es la media por capa, σ_l la escala RMS por coordenada y B_l un sesgo aprendido. El residuo ε_l concentra lo que los claims no explican, y el autor exige reportar la "error share" (fracción del efecto que pasa por ε) junto a cada resultado.

El entrenamiento usa 50.000 documentos web en inglés de openbmb/Ultra-FineWeb, con 10 posiciones por documento a partir del token 50. Los splits se separan por documento: 99.004 filas para SFT del AV, 99.001 para SFT del AR, 128.000 prompts de RL (19.995 documentos) y 300 posiciones de test. Las explicaciones profesor las generó gpt-oss-120b con esfuerzo de razonamiento alto y una instrucción que exige claims autocontenidos de unas 25 palabras, uno de ellos sobre el tema o entidad del pasaje y otro sobre el token final; se conservaron 198.994 de 200.926 respuestas. Tras el SFT se aplicaron 275 pasos de GRPO. La innovación principal es la reconstrucción aditiva: al dar a cada claim su propio vector, "eliminar un claim" equivale a restar u_j, lo que permite medir atribución por ablación.

## Capacidades

- Verbalización de activaciones: traduce los vectores de las capas 24-32 de Gemma-3-12B-it a descripciones en inglés de 1 a 4 claims.
- Reconstrucción aditiva: regenera las activaciones de las 9 capas a partir de los claims, con una FVE de 0,472 en posiciones held-out tras el RL.
- Atribución por ablación: restar el vector de un claim hace que el AV deje de escribirlo y permite estimar su efecto; la estimación lineal correlaciona 0,96-0,97 con la eliminación real.
- Análisis de circuitos: permite construir grafos donde los nodos son claims en una posición y las aristas miden el cambio de un nodo posterior al eliminar un claim anterior.
- No es un modelo de chat, código, matemáticas, visión ni tool calling; hereda del modelo base las capacidades de generación, pero el artefacto publicado está orientado a análisis de representaciones.
- No se documentan capacidades multilingües ni modo de razonamiento explícito más allá de las etiquetas think del modelo base.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el NLA para obtener descripciones legibles de lo que Gemma-3-12B-it representa en las capas 24-32 y comparar los claims con hipótesis sobre features.
- Análisis de circuitos por ablación: restar el vector u_j de un claim concreto y medir el cambio en la predicción del siguiente token para estimar la contribución causal de esa representación.
- Auditoría de sesgos representacionales: verbalizar activaciones en dominios sensibles y revisar qué claims aparecen sistemáticamente, con la cautela de que la atribución reportada es débil.
- Docencia y divulgación: ilustrar cómo un autoencoder en lenguaje natural descompone activaciones en afirmaciones y cómo se valida la reconstrucción con FVE.
- Reproducción de experimentos: el repositorio incluye pesos y resultados crudos para replicar las métricas de reconstrucción y de eliminación de claims descritas en la nota.
- Desarrollo de métodos NLA: servir de base para probar variantes del reconstructor (no aditivo, con atención cruzada) o para estudiar el problema de claims duplicados que el autor documenta.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| FVE de reconstrucción ida y vuelta en posiciones held-out, antes de RL | 0,264 |
| FVE de reconstrucción ida y vuelta en posiciones held-out, tras RL (275 pasos GRPO) | 0,472 |
| Correlación entre estimación lineal del efecto de un claim y eliminación real | 0,96-0,97 |
| Proporción de explicaciones con dos o más claims sobre el token final tras RL | 100 % |
| Proporción de explicaciones con un par de claims casi duplicados tras RL | 88 % |
| Fracción del efecto de un token anterior que pasa por el error de reconstrucción (logit del siguiente token) | 73-81 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 81,2 GB e incluye pesos en safetensors, por lo que la inferencia en precisión completa requiere más de 80 GB de VRAM.
- GPU recomendadas: A100 80 GB o H100 80 GB para cargar el conjunto completo; no se documenta despliegue en GPUs de consumo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin cuantización, y no se publican variantes cuantizadas.
- Opciones de despliegue: transformers es la librería declarada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thought-circuit-gemma-3-12b-v2-additive | no disponible (base 12B) | no disponible | NLA aditivo multicapa (24-32) sobre Gemma-3-12B-it | gemma | Hugging Face, 0 descargas |
| kitft/natural_language_autoencoders (Gemma-3-12B, capa 32) | base 12B | no disponible | NLA de una sola capa | gemma | Hugging Face |
| SAEs sobre Gemma-3-12B (familia Gemma Scope) | base 12B | no aplica | Diccionarios dispersos por capa | gemma | Hugging Face |

La comparación con SAEs es la más directa en cuanto a objetivo (descomponer activaciones en features atribuibles); la diferencia es que aquí los nodos son afirmaciones en lenguaje natural en lugar de direcciones latentes. No se dispone de métricas comparables de FVE entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Atribución débil: para la computación propia de Gemma, eliminar el vector de un claim no supera a eliminar un vector aleatorio del mismo tamaño; entre el 73 % y el 81 % del efecto de un token anterior pasa por el error de reconstrucción.
- El parche sobrescribe capas: la eliminación reemplaza las salidas de las 9 capas en un token, de modo que los cambios en capas bajas no llegan a las altas y la predicción del siguiente token solo ve la parte de la capa 32.
- Claims repetidos: tras el RL, el 100 % de las explicaciones contienen dos o más claims sobre el token final y el 88 % un par casi duplicado, lo que infla parte de la ganancia de reconstrucción.
- Corpus y idioma: el entrenamiento usa solo documentos web en inglés de Ultra-FineWeb; no se documenta comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en los claims: el AV es un modelo de lenguaje y puede generar afirmaciones plausibles no fieles a la activación; la validación debe hacerse por ablación, no por lectura.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los Gemma Terms of Use, con obligaciones de atribución y restricciones de uso aceptable.
- Artefacto de investigación: sin descargas ni likes, sin pipeline declarado y con una model card en forma de nota de traspaso; no está pensado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tueminh/thought-circuit-gemma-3-12b-v2-additive
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Repositorio de referencia del NLA: https://github.com/kitft/natural_language_autoencoders
- Paper citado sobre NLA (Bazzani & Mossing 2026): arXiv 2611.19507
- Dataset de texto: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Código del proyecto: rama `thought-circuit` (no se proporciona URL directa en la información disponible)
