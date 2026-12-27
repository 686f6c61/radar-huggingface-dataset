# verycoololiver/Nanbeige4.3-3B-Korean-GGUF

## Resumen

Nanbeige4.3-3B-Korean-GGUF es una adaptacion al coreano del modelo Nanbeige/Nanbeige4.3-3B, un transformer "looped" de 3B de parametros (22 capas aplicadas dos veces, `num_loops=2`) desarrollado originalmente por Nanbeige con soporte solo para ingles y chino. La adaptacion, publicada por el usuario verycoololiver, anade capacidades en coreano mediante un ajuste fino con 2.000 ejemplos limpios de instrucciones, razonamiento y estilo de escritura en coreano, y se distribuye exclusivamente en formato GGUF cuantizado para su uso en llama.cpp, Ollama, LM Studio y PocketPal.

El modelo resuelve un problema concreto: el base model carecia de competencia en coreano, con tasas bajas de respuestas integramente en hangul y cierres defectuosos de las etiquetas think en tareas de razonamiento. Tras el ajuste, la evaluacion del autor reporta mejoras de +10 puntos porcentuales en KMMLU (36,7% a 46,7%) y +12 puntos en GSM8K-ko (28,0% a 40,0%), con una reduccion de la perdida en un split de evaluacion coreano de 2,2483 a 1,6225.

Su relevancia actual radica en que ofrece un modelo de razonamiento de ~4,17B de parametros con licencia Apache-2.0, cuantizaciones desde 2,24 GB (IQ4_XS) hasta 4,13 GB (Q8_0), y soporte de modo thinking, lo que permite desplegarlo en GPU de consumo, portatiles de 4 GB de VRAM e incluso telefonos moviles, con inferencia local en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (22 capas aplicadas 2 veces, `num_loops=2`) |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Nanbeige4.3-3B: un transformer de 22 capas que se ejecutan dos veces por token (`num_loops=2`), lo que duplica los slots de KV-cache por token (44 en lugar de 22). El autor preserva esta configuracion durante la cuantizacion con `llama.cpp` (commit `196ccf48fc73`). El ajuste se realizo con LoRA (`r=16`, `alpha=32`, `lr=5e-05`) sobre 2.000 ejemplos coreanos, durante 169,8 minutos en una Tesla T4; los pesos se fusionaron en FP16 antes de cuantizar. Existe tambien un adaptador LoRA F16 separado de 45,74 MiB para aplicar sobre el base GGUF sin descargar de nuevo los 2,4 GB del modelo completo.

Los datos de entrenamiento provienen integramente de conjuntos con licencias permisivas (MIT o Apache-2.0): `MarkrAI/KoCommercial-Dataset`, `heegyu/open-korean-instructions`, `coastral/korean-writing-style-instruct`, `HAERAE-HUB/KMMLU` y `kuotient/gsm8k-ko`. No se especifica el numero total de tokens de preentrenamiento del base model ni si hubo etapa de RLHF o DPO. El modelo soporta dos modos de inferencia: no-thinking rapido y modo thinking mediante etiquetas think.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento paso a paso en modo thinking (etiquetas think), con cierre correcto de la etiqueta mejorado hasta el 56,0% en GSM8K-ko.
- Resolucion de problemas matematicos e instrucciones (GSM8K-ko: 40,0% exact match).
- Conocimiento academico y profesional en coreano en seis materias evaluadas en KMMLU (historia, derecho, economia, informatica, psicologia y bienestar social).
- Escritura natural en coreano con estilo reducido de fuga de caracteres CJK chinos (0,0% de fuga medida).
- Conversacion multiturno (etiqueta `conversational`).
- Compatibilidad con llama.cpp, Ollama y LM Studio, incluida la ejecucion en movil via PocketPal.
- No se mencionan tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Asistente conversacional en coreano para atencion al cliente: el modelo responde con 52,0% de tasa de respuestas puras en hangul y 0,0% de fuga de caracteres chinos, lo que reduce la necesidad de postprocesado linguistico en produccion.
- Tutoria academica en materias coreanas: con 46,7% de exact match en KMMLU (y hasta 70,0% en economia), es apto para generar preguntas de repaso, explicaciones y resumenes de derecho, historia o informatica.
- Resolucion asistida de problemas matematicos: el modo thinking y el 40,0% en GSM8K-ko permiten integrarlo en cuadernos de ejercicios o plataformas de practica escolar con justificaciones paso a paso.
- Escritura de contenido editorial en coreano: los datos de estilo de escritura (`korean-writing-style-instruct`) permiten redactar articulos, correos y publicaciones con tono natural, usando la cuantizacion Q6_K si se prioriza fidelidad.
- Prototipado local en portatiles o moviles: con IQ4_XS (2,24 GB) o Q4_K_M (2,40 GB) se despliega en un portatil de 4 GB de VRAM o un telefono con PocketPal para demos offline sin conexion a la nube.
- Bot de razonamiento embebido en aplicaciones de escritorio: Ollama y LM Studio permiten una instalacion de una linea (`ollama run hf.co/verycoololiver/Nanbeige4.3-3B-Korean-GGUF:Q4_K_M`), adecuada para integraciones con interfaz de linea de comandos o plugins.
- Fine-tuning posterior de bajo coste: al ser Apache-2.0 y disponer de un adaptador LoRA de 45,74 MiB, se puede ajustar a dominios concretos (legal, sanitario) sobre el base GGUF sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Evaluacion determinista (`do_sample=False`) del autor sobre 60 preguntas oficiales de KMMLU (6 materias), 25 problemas retenidos de GSM8K-ko y un split coreano retenido de 100 filas:

