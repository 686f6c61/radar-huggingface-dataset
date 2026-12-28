# SkipFloInc/Skippy-Jr-4B

## Resumen

Skippy-Jr-4B es un modelo de razonamiento de pesos abiertos desarrollado por SkipFlo Inc., un equipo de ingenieria de IA con sede en Estados Unidos. El modelo combina una topologia hibrida de 56 subcapas con un nucleo recurrente compartido de 24 subcapas, lo que permite escalar la profundidad efectiva de razonamiento en tiempo de inferencia (de 56 capas con K=1 hasta 128 capas con K=4) sin anadir parametros nuevos, reutilizando los mismos pesos.

Con 4.367.982.144 parametros en BF16 y una ventana de contexto nativa de 262.144 tokens, el modelo apunta a razonamiento matematico de nivel olimpiada y ciencia de nivel de posgrado dentro de un presupuesto de una sola GPU. La arquitectura emplea atencion lineal hibrida (3-Householder Gated DeltaProduct), atencion completa agrupada por consultas (GQA) y MLP con activacion relu², ademas de un esquema de enrutamiento de bucles por peticion (K en {1, 2, 3, 4}) y un modo automatico Auto-K*.

Su relevancia actual radica en proponer un diseno "elastic-depth": un modelo de 4B que, al iterar su nucleo recurrente, compite en tareas de razonamiento con modelos de mayor tamano, y que se distribuye con codigo PyTorch independiente y soporte nativo para vLLM. El checkpoint es solo de texto; existe una variante multimodal companera (Skippy-Jr-4B-VL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido recurrente: 56 subcapas con atencion lineal (3-Householder Gated DeltaProduct) y atencion completa GQA, MLP relu² y nucleo recurrente compartido de 24 subcapas |
| Parametros totales | 4.367.982.144 (BF16) |
| Parametros activos | no disponible (no es un MoE; el nucleo recurrente se reutiliza K veces) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16 y cuantizacion solo de pesos INT8 (W8A16, int8_per_channel_weight_only); no usar FP8 W8A8 dinamico |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (etiqueta "other" en el Hub) |
| Formato de pesos | safetensors, con codigo standalone modeling_skippy_jr.py incluido (custom_code) |

## Arquitectura y entrenamiento

La topologia de 56 subcapas se divide en tres bloques: el bloque de entrada I (L0-L13, 14 subcapas) con 6 GDP, 2 atenciones completas (L5, L12) y 6 MLP relu²; el nucleo recurrente compartido R_theta (L14-L37, 24 subcapas) con 11 GDP, 3 atenciones completas (L19, L26, L33) y 10 MLP relu², que se visita K veces por token; y el bloque de lectura de salida O (L38-L55, 18 subcapas) con 6 GDP, 3 atenciones completas (L42, L52, L54) y 9 MLP relu². La profundidad efectiva sigue la formula D_eff(K) = 14 + 24K + 18 = 32 + 24K, de modo que K=1 produce 56 capas, K=2 produce 80, K=3 produce 104 y K=4 produce 128.

Dentro de cada iteracion del bucle i = 1 a K se aplica una adicion de ancla multimodal de entrada (s_i = s_{i-1} + h_in), una "seam" de entrada condicionada para i >= 2 con RMSNorm, FiLM y mezcla de h_in, el nucleo compartido de 24 subcapas con pre-norm FiLM y un subespacio residual condicionado de 384 canales, y una revision de estado con delta adaptativo que pondera la diferencia entre el resultado del nucleo y el estado previo. Actualmente la condicion de bucle emplea tau_i = i/K y kappa = K/4. El enrutamiento de bucles admite K fijado por peticion o Auto-K*.

No consta informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la model card. Si se indica que el checkpoint VL companero se construyo con un codificador de vision entrenable con puente propio y un 0,00 % de deriva del backbone de texto.

## Capacidades

- Generacion de texto conversacional en ingles y razonamiento de multiples pasos con profundidad escalable (K de 1 a 4).
- Razonamiento matematico avanzado, orientado a problemas de estilo olimpiada (AIME, HMMT, MATH-500).
- Razonamiento cientifico de nivel de posgrado (evaluado en GPQA Diamond).
- Generacion y resolucion de codigo (evaluado con EvalPlus/MBPP+).
- Ventana de contexto nativa de 262.144 tokens para tareas de horizonte largo.
- Profundidad de razonamiento configurable por peticion (K=1, 2, 3 o 4) y modo automatico Auto-K*.
- Modo de razonamiento con etiquetas think en la salida; se recomienda usar skip_special_tokens=false o un parser de razonamiento dedicado.
- Capacidades multimodales solo en el checkpoint companero Skippy-Jr-4B-VL, no en este.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos de competicion: sirve para generar soluciones paso a paso de problemas tipo AIME u HMMT, aprovechando el modo K=4 para obtener la mayor profundidad de razonamiento sin cargar un modelo de mayor numero de parametros.
- Asistencia cientifica de dominio tecnico: respuesta a preguntas de nivel de posgrado en fisica, quimica o biologia mediante GPQA, con la ventana de 256K para incorporar articulos largos como contexto.
- Analisis de codigo y generacion en pipelines de investigacion: evaluacion y sintesis de funciones Python con EvalPlus/MBPP+, integrable via vLLM como servicio interno.
- Procesamiento de documentos extensos: resumen y consulta de repositorios o informes que superen los 200.000 tokens en una unica pasada, gracias al contexto nativo de 262.144 tokens.
- Investigacion academica en eficiencia: estudio de modelos recurrentes de profundidad elastica en una sola GPU, con codigo PyTorch standalone y pesos abiertos para inspeccion y ajuste fino.
- Prototipado en equipos independientes y educacion: despliegue de un modelo de razonamiento de 4B en una estacion de trabajo con una GPU consumer, con la opcion de cuantizacion W8A16 para reducir huella.
- Evaluacion de rutado de bucles: comparar K=1 frente a K=4 y Auto-K* en tareas propias para calibrar el coste computacional frente a la calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en el backbone de 4,37B (BF16, contexto nativo de 256K, sin herramientas externas, presence_penalty=0,0, repetition_penalty=1,0, skip_special_tokens=false):

| Benchmark | K=1 (56L) | K=4 (128L) | Notas |
|---|---:|---:|---|
| AIME 2025 | 46,7 % | 96,7 % | 29/30, T=0,6 |
| AIME 2026 | no disponible | 96,7 % | 29/30, T=1,0 |
| GPQA Diamond | 63,1 % | 75,8 % | 150/198 con K=4, T=0,6; 125/198 con K=1, T=1,0 |
| MATH-500 | 85,0 % | 87,8 % | 439/500, T=0,6 (Auto-K*: 87,4 %) |
| HMMT Feb 2025 | 33,3 % | 83,3 % | 25/30, T=0,7 |
| EvalPlus MBPP+ | 74,3 % | 79,4 % | 300/378, T=0,6 |

Checklist QA del autor: tanto W8A16 como BF16 superan 16/16 comprobaciones de conversacion, identidad, codigo y anti-bucle en K=1 y K=4. No se proporcionan comparaciones con modelos de terceros en los datos disponibles.

## Requisitos de hardware

- VRAM estimada: con BF16 y 4.367.982.144 parametros se situa en torno a 8,8 GB solo de pesos (coincide con el tamano de repo de 8,8 GB); con INT8 W8A16 se reduce aproximadamente a la mitad. Los requisitos reales de VRAM dependen de la ventana de contexto y del estado recurrente, y no se detallan en la informacion disponible.
- GPU recomendadas: el autor afirma que el modelo cabe en una sola GPU; orientativamente una RTX 4090 (24 GB) es suficiente en BF16 para pesos, con margen para KV cache moderado. Para contexto completo de 262.144 tokens se recomienda una GPU profesional (A100 40/80 GB, H100).
- Cabe en GPU consumer: si, con cuantizacion W8A16 les cabe en GPUs de 16 GB o menos; no disponible el detalle exacto de VRAM por cuantizacion.
- Opciones de despliegue: vLLM es la via soportada de forma nativa; tambien es posible ejecutar inferencia en PyTorch puro con modeling_skippy_jr.py incluido en el repositorio. Compatibilidad con llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponible.
- Advertencia de cuantizacion: el autor aconseja no usar FP8 W8A8 dinamico sobre los MLP relu²; usar BF16 o W8A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ren. matematico | Disponibilidad |
|---|---:|---:|---|---|---|
| Skippy-Jr-4B (K=4) | 4,37B | 262.144 | OpenMDW-1.1 | 96,7 % en AIME 2025 | Hugging Face, pesos abiertos |
| Modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible comparativas con otros modelos de la misma categoria o tamano, ni resultados de terceros. La model card no cita modelos alternativos.

## Limitaciones y advertencias

- Sensibilidad a los parametros de muestreo: aplicar presence_penalty distinto de cero (por ejemplo 0,10-0,25) o eliminar los tokens especiales antes de extraer el cierre de las etiquetas think degrada el razonamiento olimpico de horizonte largo en mas de 15 puntos.
- Configuracion recomendada en produccion: presence_penalty=0,0, repetition_penalty=1,0 y skip_special_tokens=false (o un parser de razonamiento dedicado).
- Soporte unicamente en ingles; sin capacidades multilingues declaradas.
- La arquitectura (topologia de profundidad elastica y condicionamiento de bucle de 384 canales) no esta integrada en transformers estandar, por lo que requiere el codigo custom incluido o vLLM; riesgo de compatibilidad con otras herramientas de inferencia no disponible.
- Licencia OpenMDW-1.1 (marcada como "other" en el Hub): consultar el archivo LICENSE y NOTICE antes de uso comercial; las condiciones de uso comercial no estan detalladas en la informacion disponible.
- No es un modelo multimodal: la vision requiere el checkpoint Skippy-Jr-4B-VL.
- Posibles sesgos inherentes a modelos de 4B entrenados en ingles y riesgo de alucinacion tipico en tareas generativas; no se documentan analisis de sesgo.
- No se han documentado datos sobre dataset de entrenamiento ni sobre mitigaciones de seguridad o contenido danino.
- Repositorio muy reciente (creado el 28 de diciembre de 2026) con cero descargas y cero likes en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/SkipFloInc/Skippy-Jr-4B
- Checkpoint multimodal companero: https://huggingface.co/SkipFloInc/Skippy-Jr-4B-VL
- Sitio web del autor: https://skipflo.com
- Papel o articulo tecnico: no disponible
- Repositorio de codigo independiente: no disponible (el codigo modeling_skippy_jr.py se distribuye dentro del propio repositorio de Hugging Face)
- Demos: no disponible
