# neuronpedia/inkling-2-mini-saes

## Resumen

Inkling 2 Mini SAEs es un conjunto de tres autoencoders dispersos (SAE) entrenados por Neuronpedia sobre el modelo Thinking Machines Inkling 2 Mini. No es un modelo generativo: es una herramienta de interpretabilidad mecanicista que descompone las activaciones internas del modelo base en 32.768 características interpretables, cada una de las cuales puede examinarse y utilizarse para dirigir (steering) el comportamiento del modelo. El paquete se distribuye con la librería SAELens y ocupa 1,8 GB.

Los tres SAE se entrenaron sobre puntos de lectura distintos: entrada del MLP de las capas desplegadas 24 y 36 (`blocks.24.mlp.hook_in` y `blocks.36.mlp.hook_in`) y salida del bloque 35 (`blocks.35.hook_resid_post`). Se trata de SAE Matryoshka, de modo que los primeros N características funcionan como SAE más pequeños, lo que permite reducir el número de características activas sin reentrenar.

El interés actual reside en que Inkling 2 Mini emplea una arquitectura con capas repetidas en bucle: 24 capas de pesos de las que 12 se ejecutan tres veces, dando lugar a 48 capas "desplegadas" por token. Esto complica la extracción de activaciones, porque un hook estándar sobre una capa en bucle se dispara tres veces por pasada hacia delante, y hay que seleccionar la llamada correcta. Los SAE publicados incluyen código de referencia para resolver ese problema.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso (Matryoshka SAE) sobre el modelo base Thinking Machines Inkling 2 Mini |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE; es un SAE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible; los SAE se cargan en el dispositivo indicado (por ejemplo `cuda`) sin cuantización documentada |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cargables mediante SAELens (`SAE.from_pretrained`); formato de archivo concreto no disponible |
| Caracteristicas por SAE | 32.768 |
| Puntos de lectura | `blocks.24.mlp.hook_in`, `blocks.35.hook_resid_post`, `blocks.36.mlp.hook_in` |
| Libreria | sae-lens (probado con sae-lens 6.57.1 y transformers 5.27.1) |
| Dataset de entrenamiento | monology/pile-uncopyrighted |

## Arquitectura y entrenamiento

Cada SAE es un autoencoder disperso con 32.768 características entrenado sobre las activaciones de un punto concreto del modelo Inkling 2 Mini. Son SAE Matryoshka: la primera característica funciona de forma independiente y las primeras 128, 512, 2.048, 8.192 y 32.768 ofrecen reconstrucciones parciales con varianza explicada creciente. Respecto al modelo base, Inkling 2 Mini tiene 24 capas de pesos con un esquema de bucle: las capas 0-5 se ejecutan una vez, las capas 6-17 se ejecutan tres veces (pasadas primera, segunda y tercera) y las capas 18-23 una vez, Totando 48 capas desplegadas por token. En consecuencia, las capas 24 y 36 de la numeración desplegada corresponden a la misma capa de pesos (la 12) en la segunda y la tercera pasada, y la capa 35 corresponde a la capa de pesos 11 en la tercera pasada.

El conjunto se entrenó sobre el split `monology/pile-uncopyrighted`. La escala se aplicó plegada en los pesos al guardar los SAE, por lo que el usuario debe pasar las activaciones en bruto. El modelo base no tiene token BOS y los SAE se entrenaron sin él, de modo que debe evitarse añadir BOS al tokenizar. Para dirigir el comportamiento, la ficha recomienda usar la capa 35 sumando `strength * sae.W_dec[feature]` a la salida del bloque 35 en la tercera pasada; las pruebas del autor usaron intensidades en torno a 215, cercanas al tamaño típico de las activaciones en esa capa. Los dos SAE de entrada de MLP no dirigieron bien en su punto de lectura.

## Capacidades

- Descomposición de activaciones del modelo base en 32.768 características interpretables.
- Reconstrucción de activaciones (`sae.encode` / `sae.decode`) para análisis de fidelidad.
- Identificación de características activas por token y ranking de las más relevantes (`topk`).
- Steering o dirección del modelo mediante la suma de direcciones del decodificador.
- Matryoshka: uso de subconjuntos de las primeras N características como SAE de menor tamaño (N = 128, 512, 2.048, 8.192 o 32.768).
- Exploración de características en la interfaz web de Neuronpedia para cada uno de los tres puntos de lectura.
- Compatibilidad con el ecosistema SAELens y transformers para extracción de activaciones.
- Soporte de hooks personalizados para capas en bucle, con selección explícita de la pasada (loop pass).
- No realiza generación de texto, razonamiento, código, visión, tool calling ni agentes: esas capacidades pertenecen al modelo base, no a los SAE.

