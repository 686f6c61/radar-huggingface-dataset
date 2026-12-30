# stfkdr/Nexa-1-Nano

## Resumen

Nexa-1 Nano es un modelo de generacion de texto en frances desarrollado por Nexia Group (Burkina Faso) mediante un ajuste fino LoRA de dos pasadas sobre Qwen3.5-4B en precision bf16. Su proposito es actuar como asistente en frances orientado a las realidades culturales, administrativas y sociales de Burkina Faso, cubriendo historia, lenguas, la AES, vida cotidiana y redaccion de correspondencia administrativa local. Se distribuye en dos formatos de 2,7 GB cada uno: GGUF Q4_K_M para ordenadores y telefonos mediante PocketPal, LM Studio, Jan o llama.cpp, y LiteRT-LM int4 para Android con Google AI Edge Gallery ejecutando en CPU.

El modelo parte de una arquitectura Qwen3.5-4B (4 mil millones de parametros), por lo que hereda su ventana de contexto, su tokenizador y su soporte conversacional. La adaptacion se realizo con 890 ejemplos propios de Nexia Group y 3.783 conversaciones en frances del dataset Luth-2-Post-Training-SFT, y emplea el plantilla de conversacion de Luth-2. Su relevancia actual reside en que demuestra un flujo de ajuste fino cultural de bajo coste sobre un modelo base Apache 2.0, manteniendo el rendimiento general del modelo original dentro de la marge de error de las pruebas publicas en frances.

El modelo esta pensado para ejecucion completamente offline en dispositivos modestos (telefono o portatil), con un prompt de sistema vacio recomendado puesto que las instrucciones de comportamiento ya estan embebidas. La licencia Apache 2.0 y la pequenez del modelo lo hacen util para despliegues en entornos con conectividad limitada o requisitos de soberania de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen3.5-4B), ajuste fino LoRA |
| Parametros totales | 4 mil millones (heredados de Qwen3.5-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), int4 con GPTQ (LiteRT-LM) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B mediante ajuste fino LoRA en bf16 con dos pasadas de entrenamiento. El dataset combina 890 ejemplos redactados y revisados por Nexia Group (sobre Burkina Faso, Africa, identidad de Nexa, mentalidad y conversacion) con 3.783 conversaciones generales en frances del dataset Luth-2-Post-Training-SFT (kurakurai, CC BY 4.0). Se emplea el plantilla de conversacion de Luth-2 con licencia Apache 2.0.

El archivo LiteRT-LM se genera cuantizando los pesos a int4 mediante GPTQ con calibracion sobre los datos de entrenamiento, dejando los calculos en fp32 y empaquetando posteriormente el resultado en LiteRT-LM. Segun el autor, ambos artefactos (GGUF Q4_K_M y LiteRT-LM int4) presentan una calidad muy similar, desviandose en proporcion comparable respecto al modelo sin comprimir en 100 respuestas de prueba. Las conversaciones de entrenamiento parecen incluir etiquetas think segun la referencia al "modo reflexion" desactivado durante la evaluacion, si bien la model card no detalla el uso de etiquetas think en inferencia.

## Capacidades

- Generacion de texto en frances con registro conversacional natural y tutoiement.
- Respuestas concisas en preguntas simples y respuestas detalladas cuando se solicita explicacion o ejemplos.
- Formateo de planes, listas y pasos.
- Conversacion multi-turno con memoria del contenido previo.
- Conocimiento especifico sobre Burkina Faso y Africa: historia, lenguas, AES, vida cotidiana, riquezas culturales.
- Redaccion de cartas administrativas burkinesas con formulas de cortesia locales.
- Acompanamiento motivacional con pasos concretos y sin promesas falsas.
- Capacidades generales heredadas del modelo base: matematicas (MGSM en frances 89,6), razonamiento cientifico (GPQA-Diamond FR 61,6), seguimiento de instrucciones (IFEval-FR 80,9 reglas; 81,2 en Nexa).
- No soporta vision, audio ni otras modalidades: unicamente texto.
- Funciona completamente offline tras la descarga.
- No se indica soporte explicito de tool calling ni function calling.

## Casos de uso

- Asistente personal offline en telefono Android para ciudadanos burkineses con conectividad limitada: se usa el archivo LiteRT-LM con Google AI Edge Gallery en modo CPU, permitiendo consultas sin internet una vez descargado entre 2,7 GB de almacenamiento.
- Redaccion de correspondencia administrativa local: el ajuste con 890 ejemplos propios da al modelo las formulas de cortesia y estructuras esperadas en cartas administrativas de Burkina Faso, reduciendo la necesidad de plantillas externas.
- Atencion y acompanamiento en frances con tono culturalmente adecuado: el ajuste sobre conversaciones francesas y ejemplos de identidad Nexa permite respuestas empaticas con pasos concretos, adecuado para aplicaciones de apoyo emocional ligero o consejo cotidiano.
- Formacion y divulgacion sobre Burkina Faso y Africa: el modelo puede usarse como base para chat en web o aplicacion movil que explique historia, lenguas y contexto regional desde una perspectiva local.
- Despliegue en portatil con LM Studio, Jan o llama.cpp: el archivo GGUF Q4_K_M de 2,7 GB permite ejecucion en ordenador sin GPU dedicada, con水温 0,7, top-k 40, top-p 0,95 y min-p 0,05 recomendados.
- Prototipado rapido de asistentes sectoriales en frances: al ser un base Apache 2.0 ajustable, equipos pueden LoRA sobre Nexa-1 Nano para dominios especificos (agricultura, salud comunitaria, tramites) manteniendo el registro cultural local.
- Entornos con requisitos de soberania de datos: la ejecucion offline con licencia Apache 2.0 evita enviar informacion a servicios en la nube externos.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre la suite de Luth (kurakurai), en frances, con temperatura 0,6, sin modo reflexion y archivos GGUF Q4_K_M:

