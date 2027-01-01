# SLM-Records/maxkornstein__Fairforth-393M-Base

## Resumen

Fairforth-393M es un modelo de lenguaje en ingles de 393 millones de parametros (426.829.248 pesos en los metadatos del Hub) preentrenado desde cero, sin inicializacion a partir de otro modelo, por el desarrollador independiente maxkornstein y publicado bajo el perfil SLM-Records. Se publica en dos checkpoints del mismo entrenamiento: la version Base (checkpoint final de preentrenamiento) y la version Instruct (Base tras un ajuste fino corto sobre OpenThink). El objetivo declarado es demostrar que un SLM competitivo puede entrenarse en un solo equipo alquilado de 8x RTX 5090 en unas 44 horas de entrenamiento, con receta, datos y evaluaciones completamente documentados.

La arquitectura es un transformer decoder-only de 28 capas, anchura 1024, 16 cabezas de atencion, contexto de 2.048 tokens, SwiGLU, posiciones rotatorias, normalizacion RMS en queries y keys, residual de valores de la primera capa y embeddings de entrada/salida compartidos. El modelo incorpora dos tecnicas de eficiencia poco habituales en esta escala: Token-Superposition Training (cada posicion de entrenamiento cubre seis tokens) y un tokenizador BPE propio de 32.768 entradas que divide los numeros en digitos individuales. Lo relevante ahora para desarrolladores e investigadores es la transparencia total de la receta, la licencia Apache 2.0 y los resultados de evaluacion reproducidos en CPU y GPU con transformers 4.57 y 5.27.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (28 capas, anchura 1024, 16 cabezas, SwiGLU con oculta 2816, RoPE, RMS-norm en Q y K, residual de valores desde la capa 1, embeddings entrada/salida compartidos) |
| Parametros totales | 393.274.843 (metadatos del Hub: 426.829.248 pesos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el autor publica y evalua en float32, con una evaluacion ArithMark-2 en bfloat16; no se declaran cuantizaciones oficiales) |
| Idiomas soportados | Ingles (etiqueta `en` en el Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con `custom_code` y `trust_remote_code=True`); tamano del repo 1,7 GB |

## Arquitectura y entrenamiento

Decoder-only transformer de 28 capas con anchura 1024, 16 cabezas y FFN SwiGLU de dimension oculta 2816. Usa posiciones rotatorias (RoPE), normalizacion RMS aplicada a queries y keys, residual de valores tomado de la primera capa y embeddings de entrada/salida compartidos. El tokenizador es un BPE propio de 32.768 entradas entrenado sobre el texto de preentrenamiento, disenado para partir los numeros en digitos individuales. El codigo del modelo inserta automaticamente el token de fin de texto que espera al inicio de la secuencia.

El preentrenamiento leyo 120,4 mil millones de tokens para 48,17 mil millones de posiciones de entrenamiento, mediante Token-Superposition Training (cada posicion cubre seis tokens). Composicion por fuente: ClimbMix (`karpathy/climbmix-400b-shuffle`) con el 85% inicial cayendo al 52% (95,4B tokens); FineMath `finemath-3plus` con 8-9% (9,8B); UltraData-Math L3 con 7% subiendo al 14% (9,9B); Cosmopedia v2 con 0% subiendo al 20% en la segunda mitad (4,1B); y problemas de palabras escritos por LLM (OpenMathInstruct-2 filtrado por `gsm8k`/`augmented_gsm8k` y Orca-Math 200k) con 0% hasta el paso 46.935 y 4-5% despues (1,26B). Los documentos de ClimbMix se usaron como maximo una vez; las fuentes menores presentan relecturas parciales (hasta ~1,4 pasadas en FineMath, ~1,5 en UltraData-Math y ~1,9 de media en los problemas de palabras). La version Instruct es el Base tras un ajuste fino corto sobre OpenThink. El autor declara que no se fusionaron, promediaron ni editaron pesos, y que no se genero texto sintetico propio ni se escribio nada en formato de benchmark; si se admite que el conjunto de problemas de palabras se anadio a mitad del entrenamiento tras observar las puntuaciones en el paso 40.000.

