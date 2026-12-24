# sautilm/SautiLM-Nuru-Agri

## Resumen
SautiLM-Nuru-Agri es un clasificador de imagenes de 1,074 MB en formato TFLite INT8, desarrollado por SautiLM Research (Bunia, Ituri, Republica Democratica del Congo) y parcialmente en cooperacion con MusanTek. Deriva de `tf.keras.applications.MobileNetV3Small` y se disena para ejecucion 100 % offline en dispositivos moviles de gama media-baja, con un presupuesto de inferencia medido en 49,73 ms por imagen y 110 ms extremo a extremo en un Pixel 7.

El modelo clasifica fotos reales de cultivos en 9 categorias del espacio de la Comunidad de Africa Oriental (EAC) mas una clase `non_plant`, entrenado sobre 4.032 imagenes autenticas sin datos sinteticos. Forma parte del ecosistema modular de SautiLM (junto a los niveles Jua, Kuu y Radi) y alimenta la primera pasada de vision de la aplicacion movil Juamea (`com.musantek.juamea`), donde los resultados se integran en un informe agronomico determinista construido sobre una base SQLite con 2.369 registros de CGIAR, IITA y NARS.

Su relevancia radica en el enfoque de despliegue soberano y desconectado para agricultores de la Republica Democratica del Congo y Africa Oriental: pesos Apache-2.0, huella de 1,074 MB apta para moviles sin GPU dedicada y un marco de garantias de produccion que advierte explicitamente de la deriva de dominio fuera de distribucion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (red convolucional compacta), exportada a TFLite INT8 |
| Parametros totales | No disponible en la model card (arquitectura base`MobileNetV3Small`; el artefacto pesa 1,074 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; entrada fija `224x224x3`) |
| Tipos de cuantizacion | TFLite `int8` dynamic/full-integer, exportado con LiteRT 1.4.2 |
| Idiomas soportados | `fr`, `en`, `sw` (etiquetado de la ficha; la salida del modelo son clases) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`sautilm-nuru-agri.tflite`) |

## Arquitectura y entrenamiento
La arquitectura es una MobileNetV3-Small convencional de Keras/TensorFlow, compilada a TFLite con cuantizacion entera de 8 bits y entrada `float32 [0..255]` de 224x224x3. La cabecera de clasificacion produce 10 clases: 9 clases de cultivo y patologia del espacio EAC mas una clase `non_plant`. El autor indica que no se emplean pesos de Gemma ni MedGemma, solo datos agricolas publicos y fotos propias.

El entrenamiento consistio en un ajuste fino en dos etapas sobre la base MobileNetV3-Small, con 18 epocas, tasa de aprendizaje cosenoidal, funcion de perdida focal y ponderacion balanceada de clases. El conjunto de datos son 4.032 fotografias reales de cultivos y plantas no cultivadas, sin imagenes sinteticas, repartidas entre las 9 clases EAC y `non_plant`. No se documenta el numero de tokens ni el reparto exacto por clase.

## Capacidades
- Clasificacion de imagenes de cultivos y patologias en 9 clases del ambito EAC, mas una clase `non_plant` para rechazar entradas no vegetales.
- Entrada fija `224x224x3` en `float32` con rango `[0..255]`, lista para integrarse en pipelines moviles de captura.
- Inferencia 100 % offline en dispositivo, sin dependencia de red ni servicio remoto.
- Ejecucion en Android mediante LiteRT 1.4.2 con cuantizacion INT8; pesos y artefacto de 1,074 MB.
- Integracion documentada como primera pasada de un pipeline determinista que enriquece la clasificacion con anotaciones agronomicas de una base SQLite.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso, codigo ni funciones conversacionales.
- Soporte de idiomas limitado al etiquetado `fr`, `en` y `sw`; no genera texto en esos idiomas.

## Casos de uso
- Diagnostico asistido en campo sin cobertura: un tecniso agriculture photographer la hoja, el modelo clasifica la patologia en el movil y la salida se combina con el informe agronomico local, funcionando en zonas rurales con conectividad intermitente gracias al pipeline offline.
- Aplicacion movil de extension agraria: integrar el `.tflite` en Juamea como filtro de primera pasada para priorizar las consultas que requieren atencion humana, usando la latencia de ~50 ms/image que permite procesar lotes de capturas en segundos.
- Clasificacion de no-plantas en campo: la clase `non_plant` sirve para descartar fotos que no son vegetacion antes de la inferencia agronomica completa, reduciendo falsos positivos en el flujo.
- Despliegue en dispositivos de gama baja: el artefacto de 1,074 MB y la cuantizacion INT8 permiten ejecutar la inferencia en telefonos Android modestos, adecuado para programas de distribucion masiva de herramientas a cooperativas pequenas.
- Validacion en portales sin red: para ONGs que trabajan en Republica Democratica del Congo y Africa Oriental, el modelo Apache-2.0 se puede redistribuir sin servidores locales y sin GPU, con los pesos en el propio repositorio.
- Tamizado previo a revision experta: usar la confianza de salida como umbral (el autor documenta 67,4 % de cobertura con `conf >= 0.55`) para enviar solo los casos dudosos a agrónomos, tal como propone la evaluacion selectiva.

