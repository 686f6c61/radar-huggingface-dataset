# YazidFarez/receipt-distill-qwen2.5-1.5b-gguf

## Resumen

receipt-distill es un ajuste fino de Qwen2.5-1.5B-Instruct especializado en una única tarea: convertir el texto OCR de un recibo de caja en un objeto JSON estructurado con artículos, subtotales, impuestos, total y desglose de pago. Lo desarrolla el usuario YazidFarez y se distribuye en formato GGUF cuantizado a 8 bits, pensado para ejecutarse en CPU. El modelo no procesa imágenes: recibe texto y devuelve JSON.

La relevancia del proyecto está en su enfoque de destilación: se entrenó a partir de las salidas de gpt-oss-120b como modelo profesor, combinando 579 ejemplos etiquetados sobre recibos reales de CORD v2 y 622 ejemplos sintéticos. Según la model card, el estudiante de 1.500 millones de parámetros supera ligeramente al profesor de 120.000 millones en el test de CORD v2, lo que ilustra el potencial de la destilación de tareas estrechas.

El modelo está limitado a recibos indonesios en rupias, con idiomas declarados indonesio e inglés, y su uso previsto es la extracción de información con decodificación JSON restringida. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q8_0 (fichero publicado); se menciona una variante Q4_K_M descartada por errores |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo fusionado y cuantizado); no se publican safetensors del ajuste |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parámetros. Sobre esa base se aplicó un LoRA codificado a mano con rango 16 y alpha 32, learning rate 2e-4, batch efectivo de 16 y 2 épocas seleccionadas por validación, entrenado en fp16 sobre una GPU T4. El adaptador se fusionó con los pesos base y se convirtió a GGUF con llama.cpp build `b12977`.

Los datos de entrenamiento son 579 ejemplos derivados de recibos reales de CORD v2 (con y sin ruido) etiquetados por gpt-oss-120b, más 622 ejemplos sintéticos cuya respuesta se conoce por construcción. Las anotaciones humanas de CORD no se usaron como objetivo de entrenamiento: sirvieron para calibrar el generador sintético, mostrar un ejemplo al profesor y elegir hiperparámetros en validación. Se eliminaron los ejemplos que describían la misma comanda que un recibo de validación o test. La innovación principal no es arquitectónica sino metodológica: destilación de una tarea de extracción muy acotada con salida JSON validada por esquema y decodificación restringida.

## Capacidades

- Extracción de información de texto OCR de recibos: artículos (nombre, cantidad, precio unitario, precio, descuento, subartículos), subtotal, descuento, servicio, impuesto, otros cargos, total, efectivo, tarjeta, pago electrónico y cambio.
- Generación de JSON válido conforme a un esquema predefinido (`schema_reponse.json`) con decodificación restringida.
- Conversación con plantilla de chat de Qwen (`<|im_start|>` / `<|im_end|>`) y rol de sistema para fijar la instrucción.
- Multilingüe limitado: indonesio e inglés declarados; la tarea se ha aprendido sobre recibos en indonesio.
- No soporta visión: no lee imágenes, solo texto OCR.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso más allá de la generación estructurada.
- No se documenta modo de razonamiento explícito, audio ni otras modalidades.

## Casos de uso

- Digitalización de tickets de caja para contabilidad: el modelo recibe el texto OCR de un recibo y devuelve un JSON con artículos y totales que puede volcarse a un ERP o base de datos; encaja por su salida estructurada validada por esquema.
- Automatización de gastos de empleados: procesar lotes de recibos escaneados y extraer el total y el método de pago para conciliación, con revisión humana por la tasa de error documentada.
- Preprocesado en pipelines de OCR: usar el modelo como etapa de estructuración tras un motor OCR (Tesseract, PaddleOCR) para convertir texto plano en registros normalizados.
- Extracción en el borde o en local: al ejecutarse en CPU con llama.cpp y un GGUF de 1,65 GB, permite desplegar la extracción en portátiles o servidores sin GPU, útil para privacidad de datos financieros.
- Generación de datasets etiquetados: el propio enfoque de destilación puede reproducirse para crear anotaciones JSON de recibos a partir de texto OCR y validar esquemas.
- Prototipado rápido de extracción documental: como base para experimentar con decodificación restringida y esquemas JSON en tareas de información estructurada antes de escalar a modelos mayores.
- Verificación de totales en auditoría interna: contrastar el total extraído con la suma de artículos como control automático, dado que el modelo acierta el total en el 94 % de los casos del test.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test de CORD v2 (100 recibos), con el fichero Q8_0, llama.cpp en CPU y decodificación restringida:

