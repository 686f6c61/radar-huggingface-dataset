# YuxiangLu/MinRSI-1.5B

## Resumen

MinRSI-1.5B es una coleccion de adaptadores LoRA publicada por YuxiangLu como material reproducible del articulo *Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits*. No es un modelo base al uso, sino un conjunto de 97 checkpoints de fin de generacion procedentes de ocho ejecuciones de aprendizaje por refuerzo sobre el backbone Qwen2.5-Math-1.5B. El objetivo es estudiar la auto-mejora recursiva longitudinal en razonamiento matematico: como evoluciona la politica a lo largo de generaciones sucesivas, cuando aparece y desaparece el andamiaje autonomo (uso de bloques de codigo Python) y donde estan los limites de estabilidad del proceso.

Tecnicamente, cada checkpoint es un adaptador LoRA de rango 32 (alpha 64, dropout cero) con 36.929.536 parametros en FP32, entrenado con Dr. GRPO. Tres ejecuciones "Text" aprenden sin interprete de Python; tres ejecuciones "Online TIR" reciben retroalimentacion real de un interprete durante el aprendizaje; y dos ejecuciones adicionales sirven como controles (muestreo uniforme y reasignacion de recompensas dentro del grupo). El repositorio ocupa 14,3 GB en total.

Su relevancia es metodologica: permite a investigadores comparar una generacion con la anterior, con la rama hermana de la misma semilla o con un control de recompensa o curriculum, usando pesos originales byte a byte. Los resultados publicados en la model card cuantifican la trayectoria en forma de U invertida del uso de codigo y la divergencia de estrategias segun el acceso a ejecucion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Math-1.5B) con adaptadores LoRA (PEFT) |
| Parametros totales | 1.500 millones aprox. en el backbone; 36.929.536 por adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en las comparaciones externas congeladas (ventana separada); contexto nativo del backbone no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en FP32; el backbone se carga en BF16 en el ejemplo oficial) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); requiere el backbone Qwen2.5-Math-1.5B en revision `4a83ca6e4526a4f2da3aa259ec36c259f66b2ab2` |
| Rango LoRA / alpha / dropout | 32 / 64 / 0 |
| Tamano total del repo | 14.333.738.112 bytes (14,3 GB) |
| Checkpoints | 97, distribuidos en 8 ejecuciones de RL |

## Arquitectura y entrenamiento

El backbone es Qwen2.5-Math-1.5B, un transformer decoder-only especializado en matematicas. Sobre el se aplican adaptadores LoRA de rango 32 con alpha 64 y dropout cero, entrenados mediante Dr. GRPO (una variante de GRPO para aprendizaje por refuerzo con recompensas verificables). El entrenamiento parte de resultados matematicos verificados, no de preferencias humanas: la senal de recompensa es la correccion de la respuesta final.

El diseno experimental se organiza en ocho ejecuciones. Las tres ejecuciones "Dynamic Text" (semillas 1 a 3) cubren las generaciones R01 a R15 y aprenden sin interprete de Python. En R5, cada una de estas ejecuciones aporta un padre a una rama "Online TIR", que recibe retroalimentacion real del interprete durante el aprendizaje y cubre R06 a R17 (semilla 1) o R06 a R15 (semillas 2 y 3). Dos ejecuciones adicionales estudian el muestreo uniforme (R01-R15) y la reasignacion de recompensas dentro del grupo (R01-R05). Cada checkpoint conserva los bytes originales de los pesos, y el manifiesto `MODEL_MANIFEST.json` registra directorio, padre, digest del peso original, digest del fichero portable y configuracion LoRA de forma legible por maquina.

La innovacion tecnica central es el andamiaje autonomo emergente: la fraccion de respuestas que contienen bloques de codigo Python alcanza su maximo en R6, R5, R5 y R6 en las semillas 1-3 de Text dinamico y en Uniform, respectivamente, y cae entre 19,26 y 29,16 puntos porcentuales hacia R15 mientras la precision sigue subiendo. Es decir, el modelo aprende a usar herramientas y luego las abandona parcialmente a medida que internaliza la estrategia.

## Capacidades

