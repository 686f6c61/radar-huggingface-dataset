# YichengXia/LongCat-Flash-Lite-jacobian-lens

## Resumen

LongCat-Flash-Lite-jacobian-lens es un artefacto de interpretabilidad, no un modelo generativo. Se trata de una "lente jacobiana" (Jacobian lens) ajustada sobre el modelo meituan-longcat/LongCat-Flash-Lite, un transformer de mezcla de expertos (MoE) de 68.500 millones de parametros y 14 capas. La lente es un conjunto de matrices que permiten proyectar las activaciones internas de cada capa al espacio de logits del modelo, de modo que un investigador puede leer que conceptos "contiene" el modelo en un punto intermedio de su computo antes de que los emita como tokens.

El trabajo lo publica el usuario YichengXia y sigue la metodologia del articulo de Gurnee et al. (2026) sobre lentes jacobianas, con una reimplementacion del estimador de referencia que procesa las capas de una en una para que solo un bloque decodificador deba residir en la GPU. Se ajusto sobre 100 prompts de WikiText-103 con 13 sitios de lectura (salida de cada capa mas la salida del embedding de entrada).

Su relevancia es doble. Por un lado, es una de las primeras lentes jacobianas publicas para un MoE grande con embeddings de n-gramas hasheados (2, 3 y 4-gramas), una arquitectura poco cubierta por las herramientas de interpretabilidad existentes. Por otro, el propio autor documenta que la lente rinde por debajo del logit lens en su evaluacion: pass@10 de 0,28 frente a 0,36 sobre 534 items, lo que convierte al artefacto en un caso de estudio honesto sobre cuando la lente jacobiana no aporta ventaja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente jacobiana (artefacto de interpretabilidad) sobre un transformer MoE; el modelo base tiene 14 capas, cada una con dos sub-bloques atencion+MLP y un MoE de atajo |
| Parametros totales | 68.500 millones (modelo base LongCat-Flash-Lite); la lente en si ocupa 0,3 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el modelo base en la informacion proporcionada; el ajuste de la lente usa max_seq_len=128 |
| Tipos de cuantizacion | no disponible; la lente se distribuye en float16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), float16, cargado con torch.load(weights_only=True) |

## Arquitectura y entrenamiento

La lente se compone de 13 matrices de proyeccion: lens["J"][i] para i de 0 a 12, correspondientes a la salida de cada capa decodificadora, mas lens["J_embed"] para la salida del embedding de entrada. Cada matriz mapea la activacion de su sitio a la salida de la ultima capa (la 13), antes de la normalizacion final. El embedding de LongCat combina la media del embedding de token base con 12 proyecciones de busquedas de n-gramas, un sitio que las herramientas estandar no reconocen y que obliga a usar jlens.JacobianLens.load para ignorar las claves extra.

El ajuste usa el mismo estimador que jlens.fitting.jacobian_for_prompt: cotangentes one-hot en cada posicion objetivo valida y gradientes promediados sobre las posiciones fuente, con max_seq_len=128 y skip_first=16. Los datos son parrafos de al menos 600 caracteres que no sean encabezados, en orden de stream, truncados a 2000 caracteres; los 6 primeros se reservan para evaluacion y los siguientes n_prompts se usan para el ajuste (100 en total). La implementacion empuja el cotangente capa a capa con almacenamiento en fp32 entre bloques, y se valido contra jlens.fit con un Qwen3 diminuto y un LongCat aleatorio diminuto construido con el codigo del propio modelo. El coste es de unos 70 segundos por prompt en una NVIDIA A100-SXM4-80GB.

## Capacidades

- Lectura latente de conceptos intermedios: permite consultar que conceptos mantiene el modelo en cada capa antes de emitirlos, mediante la proyeccion de activaciones al espacio de logits.
- Cobertura de 13 sitios de lectura mas el sitio de embedding, incluido el embedding con n-gramas hasheados.
- Compatibilidad con el ecosistema jlens: el archivo se carga con jlens.JacobianLens.load.
- Evaluacion de calidad incluida: latent_eval.json, lens_quality.json y fit_history.json con normas jacobianas por prompt y convergencia.
- Codigo de ajuste y evaluacion incluido en code/.
- No genera texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso: es un artefacto de analisis, no un modelo de inferencia.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: aplicar la lente a las activaciones de LongCat-Flash-Lite para estudiar en que capa emerge un concepto concreto antes de ser verbalizado, usando los sitios 0 a 12 y el sitio de embedding.
- Auditoria de modelos MoE: analizar si el enrutamiento por expertos concentra informacion semantica en capas especificas, comparando las normas jacobianas por sitio registradas en fit_history.json.
- Estudio de embeddings de n-gramas: el sitio J_embed permite investigar como contribuyen las busquedas de 2, 3 y 4-gramas hasheadas a la representacion de entrada, un aspecto no cubierto por lentes estandar.
- Reproduccion de resultados: el codigo incluido y los ficheros de evaluacion permiten replicar el pass@k por conjunto de prompts y verificar la comparacion con el logit lens.
- Docencia y formacion: como ejemplo practico de ajuste de una lente jacobiana sobre un modelo de 68.500 millones de parametros con recursos limitados, gracias al procesamiento por capas que solo requiere un bloque en GPU.
- Desarrollo de herramientas: servir de referencia para adaptar jlens a arquitecturas con embeddings no estandar, ya que documenta el manejo de claves adicionales en el archivo de lente.

## Benchmarks y rendimiento

Evaluacion de lectura latente sobre 534 items (filtro de letras/digitos), pass@1 / pass@10:

| Conjunto de prompts | n | J-lens | logit lens | J-lens sin filtro | logit sin filtro |
|---|---|---|---|---|---|
| multihop | 84 | 0,19 / 0,56 | 0,23 / 0,60 | 0,19 / 0,54 | 0,23 / 0,60 |
| multilingual | 107 | 0,21 / 0,48 | 0,29 / 0,52 | 0,16 / 0,39 | 0,23 / 0,48 |
| poetry | 98 | 0,02 / 0,06 | 0,02 / 0,05 | 0,02 / 0,06 | 0,02 / 0,05 |
| order-ops | 55 | 0,03 / 0,29 | 0,15 / 0,45 | 0,05 / 0,35 | 0,11 / 0,40 |
| association | 94 | 0,02 / 0,06 | 0,00 / 0,03 | 0,01 / 0,03 | 0,00 / 0,03 |
| typo | 96 | 0,08 / 0,25 | 0,25 / 0,58 | 0,07 / 0,21 | 0,24 / 0,58 |
| todos | 534 | 0,10 / 0,28 | 0,16 / 0,36 | 0,09 / 0,25 | 0,14 / 0,35 |

Calibracion con el mismo codigo sobre Qwen3-1.7B y la lente publicada de Neuronpedia (466 prompts, filtro de letras/digitos), pass@10:

| Conjunto de prompts | J-lens | logit lens |
|---|---|---|
| multihop | 0,36 | 0,45 |
| multilingual | 0,50 | 0,42 |
| poetry | 0,02 | 0,03 |
| order-ops | 0,48 | 0,44 |
| association | 0,02 | 0,00 |
| typo | 0,70 | 0,65 |

Convergencia tras el ultimo prompt, mediana de la norma jacobiana por prompt dividida por la raiz de la dimension y cambio relativo de la media en el ultimo prompt: embedding 28,50 y 2,9e-02; capa 0 2,88 y 2,0e-02; capa 6 0,98 y 9,1e-03; capa 12 1,13 y 1,8e-03. Las lentes publicas detienen el ajuste en 2e-3.

## Requisitos de hardware

- La lente en si ocupa 0,3 GB en float16 y cabe en cualquier GPU consumer.
- Para usarla hay que cargar el modelo base LongCat-Flash-Lite (68.500 millones de parametros), lo que domina los requisitos de VRAM; no se especifica en la informacion disponible la VRAM exacta necesaria.
- El ajuste se realizo en una NVIDIA A100-SXM4-80GB (Google Colab) a unos 70 segundos por prompt, gracias al procesamiento por capas que mantiene un solo bloque decodificador en GPU con almacenamiento fp32 entre bloques.
- El modelo base requiere transformers==4.57.6 y trust_remote_code=True.
- Despliegue: carga directa con PyTorch y jlens; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput de inferencia del modelo base: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Parametros del base | Capas cubiertas | Licencia | Pass@10 (lectura latente) |
|---|---|---|---|---|---|
| LongCat-Flash-Lite-jacobian-lens | LongCat-Flash-Lite (MoE) | 68.500 millones | 13 + embedding | MIT | 0,28 |
| Lente publicada de Neuronpedia | Qwen3-1.7B | 1.700 millones | no disponible | no disponible | 0,36 en multihop, 0,50 en multilingual, 0,70 en typo |
| Logit lens (referencia) | LongCat-Flash-Lite | 68.500 millones | todas | no aplica | 0,36 |

La lente de este repositorio es la unica de la comparativa ajustada sobre un MoE de 68.500 millones de parametros con embeddings de n-gramas; la de Neuronpedia sirve como calibracion metodologica sobre un modelo denso mucho menor.

## Limitaciones y advertencias

- Rendimiento inferior al logit lens en el modelo objetivo: pass@10 de 0,28 frente a 0,36 en el agregado de 534 items, y peor en cinco de los seis conjuntos de prompts.
- El autor reconoce dos causas sin resolver: la media sobre 100 prompts puede seguir siendo ruidosa, y LongCat tiene solo 14 capas pero cada una abarca dos sub-bloques y un MoE, por lo que cada mapa promedia mas no linealidad.
- La utilidad del mapa del sitio de embedding esta en duda: sus jacobianos por prompt son los mas ruidosos de todos los sitios.
- No es un predictor de siguiente token: la lente jacobiana suma el efecto de una activacion sobre todas las posiciones posteriores, por lo que lens_quality.json solo se incluye por completitud.
- La evaluacion es una reimplementacion a partir del README del dataset, no el codigo oficial del articulo, y los intermedios se emparejan solo por sus formas superficiales de un unico token.
- El ajuste usa solo 100 prompts de WikiText-103 con secuencias de 128 tokens, una cobertura limitada de dominios e idiomas.
- La convergencia queda por encima del umbral de 2e-3 que usan las lentes publicas en varios sitios (embedding 2,9e-02, capa 0 2,0e-02).
- Dependencia estricta de transformers==4.57.6 y trust_remote_code=True; los prompts deben codificarse con token BOS forzado, que el tokenizer no anade por si mismo.
- Licencia MIT, sin restricciones conocidas para uso comercial del artefacto; el modelo base puede tener condiciones propias no detalladas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YichengXia/LongCat-Flash-Lite-jacobian-lens
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-Flash-Lite
- Articulo de referencia sobre lentes jacobianas: https://transformer-circuits.pub/2026/workspace/index.html
- Implementacion de referencia: https://github.com/anthropics/jacobian-lens
- Conjuntos de evaluacion: https://github.com/anthropics/jacobian-lens/tree/581d398613e5602a5af361e1c34d3a92ea82ba8e/data/evaluations
