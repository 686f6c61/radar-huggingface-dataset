# OnePoke2/qwen-3stmt-deck-lora

## Resumen

`OnePoke2/qwen-3stmt-deck-lora` es un adaptador LoRA desarrollado por el usuario OnePoke2 que se monta sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct` de Alibaba Qwen. Su proposito es muy concreto: transformar los datos numericos de los tres estados financieros de una empresa japonesa (cuenta de perdidas y ganancias, balance de situacion y estado de flujos de efectivo) en una tabla DSL de 24 filas fijas, pensada para incrustarse como primera diapositiva 16:9 de una presentacion corporativa. El modelo no analiza ni interpreta los datos: solo los reestructura en un formato tabular determinista.

El adaptador emplea LoRA con rango 16, alpha 32 y dropout 0,05, y se entreno sobre 171 muestras sinteticas generadas a partir de 28 perfiles de empresa distintos, con tres periodos contables por muestra y garantizando identidades contables (cuadre de balance, coherencia de flujos y saldo de caja). El entrenamiento se hizo en CPU con 6 hilos durante unos 61 minutos, lo que da una idea de la escala modesta del proyecto.

Es relevante ahora porque ejemplifica un patron muy util en produccion: usar un modelo pequeno y especializado para una tarea de estructuración estricta, delegando los calculos analiticos al codigo Python determinista. Con un modelo base de solo 0,5 mil millones de parametros, el autor reporta un 95,8% de tablas completamente correctas en validacion, lo que demuestra que la especializacion via LoRA puede compensar la falta de capacidad bruta del modelo base en tareas de formato fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=16, alpha=32, dropout=0,05) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible; el autor usa float32 en el ejemplo de inferencia |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. La contribucion del LoRA es un conjunto de matrices de bajo rango (r=16, alpha=32, dropout=0,05) que reorientan la generacion del modelo base hacia un formato DSL de 24 lineas fijas: 7 lineas de cuenta de resultados, 10 de balance y 7 de flujos de efectivo, precedidas de una linea de titulo y cerradas con un token `END`. Cada linea sigue el patron `<elemento>|<periodo1>,<periodo2>,<periodo3>` con enteros sin separador de miles y negativos con signo menos.

Los datos de entrenamiento son 100% sinteticos: 28 perfiles de empresa que varian sector, crecimiento, rentabilidad, capital circulante y estructura de capital, de los que se generaron 172 muestras (una descartada por exceder la longitud maxima, quedando 171). Cada muestra contiene tres periodos contables construidos para satisfacer identidades contables: cuadre de balance, coherencia entre flujos y variacion de caja, y saldo inicial/final de efectivo. El entrenamiento consistio en 2 epocas sobre CPU con 6 hilos, con una duracion total de aproximadamente 61 minutos. No se menciona uso de RLHF ni DPO; es un ajuste supervisado clasico sobre el formato de salida.

## Capacidades

- Generacion de texto estructurado en formato DSL tabular de 24 filas fijas a partir de datos JSON de entrada.
- Reestructuracion de datos contables japoneses (PL, BS, CF) en una tabla de presentacion con tres periodos.
- Respeto estricto del orden de filas y del esquema fijo: no anade, omite ni reordena lineas.
- Formateo numerico controlado: enteros sin separadores, negativos con signo menos.
- Generacion de un titulo de diapositiva seleccionado entre tres opciones predefinidas.
- Capacidad multilingue limitada al japones; no se documenta soporte de otros idiomas.
- No soporta tool calling, function calling ni razonamiento multi-paso; su alcance es exclusivamente la transformacion de formato.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion automatica de la primera diapositiva de informes financieros: el modelo recibe los datos de los tres estados contables en JSON y devuelve el DSL listo para renderizar como tabla en una presentacion 16:9, eliminando el trabajo manual de maquetacion en herramientas como PowerPoint.
- Integracion en pipelines de reporting mensual: un script en Python parsea los TSV de Excel, invoca el adaptador, valida la salida contra los datos de entrada y genera el PPTX y el Excel finales; el autor publica este pipeline completo en un Space.
- Estandarizacion de formatos entre equipos: al fijar un DSL de 24 filas, todas las areas de la empresa producen tablas con la misma estructura, lo que facilita su comparacion y su volcado a sistemas posteriores.
- Prototipado rapido en entornos con recursos limitados: al ejecutarse en CPU con 6 hilos y un modelo base de 0,5B en float32, puede desplegarse en portatiles o contenedores sin GPU, con un coste de inferencia de unos 60 segundos por tabla.
- Generacion de datos de prueba y demos: util para crear presentaciones financieras sinteticas o conjuntos de datos de ejemplo con estructura contable coherente.
- Educacion y formacion interna: permite a analistas junior ver como se estructura una tabla resumen de los tres estados financieros a partir de los datos brutos, con validacion automatica de cuadres.
- Preprocesado para modelos mayores: el DSL generado puede alimentar a un modelo de mayor tamano que se encargue del analisis cualitativo, separando la estructuración determinista del razonamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 24 muestras de validacion (empresas y periodos no vistos durante el entrenamiento):

| Metrica | Modelo base | Adaptador LoRA |
|---|---|---|
| Las 24 filas generadas correctamente | 0,0% | 95,8% |
| Coincidencia de filas | 0,0% | 99,3% |
| Coincidencia de celdas (72 celdas: 24 filas x 3 periodos) | 0,0% | 99,4% |
| Tabla completa identica | 0,0% | 95,8% |

Notas sobre la evaluacion: 23 de las 24 muestras produjeron las 24 filas exactas; la restante omitio las tres ultimas filas (caja inicial, caja final y flujo de caja libre), que el autor recomienda completar desde los datos de entrada en el codigo de inferencia. El tiempo de inferencia reportado es de aproximadamente 60 segundos por muestra en CPU con 6 hilos y `max_new_tokens=620`. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el autor ejecuta la inferencia en CPU con 6 hilos. En float32, el modelo base de 0,5B ocupa aproximadamente 2 GB de RAM mas el adaptador.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM puede alojar el modelo en float16 o cuantizado; no se documentan pruebas en GPU especificas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), aunque el caso de uso documentado es CPU.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor); el formato LoRA sobre safetensors es compatible con llama.cpp, Ollama y vLLM previa fusion o conversion, aunque el autor no documenta estos flujos.
- Latencia y throughput: aproximadamente 60 segundos por tabla en CPU de 6 hilos con `max_new_tokens=620`; no se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OnePoke2/qwen-3stmt-deck-lora | 0,5B + LoRA | no disponible | Estructuracion de estados financieros japoneses en DSL | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Instrucciones generales | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Instrucciones generales | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible | Instrucciones generales, mayor capacidad de razonamiento | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre este adaptador y alternativas especializadas en generacion de informes financieros; la comparativa se limita a la familia Qwen2.5 por ser el linaje directo del modelo. El adaptador supera claramente al modelo base en la tarea especifica (95,8% frente a 0,0% en tablas completas), pero no se han evaluado sus capacidades fuera de ese dominio.

## Limitaciones y advertencias

- Esquema de entrada rigido: solo acepta PL de 7 lineas, BS de 10 lineas y CF de 7 lineas, con exactamente tres periodos; cualquier variacion rompe la tarea.
- La exactitud numerica depende de los datos de entrada; el propio autor recomienda validar la salida contra la entrada y corregir automaticamente las discrepancias.
- En la validacion, 1 de cada 24 muestras omitio las tres ultimas filas, por lo que la salida no es fiable al 100% sin postprocesado.
- No es una herramienta de auditoria contable ni de decision de inversion; el autor lo advierte explicitamente.
- No contempla diferencias entre marcos contables (J-GAAP frente a IFRS).
- El texto analitico y las propuestas no los genera el modelo: son plantillas calculadas en Python a partir de los numeros de entrada.
- Solo soporta japones; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en los valores numericos si la entrada es ambigua o esta mal formada; la validacion externa es obligatoria en produccion.
- Licencia Apache-2.0 permite uso comercial, pero esta sujeta a la licencia del modelo base Qwen2.5-0.5B-Instruct; conviene revisar los terminos de Qwen.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento comunitario documentado; la fecha de creacion indicada (2026-12-03) resulta anomala y conviene verificarla.
- Entrenado en CPU sobre 171 muestras sinteticas; la diversidad de datos es limitada y podria no generalizar a estructuras contables atipicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OnePoke2/qwen-3stmt-deck-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Space con el pipeline completo (TSV a PPTX/Excel), referenciado en la model card: no disponible la URL exacta en la informacion proporcionada
- Paper o blog tecnico del autor: no disponible
- Repositorio de codigo: no disponible