## Casos de uso

- Análisis de comportamiento del modelo base: extraer las activaciones de un prompt concreto y encodearlas con el SAE de la capa 35 para identificar qué características se activan ante un concepto determinado (por ejemplo, términos gastronómicos en el ejemplo de la ficha).
- Auditoría de sesgos y conceptos: usar los SAE para localizar características asociadas a temas sensibles o estereotipos y cuantificar su activación en distintos estímulos.
- Steering controlado de la generación: sumar `strength * sae.W_dec[feature]` a la salida del bloque 35 en la tercera pasada para amplificar o suprimir un concepto durante la inferencia. Es el caso de uso principal recomendado por el autor, con intensidades alrededor de 215.
- Evaluación de fidelidad de la reconstrucción: comparar la pérdida del modelo original con la obtenida al sustituir la activación por la reconstrucción del SAE (por ejemplo, 1,8901 frente a 1,9033 en la capa 35) para validar la calidad del SAE antes de usarlo en estudios.
- Investigación mecanicista en capas en bucle: los SAE permiten estudiar cómo las características persisten o cambian entre la primera, la segunda y la tercera pasada de una misma capa de pesos, un fenómeno inusual en transformers estándar.
- Reducción de coste en estudios a gran escala: aprovechar la propiedad Matryoshka para usar las primeras 512 o 2.048 características (con 41,6 % y 52,2 % de varianza explicada en la capa 35) en lugar de las 32.768, cuando el análisis no requiera máxima fidelidad.
- Catálogo explorable de características: navegar las características de la capa 35 en Neuronpedia (enlace `inkling-2-mini/35-residpost-matryoshka-32k`) para inspeccionar interpretaciones de características concretas sin ejecutar el modelo localmente.
- Integración en pipelines de interpretabilidad: la API de SAELens permite cargar cada SAE con una línea y encadenar la extracción de activaciones con un hook sobre la capa y pasada correctas, lo que facilita automatizar análisis de series de prompts.

## Benchmarks y rendimiento

Los datos siguientes corresponden a la evaluación de los propios SAE (no del modelo base) sobre 131.072 tokens reservados (512 pasajes de 256 tokens del test split de Pile), con `eval_checkpoints.py` y `eval35.py`.

| Metrica | Layer 24 | Layer 35 | Layer 36 |
|---|---|---|---|
| Varianza explicada | 59,1 % | 66,7 % | 61,9 % |
| Caracteristicas activas por token (L0) | 68,3 | 66,4 | 68,5 |
| Perdida, modelo original | 1,8901 | 1,8901 | 1,8901 |
| Perdida con reconstruccion del SAE | 1,8903 | 1,9033 | 1,8918 |
| Perdida con activacion puesta a cero | 1,8940 | 2,0396 | 1,8948 |
| Perdida recuperada frente a poner a cero | 94,8 % | 91,1 % | 64,2 % |
| Perdida recuperada frente a la media | 96,2 % | 94,6 % | 71,6 % |
| Caracteristicas que nunca se activaron en la muestra | 3.614 | 2.359 | 3.660 |
| Caracteristicas muertas al final del entrenamiento | 16 | 4 | 25 |

La ficha advierte de que la métrica de pérdida recuperada significa poco para las capas 24 y 36, porque poner a cero la entrada del MLP solo eleva la pérdida 0,004-0,005 y, por tanto, no hay casi nada que recuperar.

Varianza explicada por las primeras N características (propiedad Matryoshka):

| Primeras N caracteristicas | Layer 24 | Layer 35 | Layer 36 |
|---|---|---|---|
| 128 | 21,2 % | 30,4 % | 23,0 % |
| 512 | 33,0 % | 41,6 % | 35,1 % |
| 2.048 | 44,7 % | 52,2 % | 47,2 % |
| 8.192 | 53,6 % | 60,7 % | 56,3 % |
| 32.768 | 59,1 % | 66,7 % | 61,9 % |

