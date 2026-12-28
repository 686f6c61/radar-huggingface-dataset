# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parametros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su principal singularidad es la arquitectura Mixture-of-Attentions (MoA), que sustituye la puntuacion de atencion clasica basada en producto escalar (Q·Kᵀ) por una distancia de Mahalanobis negativa al cuadrado bajo una metrica diagonal aprendida, con regularizacion de la desigualdad triangular sobre tripletas aleatorias durante el entrenamiento.

El modelo emplea cuatro bloques MoA con cuatro rutas paralelas (convolucion local, atencion metrica global de 64 cabezas, mezcla de canales con compuerta y atencion metrica multi-query), un router top-2 por token, HyperFFN de tres ramas y una cabeza LM que ejecuta a su vez una mezcla propia antes de proyectar a 48.000 tokens de vocabulario. Con 262.144 tokens vistos en 512 pasos, se trata de un modelo de investigacion centrado en validar una innovacion arquitectonica concreta mas que un modelo listo para produccion.

Es relevante ahora porque propone una alternativa geometricamente consistente a la atencion estandar y publica la implementacion junto a los pesos en safetensors, lo que permite reproducir y auditar el diseno. Su licencia Creative Commons y su unico idioma soportado (ingles) acotan su uso, pero lo convierten en una referencia util para investigacion sobre atencion basada en metricas y enrutado disperso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA), 4 bloques, router top-2 y HyperFFN de 3 ramas |
| Parametros totales | 69.130.608 (69,1 M) |
| Parametros activos | Enrutado top-2 de 4 rutas por token en atencion y en HyperFFN; numero exacto de parametros activos no disponible |
| Longitud de contexto | 1.024 tokens (maximo de secuencia usado en entrenamiento) |
| Tipos de cuantizacion | No disponible (el autor publica pesos en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Creative Commons (cc) |
| Formato de pesos | safetensors (biblioteca transformers) |

Reparto del presupuesto de parametros segun la model card: embedding de tokens compartido con la salida 24,6 M (35,5 %), bloques MoA 28,9 M (41,8 %), HyperFFN compartido 4,2 M (6,1 %), cabeza LM MoA 10,8 M (15,6 %) y RoPE mas normalizaciones 0,6 M (0,9 %).

## Arquitectura y entrenamiento

Cada bloque MoA combina cuatro caminos paralelos por token: una convolucion local en profundidad, atencion metrica global multi-cabeza, mezcla de canales con compuerta y atencion metrica multi-query. En la atencion metrica, cada una de las 64 cabezas opera en un espacio de 8 dimensiones con su propia escala diagonal aprendida, un origen de bola entrenable y un radio adaptativo que enmascara pares fuera de la bola antes del softmax; el regularizador de desigualdad triangular se aplica con lambda=0,01 sobre 64 muestras por lote. Un router aprendido selecciona las dos mejores rutas (top-2 de 4) por posicion y unas compuertas de caracteristicas escalan la salida de cada ruta antes de mezclarlas, con residual y DropPath.

El codificador posicional es BlackHoleRoPE: rotaciones unitarias de Q y K con perturbaciones de fase aprendidas a partir de una base de Fourier compacta, y una compuerta de energia acotada a [0,5; 2,0] sobre las amplitudes de V. HyperFFN integra tres ramas (SwiGLU, convolucion separable causal en profundidad y cuello de botella de bajo rango con compuerta) enrutadas tambien de forma dispersa. La cabeza LM aplica su propia mezcla de atenciones (32 cabezas, head_dim=16) antes de proyectar a logits mediante una transformacion SwiGLU, con pesos atados al embedding de entrada.

El entrenamiento es de tipo SFT con TRL: optimizador AdamW, tasa de aprendizaje de 3e-4 decayendo en coseno hasta 0, lote de 4, longitud maxima de 1.024 tokens, 512 pasos y 8 epocas, en fp32 sobre una NVIDIA H100 (via Colab). Los datos son tres conjuntos publicos: Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), UltraData-Math (matematicas) y alpaca-cleaned (seguimiento de instrucciones general). El total procesado fue de 262.144 tokens.

## Capacidades

- Generacion de texto autoregresiva en ingles con pipeline text-generation.
- Razonamiento multi-paso y resolucion de problemas matematicos, motivados por las fuentes de entrenamiento (Opus-4.6-Reasoning-3000x-filtered y UltraData-Math).
- Seguimiento de instrucciones generales, cubierto por alpaca-cleaned.
- Atencion geometrica con enrutado disperso top-2 y poda por radio de bola, que reduce el coste efectivo de la atencion.
- Codificacion posicional BlackHoleRoPE con perturbaciones de fase aprendidas y control de energia en V.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible) y con la libreria transformers/TRL.
- Soporte de tool calling, function calling, agentes, vision, audio y modo de razonamiento explicito: no disponible en la informacion.

## Casos de uso