## Capacidades

- Generacion de texto en ingles con contexto de 2.048 tokens.
- Aritmetica de expresiones desnudas: la version Base responde casi perfectamente a formatos del tipo `a + b =` (ArithMark-2: 67,92).
- Problemas de palabras aritmeticos basicos (sumas y restas) tras el ajuste fino: ArithMark-3 pasa de 48,10 (Base) a 71,60 (Instruct).
- Razonamiento ligero de sentido comun y conocimiento general a escala de 393M (HellaSwag 54,28/56,94; PIQA 73,56/73,94).
- Clasificacion por eleccion multiple normalizada (ARC-Easy 63,76/71,38; ARC-Challenge 34,64/44,03).
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso estructurado.
- No se declara capacidad de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingue limitado al ingles.
- Tokenizador con division digit a digit, orientado a tareas numericas.

## Casos de uso

- Evaluacion academica de recetas de preentrenamiento a pequena escala: el modelo sirve como referencia reproducible para estudiar el efecto de Token-Superposition Training, del tokenizador digit-by-digit y de la mezcla de datos matematicos, porque todos los hiperparametros, pasos y fuentes estan documentados.
- Fine-tuning de investigacion en dominios concretos: con 393M de parametros y licencia Apache 2.0, se puede ajustar en una sola GPU consumer (RTX 4090 o similar con LoRA) para tareas de clasificacion o generacion acotada.
- Clasificacion y puntuacion de texto en pipelines educativos: el modelo obtiene 71,38 en ARC-Easy y 73,94 en PIQA en la version Instruct, suficiente para ordenar candidatos de respuesta en ejercicios de primaria o secundaria antes de una revision humana.
- Tutor de aritmetica elemental: el ajuste fino en problemas de palabras (71,60 en ArithMark-3 y 69,8% en el conjunto fuera de plantilla del autor) lo hace util como generador de explicaciones de sumas y restas en aplicaciones offline o embebidas.
- Generacion de texto con requisitos de despliegue minimos: con 1,7 GB de repo en float32 cabe en GPU de 8 GB o menos y puede ejecutarse en CPU, adecuado para entornos sin acelerador.
- Base para experimentos de destilacion o comparacion de arquitecturas: al ser un checkpoint genuino entrenado desde cero y con evaluaciones en transformers 4.57 y 5.27, permite medir deriva de libreria o variaciones de inferencia como control.
- Investigacion sobre tokenizacion numerica: el BPE propio que separa digitos permite estudiar como afecta la segmentacion al rendimiento aritmetico, comparandolo con tokenizadores BPE estandar en experimentos controlados.

## Benchmarks y rendimiento

Evaluaciones zero-shot con lm-eval 0.4.13 en float32 y metrica `acc_norm` (ArithMark-2 ejecutado con los valores por defecto del script, que usan bfloat16 en GPU):

| Tarea | Base | Instruct |
|---|---|---|
| HellaSwag | 54,28 | 56,94 |
| ARC-Easy | 63,76 | 71,38 |
| ARC-Challenge | 34,64 | 44,03 |
| PIQA | 73,56 | 73,94 |
| ArithMark-3 | 48,10 | 71,60 |
| ArithMark-2 | 67,92 | 73,28 |

Conteos exactos declarados: Base 5.451/10.042 (HellaSwag), 1.515/2.376 (ARC-Easy), 406/1.172 (ARC-Challenge), 1.352/1.838 (PIQA), 481/1.000 (ArithMark-3), 1.698/2.500 (ArithMark-2); Instruct 5.718/10.042, 1.696/2.376, 516/1.172, 1.359/1.838, 716/1.000 y 1.832/2.500. En un conjunto propio de 500 problemas de palabras fuera de plantilla (solo evaluacion) el autor reporta 46,8% para Base y 69,8% para Instruct. No se publican resultados de ArithMark-4 en la informacion disponible.

