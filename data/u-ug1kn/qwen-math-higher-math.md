# U-Ug1kn/qwen-math-higher-math

## Resumen

Qwen2.5-Math-1.5B-HigherMath es un ajuste fino del modelo Qwen2.5-Math-1.5B-Instruct de Alibaba, publicado por el usuario U-Ug1kn en Hugging Face. Se distribuye unicamente como archivo GGUF cuantizado en Q4_K_M, pensado para inferencia en CPU y en hardware de consumo. El objetivo del ajuste no es mejorar la precision matematica del modelo base, sino fijar una convencion de salida concreta: razonamiento paso a paso, LaTeX para las expresiones y la respuesta final encerrada en una etiqueta de respuesta en caja.

El modelo se entreno sobre 1.500 ejemplos del dataset AI-MO/NuminaMath-CoT, orientados a problemas de estilo universitario: calculo, algebra lineal, ecuaciones diferenciales ordinarias, series y probabilidad. Es un modelo pequeno (1.543.714.304 parametros, aproximadamente 1,5 mil millones) con una ventana de contexto nativa de 4.096 tokens y licencia Apache 2.0.

Su relevancia practica es acotada pero clara: ofrece un generador de soluciones matematicas con formato predecible y verificable, ejecutable en un portatil sin GPU, lo que facilita el parseo automatico de respuestas mediante coincidencia de llaves y la verificacion con herramientas como math-verify. El propio autor advierte que no es un asistente general, ni un modelo de codigo, ni un modelo que lidere benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (28 capas, hidden 1536, FFN 8960) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens nativos, sin configuracion de RoPE scaling |
| Tipos de cuantizacion | Q4_K_M (general.file_type = 15); no se publican otras variantes |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero qwen-math-q4_k_m.gguf, 986.047.936 bytes) |

Otros datos verificados del GGUF: atencion con 12 cabezas y 2 cabezas KV (GQA), dimension de cabeza 128, vocabulario de 151.936 tokens, RoPE con theta = 10000 sin metadatos de escalado, token EOS 151645 (`<|im_end|>`), token de padding 151665 heredado del conversor y campo `general.name` con valor "Qwen Math Merged". Hash SHA256 del archivo: `68ab90816945626aed4320d37a2f41300a7e9117aa01b0b5715cb090d9f4124e`.

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2 estandar en su variante de 1,5 B: un transformer decoder-only denso con 28 capas, atencion multi-cabeza con group query attention (12 cabezas de consulta y 2 de clave-valor), normalizacion RMSNorm y embeddings rotatorios. El modelo base, Qwen2.5-Math-1.5B-Instruct, fue entrenado por Alibaba con un enfoque de razonamiento matematico que incluye razonamiento integrado con herramientas (tool-integrated reasoning), es decir, capacidad de invocar Python o calculadora durante la resolucion. El ajuste fino de U-Ug1kn parte de ese modelo y lo especializa en un unico formato de salida.

El entrenamiento consistio en 1.500 ejemplos de NuminaMath-CoT con una convencion de salida fija: razonamiento paso a paso, LaTeX para las matematicas y respuesta final en una etiqueta de respuesta en caja. El autor verifico que 142 de los 338 tensores del GGUF resultante son identicos bit a bit a los del modelo base convertido a la misma cuantizacion, lo que confirma que el ajuste modifica solo una parte de los pesos. No se documentan datos sobre numero total de tokens de entrenamiento, composicion exacta del dataset mas alla de la referencia a NuminaMath-CoT, ni uso de RLHF o DPO en esta etapa de ajuste. Tampoco se menciona ninguna innovacion arquitectonica adicional: no hay decodificacion especulativa, atencion lineal ni mecanismos hibridos.

## Capacidades

