# robotdad/telltale-inkling-2-mini-v1.0

## Resumen

Telltale Inkling v1.0 es un adaptador LoRA experimental para deteccion de texto generado por IA en ingles, desarrollado por robotdad sobre el modelo base thinkingmachines/Inkling-2-Mini. El adaptador anade una cabeza de clasificacion y una GRU bidireccional para refinar fronteras de resaltado a nivel de palabra, con el objetivo de localizar fragmentos insertados por IA dentro de documentos mayoritariamente humanos. Se distribuye como un archivo safetensors de pequeno tamano (90.178 valores FP32) que debe combinarse con el checkpoint base de aproximadamente 20 GB.

El modelo es relevante en el contexto de la investigacion sobre deteccion de contenido sintetico, ya que propone un enfoque de deteccion a nivel de palabra (word-level highlighting) en lugar de una probabilidad global de documento. Su diseno esta pensado exclusivamente para investigacion y educacion: el propio autor advierte explicitamente que no debe usarse para decisiones de evaluacion academica, disciplina, empleo, publicacion o autenticacion. La licencia MIT cubre las contribuciones originales de Telltale, mientras que el checkpoint base tiene licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 8) sobre transformer Inkling-2-Mini + cabeza de lectura por palabra + GRU bidireccional |
| Parametros totales | 90.178 valores FP32 en el adaptador (86.016 parametros de actualizacion entrenados); checkpoint base de aproximadamente 20 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; requiere minimo 64 palabras por documento |
| Tipos de cuantizacion | no disponible (adaptador en FP32; base en BF16 en configuracion DGX Spark) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT para contribuciones originales; Apache 2.0 para el checkpoint upstream |
| Formato de pesos | safetensors (detector.safetensors) + detector.json con revision base, umbrales, reglas de region y hash de tensores |

## Arquitectura y entrenamiento

El adaptador aplica actualizaciones LoRA de rango 8 (A0/B0 y A1/B1) sobre los bloques 15 y 17 del modelo base Inkling-2-Mini, aplicadas en tres visitas con escala 2. Sobre esas representaciones se anade una cabeza de lectura (pass-three readout) con sesgo que puntua palabras, seguida de una GRU bidireccional y una capa de salida que refinan las fronteras de los resaltados. Los 86.016 parametros de actualizacion se entrenaron durante una pasada sobre 72.878 ejemplos; la cabeza de lectura y la GRU se ajustaron en una fase anterior.

El modelo base Inkling-2-Mini (thinkingmachines) se descarga por separado (aproximadamente 20 GB). El adaptador no es compatible con cargadores estandar de chat ni de PEFT: requiere el codigo personalizado del proyecto Telltale (modulo prose_detector.inkling) con backend mlx para Apple silicon o cuda para la configuracion DGX Spark probada. La regla por defecto es adaptive2, aunque el codigo expone tambien los ajustes original, peak, sustained y adaptive mas permisivo.

## Capacidades

- Deteccion a nivel de palabra de fragmentos generados por IA dentro de texto en ingles, devolviendo intervalos de palabras semiabiertos y recuentos.
- Clasificacion de texto (text-classification) y etiquetado de tokens (token-classification) mediante el adaptador.
- Localizacion de inserciones construidas de IA y de mezclas redactadas en contexto.
- Umbrales y reglas de region configurables via detector.json (regla adaptive2 por defecto).
- Requiere un minimo de 64 palabras de entrada.
- No proporciona probabilidad de autoria a nivel de documento.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion academica sobre deteccion de texto sintetico: el modelo permite estudiar la localizacion de inserciones de IA a nivel de palabra, con paneles de evaluacion documentados en el estudio del proyecto.
- Analisis forense de documentos en entornos de laboratorio: permite senalar regiones sospechosas en articulos de revista o entradas de blog para revision humana posterior, con tasas de falsos positivos medidas de 11/150 en articulos de revista y 2/600 en blogs.
- Evaluacion comparativa de detectores: sirve como linea base frente a Telltale v1.1 (Ettin 400M) para medir cobertura de palabras de IA (78,66 % frente a 67,41 %) y falsos positivos en documentos humanos (2/1.712 frente a 5/1.712).
- Educacion y formacion en tecnicas de deteccion: el codigo y los metodos publicados permiten reproducir el pipeline de entrenamiento y evaluacion en cursos de NLP.
- Auditoria de corpus de investigacion: para marcar fragmentos potencialmente generados en conjuntos de datos antes de su analisis, siempre con validacion humana.
- Experimentacion con adaptadores LoRA sobre modelos base grandes: el proyecto ilustra como anadir cabezas de clasificacion a nivel de token sobre un transformer preentrenado con un presupuesto de entrenamiento reducido (una pasada sobre 72.878 ejemplos).

## Benchmarks y rendimiento

