# RaneChoeun/Restnet-Transform-CTC

## Resumen

Restnet-Transform-CTC es un modelo de reconocimiento de texto manuscrito (HTR) para jemer (khmer), desarrollado por el usuario RaneChoeun y publicado en Hugging Face bajo licencia MIT. Combina un backbone ResNet34 para extraccion de caracteristicas visuales con un Transformer encoder y una capa de decodificacion CTC (Connectionist Temporal Classification), un diseno habitual en OCR de secuencias sin segmentacion previa de caracteres.

El modelo se entrena en dos fases sobre el conjunto `khmer_hw_ocr_v1.0_gold`: una pre-etapa de transferencia con 11.490 lineas externas y un ajuste fino posterior con experience replay y EMA (exponential moving average). El resultado reportado por el autor es un CER oficial del 13,24 % en test (13,20 % en jemer puro y 17,14 % en texto mixto jemer-ingles), con un CER de validacion del 11,42 %.

Es relevante porque el jemer es un idioma con escasos recursos en OCR y la escritura manuscrita jemer presenta retos especificos (diacriticos apilados, ligaduras, variabilidad caligrafica). El modelo ocupa solo 0,1 GB en el repositorio, lo que lo hace ligero para despliegue, aunque su adopcion actual es muy baja (14 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet34 + Transformer encoder + CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por lineas de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

La arquitectura sigue el patron CNN + Transformer + CTC: un backbone ResNet34 extrae mapas de caracteristicas de la imagen de la linea manuscrita, un Transformer encoder modela dependencias secuenciales sobre esas caracteristicas y una cabeza CTC produce la secuencia de simbolos sin necesidad de alineamiento caracter a caracter. Este diseno es adecuado para texto manuscrito porque evita la segmentacion explicita de glifos, problematica en jemer por los diacriticos apilados y las ligaduras.

El entrenamiento se realizo en dos etapas con transfer learning: primero una pre-etapa sobre 11.490 lineas externas y despues un ajuste fino sobre `khmer_hw_ocr_v1.0_gold` empleando experience replay (para mitigar el olvido catastrofico) y EMA de pesos. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplico RLHF/DPO (no aplica en un modelo discriminativo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en jemer (lineas de texto), con soporte para texto mixto jemer-ingles.
- Decodificacion CTC sin segmentacion previa de caracteres.
- Salida a nivel de linea con metricas de error a nivel de caracter (CER) y de palabra (WER).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision general: es un modelo especializado de OCR.
- No soporta tool calling, function calling ni comportamiento de agente.
- Capacidades multilingues limitadas a jemer e ingles dentro de la tarea de reconocimiento.

## Casos de uso

- Digitalizacion de archivos manuscritos jemeres: el modelo puede procesar lineas escaneadas de documentos historicos o administrativos y transcribirlas a texto Unicode, aprovechando su CER del 13,24 % en test para reducir el esfuerzo de correccion manual.
- Extraccion de datos de formularios manuscritos: integrado en un pipeline de OCR previo a un post-procesado con reglas o un LLM, permite obtener campos de texto en jemer e ingles desde formularios escaneados.
- Preservacion de patrimonio documental: digitalizacion masiva de manuscritos jemeres con un modelo ligero (0,1 GB) que puede ejecutarse en hardware modesto, adecuado para proyectos con presupuesto limitado.
- Procesamiento de documentos mixtos jemer-ingles: el autor reporta un CER del 17,14 % en texto mixto, util para documentos bilingues como actas o facturas.
- Linea base para investigacion en HTR jemer: al ser un modelo abierto con licencia MIT y arquitectura estandar, sirve como punto de partida para fine-tuning con datasets propios.
- Evaluacion comparativa de sistemas OCR: su conjunto de metricas publicadas (CER, WER, cluster CER) permite usarlo como referencia en benchmarks internos de OCR jemer.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER en test oficial | 13,24 % |
| CER en test (jemer) | 13,20 % |
| CER en test (mixto) | 17,14 % |
| WER en test oficial | 78,61 % |
| Cluster CER en test oficial | 22,05 % |
| CER en validacion | 11,42 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. El WER elevado (78,61 %) frente al CER (13,24 %) sugiere que, aunque se reconocen caracteres individuales con cierta precision, la exactitud a nivel de palabra completa es baja, lo que indica errores frecuentes dentro de las palabras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del repositorio (0,1 GB) y la arquitectura ResNet34 + Transformer, es previsible que quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: el modelo se distribuye en PyTorch (.pth); no se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, existen otros sistemas de OCR jemer (por ejemplo, basados en CRNN o en modelos de vision-lenguaje), pero no se han aportado parametros, contexto, rendimiento ni licencia de esos sistemas para realizar una comparativa rigurosa.

## Limitaciones y advertencias

- El WER del 78,61 % indica que la transcripcion a nivel de palabra es poco fiable; el uso en produccion requerira post-procesado o correccion humana.
- El CER en texto mixto jemer-ingles (17,14 %) es notablemente peor que en jemer puro (13,20 %), por lo que los documentos bilingues son un caso debil.
- No se detalla la composicion del dataset de entrenamiento ni posibles sesgos de dominio (tipo de letra, calidad de escaneo, soporte de escritura).
- Riesgo de alucinacion de simbolos en CTC: en zonas de baja calidad de imagen el modelo puede emitir caracteres espurios; no se han publicado analisis de calibracion.
- Licencia MIT: permite uso comercial y modificacion, pero no se especifican condiciones adicionales de atribucion mas alla de las de la propia licencia.
- El modelo es de investigacion temprana: 14 descargas y 0 likes, sin pipeline declarado en Hugging Face, lo que sugiere que no ha sido validado por terceros.
- No se documentan requisitos de preprocesado (resolucion de entrada, normalizacion, altura de linea), lo que dificulta su reproduccion exacta.
- No se especifica el vocabulario ni el mapeo de salida CTC, imprescindible para decodificar correctamente las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaneChoeun/Restnet-Transform-CTC
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados al modelo.