- Generacion de soluciones matematicas paso a paso en ingles, con notacion LaTeX.
- Cierre de la respuesta final en una etiqueta de respuesta en caja, lo que facilita el parseo automatico.
- Cobertura de calculo diferencial e integral, algebra lineal (valores propios, matrices), ecuaciones diferenciales ordinarias, series y convergencia, y probabilidad con razonamiento bayesiano.
- Razonamiento de cadena de pensamiento (chain-of-thought) explicito y extenso: las soluciones pueden alcanzar aproximadamente 1.800 tokens generados.
- No soporta tool calling ni function calling en esta variante; el prompt de sistema recomendado prohibe explicitamente el uso de Python, calculadora o herramientas externas.
- No es un modelo de codigo ni un asistente general conversacional.
- Capacidad multilingue practicamente nula: ante una pregunta en ruso, la salida no contiene ningun caracter cirilico y responde en ingles.
- No dispone de modo thinking separado, vision, audio ni otras capacidades especiales.

## Casos de uso

- Generacion de soluciones para plataformas de ejercicios matematicos: el modelo produce soluciones paso a paso con LaTeX y respuesta final en etiqueta de caja, de modo que un backend puede extraer la respuesta con coincidencia de llaves equilibradas y verificarla con math-verify. Es adecuado porque el formato es estable y predecible incluso con decodificacion greedy.
- Evaluacion automatica de problemas universitarios: en un pipeline de correccion, el modelo puede generar la solucion de referencia de un problema de calculo o algebra lineal y compararla con la respuesta del alumno mediante una herramienta de verificacion simbolica, evitando falsos negativos por diferencias de notacion como `1/2` frente a `\frac{1}{2}`.
- Asistente de estudio sin conexion: al ejecutarse en CPU con aproximadamente 1,2 GB de RAM, puede desplegarse en un portatil o en un equipo sin GPU para resolver dudas de matematicas de nivel universitario en entornos sin acceso a la nube.
- Generacion de material docente: produccion de soluciones detalladas y con notacion consistente para apuntes, boletines de ejercicios o bancos de problemas, con la ventaja de que el formato LaTeX permite renderizado directo.
- Prototipado de sistemas de razonamiento matematico: por su tamano reducido y su licencia Apache 2.0, sirve como componente de bajo coste en pruebas de concepto de pipelines de razonamiento, antes de escalar a modelos mayores.
- Extraccion estructurada de respuestas en entornos educativos: dado que la respuesta final siempre va en la etiqueta de caja, un sistema de gestion de aprendizaje puede registrar la respuesta del modelo como campo estructurado sin necesidad de un segundo modelo extractor.
- Analisis de convergencia de series y problemas de probabilidad: el modelo ha demostrado en la comprobacion del autor resolver correctamente problemas de convergencia de series y de probabilidad bayesiana con sensibilidad y especificidad, utiles en cursos introductorios de analisis y estadistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la informacion disponible. El autor indica explicitamente que las cifras de evaluacion provienen de una unica ejecucion no emparejada y que no deben considerarse un resultado.

La unica evidencia empirica es una comprobacion manual de 6 problemas con decodificacion greedy (temperatura 0, semilla 0), en CPU (AMD Ryzen 7 5700G, 8 nucleos), con Ollama 0.40.16 y contexto de 4.096 tokens:

| Problema | Correcto | Tokens generados | Etiqueta de caja extraible |
|---|---:|--:|:-:|
| Derivada de x^3 ln x | si | 397 | si |
| Integral de x e^{2x} dx | si | 642 | si |
| Valores propios de [[2,1],[1,2]] | si | 475 | si |
| Bayes: sensibilidad 99 %, especificidad 95 %, prevalencia 1 % | si | 556 | si |
| Convergencia de la serie de n!/n^n | si | 713 | si |
| Integral de superficie sobre el cubo unitario (teorema de la divergencia y rederivacion cara a cara) | si | 1.788 | si |