No se han publicado en la información disponible resultados de benchmarks del modelo base Inkling 2 Mini (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- El modelo base Inkling 2 Mini necesita aproximadamente 53 GB de memoria de GPU en bfloat16 para ejecutarse con `transformers` y extraer activaciones.
- El SAE en sí es pequeño (el repositorio completo con los tres ocupa 1,8 GB); puede residir en una GPU pequeña o incluso en CPU si se separa del modelo base.
- GPU recomendadas para el conjunto completo (modelo base + SAE): H100 (80 GB), A100 de 80 GB o una configuración multi-GPU; el modelo base cabe en una memoria de 53 GB, por lo que una tarjeta de 80 GB es el mínimo práctico en una sola GPU.
- No cabe en GPU de consumo (RTX 4090 con 24 GB es insuficiente para el modelo base en bfloat16).
- Despliegue: la carga de los SAE se hace con `SAE.from_pretrained` de SAELens (`device="cuda"`); el modelo base se carga con `AutoModelForImageTextToText` de transformers en bfloat16 y `device_map="cuda"`. La librería probada es sae-lens 6.57.1 con transformers 5.27.1.
- Latencia y throughput estimados: no disponibles. La ficha solo documenta que el modelo base requiere unos 53 GB de VRAM y ensaya la extracción de activaciones con `use_cache=False`.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuronpedia Inkling 2 Mini SAEs | 3 SAE Matryoshka sobre Inkling 2 Mini | 32.768 por SAE, en 3 puntos de lectura | monology/pile-uncopyrighted | Apache 2.0 | Repositorio Hugging Face y explorador en Neuronpedia |
| SAE de otros modelos publicados por Neuronpedia | SAE sobre otros modelos base | no disponible | no disponible | depende del modelo | Neuronpedia |
| SAE de Gemini/Claude u otros laboratorios | SAE propietarios | no disponible | no disponible | no disponible | no disponibles públicamente |

Los comparables directos serían otros conjuntos de SAE de la misma categoría. La información disponible no permite comparar métricas de varianza explicada, L0 o pérdida recuperada con otros SAE, porque no se incluyen cifras de alternativas.

## Limitaciones y advertencias

- El steering en la capa 35 depende de la pasada en bucle correcta: la dirección debe sumarse a la salida del bloque 35 específicamente en la tercera pasada, no en la primera ni en la segunda.
- Los dos SAE de entrada de MLP (capas 24 y 36) no dirigieron bien en su punto de lectura; solo la capa 35 es adecuada para steering según el autor.
- La métrica de pérdida recuperada de las capas 24 y 36 es engañosa: esa entrada tiene poco efecto en la pérdida, por lo que un valor alto no indica gran fidelidad semántica.
- Los SAE se entrenaron sin token BOS; añadir BOS al tokenizar altera las activaciones y puede invalidar los resultados.
- El modelo base tiene capas en bucle (24 capas de pesos, 48 desplegadas), de modo que los hooks estándar de `transformers` se disparan una vez por pasada y hay que seleccionar la llamada correcta con la lógica de `locate` que incluye la ficha.
- La escala de activaciones está plegada en los pesos del SAE; pasar activaciones preescaladas daría resultados incorrectos.
- Número elevado de características muertas o nunca activadas en la muestra (16 a 25 muertas al final del entrenamiento y entre 2.359 y 3.660 que no se activaron en 131.072 tokens), lo que reduce la cobertura efectiva en producción.
- Riesgo de alucinación en la interpretación de características: las etiquetas de características en Neuronpedia son anotaciones automáticas o humanas que pueden ser incorrectas o incompletas.
- La licencia Apache 2.0 cubre los SAE; el uso comercial del modelo base Thinking Machines Inkling 2 Mini depende de su licencia propia, no especificada en la información disponible.
- No se documentan idiomas soportados ni sesgos específicos; el dataset de entrenamiento (Pile sin copyright) puede introducir sesgos del corpus en inglés.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un lanzamiento reciente (creado el 18 de diciembre de 2026) sin validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neuronpedia/inkling-2-mini-saes
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Neuronpedia (capas y características): https://www.neuronpedia.org
- Explorador capa 24: https://www.neuronpedia.org/inkling-2-mini/24-mlpin-matryoshka-32k
- Explorador capa 35: https://www.neuronpedia.org/inkling-2-mini/35-residpost-matryoshka-32k
- Explorador capa 36: https://www.neuronpedia.org/inkling-2-mini/36-mlpin-matryoshka-32k
- Libreria SAELens: https://github.com/decoderesearch/SAELens
- Scripts de evaluacion citados: `training/eval_checkpoints.py` y `training/eval35.py` (en el repositorio del modelo)
- Dataset de entrenamiento: monology/pile-uncopyrighted (referenciado como `region:us` en los tags)