Controles de reproducibilidad declarados: en Instruct, una ejecucion completa en CPU en float32 de las cuatro tareas de lm-eval y ArithMark-3 dio los mismos conteos que en GPU; en Base se verifico un subconjunto de 300 items por tarea. ArithMark-3 es estable en batch sizes 1, 13 y 64, y un subconjunto de 300 items de lm-eval lo es en batch sizes 1, 7 y 64. Las puntuaciones se reprodujeron desde el Hub con transformers 5.27 y 4.57.

## Requisitos de hardware

- VRAM estimada: ~1,7 GB para el checkpoint en float32 (0,4B parametros x 4 bytes). No se publican peso de bfloat16 ni de cuantizaciones GGUF.
- GPU recomendadas: RTX 4090, RTX 5090, A100 o H100 sobran; cualquier GPU con 2 GB o mas de VRAM puede ejecutar el modelo.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y baja VRAM; el autor verifico ejecucion en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (soportado explicitamente en las versiones 4.57 y 5.27); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Entrenamiento: el preentrenamiento completo se realizo en un equipo de 8x RTX 5090 alquilado durante unas 44 horas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultados publicados | Idiomas |
|---|---|---|---|---|---|
| Fairforth-393M Instruct | 393M | 2.048 | Apache 2.0 | HellaSwag 56,94; ARC-C 44,03; PIQA 73,94; ArithMark-3 71,60 | en |
| Fairforth-393M Base | 393M | 2.048 | Apache 2.0 | HellaSwag 54,28; ARC-C 34,64; PIQA 73,56; ArithMark-3 48,10 | en |
| Alternativas de ~400M (SmolLM2-360M, Qwen2.5-0.5B, H2O-Danube3-500M) | 360-500M | no disponible en esta ficha | no disponible en esta ficha | no disponible para comparar | no disponible en esta ficha |

No se dispone en la informacion proporcionada de puntuaciones de modelos comparables en el mismo harness, por lo que no es posible establecer comparacion numerica directa con alternativas de tamano similar.

## Limitaciones y advertencias

- Solo ingles; no se declara soporte multilingue.
- Ventana de contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion inherente a un modelo de 393M con 48,17 mil millones de posiciones de entrenamiento; rendimiento en ARC-Challenge (44,03 Instruct) indica conocimiento factual limitado.
- El modelo requiere `trust_remote_code=True` y ejecuta codigo del repositorio (`custom_code`), lo que implica revisar los ficheros antes de desplegar en produccion.
- La version Base esta a nivel de azar en problemas de palabras aritmeticos (48,10 en ArithMark-3); solo la version Instruct es utilizable para ese fin.
- El añadido de datos de problemas de palabras a mitad del entrenamiento se hizo tras observar puntuaciones, algo explcitado por el autor; los resultados en plantillas no vistas (69,8% Instruct) son inferiores a los de plantilla.
- No se han publicado pesos cuantizados ni soporte verificado en motores de inferencia optimizados (vLLM, llama.cpp), lo que puede limitar despliegues de alto rendimiento.
- Licencia Apache 2.0 permisiva para uso comercial, sin restricciones adicionales conocidas.
- Modelo de investigacion con 0 descargas y 0 likes en el Hub en el momento de la consulta: soporte comunitario practicamente inexistente.

## Enlaces

- [Hugging Face - maxkornstein__Fairforth-393M-Base](https://huggingface.co/SLM-Records/maxkornstein__Fairforth-393M-Base)
- [Dataset karpathy/climbmix-400b-shuffle](https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle)
- [Dataset HuggingFaceTB/finemath](https://huggingface.co/datasets/HuggingFaceTB/finemath)
- [Dataset openbmb/UltraData-Math](https://huggingface.co/datasets/openbmb/UltraData-Math)
- [Dataset HuggingFaceTB/smollm-corpus](https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus)
- [Dataset nvidia/OpenMathInstruct-2](https://huggingface.co/datasets/nvidia/OpenMathInstruct-2)
- [Dataset microsoft/orca-math-word-problems-200k](https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k)
- Checkpoint hermano mencionado en la model card: `maxkornstein/Fairforth-393M-Instruct` (URL directa no disponible en la informacion proporcionada)