## Benchmarks y rendimiento
| Metrica | Valor | Conjunto |
|---|---|---|
| Exactitud en validacion | 92,06 % | 4.032 fotos reales en distribucion |
| Macro-F1 en validacion | 92,31 % | 4.032 fotos reales en distribucion |
| Exactitud OOD bruta | 61,7 % | 467 fotos independientes (227 PlantDoc test + Wikimedia) |
| Exactitud OOD selectiva | 80,3 % (cobertura 67,4 %, `conf >= 0.55`) | 467 fotos independientes |
| Latencia de inferencia | 49,73 ms/imagen | Pixel 7, LiteRT 1.4.2 |
| Latencia extremo a extremo | 110 ms | Pixel 7, LiteRT 1.4.2 |
| Exactitud por clase (OOD) | `tomato_blight` 14,1 %; `banana_sigatoka` 20,0 %; `non_plant` 59,1 % | 467 fotos independientes |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo es un clasificador de imagenes.

## Requisitos de hardware
- No requiere VRAM: el modelo esta pensado para inferencia en CPU movil con el runtime LiteRT 1.4.2 en Android.
- Artefacto de 1,074 MB de pesos INT8, lo que permite cargarlo en dispositivos moviles de gama media sin memoria dedicada.
- Objetivo de hardware verificado: Pixel 7, con 49,73 ms por imagen y 110 ms extremo a extremo.
- Cabe en cualquier movil Android moderno compatible con LiteRT y TFLite; no se ha documentado requisito de GPU.
- No se recomienda para servidores con vLLM, llama.cpp u Ollama: no es un modelo generativo y no dispone de pesos GGUF ni safetensors.
- Despliegue previsto: aplicacion Android Juamea (`com.musantek.juamea`) con LiteRT, y cualquier app TFLite compatible.
- No se documentan datos de throughput agregado ni memoria maxima en uso.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SautiLM-Nuru-Agri | No disponible (artefacto 1,074 MB) | Imagen `224x224x3` | 92,06 % exactitud en distribucion; 61,7 % OOD bruto | Apache-2.0 | Hugging Face (`sautilm/SautiLM-Nuru-Agri`) |
| SautiLM-Nuru-STEM | No disponible | No disponible | No disponible | Apache-2.0 (segun la ficha del autor) | Mencionado en el ecosistema SautiLM |
| SautiLM-Nuru-Med | No disponible | No disponible | No disponible | Apache-2.0 (segun la ficha del autor) | Mencionado en el ecosistema SautiLM |
| SautiLM-Nuru-Ius | No disponible | No disponible | No disponible | Apache-2.0 (segun la ficha del autor) | Mencionado en el ecosistema SautiLM |

No se han aportado resultados comparativos frente a otros clasificadores agricolas (por ejemplo, modelos de la familia PlantVillage-Disease) en la informacion disponible; los cuatro hermanos del ecosistema Nuru comparten licencia y formato pero no publican metricas en la card.

## Limitaciones y advertencias
- Deriva de dominio severa: la exactitud cae del 92,06 % en distribucion al 61,7 % bruto en 467 fotos OOD de PlantDoc y Wikimedia.
- Clases muy debiles fuera de distribucion: `tomato_blight` 14,1 %, `banana_sigatoka` 20,0 % y `non_plant` 59,1 %, segun la propia evaluacion del autor.
- No apto para certificacion fitosanitaria: el autor exige explicitamente un reentrenamiento `v3` multdominio y validacion de campo en RDC/EAC antes de cualquier uso certificado.
- Sesgo por tamaño y composicion del dataset: 4.032 fotos, sin datos sinteticos y sin desglose por pais, iluminacion, camara o estacion del anio; puede generalizar mal a capturas de telefonos distintos.
- Sin capacidad generativa: no produce explicaciones, recomendaciones ni texto; la salida es una etiqueta de clase y, en el pipeline de Juamea, un informe determinista agregado aparte.
- Idiomas `fr`, `en`, `sw` solo describen el etiquetado del modelo; no hay comprension de lenguaje natural.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor impone guardrails de produccion (incluido el umbral selectivo `conf >= 0.55`) que deberian respetarse para evitar falsos positivos.
- El modelo base MobileNetV3-Small puede compartir sesgos de sus datos de preentrenamiento sobre objetos y escenas no agricolas.
- Riesgo de alucinacion bajo pero no nulo: en clasificacion, aparece como confianza mal calibrada y generalizacion espuria en imagenes fuera de las clases EAC.

## Enlaces
- Hugging Face: https://huggingface.co/sautilm/SautiLM-Nuru-Agri
- Web del autor: https://sautilm.com
- Socio tecnico: https://www.musantek.com
