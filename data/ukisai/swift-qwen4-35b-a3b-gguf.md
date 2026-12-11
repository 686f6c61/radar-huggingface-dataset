# ukisai/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift Qwen4-35B-A3B es un derivado de razonamiento eficiente del modelo Qwen4-35B-A3B de Qwen, desarrollado por UkisAI. Su propuesta central es reducir de forma drástica el numero de tokens de razonamiento generados (un 54,2 % menos en la mediana y un 48,2 % menos en la media, medido en Terminal-Bench 2.1) sin sacrificar calidad, e incluso mejorando los resultados del modelo base en tareas de codigo, matematicas, seguimiento de instrucciones y uso de agentes. La version publicada en este repositorio es una cuantizacion GGUF pensada para inferencia con llama.cpp.

El modelo parte de una arquitectura MoE con atencion hibrida, con 35.896.231.808 parametros totales y, segun el nombre del modelo, 3.000 millones de parametros activos por token (configuracion A3B). El pipeline declarado es image-text-to-text, lo que indica soporte de entrada de imagen ademas de texto. La licencia es Apache 2.0, lo que facilita su uso comercial.

Su relevancia actual radica en el problema del "sobrepensamiento" de los modelos de razonamiento: generar cadenas de pensamiento excesivamente largas encarece la inferencia y aumenta la latencia sin mejorar la precision. Swift Qwen4-35B-A3B ataca ese problema penalizando tokens de alta entropia asociados a razonamiento patologico, en lugar de premiar directamente respuestas cortas, y mantiene el anclaje de las capas de atencion para no degradar tareas agenticas de horizonte largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (derivado de Qwen4-35B-A3B) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3.000 millones (configuracion A3B, segun denominacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples; el repositorio incluye ficheros GGUF, con uso de imatrix segun tags) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 879,4 GB con multiples ficheros); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) y atencion hibrida, heredado de Qwen4-35B-A3B. Sobre esa base, UkisAI aplica un post-entrenamiento que combina destilacion on-policy contextual (paper arXiv 2608.07935) con "adaptive entropy-sparing" (paper arXiv 2611.11901) para razonamiento eficiente. La innovacion principal es la destilacion on-policy con modulos desacoplados, adaptada a la arquitectura MoE con atencion hibrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y se busca ganancia en matematicas y codigo, mientras que las capas de atencion se anclan con la KL del modelo base para preservar y mejorar la precision agentica de horizonte largo.

El enfoque de eficiencia no premia directamente cadenas de razonamiento mas cortas, sino que identifica los tokens de alta entropia ligados a sobrepensamiento patologico y los penaliza. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), orientado a reducir tokens de razonamiento.
- Codigo y matematicas: mejoras reportadas de +7,1 pp en LiveCodeBench y +1,3 pp en AIME 2026 frente al base.
- Razonamiento agentico y uso de terminal: +7,0 pp en Terminal-Bench 2.1.
- Ingenieria de software agentica: +1,2 pp en DeepSWE v1.1.
- Entrada de imagen ademas de texto (pipeline image-text-to-text).
- Seguimiento de instrucciones mejorado respecto al modelo base.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible (los tags incluyen "agentic" y "endpoints_compatible").
- Capacidades multilingues: no disponibles.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo esta optimizado para Terminal-Bench 2.1 y reduce tokens de razonamiento, lo que abarata y acelera bucles agenticos de ejecucion de comandos con verificacion iterativa.
- Generacion de codigo en produccion: las ganancias en LiveCodeBench y DeepSWE lo hacen adecuado para pipelines de CI/CD donde se generan parches o tests y se valida su ejecucion.
- Razonamiento matematico asistido: util en entornos de resolucion de problemas (AIME 2026) donde se necesita precision con menor coste por consulta gracias a la reduccion de tokens de pensamiento.
- Despliegue local con llama.cpp: al publicarse en GGUF, permite ejecutar el modelo en estaciones de trabajo y servidores sin GPU de datacenter, con cuantizaciones ajustadas mediante imatrix.
- Asistentes de codigo con entrada de imagen: al soportar image-text-to-text, puede analizar capturas de pantalla de errores, diagramas o interfaces junto con texto para diagnosticar problemas.
- Evaluacion comparativa de eficiencia de razonamiento: sirve como referencia para investigar tecnicas de reduccion de tokens de pensamiento manteniendo calidad.
- Atencion tecnica especializada: conversaciones multi-turno sobre documentacion o incidencias tecnicas, aunque la longitud de contexto no esta confirmada.

## Benchmarks y rendimiento

Resultados reportados por el autor comparando el modelo base Qwen4-35B-A3B con Swift Qwen4-35B-A3B. Las puntuaciones de un solo turno son medias de cinco semillas (0-4). La tabla original esta truncada en la informacion disponible; se recogen los datos explicitamente citados en el texto.

| Benchmark | Base | Swift | Cambio en puntuacion | Reduccion de tokens (media) |
|---|---|---|---|---|
| Terminal-Bench 2.1 | no disponible | no disponible | ~+7,0 pp | 48,2 % (media); 54,2 % (mediana) |
| LiveCodeBench | no disponible | no disponible | +7,1 pp | no disponible |
| AIME 2026 | no disponible | no disponible | +1,3 pp | no disponible |
| DeepSWE v1.1 | no disponible | no disponible | +1,2 pp | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35.896 millones de parametros totales, una cuantizacion de 4 bits requiere del orden de 18-20 GB de VRAM solo para pesos, mas overhead de contexto y cache KV; las cuantizaciones de 8 bits rondarian los 36-38 GB. Estos calculos son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encajan GPU de datacenter (A100 80 GB, H100) y, en cuantizaciones bajas, GPU de consumo de gama alta con 24 GB o mas.
- Cabe en GPU de consumo: probable en cuantizaciones de 4 bits o inferiores en GPU con 24 GB o mas, aunque no esta confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otras opciones como vLLM, TGI u Ollama no estan confirmadas para esta version cuantizada.
- Latencia y throughput: no disponibles. La reduccion de tokens de razonamiento (48,2 % de media) deberia traducirse en menor latencia y coste por consulta, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift Qwen4-35B-A3B | 35,9 B totales / 3 B activos (MoE) | no disponible | Apache 2.0 | Version eficiente en tokens de razonamiento; este repo es GGUF |
| Qwen4-35B-A3B (base) | 35,9 B totales / 3 B activos (MoE) | no disponible | no disponible | Modelo de referencia; Swift lo supera en benchmarks citados con menos tokens |
| Otras alternativas | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La ficha se basa en la model card del autor; los benchmarks no han sido verificados de forma independiente.
- El repositorio tiene 0 descargas y solo 3 likes en el momento de la consulta: es un lanzamiento muy reciente y poco validado por la comunidad.
- La tabla de benchmarks de la model card esta truncada en la informacion disponible; faltan las puntuaciones absolutas por modelo.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- Riesgo de alucinacion: inherente a los modelos de razonamiento; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- La reduccion de tokens de razonamiento puede afectar a tareas que requieren cadenas de pensamiento muy largas; conviene validar en el dominio concreto.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el fichero LICENSE del modelo base y las condiciones de los componentes heredados.
- El tamano del repositorio (879,4 GB) implica costes de almacenamiento y descarga considerables si se quieren todas las cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo base (post-entrenado): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de UkisAI: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Configuraciones de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Paper de destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Demo en video: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/resolve/main/swift-qwen4-demo-7x.mp4