- Generacion de texto y razonamiento matematico con respuestas de hasta 3.000 tokens de finalizacion en las evaluaciones congeladas.
- Uso autonomo de herramientas: genera bloques de codigo Python como andamiaje intermedio aunque no se le pida explicitamente (capacidad emergente del RL, no programada).
- Modo Tool-On / Tool-Off: el mismo adaptador Online puede operar con o sin acceso a interprete real, lo que permite medir el efecto de la ejecucion.
- Razonamiento multi-paso en problemas matematicos verificables.
- Aprendizaje por refuerzo con recompensas verificables (no RLHF clasico).
- No se documentan capacidades de vision, audio, tool calling estructurado tipo function calling ni agentes generales fuera del dominio matematico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre auto-mejora recursiva: cargar dos generaciones consecutivas (por ejemplo, Text Seed 2 en R04 y R05) y medir la deriva de la politica con el mismo prompt y decodificacion greedy, usando el manifiesto para verificar la cadena de padres.
- Estudio del andamiaje autonomo: comparar la tasa de respuestas con bloques de codigo entre R05 y R15 para reproducir la trayectoria en U invertida descrita en el articulo y analizar entropia de politica.
- Evaluacion del efecto del interprete: emparejar dentro de la misma semilla el adaptador Text y el Online TIR y medir la diferencia de precision con Tool-On y Tool-Off sobre el mismo conjunto de problemas.
- Reproduccion de articulos: el ejemplo de carga fija la revision del backbone y aplica el prompt de texto del paper con comprobacion de presupuesto de contexto y decodificacion greedy, lo que facilita la replicacion exacta.
- Analisis de estabilidad del RL: el par R16-R17 de la semilla 1 Online sirve para estudiar la degradacion tardia (uso real de herramienta sube de 4.720 a 5.025 de 5.292 problemas, pero las respuestas correctas caen de 3.865 a 3.581 con ejecucion y de 3.419 a 3.115 sin ella).
- Docencia y formacion: usar los controles de muestreo uniforme y recompensa barajada para ilustrar como la asignacion de recompensas afecta al aprendizaje (2.986 frente a 1.972 respuestas correctas en R5 partiendo ambos de 1.645/5.292).
- Auditoria de tecnicas de RL: comparar Dr. GRPO con LoRA rango 32 frente a otras configuraciones sobre el mismo backbone y el mismo conjunto de problemas matematicos.

## Benchmarks y rendimiento

Los datos disponibles son de evaluacion externa congelada sobre 14.810 problemas unicos validos, con decodificacion greedy y hasta 3.000 tokens de finalizacion, a la generacion R14:

| Configuracion (R14) | Precision greedy (3 semillas) |
|---|---|
| Text nativo | 67,40 % ± 0,75 pp |
| TIR zero-shot con el mismo prefijo | 69,46 % ± 0,83 pp |
| Online Tool-Off | 65,27 % ± 0,52 pp |
| Online Tool-On | 71,53 % ± 0,64 pp |

La dispersion indicada es la desviacion estandar muestral entre semillas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el backbone de 1.500 millones en BF16 ocupa aproximadamente 3 GB; con cache KV para 4.096 tokens y lotes pequenos, cabe holgadamente en 8 GB. Con cuantizacion de 4 bits del backbone (no publicada en el repo, pero aplicable con herramientas externas) cabria en 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia; A100 o H100 solo son necesarias para entrenamiento o evaluaciones a gran escala.
- Cabe en GPU consumer: si, en la mayoria de modelos con 8 GB o mas.
- Despliegue: el ejemplo oficial usa `transformers` con `attn_implementation="eager"` y `peft.PeftModel`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre un backbone estandar, seria tecnicamente posible fusionarlo y servirlo con vLLM o TGI, pero no esta verificado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision matematica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinRSI-1.5B (R14 Online Tool-On) | 1,5 B + LoRA 36,9 M | 4.096 en evaluacion | 71,53 % ± 0,64 pp (14.810 problemas) | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B (base) | 1,5 B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 aprox. | no disponible en esta ficha | MIT | Hugging Face |

La comparacion con alternativas de la misma categoria no puede completarse con datos verificados en la informacion proporcionada; los valores de contexto y precision de los modelos alternativos no estan disponibles aqui y no deben tomarse como cifras confirmadas.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es una coleccion de checkpoints de investigacion con 97 adaptadores; hay que elegir explicitamente generacion, semilla y rama.
- El rendimiento depende de la revision exacta del backbone (`4a83ca6e...`); usar otra revision invalida la reproducibilidad.
- Dominio limitado a matematicas verificables; no se documentan capacidades generales, de codigo de produccion ni multilingues.
- Riesgo de alucinacion en pasos intermedios: las trayectorias terminadas por presupuesto puntuan cero y los casos no resueltos permanecen en el denominador de precision confirmada, lo que puede infraestimar el rendimiento real.
- El feedback de herramienta consume presupuesto de finalizacion, lo que puede truncar razonamientos largos.
- La reasignacion de recompensas (shuffled-reward) muestra crecimiento medible incluso con senal corrupta, lo que advierte sobre la atribucion causal de mejoras en RL.
- La degradacion tardia R16-R17 (mas uso de herramienta, menos respuestas correctas) indica inestabilidad del proceso de auto-mejora a largo plazo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones; verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/YuxiangLu/MinRSI-1.5B
- Modelo base fijado: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B/tree/4a83ca6e4526a4f2da3aa259ec36c259f66b2ab2
- Manifiesto de checkpoints: `MODEL_MANIFEST.json` dentro del repositorio
- Resultados longitudinales internos: `results/internal_unified.csv` dentro del repositorio
- Resultados del paper: `results/paper_highlights.json` dentro del repositorio
