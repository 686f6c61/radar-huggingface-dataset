# Szarywilk/Bitkiwolowe

## Resumen

Bitkiwolowe es un modelo de lenguaje de 34.976 parametros, con arquitectura Llama (`LlamaForCausalLM`), desarrollado por Filip Majchrzak (usuario Szarywilk) y entrenado desde cero sobre 10 millones de tokens del dataset Cosmopedia. Se trata de un experimento de investigacion disenado para explorar hasta donde se puede llevar el score de eficiencia E = S / (P × T) de un leaderboard de modelos pequenos reduciendo el producto de parametros por tokens de entrenamiento, y para analizar que mide realmente esa metrica a esta escala.

El modelo tiene 2 capas, tamano oculto de 32, 4 cabezas de atencion (2 cabezas clave-valor, con tamano de cabeza 8), MLP SwiGLU de 64 unidades, vocabulario de 512 tokens byte-level BPE y una longitud de contexto de 256 tokens. Fue entrenado en 73 segundos sobre una CPU de 4 nucleos, en una sola pasada de 1.221 pasos de 32 secuencias de 256 tokens, con embedding de entrada y salida compartidos (tied embeddings).

Su relevancia es puramente metodologica: sirve como caso limite para estudiar el comportamiento de metricas de eficiencia cerca del azar y para documentar practicas de seleccion de checkpoints sin fuga de informacion de evaluacion. Su autor lo describe explicitamente como un juguete de investigacion y no como un generador de texto util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer causal con embedding de entrada y salida compartidos |
| Parametros totales | 34.976 (embeddings compartidos contados una vez) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (el modelo se evaluo en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 2 capas, tamano oculto 32, 4 cabezas de atencion (2 cabezas clave-valor, tamano de cabeza 8), MLP SwiGLU de 64 unidades, vocabulario de 512 tokens byte-level BPE con digitos separados.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal estilo Llama con embedding de entrada y de salida compartidos (tied embeddings). El tokenizador es un byte-level BPE propio de 512 tokens, entrenado sobre los primeros 2.000 documentos de cada uno de los cuatro archivos usados. El contexto maximo es de 256 tokens, con secuencias de esa misma longitud durante el entrenamiento.

Los datos provienen del primer archivo parquet de cuatro subconjuntos de Cosmopedia (`stories`, `openstax`, `stanford` y `web_samples_v2`), con documentos unidos por `<|endoftext|>` y cortados en secuencias de 256 tokens, tomando 8 secuencias de cada subconjunto por paso. Se vieron 10.002.432 tokens en total (1.221 pasos × 32 secuencias × 256 tokens), en una sola pasada y sin repetir tokens. La receta de optimizacion usa AdamW (β 0.9 y 0.95), learning rate 3e-3 con 100 pasos de warm-up y decaimiento coseno hasta 3e-4, weight decay 0.1 en matrices, gradient clipping 1.0, batch 32, precision float32 y semilla 3. No se uso RLHF ni DPO.

El proceso de seleccion del checkpoint se fijo por adelantado antes de puntuar los conjuntos de evaluacion: se construyo un conjunto de desarrollo a partir de los splits de entrenamiento de los benchmarks; se evaluaron siete configuraciones (28K–112K parametros, 7,5M–15M tokens, semilla 1) eligiendo la de mayor S/(P × T) en dev entre las que alcanzaban dev S >= 1.0; se entrenaron cinco semillas de la configuracion elegida y se publico la de mejor dev S (semilla 3). Las cinco semillas se puntuaron despues una unica vez en los conjuntos de evaluacion y se reportan todos los resultados. El autor senala que en modelos diminutos previos la S de desarrollo no predijo la S de evaluacion (Spearman 0.04 sobre 10 modelos) y que, en efecto, la semilla seleccionada obtuvo la puntuacion mas baja de las cinco en evaluacion. Se realizo una comprobacion de contaminacion comparando n-gramas de palabras de las cuatro evaluaciones con el texto decodificado de las 39.072 secuencias de entrenamiento: 0 coincidencias en 10.042 preguntas de HellaSwag, 0 de 2.376 de ARC-Easy, 0 de 1.172 de ARC-Challenge y 0 de 1.838 de PIQA.

## Capacidades

- Generacion autoregresiva de texto sobre vocabulario byte-level BPE de 512 tokens y contexto de 256 tokens.
- No dispone de capacidades reales de comprension: el propio autor indica que el modelo no lee la pregunta y que sus elecciones reflejan la fluidez de cada respuesta de forma aislada (al puntuar preguntas con el contexto de otra pregunta distinta, elige la misma respuesta en el 96–98 % de los casos).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- Soporte multilingue limitado al ingles, segun la model card.
- Capacidades especiales: ninguna (ni modo de razonamiento, ni vision, ni audio). Se usa como objeto de estudio metodologico.

## Casos de uso

- Estudio del comportamiento de metricas de eficiencia: sirve para analizar que mide el score E = S / (P × T) cuando el modelo opera en el rango del azar, comparando su puntuacion con lineas base como una tabla de bigramas entrenada sobre los mismos 10M tokens (S = 0,87).
- Investigacion sobre seleccion de checkpoints: el proceso documentado (conjunto de desarrollo disjunto, seleccion previa a la evaluacion, reporte de las cinco semillas) puede reutilizarse como ejemplo de diseno experimental sin fuga de informacion.
- Analisis de ruido estadistico en evaluaciones de modelos pequenos: con un error estandar de S de aproximadamente ±0,88 y un intervalo bootstrap del 95 % de [−1,29; 2,19], resulta util para ilustrar como interpretar diferencias dentro del ruido en benchmarks de opcion multiple.
- Pruebas de tokenizadores BPE diminutos: un vocabulario de 512 tokens con digitos separados es util para validar pipelines de tokenizacion y decodificacion byte-level en entornos academicos.
- Validacion de infraestructura de evaluacion: su evaluacion con lm-evaluation-harness 0.4.13 en float32 y con la longiud de contexto restringida permite comprobar la configuracion de harnesses sobre modelos con ventana muy corta.
- Docencia y formacion: como ejemplo reproducible de entrenamiento completo (10M tokens en 73 segundos en CPU de 4 nucleos) con codigo, receta e hiperparametros documentados.
- Pruebas de integracion de librerias: al ser un `LlamaForCausalLM` pequeno, sirve para tests de carga y despliegue con `transformers` y endpoints compatibles de text-generation-inference.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13, metrica `acc_norm` en porcentaje. HellaSwag y PIQA sobre splits de validacion; ARC-Easy y ARC-Challenge sobre splits de test.

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | S |
|---|---|---|---|---|---|
| Bitkiwolowe (checkpoint publicado, semilla 3) | 25,93 | 25,88 | 27,73 | 48,86 | 0,46 |
| Misma receta, semilla 1 | 25,83 | 27,99 | 25,77 | 50,38 | 1,46 |
| Misma receta, semilla 2 | 25,67 | 27,02 | 27,30 | 49,29 | 0,79 |
| Misma receta, semilla 4 | 26,03 | 25,59 | 26,71 | 50,05 | 1,00 |
| Misma receta, semilla 5 | 26,00 | 27,53 | 27,39 | 49,35 | 1,10 |
| Media de las cinco semillas | no disponible | no disponible | no disponible | no disponible | 0,96 |
| Tabla de bigramas sobre los mismos 10M tokens (suavizado add-1, sin red) | no disponible | no disponible | no disponible | no disponible | 0,87 |

El score S se calcula como la media corregida por azar: ((HS−25)/0,75 + ((ARC-E−25)/0,75 + (ARC-C−25)/0,75)/2 + (PIQA−50)/0,5) / 3. La incertidumbre de S es de aproximadamente ±0,88 (un error estandar); el intervalo bootstrap del 95 % para este checkpoint es [−1,29; 2,19], por lo que no se distingue del azar. Veintisiete opciones de respuesta de PIQA (en 15 preguntas) superan los 256 tokens de contexto y se puntuan en posiciones que nunca se entrenaron.

## Requisitos de hardware

- VRAM estimada para inferencia: minima. Con 34.976 parametros, los pesos ocupan decenas de kilobytes en float32, por lo que el modelo cabe en cualquier CPU o GPU moderna con margen amplio.
- GPU recomendadas: innecesarias. El entrenamiento se completo en 73 segundos en una CPU de 4 nucleos; la inferencia no requiere acelerador.
- Cabe en GPU consumer: si, en cualquier GPU consumer o integrada, y tambien en CPU sin problema.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM`), endpoints compatibles de text-generation-inference (segun los tags del Hub); no se documenta conversión a GGUF ni despliegue con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La informacion proporcionada solo documenta comparaciones internas: las cinco semillas de la misma receta y una linea base de bigramas entrenada sobre los mismos 10M tokens. No se proporcionan datos de models externos comparables.

| Modelo | Parametros | Contexto | S (score de eficiencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bitkiwolowe (semilla 3) | 34.976 | 256 tokens | 0,46 | Apache 2.0 | Hugging Face (`Szarywilk/Bitkiwolowe`) |
| Misma receta, semilla 1 | 34.976 | 256 tokens | 1,46 | Apache 2.0 | no disponible (no publicado) |
| Media de cinco semillas | 34.976 | 256 tokens | 0,96 | Apache 2.0 | no disponible |
| Tabla de bigramas (add-1) sobre 10M tokens | sin red neuronal | no disponible | 0,87 | no disponible | no disponible |

No se dispone de comparaciones con modelos externos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta en el nivel del azar en las cuatro pruebas evaluadas; sus puntuaciones no se distinguen estadisticamente del azar (intervalo bootstrap del 95 %: [−1,29; 2,19]).
- No lee la pregunta: al puntuar cada pregunta con el contexto de otra pregunta distinta elige la misma respuesta en el 96–98 % de los casos.
- Genera texto repetitivo y agramatical; no es apto para ninguna tarea que requiera comprension de texto.
- Contexto muy corto (256 tokens): 27 opciones de respuesta de PIQA (en 15 preguntas) lo exceden y quedan fuera del rango entrenado.
- Vocabulario de 512 tokens: cobertura muy limitada del ingles y sin soporte para otros idiomas.
- Riesgo de alucinacion: no aplica en el sentido habitual, porque el modelo no produce contenido factico util; cualquier salida debe tratarse como ruido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente su uso fuera del estudio de modelos diminutos y de metricas de eficiencia.
- Caveat de produccion: la semilla publicada fue la de mejor resultado en desarrollo, pero la de peor resultado en evaluacion de las cinco probadas; el autor advierte que la S de desarrollo no predijo la de evaluacion en trabajos previos (Spearman 0.04).
- Autoría y uso de IA: el codigo de entrenamiento y evaluacion, los experimentos y la model card se prepararon con asistencia de IA (Claude, Anthropic) bajo direccion del autor, Filip Majchrzak (ORCID 0009-0007-3475-8900).

## Enlaces

- Hugging Face: https://huggingface.co/Szarywilk/Bitkiwolowe
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- ORCID del autor: https://orcid.org/0009-0007-3475-8900
