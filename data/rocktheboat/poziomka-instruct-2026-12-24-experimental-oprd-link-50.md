# RockTheBoat/poziomka-instruct-2026-12-24-experimental-OPRD-Link-50

## Resumen

Poziomka Run15 · OPRD-Link 256D · step 50 es un checkpoint experimental de un modelo de lenguaje en polaco con arquitectura MoE (mezcla de expertos) perteneciente a la familia Bailing, publicado por el usuario RockTheBoat el 24 de diciembre de 2026. Se trata de un estudiante independiente obtenido tras una fase de destilacion representacional desde el modelo docente Instruktor Lotnictwa 7B 2 (cpral/instruktor-lotnictwa-7B-2-hf) mediante la herramienta OPRD-Link, antes de cualquier reparacion a nivel de tokens.

El modelo parte del checkpoint cpral/poziomka_instruct_eksperyment_bieg15_5214 y cuenta con 4.119.797.632 parametros de pesos completos segun los metadatos del Hub, con un tamano de repositorio de 8,2 GB en formato safetensors y BF16. Su licencia y su pipeline no estan declarados. Su relevancia es estrictamente de investigacion: documenta el comportamiento de una alineacion por destilacion en un paso temprano (step 50), con diagnostico de distancia representacional y divergencia KL frente al docente.

