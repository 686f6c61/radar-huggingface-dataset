# tysirai/Qwen2.5-VL-7B-Age

## Resumen

tysirai/Qwen2.5-VL-7B-Age es un modelo alojado (hosted) publicado por TysirAI que adapta el modelo vision-lenguaje Qwen2.5-VL-7B-Instruct de Alibaba para la tarea de estimacion de edad facial en imagenes reales (face/age/real). No se trata de un reentrenamiento: el autor declara explicitamente que los pesos se cargan directamente del repositorio original de Qwen (commit cc594898137f) y no se copian en este repositorio. Lo que aporta esta publicacion es una envoltura reproducible con interfaz tipada, un prompt fijo (age_integer_v1) y una evaluacion estandarizada sobre varios conjuntos de datos publicos de edad facial.

El modelo resuelve un problema concreto: convertir un recorte facial alineado en una estimacion de edad en anos mediante generacion de texto. La salida es un entero extraido de la respuesta del VLM, con decodificacion greedy, bfloat16 y un maximo de 8 tokens nuevos. Adicionalmente devuelve una senal booleana text:clean que indica si la respuesta del modelo es limpia (es decir, si contiene un numero parseable). Esta aproximacion zero-shot evita entrenamiento adicional y aprovecha las capacidades de percepcion visual del Qwen2.5-VL de 7 mil millones de parametros.

Su relevancia actual es doble: por un lado, demuestra que un VLM generico de 7B puede obtener errores medios absolutos en torno a 4-5 anos en benchmarks de edad facial sin ajuste fino; por otro, ofrece una linea base reproducible y con licencia Apache-2.0 para comparar futuros modelos especializados. El repositorio, sin embargo, es de muy reciente creacion y con muy poca traccion (68 descargas, 0 likes), y la model card esta incompleta en varios apartados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (Qwen2.5-VL-7B-Instruct, ViT + LLM decoder) |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-VL-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible; la model card indica uso en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (los pesos se cargan del repo Qwen/Qwen2.5-VL-7B-Instruct, no se copian) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-VL-7B-Instruct, descrita en el informe tecnico de Bai et al. (arXiv:2502.13923, 2025): un transformer multimodal que combina un codificador visual con un decodificador de lenguaje de 7B parametros. Esta publicacion no modifica ni reentrena esos pesos; se limita a cargarlos desde el commit cc594898137f del repositorio oficial de Qwen y a aplicarlos en modo zero-shot a la estimacion de edad.

El "entrenamiento" declarado por el autor es inexistente en el sentido clasico: no hay ajuste fino, ni RLHF, ni DPO especifico para esta tarea. La unica capa de ingenieria anadida es el protocolo de inferencia: prompt age_integer_v1, decodificacion greedy, bfloat16, maximo de 8 tokens nuevos y extraccion del primer entero de la respuesta. Los datos de entrenamiento del modelo base figuran como undisclosed. La entrada esperada es el recorte facial alineado segun el prefijo del protocolo, lo que hace que el rendimiento dependa fuertemente del preprocesado de la cara.

## Capacidades

- Estimacion de edad facial en anos a partir de un recorte de cara alineado, devolviendo un entero.
- Salida auxiliar text:clean (booleano) que indica si la respuesta generada es parseable como numero.
- Percepcion visual general heredada de Qwen2.5-VL-7B-Instruct (descripcion de imagenes, lectura de texto en imagen, comprension de escenas).
- Generacion de texto y razonamiento multimodal heredados del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no documentado especificamente en esta publicacion).
- Capacidades multilingues del modelo base (no documentadas en esta publicacion).
- No se documenta modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Verificacion de edad en onboarding digital: el modelo puede estimar la edad a partir de una selfie o documento para activar flujos de verificacion de mayoria de edad, usando la salida booleana text:clean para descartar respuestas no parseables antes de decidir.
- Moderacion de contenido con restriccion de edad: integrado en un pipeline de subida de imagenes, permite etiquetar contenido con estimacion de edad y derivar a revision humana cuando el MAE esperado (en torno a 5 anos) cae cerca de un umbral legal.
- Analitica demografica agregada: procesar lotes de imagenes de camaras o kioscos para estimar la distribucion de edades de una audiencia, asumiendo el error medio de 4-5 anos documentado en los benchmarks.
- Investigacion academica en estimacion de edad: sirve como linea base zero-shot reproducible (prompt y decodificacion fijos) para comparar contra modelos especializados como DEX o redes de regresion dedicadas.
- Control de acceso por franjas de edad: en entornos con requisitos de edad (por ejemplo, venta de productos restringidos), usar la estimacion como senal secundaria combinada con otros metodos, nunca como unico criterio.
- Construccion de datasets etiquetados: preetiquetar grandes volumenes de caras con edad estimada y filtrar por text:clean para reducir el coste de anotacion manual, con revision posterior de los casos limite.
- Pruebas de robustez de VLMs: evaluar como un modelo generico de 7B se comporta en una tarea de regresion numerica discreta, midiendo la tasa de respuestas no parseables y el MAE por franja de edad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, verified: false). La metrica cs@5 corresponde a la precision acumulada a 5 anos y mae al error medio absoluto en anos.