- Investigacion sobre atencion geometrica y dispersa: el modelo sirve como banco de pruebas reproducible para comparar la atencion por distancia de Mahalanobis frente al producto escalar estandar, con pesos publicos y arquitectura documentada.
- Validacion de arquitecturas MoA y routers top-k: permite estudiar si el enrutado disperso por token aprende preferencias estables, como sugiere el descenso de la varianza de la perdida (sigma de 0,291 a 0,142) a lo largo de 8 epocas.
- Prototipado rapido de pipelines de generacion: con 69 M de parametros y contexto de 1.024 tokens, cabe en una GPU de consumo y permite iterar sobre prompts de instrucciones en un bucle local corto.
- Experimentos de destilacion o inicializacion: los 262.144 tokens procesados y la tasa de aprendizaje coseno completa hacen del modelo un punto de partida barato para pruebas de fine-tuning con TRL.
- Evaluacion de codificadores posicionales alternativos: BlackHoleRoPE puede compararse contra RoPE estandar con el mismo presupuesto de parametros de 0,6 M dedicado a RoPE y normalizaciones.
- Educcion y demostraciones de entrenamiento SFT: el informe de perdida por epoca (de 2,887 a 1,014), precision de token (de 59,2 % a 80,8 %) y mejor paso (perdida 0,599, precision 88,4 %) sirven como ejemplo de registro de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados son las metricas de entrenamiento sobre los datos de SFT:

| Epoca | Perdida media | Perdida minima | Sigma | Precision de token |
|---|---|---|---|---|
| 1 | 2,887 | 2,285 | 0,291 | 59,2 % |
| 2 | 2,324 | 1,651 | 0,259 | 63,4 % |
| 3 | 1,931 | 1,232 | 0,211 | 68,4 % |
| 4 | 1,616 | 1,012 | 0,201 | 74,4 % |
| 5 | 1,432 | 0,954 | 0,169 | 77,0 % |
| 6 | 1,211 | 0,677 | 0,180 | 79,0 % |
| 7 | 1,075 | 0,599 | 0,151 | 80,1 % |
| 8 | 1,014 | 0,718 | 0,142 | 80,8 % |

Mejor paso individual: paso 393, perdida 0,599, precision de token 88,4 %.

## Requisitos de hardware

- VRAM estimada: en fp32 (pesos publicados) rondaria 0,3 GB para pesos mas el estado de inferencia; con cuantizaciones de 8 o 4 bits quedaria por debajo de 0,2 GB. El dato exacto no esta publicado, la estimacion se deriva de los 69,1 M de parametros.
- GPU recomendadas: cualquier GPU de consumo moderna sirve; el autor entreno en NVIDIA H100, lo que indica que una A100, H100 o RTX 4090 estan sobradamente dimensionadas.
- Cabe en GPU de consumo: si, en cualquier tarjeta con al menos 2 GB de VRAM, incluidas RTX 30/40, GTX 16 y portatiles con GPU integrada de gama actual.
- Opciones de despliegue: transformers (biblioteca declarada) y endpoints de Hugging Face (tag endpoints_compatible). No se ha publicado compatibilidad verificada con vLLM, llama.cpp, Ollama ni TGI; la arquitectura MoA, ajena al stack estandar, puede requerir implementacion propia en servidores de inferencia.
- Latencia y throughput: no disponibles. Conviene tener en cuenta el coste de la atencion metrica con 64 cabezas y 4 rutas, y la mezcla en la cabeza LM, que pueden ser mas caros que una atencion estandar a igual numero de parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| DiscoverLM-70M | 69,1 M | 1.024 | MoA, router top-2, BlackHoleRoPE | cc | no |
| GPT-2 small (referencia de la misma escala) | 124 M | 1.024 | Transformer estandar con RoPE/abs | no disponible | no en la informacion disponible |
| SmolLM2-135M | 135 M | 2.048 | Transformer denso | no disponible en la informacion | no en la informacion disponible |
| MobileLLM-125M | 125 M | 2.048 | Transformer profundo y estrecho | no disponible en la informacion | no en la informacion disponible |

La comparativa con modelos de la misma categoria no puede sustentarse con datos de benchmark, ya que DiscoverLM-70M no ha publicado evaluaciones estandar. A igualdad de escala, su diferencia principal es arquitectonica: enrutado disperso top-2, atencion por distancia de Mahalanobis con garantia de desigualdad triangular y una cabeza LM con mezcla propia, frente al transformer denso convencional.

## Limitaciones y advertencias

- Entrenamiento muy corto: 262.144 tokens y 512 pasos son insuficientes para un modelo de proposito general. La calidad esperada en tareas abiertas sera baja pese a la precision de token del 80,8 % sobre los datos de SFT, que puede reflejar sobreajuste a esos tres conjuntos.
- Unicamente ingles: la model card declara solo el idioma en; no hay soporte multilingue.
- Contexto de 1.024 tokens: insuficiente para documentos largos, conversaciones extensas o razonamiento con cadenas largas.
- Riesgo de alucinacion alto por tamano y presupuesto de entrenamiento reducidos; no se han publicado evaluaciones de factualidad ni de seguridad.
- Sesgos no evaluados: no hay informacion sobre sesgos de genero, etnia u otros, ni sobre filtrado de contenido.
- Arquitectura personalizada: las rutas MoA, BlackHoleRoPE y HyperFFN no forman parte del stack estandar de transformers; cabe esperar problemas de compatibilidad con motores de inferencia optimizados y con cuantizacion, y requiere revisar el codigo del autor.
- Licencia Creative Commons sin version especificada en la informacion disponible: antes de un uso comercial conviene confirmar las condiciones exactas del termino "cc" declarado por el autor.
- Terminos de la model card ajenos a especificaciones verificables: expresiones como "The geometry is enforced, not hoped for" son afirmaciones del autor, no resultados medidos.
- El tag sft indica un modelo afinado, no un modelo base preentrenado con corpus masivo; su utilidad como base para fine-tuning adicional es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
