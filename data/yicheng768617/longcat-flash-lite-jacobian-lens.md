# yicheng768617/LongCat-Flash-Lite-jacobian-lens

## Resumen

LongCat-Flash-Lite-jacobian-lens es un artefacto de interpretabilidad publicado por el usuario yicheng768617 sobre el modelo meituan-longcat/LongCat-Flash-Lite, un mixture-of-experts de 68.500 millones de parametros desarrollado por Meituan LongCat. No es un modelo generativo en si: es una "lente jacobiana" (Jacobian lens), una herramienta derivada del trabajo de Gurnee et al. (2026) que permite leer representaciones latentes intermedias proyectandolas al espacio de logits del modelo base.

El artefacto se ajusta sobre 100 prompts de WikiText-103 mediante una reimplementacion con streaming por capas del estimador de referencia, de modo que solo un bloque decodificador debe residir en GPU. El resultado es un conjunto de matrices J para los sitios de las capas 0 a 12 y para la salida del embedding de entrada, almacenadas en float16.

Su relevancia es metodologica: documenta de forma transparente un caso en el que la lente jacobiana rinde por debajo de la logit lens (pass@10 de 0,28 frente a 0,36 sobre 534 items), un resultado contrario al observado en Qwen3-1.7B con la lente publicada de Neuronpedia. El repositorio incluye codigo de ajuste y evaluacion, historial de convergencia y evaluacion de calidad, lo que lo convierte en material util para investigadores de interpretabilidad mecanistica mas que para despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente jacobiana (matrices de proyeccion lineal) sobre un transformer MoE subyacente |
| Parametros totales | No disponible para la lente; el modelo base LongCat-Flash-Lite tiene 68.500 millones |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float16 (pesos de la lente); el modelo base no se distribuye aqui |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | .pt (PyTorch, float16) mas config.yaml, JSON de evaluacion y codigo |

## Arquitectura y entrenamiento

El modelo base LongCat-Flash-Lite es un transformer MoE de 68.500 millones de parametros con 14 capas decodificadoras. Cada capa se compone de dos sub-bloques de atencion mas MLP y un MoE de tipo shortcut que lee tras la primera atencion y escribe al final de la capa. Una particularidad relevante es que el embedding de entrada incorpora embeddings hasheados de 2-, 3- y 4-gramas: la representacion de entrada es la media del embedding del token base y 12 proyecciones de lookups de n-gramas.

La lente se ajusta con el estimador de jlens.fitting.jacobian_for_prompt: cotangentes one-hot en cada posicion objetivo valida, gradientes promediados sobre posiciones fuente, max_seq_len=128 y skip_first=16. La implementacion empuja el cotangente capa a capa con almacenamiento en fp32 entre bloques, y se valido contra jlens.fit en un Qwen3 pequeno y en un LongCat aleatorio pequeno construido con el codigo del propio modelo. El coste es de aproximadamente 70 segundos por prompt en una A100-SXM4-80GB. Los datos de ajuste son parrafos de al menos 600 caracteres no titulos, en orden de stream, truncados a 2000 caracteres; los 6 primeros se reservan para evaluacion.

## Capacidades

- Lectura de representaciones latentes: proyecta activaciones de las capas 0 a 12 y de la salida del embedding al espacio de logits del modelo base.
- Sitio de embedding personalizado: J_embed maneja la media del embedding base y 12 lookups de n-gramas proyectados, un sitio que las herramientas estandar no reconocen.
- Evaluacion de conceptos intermedios: permite comprobar si un concepto que el modelo debe retener pero nunca escribe aparece en la distribucion de la lente.
- Ajuste reproducible: incluye codigo de ajuste y evaluacion, historial de convergencia por prompt y por sitio, y evaluacion de calidad.
- Compatibilidad con jlens: jlens.JacobianLens.load lee el fichero e ignora las claves extra.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: analizar que conceptos intermedios representa LongCat-Flash-Lite en capas concretas, usando la lente como sonda sobre activaciones reales.
- Auditoria de modelos MoE: estudiar como se distribuye la informacion en un modelo con 14 capas densas en sub-bloques y un MoE shortcut, un caso poco cubierto por las lentes publicadas.
- Analisis de embeddings de n-gramas: explorar el sitio J_embed para entender como contribuyen los lookups hasheados de 2-, 3- y 4-gramas a la representacion de entrada.
- Reproduccion de experimentos: reutilizar el codigo de ajuste con streaming por capas para generar lentes en GPUs con VRAM limitada, ya que solo un bloque debe estar en GPU.
- Comparacion de metodos de lectura: contrastar lente jacobiana frente a logit lens en un modelo concreto, con el conjunto de evaluacion de seis prompt sets incluido.
- Docencia y formacion: usar el repositorio como ejemplo practico de estimacion de jacobianos y de evaluacion de lentes con pass@k.