| Metrica | Base Nanbeige4.3-3B | Ajuste coreano | Delta |
|---|---:|---:|---:|
| KMMLU 6 materias (exact match) | 36,7% (22/60) | 46,7% (28/60) | +10,0% |
| GSM8K-ko coreano (exact match) | 28,0% (7/25) | 40,0% (10/25) | +12,0% |
| Tasa de respuesta pura en coreano (0% fuga CJK, >=55% hangul) | 48,0% | 52,0% | +4,0% |
| Fuga de caracteres CJK chinos | 0,0% | 0,0% | 0,0% |
| Cierre limpio de la etiqueta think (GSM8K-ko) | 48,0% | 56,0% | +8,0% |
| Perdida en split coreano retenido (100 filas) | 2,2483 | 1,6225 | -0,6258 |

Desglose por materia en KMMLU:

| Materia KMMLU | Base | Ajuste coreano | Delta |
|---|---:|---:|---:|
| Korean-History | 30,0% (3/10) | 40,0% (4/10) | +10,0% |
| Law | 40,0% (4/10) | 50,0% (5/10) | +10,0% |
| Economics | 40,0% (4/10) | 70,0% (7/10) | +30,0% |
| Computer-Science | 40,0% (4/10) | 50,0% (5/10) | +10,0% |
| Psychology | 40,0% (4/10) | 40,0% (4/10) | 0,0% |
| Social-Welfare | 30,0% (3/10) | 30,0% (3/10) | 0,0% |

No se han publicado resultados de benchmarks comparativos frente a modelos externos (Llama, Qwen, EXAONE) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: con Q4_K_M (2,40 GiB) se puede ejecutar en GPU con 4-8 GB; con Q8_0 (4,13 GB) o Q6_K (3,19 GB) se recomienda 8 GB o mas.
- Consumo de KV-cache: el autorecomienda usar `-fa on -ctk q8_0 -ctv q8_0` en GPU de 4-8 GB porque `num_loops=2` duplica los slots del KV-cache (44 por token) y estas flags reducen su memoria aproximadamente a la mitad.
- Consumidor: cabe en portatiles de 4 GB con IQ4_XS (2,24 GB) y en telefonos via PocketPal; tambien en GPUs de escritorio tipo RTX 3090/4090 con margen amplio.
- Servidores: validado en una Tesla T4 de 16 GB; modelos superiores (A100, H100) no tienen cifras publicadas.
- Rendimiento medido en 1x Tesla T4 16 GB con `llama-bench` (llama.cpp b13467, CUDA 12.8, `-ngl 99 -fa 1 -r 3`): con Q4_K_M, prefill `pp512` de 1.109,9 ± 4,8 tok/s y decodificacion `tg128` de 27,11 ± 0,13 tok/s.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, PocketPal y el adaptador LoRA sobre GGUF base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Korean-GGUF (este) | ~4,17B | No disponible | Apache-2.0 | GGUF | Ajuste coreano, KMMLU 46,7%, GSM8K-ko 40,0% |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B | No disponible | Apache-2.0 | No disponible | Base EN/ZH; KMMLU 36,7%, GSM8K-ko 28,0% |
| Alternativas de 3B con soporte coreano | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativa frente a Llama, Qwen o EXAONE en la informacion |

La diferencia frente al modelo base es el unico punto de comparacion directa documentado.

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos especificos; al entrenarse con 2.000 ejemplos de datasets publicos coreanos, puede heredar sesgos de esas fuentes.
- Alucinacion: el modelo mantiene una tasa de exact match de 46,7% en KMMLU y 40,0% en GSM8K-ko, por lo que en tareas factuales o matematicas debe tratarse como asistente, no como fuente de verdad.
- Cierre de la etiqueta think: solo el 56,0% de las respuestas GSM8K-ko cierran correctamente la etiqueta; en produccion conviene un postprocesado que fuerce el cierre.
- Tasa de respuesta pura en coreano del 52,0%: el resto de respuestas mezcla parcialmente otros idiomas o caracteres no hangul, aunque la fuga de CJK chino medida sea 0,0%.
- Contexto: no se ha especificado la ventana maxima oficial; el ejemplo de uso fija `-c 8192` y el KV-cache duplicado puede limitar ventanas largas en GPU pequeñas.
- Evaluacion limitada: 60 preguntas de KMMLU y 25 de GSM8K-ko es una muestra pequena, por lo que las cifras tienen mayor varianza que una evaluacion completa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio y los bundles GGUF son solo de inferencia por llama.cpp; no se recomienda usarlo como base para reentrenamiento completo sin revisar los terminos derivados del base.
- Produccion: el formato GGUF no expone tool calling nativo en la documentacion; para pipelines de agentes habria que usar la model card del base o adaptar la plantilla de chat manualmente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-GGUF
- Adaptador LoRA complementario: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-LoRA
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Guia del autor: https://obstudio.org/models/nanbeige-4.3-3b-korean/
- Indice de modelos abiertos del autor: https://obstudio.org/models/
- Dataset MarkrAI/KoCommercial-Dataset: https://huggingface.co/datasets/MarkrAI/KoCommercial-Dataset
- Dataset heegyu/open-korean-instructions: https://huggingface.co/datasets/heegyu/open-korean-instructions
- Dataset coastral/korean-writing-style-instruct: https://huggingface.co/datasets/coastral/korean-writing-style-instruct