El idioma declarado es unicamente el polaco (`pl`). No se ha publicado ninguna evaluacion de calidad conversacional, y el propio autor indica que esta queda pendiente de la herramienta de evaluacion Łodyga. Para produccion no existe validacion alguna; el interes radica en su uso como objeto de estudio del proceso de destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE (mezcla de expertos), requiere codigo propio del modelo (`custom_code`) |
| Parametros totales | 4.119.797.632 (4,12 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (limite de secuencia completo durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos exportados en BF16 con routers en FP32) |
| Idiomas soportados | polaco (`pl`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, routers en FP32) |

## Arquitectura y entrenamiento

La arquitectura es de tipo MoE dentro de la familia Bailing, con 16 bloques del estudiante alineados frente a 40 bloques del docente mediante planes de transporte congelados independientes para los estados ocultos y para los cambios residuales. Los pesos del router, la normalizacion final y la cabeza de salida permanecieron congelados durante el ajuste. El entrenamiento empleo AdamW con tasa de aprendizaje maxima de 1e-05, 3 pasos de calentamiento y esquema constante posterior, con batch global de 256 y longitud maxima de respuesta de 256 tokens.

Los datos provienen de 12.800 respuestas generadas por Poziomka Run15 (1.837.002 tokens de respuesta). Los hiperparametros de destilacion fueron: peso de estado oculto 0,5; peso de cambio residual 0,5; coeficiente de penalizacion log-norm 0,1. El enlace de destilacion tiene SHA-256 `9652dc889512f097b6c2adf88fc82113bc7727b858ca6677ecd7d53d6bbc4965`.

El diagnostico del entrenamiento muestra una reduccion de la perdida de 1,01428 a 0,88966 y de la distancia global oculta de 0,32736 a 0,27103 entre los primeros y los ultimos cinco pasos. Sin embargo, la divergencia KL inversa frente al docente se deterioro: K1 paso de 0,6580 en el paso 0 a 1,0497 en el paso 50, y la KL por secuencia de 95,80 a 141,19. Es decir, el estudiante se acerca representacionalmente al docente mientras empeora su acuerdo distribucional por token.

## Capacidades

- Generacion de texto en polaco, unica funcion declarada y unico idioma soportado.
- Destilacion representacional como capacidad de investigacion: el checkpoint permite medir el efecto de OPRD-Link sobre representaciones internas.
- Diagnostico de alineacion: incluye metricas K1, K3 y KL por secuencia para comparar pasos.
- No hay soporte declarado de tool calling, function calling ni agentes.
- No hay modo de razonamiento (thinking) declarado.
- No hay capacidades de vision, audio ni multimodalidad.
- No hay garantia de calidad conversacional: la evaluacion de conversacion esta pendiente segun el autor.
- La inferencia requiere el codigo Bailing incluido en el repositorio.

## Casos de uso

- Estudio de destilacion representacional: el checkpoint permite reproducir la comparacion entre distancia oculta, distancia residual y divergencia KL por token a lo largo de 50 pasos, usando las metricas publicadas en la model card.
- Investigacion sobre degradacion de alineacion: documenta el fenomeno de mejora en distancia representacional con empeoramiento simultaneo de la KL inversa, util para disenar objetivos de destilacion mas estables.
- Evaluacion comparativa de estudiantes destilados: sirve como referencia de un checkpoint previo a cualquier reparacion a nivel de tokens para medir cuanta mejora aportan tecnicas posteriores.
- Analisis de arquitecturas MoE polacas: con 4,12 mil millones de parametros en formato safetensors, es adecuado para inspeccionar el comportamiento del router frente a los pesos de expertos.
- Reproduccion de experimentos de la familia Poziomka: el modelo base cpral/poziomka_instruct_eksperyment_bieg15_5214 permite asignar efectos a la fase OPRD-Link frente a otras variantes.
- Pruebas de carga y despliegue de modelos con `custom_code`: sirve para validar pipelines que exigen revisar y fijar una revision concreta antes de habilitar `trust_remote_code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta metricas internas de destilacion: K1, K3, KL por secuencia, error de norma oculta, distancia de canales y norma de gradiente.

| Paso | K1 | K3 | KL por secuencia | Tokens de respuesta medios | Limite de longitud alcanzado |
|---:|---:|---:|---:|---:|---:|
| 0 | 0,6580 | 0,6514 | 95,80 | 145,6 | 29,1 % |
| 10 | 0,6682 | 0,6518 | 93,13 | 139,4 | 29,6 % |
| 20 | 0,7493 | 0,7478 | 105,32 | 140,6 | 31,7 % |
| 30 | 0,8663 | 0,8488 | 117,11 | 135,2 | 29,1 % |
| 40 | 0,9506 | 0,9081 | 124,57 | 131,0 | 25,1 % |
| 50 | 1,0497 | 1,0352 | 141,19 | 134,5 | 25,1 % |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,2 GB solo para pesos, mas activaciones y overhead del runtime; el requisito real de memoria por secuencia no esta publicado.
- GPU de datacenter recomendadas: A100, H100 o H200, especialmente si se quiere mantener margen para secuencias de 2048 tokens.
- Caben en GPU de consumo: la huella de 8,2 GB en BF16 es compatible con RTX 4090 (24 GB) y RTX 5090; quedan por confirmar con pruebas reales las ejecuciones en tarjetas de 12-16 GB, ya que la cuantizacion no esta documentada.
- Opciones de despliegue: no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al requerir codigo propio (`custom_code`) con `trust_remote_code`, el despliegue depende del codigo Bailing incluido en el repositorio.
- Latencia y throughput: no disponible.
- Advertencia de seguridad en el despliegue: hay que revisar el codigo incluido antes de habilitar `trust_remote_code` y fijar una revision concreta del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado | Calidad conversacional |
|---|---|---|---|---|---|
| Poziomka Run15 · OPRD-Link 256D · step 50 | 4,12 mil millones | 2048 | no disponible | experimental, 0 descargas | sin verificar |
| Instruktor Lotnictwa 7B 2 (docente) | 7 mil millones (por nombre) | no disponible | no disponible | docente de la destilacion | no disponible |
| cpral/poziomka_instruct_eksperyment_bieg15_5214 (modelo base) | no disponible | no disponible | no disponible | experimental | no disponible |

No se dispone de datos comparativos de terceros en la informacion proporcionada. La comparativa se limita a los modelos citados en la model card y en los metadatos del Hub; para el modelo base y el docente no se detallan parametros ni contexto.

## Limitaciones y advertencias

- Checkpoint experimental de un paso intermedio (step 50), sin filtraje ni reparacion a nivel de tokens.
- La calidad conversacional no esta verificada: el autor remite explicitamente a la evaluacion pendiente con Łodyga.
- La divergencia KL inversa frente al docente aumenta de 0,6580 a 1,0497 entre el paso 0 y el paso 50, lo que indica que la alineacion distribucional empeora pese a la mejora representacional.
- Alrededor del 25 % de las respuestas generadas alcanzan el limite de longitud de 256 tokens, lo que provoca truncamientos.
- Unico idioma declarado: polaco. No se documenta comportamiento en castellano ni en otros idiomas.
- Contexto de 2048 tokens: insuficiente para tareas de recuperacion de informacion o conversaciones largas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Requiere `trust_remote_code` y codigo propio no auditado externamente; usar solo en entornos controlados y con revision fijada.
- Riesgo de alucinacion no evaluado; no hay pertinencia de uso en produccion ni en atencion al cliente.
- Es un estudiante independiente de 4,12 mil millones de parametros: no debe asumirse su equivalencia con el docente de 7 mil millones.
- No hay informacion sobre sesgos, datos de entrenamiento originales ni filtrado de contenido.
- El resultado de la busqueda web proporcionado no esta relacionado con el modelo y no aporta datos utiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-2026-12-24-experimental-OPRD-Link-50
- Modelo base del que parte: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Poziomka Run15 (generador de respuestas): https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Herramienta OPRD-Link: https://github.com/adamo1139/OPRD-Link
- Modelo docente Instruktor Lotnictwa 7B 2: https://huggingface.co/cpral/instruktor-lotnictwa-7B-2-hf
- Herramienta de evaluacion Łodyga (pendiente de publicar resultados): https://github.com/adamo1139/lodyga