| Metrica | gpt-oss-120b (profesor) | receipt-distill Q8_0 |
|---|---|---|
| F1 de Donut | 81,2 % | 86,1 % |
| Recibos completamente correctos | 37 % | 51 % |
| Total correcto | 88 % | 94 % |
| JSON valido | 97 % | 100 % |

Datos adicionales de la model card: la diferencia con el profesor es de +4,9 puntos de F1 (IC 95 % [+1,3; +8,3]) y +14 puntos de recibos correctos ([+5; +23]), con McNemar p = 0,007; la diferencia en total no es significativa (p = 0,11). El mismo modelo entrenado sobre anotaciones humanas de CORD alcanza 90,4 % de F1 y 59 % de recibos correctos antes de cuantizar. Con errores de OCR simulados en 55 recibos, el F1 antes de cuantizar baja de 85,6 % a 78,9 %. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el GGUF Q8_0 de 1,65 GB requiere aproximadamente 2 GB de VRAM más overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4090) puede ejecutar el modelo; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM.
- Despliegue: llama.cpp (`llama-server`), Ollama y otros runners compatibles con GGUF; el ejemplo oficial usa `llama-server -m receipt-distill-Q8_0.gguf -c 4096 -np 1 --port 8080`.
- Latencia: aproximadamente 15 segundos por recibo en un procesador de portátil de 4 núcleos (i5-8365U) según la model card. El throughput no se documenta para GPU.
- Configuración de generación: greedy (`temperature=0`, `top_k=1`), sin penalización de repetición, `n_predict=768` y esquema JSON adjunto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| receipt-distill (este) | 1,5 B | no disponible (ejemplo a 4096) | Extraccion JSON de recibos por destilacion | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (modelo base) | Instrucciones generales | Apache 2.0 | safetensors y GGUF |
| gpt-oss-120b (profesor) | 120 B (MoE, activos no disponibles) | no disponible | Propósito general | no disponible en la informacion | no disponible en la informacion |
| Donut (naver-clova-ix) | no disponible | no disponible | Extraccion documento a JSON desde imagen | no disponible en la informacion | Hugging Face |

La comparación directa con Donut aparece en los benchmarks de la model card, pero no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Un recibo de cada dos contiene al menos un error según la model card; los importes deben revisarse antes de cualquier uso contable.
- Entrenado y evaluado solo con recibos indonesios en rupias; otros países, idiomas y divisas no están evaluados, y las facturas (cliente, número, IVA) no están cubiertas.
- Los resultados se miden sobre texto anotado de CORD, más limpio que la salida real de un OCR; con errores de OCR simulados el F1 baja de 85,6 % a 78,9 % antes de cuantizar.
- El formato de respuesta está aprendido con una instrucción concreta; cualquier otra instrucción degrada los resultados.
- La cuantización Q4_K_M se descartó porque añadía subtotales inexistentes en los recibos, un riesgo de alucinación numérica en cuantizaciones agresivas.
- Riesgo de sesgo: al derivarse de un dataset de recibos indonesios, puede fallar en formatos de ticket de otras regiones.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre exactitud de datos financieros recae en el integrador.
- Contexto efectivo no documentado en la model card; el ejemplo de despliegue limita a 4096 tokens.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YazidFarez/receipt-distill-qwen2.5-1.5b-gguf
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto (código, decisiones e incidencias): https://github.com/yzyazid8-web/receipt-distill
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Referencia de CORD (Park et al., 2019): no disponible en la informacion proporcionada.
