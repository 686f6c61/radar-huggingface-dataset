# Szarywilk/SAPIO-BIGOS-51M

## Resumen

SAPIO-BIGOS-51M es un modelo de lenguaje de 50.865.152 parametros, de arquitectura tipo Llama (`LlamaForCausalLM`), publicado por Szarywilk (Filip Majchrzak) bajo licencia Apache 2.0. Se entrenó desde cero sobre 2.500.608 tokens procedentes del dataset Cosmopedia, en 43 minutos y con una CPU de 4 nucleos. El objetivo declarado no es construir un generador de texto util, sino servir de banco de pruebas para el "SLM Efficiency Leaderboard" y su metrica E = S / (P × T) en la clase de modelos de menos de 100 millones de parametros.

Su relevancia es metodologica: el autor fija configuracion, receta, longitud de entrenamiento y semilla en un plan escrito antes de entrenar, no ajusta hiperparametros contra ningun benchmark y verifica la ausencia de contaminacion comparando 13-gramas de los conjuntos de evaluacion con las 117.184 secuencias tokenizadas. El checkpoint esta muy por encima del limite inferior de la clase (51M) y entrena con muy pocos tokens, lo que lo convierte en un caso extremo para estudiar como se comporta una puntuacion de eficiencia cerca del azar.

