# sautilm/SautiLM-Nuru-Agri

## Resumen
SautiLM-Nuru-Agri es un clasificador de imagenes de tipo Edge-AI desarrollado por MusanTek Research para el ecosistema SautiLM, con sede de ingenieria en Bunia (Ituri, Republica Democratica del Congo). Se trata de un modelo TFLite de 1,074 MB derivado de MobileNetV3-Small, entrenado para clasificar cultivos y material no vegetal en el contexto de Africa Oriental (EAC), pensado para funcionar 100% offline en dispositivos moviles de gama media.

El modelo resuelve un problema concreto: la clasificacion visual de cultivos en entornos con conectividad limitada o nula, integrandose como primer paso (Pass-1) del pipeline de la aplicacion Juamea, donde las salidas alimentan un motor determinista de informes agronomicos sobre una base SQLite de 2.369 registros CGIAR/IITA/NARS. Forma parte de la arquitectura modular de SautiLM (Nuru, Jua, Kuu y Radi), donde Nuru agrupa clasificadores visuales colaborativos de hasta 45 MB.

Con solo 4.032 imagenes reales de entrenamiento (sin datos sinteticos) y 9 clases EAC mas `non_plant`, el modelo prioriza el despliegue ligero sobre la cobertura amplia: alcanza un 92,06% de exactitud en validacion in-distribution, pero cae al 61,7% en fotos fuera de distribucion (OOD), un dato que el propio autor documenta como limitacion critica de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (transfer learning, 2 etapas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no generativo) |
| Tipos de cuantizacion | INT8 (dynamic/full-integer TFLite), entrada float32 [0..255] |
| Idiomas soportados | fr, en, sw (metadatos; el modelo es de clasificacion visual) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (LiteRT 1.4.2), artefacto `sautilm-nuru-agri.tflite` de 1,074 MB |

## Arquitectura y entrenamiento
El modelo parte de `tf.keras.applications.MobileNetV3Small` y aplica transfer learning en dos etapas durante 18 epocas, con programacion de learning rate cosenoidal y pesos focal/class-balanced para compensar el desbalance entre clases. No se emplea LoRA ni tecnicas de adaptacion de bajo rango. La entrada es una imagen de 224x224x3 en float32 con rango [0..255] y la salida cubre 9 clases de cultivos EAC mas una clase `non_plant`.

El conjunto de entrenamiento consta de 4.032 fotografias reales de cultivos y material no vegetal, sin imagenes sinteticas, procedentes de datasets agricolas publicos. El autor declara explicitamente que no se utilizaron pesos de Gemma ni MedGemma. La exportacion se realizo con TensorFlow/Keras y LiteRT 1.4.2 en formato TFLite INT8, optimizado para inferencia en dispositivo.

## Capacidades
- Clasificacion de imagenes de cultivos en 9 clases EAC mas `non_plant`.
- Deteccion de material no vegetal como clase de rechazo explicita.
- Inferencia 100% offline en dispositivo, sin dependencia de red.
- Ejecucion en moviles de gama media (medido en Pixel 7: 49,73 ms/imagen, 110 ms extremo a extremo).
- Integracion como Pass-1 en un pipeline determinista de informes agronomicos (Juamea).
- No soporta tool calling, agentes, generacion de texto ni razonamiento multi-paso: es un clasificador puro.
- Capacidades multilingues limitadas a metadatos (fr, en, sw); no procesa lenguaje.