## Benchmarks y rendimiento

Evaluacion de lectura latente sobre 534 items (filtro de letras/digitos), pass@1 / pass@10:

| Prompt set | n | J-lens | Logit lens |
|---|---|---|---|
| multihop | 84 | 0,19 / 0,56 | 0,23 / 0,60 |
| multilingual | 107 | 0,21 / 0,48 | 0,29 / 0,52 |
| poetry | 98 | 0,02 / 0,06 | 0,02 / 0,05 |
| order-ops | 55 | 0,03 / 0,29 | 0,15 / 0,45 |
| association | 94 | 0,02 / 0,06 | 0,00 / 0,03 |
| typo | 96 | 0,08 / 0,25 | 0,25 / 0,58 |
| Todos | 534 | 0,10 / 0,28 | 0,16 / 0,36 |

Calibracion con el mismo codigo sobre Qwen3-1.7B y la lente publicada de Neuronpedia (pass@10):

| Prompt set | J-lens | Logit lens |
|---|---|---|
| multihop | 0,36 | 0,45 |
| multilingual | 0,50 | 0,42 |
| poetry | 0,02 | 0,03 |
| order-ops | 0,48 | 0,44 |
| association | 0,02 | 0,00 |
| typo | 0,70 | 0,65 |

Convergencia tras el ultimo prompt (norma mediana por prompt y cambio relativo de la media): el sitio de embedding presenta la mayor norma (28,50) y el mayor cambio relativo (2,9e-02); la capa 12 alcanza 1,8e-03. Los valores por sitio van de 0,89 a 1,13 en norma para las capas 0 a 12.

## Requisitos de hardware

- VRAM para la lente: el repositorio ocupa 0,3 GB; la lente en float16 es ligera.
- VRAM para el modelo base: no disponible en la informacion proporcionada; con 68.500 millones de parametros requiere cuantizacion agresiva o multiples GPUs.
- GPU recomendadas: el ajuste se realizo en NVIDIA A100-SXM4-80GB (Google Colab), con unos 70 segundos por prompt.
- Estrategia de bajo consumo: el ajuste con streaming por capas permite mantener solo un bloque decodificador en GPU.
- Despliegue: se usa PyTorch y transformers==4.57.6 con trust_remote_code=True; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput de inferencia del modelo base: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Parametros base | Capas | Licencia | Pass@10 (todos) |
|---|---|---|---|---|---|
| Este repositorio | LongCat-Flash-Lite | 68.500 M | 14 | MIT | 0,28 (J-lens) |
| Lente de Neuronpedia | Qwen3-1.7B | 1.700 M | No disponible | No disponible | No disponible en el conjunto completo |
| Logit lens (referencia) | LongCat-Flash-Lite | 68.500 M | 14 | No aplica | 0,36 |

No se dispone de otras lentes jacobianas publicas para modelos MoE de este tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior a la logit lens en este modelo: pass@10 de 0,28 frente a 0,36, con diferencias notables en order-ops (0,29 frente a 0,45) y typo (0,25 frente a 0,58).
- El autor senala como causas no verificadas el ruido del promedio con solo 100 prompts y la mayor no linealidad por capa en LongCat (dos sub-bloques y un MoE por capa).
- La lente no es un predictor de siguiente token: suma el efecto de una activacion sobre todas las posiciones posteriores, por lo que lens_quality.json no debe interpretarse como calidad predictiva.
- La evaluacion es una reimplementacion del README del dataset, no el codigo del paper; los intermedios se emparejan solo por formas superficiales de un unico token.
- El sitio de embedding es el mas ruidoso y su significado esta en discusion segun el propio autor.
- Requiere transformers==4.57.6 y trust_remote_code=True; los prompts deben codificarse con token BOS forzado.
- La licencia MIT cubre el artefacto, pero el uso comercial del modelo base LongCat-Flash-Lite depende de su propia licencia, no detallada aqui.
- El repositorio tiene 19 descargas y 0 likes, sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/yicheng768617/LongCat-Flash-Lite-jacobian-lens
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-Flash-Lite
- Paper de la lente jacobiana (Gurnee et al., 2026): https://transformer-circuits.pub/2026/workspace/index.html
- Repositorio de referencia: https://github.com/anthropics/jacobian-lens
- Conjunto de evaluacion: https://github.com/anthropics/jacobian-lens/tree/581d398613e5602a5af361e1c34d3a92ea82ba8e/data/evaluations