| Test | Qwen3.5-4B | Nexa-1 Nano | Margen indicado |
|---|---|---|---|
| Global-MMLU-Lite (FR) | 76,5 | 73,0 | ±2 puntos |
| IFEval-FR (consignas) | 73,6 | 74,5 | no especificado |
| IFEval-FR (reglas) | 80,9 | 81,2 | no especificado |
| Multi-IF (FR) | 73,1 | 73,3 | no especificado |
| MGSM (FR) | 90,4 | 89,6 | ±2 puntos |
| GPQA-Diamond (FR) | 64,6 | 61,6 | ±3,4 puntos |

Test interno de invencion (preguntas sobre lugares, personas y eventos inexistentes): Nexa-1 Nano inventa respuesta en el 45 % de los casos frente al 67 % de Qwen3.5-4B bajo las mismas instrucciones. No se publican resultados comparativos con otros modelos de tamano similar.

## Requisitos de hardware

- VRAM estimada: no aplica ejecucion en GPU obligatoria; los archivos son de 2,7 GB (GGUF Q4_K_M y LiteRT-LM int4), cabiendo en memoria de CPU de telefonos y ordenadores portatiles actuales.
- LiteRT-LM (.litertlm): ejecucion en CPU en Android con Google AI Edge Gallery (el autor recomienda explicitamente seleccionar CPU y no GPU). Primer mensaje puede tardar hasta un minuto por lectura de instrucciones; los siguientes en pocos segundos.
- GGUF Q4_K_M: ejecutable en PocketPal (telefono), LM Studio, Jan y llama.cpp (ordenador). No se especifica requisito minimo de RAM, pero 2,7 GB de archivo implican al menos 3-4 GB de RAM disponibles para inferencia.
- GPU recomendadas: no disponibles; no se indica uso de GPU en la documentacion del autor.
- Compatibilidad con GPU de consumo: no confirmada; el autor orienta el uso a CPU y telefonos.
- Opciones de despliegue: PocketPal, Google AI Edge Gallery (LiteRT-LM), LM Studio, Jan, llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput: solo se documenta que el primer token en Edge Gallery puede tardar hasta un minuto y los siguientes "pocos segundos"; no hay cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Nexa-1 Nano | 4 mil millones (base Qwen3.5-4B) | no disponible | Apache 2.0 | Frances | Ajuste LoRA cultural Burkina Faso |
| Qwen3.5-4B (base) | 4 mil millones | no disponible | Apache 2.0 | no disponible en esta ficha | Modelo original sin ajuste; referencia de evaluacion del autor |
| Luth-2 (referia por datasets y plantilla) | no disponible | no disponible | Apache 2.0 (plantilla) / CC BY 4.0 (dataset) | Frances | Autor de la suite de evaluacion y dataset SFT |

No se dispone de datos de otros modelos comparables en la misma categoria (asistentes offline en frances de tamano ~4B). La comparativa se limita al modelo base y a los componentes de Luth trazados en la model card.

## Limitaciones y advertencias

- Sesgo conocido hacia el contexto cultural de Burkina Faso (pensado para esa audiencia), lo que puede reducir el rendimiento en otros paises francoparlantes.
- Riesgo de alucinacion: 45 % en el test interno de invencion sobre entidades inexistentes; especialmente en nombres, lugares, fechas, cifras y tradiciones locales.
- Exceso de cautela: puede indicar que no sabe cuando en realidad tiene conocimiento.
- Informacion potencialmente desactualizada: no tiene acceso a internet.
- No sustituye asesoramiento medico, legal ni servicios de emergencia.
- Rendimiento significativamente mejor en frances que en lenguas nacionales y otros idiomas.
- Solo procesa texto; no admite imagenes ni otras modalidades.
- Recomendacion de prompt de sistema vacio: las instrucciones del modelo estan embebidas; un prompt de sistema externo puede alterar el comportamiento esperado.
- Evaluacion del autor en archivos GGUF Q4_K_M; otras cuantizaciones no tienen datos publicados.
- No se documenta soporte de tool calling, function calling ni modo agente multi-paso.
- Longitud de contexto: el autor recomienda 4.096 tokens maximos en Edge Gallery, pero no se especifica el contexto nativo del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stfkdr/Nexa-1-Nano
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Luth-2-Post-Training-SFT: https://huggingface.co/datasets/kurakurai/Luth-2-Post-Training-SFT
- Perfil de kurakurai (autor de la suite de evaluacion Luth): https://huggingface.co/kurakurai
- Contacto del autor: stephane.ouedraogo@nexia-bf.org / +226 67 37 46 22