## Casos de uso
- Diagnostico de cultivos en campo sin conectividad: la aplicacion Juamea captura una foto y el modelo devuelve la clase de cultivo o `non_plant` en unos 110 ms en un Pixel 7, permitiendo uso en zonas rurales sin red.
- Pre-filtrado en pipelines de asistencia agronomica: la salida Pass-1 se alimenta a `buildDeterministicAgronomyReport()` sobre la base `gemmea_eac_agri.sqlite` (2.369 registros) para generar recomendaciones sin intervencion de un LLM.
- Triaje de imagenes enviadas por agricultores: descartar fotos no vegetales antes de derivarlas a un modelo mayor o a un agronomo humano, reduciendo carga manual.
- Aplicaciones de extension agricola en la RDC y Africa Oriental: despliegue en moviles de gama baja con un artefacto de 1,074 MB que cabe en almacenamiento limitado.
- Investigacion de campo con recogida de datos: clasificacion automatica de lotes de fotos para etiquetado asistido y analisis posterior.
- Formacion y demostraciones educativas: ejemplo de pipeline Edge-AI completo (captura, clasificacion, informe determinista) replicable en entornos con recursos escasos.
- Integracion en kioscos o dispositivos rugged: al ser TFLite INT8 y no requerir GPU dedicada, puede ejecutarse en hardware embebido con CPU.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Exactitud (validacion) | 92,06% | 4.032 fotos reales in-distribution |
| Macro-F1 (validacion) | 92,31% | 4.032 fotos reales in-distribution |
| Exactitud OOD cruda | 61,7% | 467 fotos independientes (227 PlantDoc test + Wikimedia) |
| Exactitud OOD selectiva | 80,3% | confianza >= 0,55, cobertura 67,4% |
| `tomato_blight` OOD | 14,1% | domain shift documentado |
| `banana_sigatoka` OOD | 20,0% | domain shift documentado |
| `non_plant` silvestre OOD | 59,1% | domain shift documentado |
| Latencia por imagen | 49,73 ms | Pixel 7, LiteRT 1.4.2 |
| Latencia extremo a extremo | 110 ms | Pixel 7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ImageNet) en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplica; el modelo corre en CPU movil. El artefacto ocupa 1,074 MB en disco.
- GPU recomendadas: no requiere GPU; medido en CPU de Pixel 7.
- Cabe en cualquier movil Android/iOS moderno y en hardware embebido con soporte LiteRT.
- Opciones de despliegue: LiteRT 1.4.2 (runtime TFLite), TensorFlow Lite Interpreter, integracion nativa en la app Juamea (`com.musantek.juamea`).
- Latencia medida: 49,73 ms/imagen y 110 ms extremo a extremo en Pixel 7; no se dispone de datos de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Clases | Licencia | Contexto de uso |
|---|---|---|---|---|---|
| SautiLM-Nuru-Agri | MobileNetV3-Small INT8 TFLite | 1,074 MB | 9 EAC + non_plant | Apache-2.0 | Edge offline, RDC/EAC |
| MobileNetV3-Small (base ImageNet) | CNN clasificacion | ~10 MB (float) | 1.000 ImageNet | Apache-2.0 | Generico, no agricola |
| SautiLM-Nuru-STEM / Med / Ius | TFLite <= 45 MB | no disponible | no disponible | no disponible | Mismo ecosistema Nuru |
| PlantDoc (modelos de referencia) | CNN entrenados en PlantDoc | no disponible | enfermedades de plantas | variable | Benchmark OOD citado por el autor |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sobreajuste al dominio: la exactitud cae del 92,06% in-distribution al 61,7% en OOD; el propio autor lo documenta como domain shift severo en `tomato_blight` (14,1%) y `banana_sigatoka` (20,0%).
- Cobertura limitada: solo 9 clases EAC mas `non_plant`; no cubre cultivos fuera de ese conjunto ni enfermedades no representadas.
- Sesgo de datos: 4.032 fotos reales sin datos sinteticos, lo que limita la diversidad de condiciones de iluminacion, dispositivos y geografia.
- No es un modelo generativo: no responde preguntas ni genera texto; cualquier uso conversacional debe apoyarse en otros componentes del ecosistema.
- Certificacion fitosanitaria: el autor advierte que el reentrenamiento `v3` multidominio y la validacion de campo en RDC/EAC son obligatorios antes de cualquier certificacion fitosanitaria.
- Uso comercial permitido por Apache-2.0, pero sin garantias; el autor no ofrece soporte ni SLA.
- El modelo debe usarse con umbral de confianza (el autor reporta 0,55 para modo selectivo) para mitigar falsos positivos en OOD.

## Enlaces
- Hugging Face: https://huggingface.co/sautilm/SautiLM-Nuru-Agri
- Sitio web SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