Rendimiento medido en el mismo equipo: 17,8 a 19,7 tokens por segundo, entre 23 y 45 segundos por problema y aproximadamente 1,2 GB de RAM con contexto de 4.096 tokens. Esta muestra de 6 casos no constituye una evaluacion estadisticamente significativa.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: aproximadamente 1,2 GB de memoria residente con contexto de 4.096 tokens en cuantizacion Q4_K_M; el fichero en disco ocupa 986 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer con al menos 2 GB de VRAM puede alojarlo, pero no se publican mediciones en GPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, aunque el caso de uso documentado es CPU.
- Opciones de despliegue: llama.cpp y Ollama (probado con Ollama 0.40.16); el formato GGUF es compatible con otros runners basados en llama.cpp. No se documenta soporte para vLLM ni TGI, que trabajan preferentemente con pesos safetensors.
- Latencia y throughput estimados: 17,8 a 19,7 tokens por segundo en CPU de 8 nucleos, con 23 a 45 segundos por problema en la muestra medida.
- Parametros de ejecucion recomendados por el autor: temperatura 0, num_ctx 4096, num_predict 3584 y semilla 0; el limite de 2.048 tokens de generacion trunca las soluciones largas.
- Nota sobre contexto: no conviene configurar num_ctx por encima de 4.096, ya que el GGUF no incluye configuracion de RoPE scaling y el modelo extrapolaria fuera de las posiciones entrenadas, degradando la coherencia. Con contexto de 4.096 tokens conviene reservar unos 3.500 tokens para la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B-HigherMath (este modelo) | 1,5 B | 4.096 | GGUF Q4_K_M | Apache 2.0 | Ajuste fino de formato sobre NuminaMath-CoT; solo ingles; sin herramientas |
| Qwen2.5-Math-1.5B-Instruct (modelo base) | 1,5 B | 4.096 | safetensors y otras conversiones | Apache 2.0 | Entrenado para razonamiento matematico con herramientas integradas; el ajuste no aporta ventaja de precision declarada |
| Qwen2.5-Math-7B-Instruct | 7 B | 4.096 | safetensors y GGUF de terceros | Apache 2.0 | Mayor capacidad y coste de inferencia; requiere mas memoria que el modelo de 1,5 B |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, formato y licencia. El propio autor senala que el ajuste no reclama ninguna ventaja de precision frente al modelo base.

## Limitaciones y advertencias

- Solo ingles: las preguntas en otros idiomas se responden en ingles, sin traduccion; no se debe esperar soporte multilingue.
- Riesgo de alucinacion en problemas fuera de la distribucion de entrenamiento: el ajuste se hizo sobre 1.500 ejemplos y el autor no reclama ventaja de precision frente al modelo base.
- Sin herramientas: el modelo no puede usar Python, calculadora ni ninguna herramienta externa en esta variante; para problemas que requieran computo simbolico pesado, la solucion puede contener errores aritmeticos.
- Contexto limitado a 4.096 tokens nativos y sin RoPE scaling: configurar valores superiores degrada la coherencia, y las soluciones largas (hasta aproximadamente 1.800 tokens) consumen buena parte del presupuesto de contexto.
- Token de padding heredado (151665) incorrecto para inferencia por lotes con padding; es inocuo en inferencia de un solo flujo.
- Verificacion de respuestas: la comparacion de cadenas simples marca como incorrectas respuestas validas por diferencias de notacion; es necesario usar math-verify o un comparador simbolico.
- El autor declara explicitamente que no es un asistente general ni un modelo de codigo, y que no lidera benchmarks de matematicas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset NuminaMath-CoT antes de un despliegue en produccion.
- La model card advierte de que las cifras de evaluacion provienen de una unica ejecucion no emparejada y no deben interpretarse como resultado de benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/U-Ug1kn/qwen-math-higher-math
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Herramienta de verificacion matematica: https://github.com/huggingface/Math-Verify
- Paper de referencia citado en los tags (arXiv 2409.12122): https://arxiv.org/abs/2409.12122