| Dataset | Split | MAE (anos) | cs@5 (%) |
|---|---|---|---|
| FG-NET | all | 4,58 | 71,84 |
| UTKFace | folder8+folder9 | 5,49 | 62,31 |
| UTKFace | folder0+folder1 | 5,48 | 63,70 |
| UTKFace | folder2+folder3 | 5,57 | 62,80 |
| UTKFace | folder3+folder4 | 5,57 | 62,31 |
| UTKFace | folder4+folder5 | 5,54 | 61,83 |
| CACD | test | 5,69 | 56,84 |
| APPA-REAL | test | 4,33 | 71,62 (epsilon_error 0,33) |
| Media del board | 2026.1 | 5,27 | 63,76 |

Los resultados proceden del board TysirAI age board 2026.1 (ejecuciones 68ab84a33fd7f7f2, 62c0230d12a7b54c, da8c2e02c298f899 y df785ec6cd168878). No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda 24 GB o mas para lotes pequenos.
- Cuantizacion: la model card solo documenta bfloat16; no se ofrecen variantes GGUF ni cuantizadas en esta publicacion.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16 con lotes pequenos.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion de 8 bits (no documentada por el autor), podria intentarse en GPUs de 16 GB; en 12 GB no es viable en bf16.
- Opciones de despliegue: al cargarse desde el repositorio de Qwen, es compatible con los runners habituales del modelo base (vLLM, TGI, transformers). El acceso via el SDK tysirai (tysirai.load) es la via documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan caracteristicas estructurales conocidas.

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen2.5-VL-7B-Age | 7B | VLM zero-shot con prompt fijo | no disponible | Apache-2.0 | Hugging Face (hosted) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | VLM generico | no disponible | Apache-2.0 | Hugging Face |
| Modelos especializados en edad facial (p. ej. DEX) | no disponible | Regresion/clasificacion dedicada | no aplica | variable | variable |

## Limitaciones y advertencias

- Resultados no verificados: las metricas del model-index figuran con verified: false y proceden del propio autor; deben tratarse como indicativas.
- Sin reentrenamiento: al ser uso zero-shot del modelo base, el rendimiento depende criticamente del preprocesado (recorte facial alineado) y del prompt age_integer_v1; cambios en cualquiera de los dos pueden degradar el MAE.
- Riesgo de respuestas no parseables: el modelo cuenta como fallo las respuestas sin numero, lo que introduce una tasa de error adicional no reflejada en el MAE.
- Error de varios anos: un MAE en torno a 5 anos impide usar el modelo como unico criterio en decisiones legales o de acceso; debe combinarse con otros metodos.
- Sesgos demograficos: no se documenta evaluacion por genero, etnia o franja de edad; los conjuntos FG-NET, UTKFace, CACD y APPA-REAL tienen distribuciones sesgadas que pueden no representar poblaciones reales.
- Limitaciones de idioma y contexto: no disponibles en la informacion proporcionada.
- Datos de entrenamiento undisclosed: aunque la licencia de pesos y codigo es Apache-2.0, la procedencia de los datos del modelo base no se detalla, lo que puede afectar a auditorias de cumplimiento.
- Caveat de produccion: la model card esta incompleta (pipeline no disponible, tamano de repo 0.0 GB, seccion de notas truncada), lo que dificulta reproducir el entorno exacto de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen2.5-VL-7B-Age
- Pesos originales: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper del modelo base: https://arxiv.org/abs/2502.13923
- Board de resultados: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.1
- Dataset FG-NET (adaptado): https://huggingface.co/datasets/tysirai/FG-NET-Age
- Dataset UTKFace (adaptado): https://huggingface.co/datasets/tysirai/UTKFace-Age
- Dataset CACD (adaptado): https://huggingface.co/datasets/tysirai/CACD-Age
- Dataset APPA-REAL (adaptado): https://huggingface.co/datasets/tysirai/APPA-REAL-Age