Se trata de un juguete de investigacion: sus resultados en HellaSwag, ARC-Easy, ARC-Challenge y PIQA estan proximos al azar y genera texto repetitivo y agramatical. No debe emplearse en ninguna tarea que requiera comprension de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (transformer decoder-only, GQA, SwiGLU), embeddings de entrada y salida atados |
| Parametros totales | 50.865.152 (embeddings atados contados una vez; coincide con el total de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (el autor evalua en float32; no publica pesos cuantizados) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |
| Capas | 4 |
| Tamano oculto | 1024 |
| Cabezas de atencion | 16 (8 cabezas key-value, tamano de cabeza 64) |
| Tamano MLP | 3072 (SwiGLU) |
| Vocabulario | 512 tokens BPE byte-level, con digitos separados |

## Arquitectura y entrenamiento

Transformer decoder-only con la configuracion estandar de Hugging Face para Llama: 4 capas, dimension oculta 1024, 16 cabezas de atencion con 8 cabezas key-value (atencion de query agrupada, tamano de cabeza 64) y MLP SwiGLU de 3072. Los embeddings de entrada y salida estan atados, de modo que el recuento de 50.865.152 parametros cuenta el embedding una sola vez. El tokenizador es un BPE byte-level propio de 512 tokens, entrenado sobre los primeros 2.000 documentos de cada uno de los cuatro ficheros de Cosmopedia empleados.

Los datos son el primer fichero parquet de cuatro subconjuntos de Cosmopedia (`stories`, `openstax`, `stanford`, `web_samples_v2`). Los documentos se unen con la etiqueta end-of-text y se cortan en secuencias de 256 tokens, incluyendo 2 secuencias de cada subconjunto en cada paso. El entrenamiento consume 2.500.608 tokens en una sola pasada, sin repetir ningun token: 1.221 pasos × 8 secuencias × 256 tokens. La receta combina Muon (momento 0.95, Nesterov, actualizacion escalada para igualar el RMS de AdamW) para las matrices de pesos ocultas y AdamW (beta 0.9 y 0.95) para embeddings y pesos de normalizacion; tasa de aprendizaje 0,001 con 100 pasos de calentamiento y decaimiento coseno hasta 0,0001, weight decay de 0,1 en matrices, recorte de gradiente 1,0, tamano de lote 8, precision float32 y semilla 1. No se anaden datos de benchmarks al entrenamiento ni texto con formato de opcion multiple, y la comprobacion de contaminacion mediante 13-gramas da cero coincidencias en las cuatro tareas.

## Capacidades

- Generacion autoregresiva de texto en ingles, limitada a una ventana de 256 tokens.
- No dispone de modo de razonamiento ni de etiquetas think.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento de multiples pasos.
- Capacidades multilingues nulas: el entrenamiento y el vocabulario estan orientados al ingles.
- Sin capacidades de vision ni de audio.
- En la practica su unica utilidad verificada es servir de linea base near-chance para estudiar metricas de eficiencia de modelos pequenos; el propio autor advierte de que el texto generado es repetitivo y agramatical.

## Casos de uso

- Estudio del SLM Efficiency Leaderboard: sirve para medir experimentalmente el comportamiento de E = S / (P × T) en el extremo de muy pocos tokens de entrenamiento y 51M de parametros, lo que permite fijar expectativas realistas sobre el coste minimo para superar el azar.
- Linea base en investigacion sobre contaminacion de benchmarks: el autor documenta el procedimiento de comparacion de 13-gramas y el numero de coincidencias por tarea (0 de 10.042 en HellaSwag, 0 de 2.376 en ARC-Easy, 0 de 1.172 en ARC-Challenge y 0 de 1.838 en PIQA), y este checkpoint reproduce exhaustivamente ese metodo.
- Referencia para experimentos de tokenizadores diminutos: el modelo emplea un BPE byte-level de solo 512 tokens, lo que permite estudiar el impacto de vocabularios muy reducidos en el recuento de parametros y en el rendimiento.
- Prueba de pipelines de evaluacion: es un checkpoint pequeno (0,2 GB) y barato de cargar que permite validar integraciones de `lm-evaluation-harness` (version 0.4.13, `acc_norm` en zero-shot) antes de lanzar evaluaciones sobre modelos mayores.
- Validacion de recetas de optimizacion hibridas: la combinacion de Muon para matrices ocultas y AdamW para embeddings y normalizacion puede reproducirse en hardware minimo (4 nucleos de CPU y 43 minutos) para comparar estabilidad de entrenamiento.
- Educacion y divulgacion: el repositorio sirve como ejemplo autocontenido de entrenamiento desde cero, tokenizador propio incluido, con una model card que documenta cada decision de diseno y la ausencia de seleccion de checkpoint.
- No es adecuado para generacion de texto en produccion, atencion al cliente, generacion de codigo, matematicas, resumen ni traduccion, dado que sus resultados son proximos al azar.

## Benchmarks y rendimiento

Evaluacion en zero-shot con lm-evaluation-harness 0.4.13, metrica `acc_norm` en porcentaje. HellaSwag y PIQA sobre splits de validacion; ARC-Easy y ARC-Challenge sobre splits de test.

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | S |
|---|---|---|---|---|---|
| SAPIO-BIGOS-51M (semilla 1) | 25,34 | 27,74 | 25,77 | 50,98 | 1,58 |
| Tabla de bigramas de los mismos 2.500.608 tokens (sin red, suavizado add-1) | 25,11 | 27,23 | 27,82 | 50,54 | 1,53 |

El indice S es la media corregida por azar del leaderboard: ((HS−25)/0,75 + ((ARC-E−25)/0,75 + (ARC-C−25)/0,75)/2 + (PIQA−50)/0,5) / 3. El error estandar de S en estos conjuntos ronda ±0,88; el intervalo bootstrap del 95 % es [-0,18, 3,29] y el 3,8 % de las muestras bootstrap tienen S ≤ 0. La fila de bigramas se construyo con exactamente las secuencias de entrenamiento del checkpoint y se puntuo del mismo modo, mostrando cuanto obtiene un modelo sin ninguna comprension de la pregunta.

Comandos de ejecucion: `lm_eval --model hf --model_args pretrained=Szarywilk/SAPIO-BIGOS-51M,dtype=float32 --tasks hellaswag,arc_easy,arc_challenge --num_fewshot 0`, y lo mismo para `piqa` anadiendo `max_length=1024` a `--model_args`. Veintisiete opciones de respuesta de PIQA (en 15 preguntas) superan la ventana de 256 tokens y se puntuan fuera del rango entrenado, ya que las posiciones mas alla de 256 nunca se entrenaron.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,2 GB en float32 (50,87M de parametros × 4 bytes), mas la cache KV de la ventana de 256 tokens; en float16 rondaria los 0,1 GB.
- GPU recomendadas: cualquiera, incluidas GPU de gama integrada; tambien funciona en CPU sin requisitos especiales.
- Cabe en cualquier GPU de consumo, incluso en modelos anteriores a las RTX; el repo ocupa 0,2 GB en disco.
- Opciones de despliegue: `transformers` (probado con `AutoModelForCausalLM` y `AutoTokenizer`), text-generation-inference segun las etiquetas del Hub, y endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El unico dato de coste publicado es el entrenamiento completo en 43 minutos sobre una CPU de 4 nucleos.

## Comparativa con modelos similares

| Aspecto | SAPIO-BIGOS-51M | Linea base de bigramas (mismos tokens) | Alternativas de <100M no disponibles |
|---|---|---|---|
| Parametros | 50.865.152 | tabla de conteo sin red neuronal | no disponible |
| Contexto | 256 tokens | no aplica (modelo de orden 2) | no disponible |
| HellaSwag | 25,34 | 25,11 | no disponible |
| ARC-Easy | 27,74 | 27,23 | no disponible |
| ARC-Challenge | 25,77 | 27,82 | no disponible |
| PIQA | 50,98 | 50,54 | no disponible |
| S | 1,58 | 1,53 | no disponible |
| Licencia | Apache 2.0 | misma receta, no publicada | no disponible |
| Disponibilidad | Hugging Face (0 descargas, 0 likes) | solo reportada en la model card | no disponible |

El unico referente comparable que aporta la informacion disponible es la linea base de bigramas construida con los mismos 2.500.608 tokens; SAPIO-BIGOS-51M la supera en 0,05 puntos de S, practicamente dentro del error de medida.

## Limitaciones y advertencias

- Rendimiento proximo al azar en las cuatro tareas de evaluacion (HellaSwag 25,34, ARC-Easy 27,74, ARC-Challenge 25,77, PIQA 50,98); no es un generador de texto util.
- Genera texto repetitivo y agramatical; el propio autor lo describe como un "research toy".
- Ventana de contexto de solo 256 tokens, insuficiente para casi cualquier aplicacion real; las posiciones superiores a 256 nunca se entrenaron y 27 opciones de PIQA quedan fuera del rango entrenado.
- Solo ingles; vocabulario de 512 tokens BPE que limita severamente la cobertura lexica.
- Riesgo de alucinacion alto y sin mecanismos de mitigacion: no hay RLHF ni DPO documentados, solo entrenamiento autoregresivo.
- Sesgos: no disponibles como analisis especifico, pero el modelo hereda la distribucion de Cosmopedia (cuatro subconjuntos: `stories`, `openstax`, `stanford`, `web_samples_v2`) de forma muy pobremente aprendida.
- Reproduccibilidad limitada por la ausencia de datos de configuracion adicionales: una sola ejecucion, semilla 1, sin seleccion de checkpoint; el error estandar de S es de ±0,88 y el 3,8 % de muestras bootstrap tienen S ≤ 0.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no tiene utilidad funcional que lo justifique.
- Documentacion generada con asistencia de IA (Claude, Anthropic) bajo direccion del autor; el autor asume la responsabilidad del lanzamiento.
- Checkpoint sin traccion en el Hub: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por terceros.
- El autor declara que este checkpoint no fue ajustado contra ningun benchmark o conjunto de desarrollo, de modo que su puntuacion no debe interpretarse como resultado de optimizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Szarywilk/SAPIO-BIGOS-51M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Modelo relacionado mencionado en la model card (tokenizador de 512 tokens): https://huggingface.co/Szarywilk/Bitkiwolowe
- Identificador ORCID del autor: https://orcid.org/0009-0007-3475-8900