| Medida | Telltale v1.1 | Inkling v1.0 adaptive2 |
|---|---:|---:|
| Inserciones de IA construidas encontradas | 86/384 | 200/384 |
| Mezclas redactadas en contexto encontradas | 188/227 | 179/227 |
| Palabras de IA cubiertas en esas mezclas | 67,41 % | 78,66 % |
| Palabras humanas marcadas en esas mezclas | 0,18 % | 0,31 % |
| Documentos humanos falsamente marcados (seis generos) | 5/1.712 | 2/1.712 |
| Articulos de revista falsamente marcados | 32/150 | 11/150 |
| Entradas de blog falsamente marcadas | 0/600 | 2/600 |

En sistemas de 128 GB, los escaneos en caliente de 1.000 palabras tardaron una mediana de 1,27 s en M4 Max y 4,07 s en DGX Spark con offload a CPU (esta ultima configuracion expande el checkpoint a BF16 y usa una implementacion de convolucion de respaldo). De 64 inserciones cortas en cada posicion, Inkling detecto 37 al inicio, tres en el medio y cero al final; la posicion de apertura y la redaccion del donante estan confundidas. Los paneles de evaluacion se usaron previamente en investigacion y algunos comparten fuentes; la configuracion por defecto se selecciono tras inspeccionar resultados. Las pruebas de inserciones cortas no validan la deteccion de parafraseo o ediciones.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa menos de 1 MB (90.178 valores FP32); el checkpoint base requiere aproximadamente 20 GB de almacenamiento y su inferencia en BF16 necesita del orden de 40 GB de memoria en GPU o memoria unificada.
- GPU recomendadas: configuracion probada en DGX Spark con backend cuda y offload a CPU; en Apple silicon se usa el backend mlx (probado en M4 Max con 128 GB).
- Cabe en GPU de consumo: no disponible; el modelo base de aproximadamente 20 GB no cabe en GPUs consumer de 24 GB en BF16 sin cuantizacion, y no se documentan recetas de cuantizacion para este adaptador.
- Opciones de despliegue: exclusivamente el codigo personalizado del proyecto Telltale (modulo prose_detector.inkling) con backend mlx o cuda; no es compatible con vLLM, llama.cpp, Ollama, TGI ni cargadores estandar de PEFT.
- Latencia y throughput: mediana de 1,27 s por escaneo de 1.000 palabras en M4 Max y 4,07 s en DGX Spark con offload a CPU, en condiciones de cache caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telltale Inkling v1.0 | Adaptador de 90.178 valores sobre base de aproximadamente 20 GB | no disponible (minimo 64 palabras) | 200/384 inserciones construidas; 2/1.712 documentos humanos falsamente marcados | MIT (adaptador) + Apache 2.0 (base) | Hugging Face (robotdad/telltale-inkling-2-mini-v1.0) |
| Telltale v1.1 (Ettin 400M) | 400M | no disponible | 86/384 inserciones construidas; 5/1.712 documentos humanos falsamente marcados | no disponible | Hugging Face (robotdad/telltale-ettin-400m-v1.1) |
| Detectores comerciales de IA | no disponible | no disponible | no disponible | propietaria | servicios comerciales |

El proyecto menciona que Telltale v1.1 con Ettin 400M es una linea base mas rapida y pequena, y que la aplicacion Telltale sigue usandola en lugar de Inkling v1.0. No se dispone de datos de benchmarks de otros detectores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental para investigacion y educacion unicamente; el autor prohibe explicitamente su uso para calificaciones, disciplina, mala conducta, empleo, publicacion o decisiones de autenticacion.
- Entrenado y evaluado con datos limitados: puede marcar texto humano y pasar por alto texto generado.
- Los resaltados no pueden establecer autoria; no se proporciona probabilidad de autoria a nivel de documento.
- Sesgo de posicion: de 64 inserciones cortas por posicion, detecto 37 al inicio, tres en el medio y cero al final; la posicion de apertura y la redaccion del donante estan confundidas.
- Las pruebas de inserciones cortas no validan la deteccion de parafraseo o ediciones.
- Los paneles de evaluacion se usaron previamente en investigacion, algunos comparten fuentes y la configuracion por defecto se selecciono tras inspeccionar resultados, lo que puede inflar las metricas reportadas.
- Solo soporta ingles; requiere al menos 64 palabras de entrada.
- No es compatible con cargadores estandar de chat ni de PEFT; requiere el codigo personalizado del proyecto y descargar el checkpoint base de aproximadamente 20 GB por separado.
- La licencia MIT cubre solo las contribuciones originales de Telltale; el checkpoint upstream tiene licencia Apache 2.0 y no se redistribuyen corpus de entrenamiento ni pesos base.
- En DGX Spark la configuracion probada usa offload a CPU, expansion a BF16 y una implementacion de convolucion de respaldo, lo que afecta a la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robotdad/telltale-inkling-2-mini-v1.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Telltale v1.1 (Ettin 400M): https://huggingface.co/robotdad/telltale-ettin-400m-v1.1
- Configuracion y benchmark: https://github.com/robotdad/telltale/blob/inkling-v1.0/docs/INKLING.md
- Metodos y resultados: https://github.com/robotdad/telltale/blob/inkling-v1.0/docs/INKLING-STUDY.md
- Codigo del detector: https://github.com/robotdad/telltale/tree/inkling-v1.0/prose_detector/inkling
- Proyecto: https://robotdad.github.io/telltale/#inkling
