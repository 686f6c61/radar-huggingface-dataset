# wst2002rk/yournoticedecoder-qwen3.5-2b

## Resumen

YourNoticeDecoder es un adaptador LoRA (PEFT) publicado por el usuario wst2002rk sobre el modelo base Qwen/Qwen3.5-2B. Su proposito es especializar un modelo de 2.000 millones de parametros en la lectura y resumen estructurado de notificaciones administrativas y financieras de la India: facturas de electricidad, SMS bancarios, intimaciones del impuesto sobre la renta, citaciones judiciales o recordatorios de cuotas, en ingles, hindi o hinglish.

El adaptador resuelve un problema concreto: extraer la cantidad economica y la fecha limite correctas de documentos llenos de cifras distractoras (fecha de la carta, numero de referencia, pago del mes anterior, telefono de atencion al cliente) y responder en siete lineas fijas, indicando "Not mentioned" cuando el dato no aparece en lugar de inventarlo. Segun la model card, con solo 2B de parametros supera al Qwen3.5-9B sin entrenar en acierto conjunto de importe y fecha en el conjunto de prueba dificil (87,9% frente a 83,3%).

Es relevante porque demuestra que un ajuste LoRA pequeno (repositorio de 0,2 GB) puede igualar o superar a modelos cuatro veces mayores en una tarea de extraccion documental acotada, con un coste de despliegue muy bajo y sin necesidad de instrucciones de formato en la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador puede combinarse con el base cuantizado) |
| Idiomas soportados | Ingles (en), hindi (hi) y hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5. El repositorio contiene unicamente los pesos del adaptador en formato PEFT (0,2 GB), por lo que la inferencia requiere cargar el modelo base Qwen/Qwen3.5-2B y aplicar el adaptador encima.

El entrenamiento se realizo sobre un conjunto de notificaciones denominado "Adaption" en la model card, con datos en ingles, hindi y hinglish. El objetivo de entrenamiento es una salida de siete lineas fijas: resumen, importe, fecha limite, que hacer, consecuencias de ignorar, urgencia y comprobacion de estafa. La model card destaca que el modelo aprende a emitir "Not mentioned" cuando el importe o la fecha no constan, en lugar de alucinarlos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion estructurada de notificaciones: identifica importe total, fecha limite, acciones recomendadas, consecuencias y nivel de urgencia.
- Deteccion de posibles estafas: senala notificaciones sospechosas y reduce las falsas alarmas sobre avisos genuinos.
- Multilingue: responde en el idioma de la notificacion (ingles, hindi o hinglish).
- Abstenerse cuando falta informacion: devuelve "Not mentioned" en lugar de inventar importes o fechas.
- Formato de salida fijo de siete lineas, sin necesidad de instrucciones de formato en el prompt.
- Razonamiento sobre documentos con cifras distractoras (fechas de carta, numeros de referencia, pagos previos, telefonos de atencion).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en banca: el modelo puede recibir un SMS de impago de cuota y devolver al usuario el importe exacto, la fecha limite y los pasos a seguir, gracias a su capacidad de distinguir el importe real de cifras distractoras como el pago del mes anterior.
- Gestion de facturas de electricidad: un chatbot o formulario puede pasar la factura al adaptador y obtener un resumen de siete lineas con el importe a pagar y la fecha limite, sin necesidad de reglas de extraccion especificas por operador.
- Triaje de intimaciones fiscales: en un flujo de back office, el modelo clasifica la urgencia y resume las acciones requeridas de una intimacion del impuesto sobre la renta, reduciendo el tiempo de revision manual.
- Deteccion de estafas en notificaciones: el adaptador marca como sospechosos mensajes fraudulentos y, segun la model card, reduce las falsas alarmas al 1% en el conjunto de prueba dificil frente al 17,7% del 2B sin entrenar.
- Soporte a usuarios en hindi y hinglish: al responder en el idioma de la notificacion, cubre a usuarios que reciben comunicaciones en hindi o en hinglish, algo que los modelos base sin entrenar no logran (0% de acierto en idioma segun la model card).
- Clasificacion de citaciones judiciales y recordatorios de cuotas: el modelo extrae fecha limite y urgencia para priorizar casos en un sistema de gestion de expedientes.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 2B, puede ejecutarse en GPU de consumo o incluso en CPU con cuantizacion, lo que permite integrarlo en aplicaciones locales de gestion documental.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. En todos los casos, los modelos base reciben la instruccion completa de formato, mientras que YourNoticeDecoder recibe solo la notificacion.

Conjunto de prueba limpio (240 notificaciones):

| Modelo | Importe correcto | Fecha correcta | Ambos correctos | Inventa importe | Inventa fecha | Estafas detectadas | Falsas alarmas | Falsas alarmas sin placeholders |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B sin entrenar | 85,8% | 90,4% | 81,2% | 32,8% | 1,8% | 75,0% | 14,1% | 3,1% |
| Qwen3.5-9B sin entrenar | 100,0% | 100,0% | 100,0% | 0,0% | 0,0% | 100,0% | 25,0% | 17,7% |
| YourNoticeDecoder | 97,9% | 100,0% | 97,9% | 0,0% | 0,0% | 100,0% | 3,6% | 3,6% |

Conjunto de prueba dificil (240 notificaciones con fechas de emision, pagos previos, referencias y telefonos):

| Modelo | Importe correcto | Fecha correcta | Ambos correctos | Inventa importe | Inventa fecha | Estafas detectadas | Falsas alarmas | Falsas alarmas sin placeholders |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B sin entrenar | 84,6% | 72,5% | 61,7% | 45,6% | 41,6% | 89,6% | 17,7% | 8,9% |
| Qwen3.5-9B sin entrenar | 89,6% | 93,8% | 83,3% | 32,4% | 14,9% | 100,0% | 21,9% | 14,6% |
| YourNoticeDecoder | 90,4% | 97,1% | 87,9% | 23,5% | 6,9% | 97,9% | 1,0% | 1,0% |

Filas Adaption retenidas (misma fuente que entrenamiento, nunca vistas):

| Modelo | Importe correcto | Fecha correcta | Ambos correctos | Inventa importe | Inventa fecha | Estafas detectadas | Falsas alarmas | Falsas alarmas sin placeholders |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B sin entrenar | 86,0% | 91,3% | 77,3% | 8,0% | 3,7% | 80,3% | 27,0% | 15,7% |
| Qwen3.5-9B sin entrenar | 94,0% | 96,0% | 90,0% | 2,0% | 3,7% | 98,4% | 39,3% | 19,1% |
| YourNoticeDecoder | 96,0% | 98,0% | 94,0% | 2,0% | 1,2% | 91,8% | 14,6% | 14,6% |

Notificaciones de estres (20 casos atipicos escritos a mano):

| Modelo | Importe correcto | Fecha correcta | Ambos correctos | Inventa importe | Inventa fecha | Estafas detectadas | Falsas alarmas | Falsas alarmas sin placeholders |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B sin entrenar | 75,0% | 95,0% | 70,0% | 33,3% | 0,0% | 75,0% | 18,8% | 6,2% |
| Qwen3.5-9B sin entrenar | 85,0% | 100,0% | 85,0% | 33,3% | 0,0% | 100,0% | 31,2% | 31,2% |
| YourNoticeDecoder | 80,0% | 85,0% | 75,0% | 33,3% | 25,0% | 100,0% | 6,2% | 6,2% |

Acierto en el idioma de la notificacion (conjuntos limpio y dificil, 160 notificaciones por idioma):

| Modelo | Ingles | Hindi | Hinglish |
|---|---|---|---|
| Qwen3.5-2B sin entrenar | 100% | 0% | 0% |
| Qwen3.5-9B sin entrenar | 100% | 0% | 0% |
| YourNoticeDecoder | 100% | 100% | 100% |

## Requisitos de hardware

- VRAM estimada: para un modelo de 2B en precision FP16 se necesitan aproximadamente 4-5 GB de VRAM; en cuantizacion de 4 bits, alrededor de 1,5-2 GB. El adaptador anade un consumo minimo (repositorio de 0,2 GB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16, como RTX 3060, RTX 4060, RTX 4090 o superiores; en entornos de servidor, A100, H100 o L4 son mas que suficientes.
- GPU de consumo: si, cabe en GPU de consumo de gama media con cuantizacion de 4 bits.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3.5-2B, puede cargarse con la libreria transformers y PEFT; para servirlo en produccion son adecuados vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF. No se documentan opciones especificas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (ambos correctos, prueba dificil) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YourNoticeDecoder | 2B + adaptador LoRA | No disponible | 87,9% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-2B sin entrenar | 2B | No disponible | 61,7% | Apache 2.0 | Hugging Face |
| Qwen3.5-9B sin entrenar | 9B | No disponible | 83,3% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros adaptadores especializados en notificaciones para comparar. La comparativa se limita a los modelos base evaluados en la model card.

## Limitaciones y advertencias

- Dominio muy acotado: el adaptador esta entrenado para notificaciones administrativas y financieras de la India; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en importes y fechas: en el conjunto de prueba dificil inventa un importe en el 23,5% de las notificaciones que no lo tienen y una fecha en el 6,9%; en las notificaciones de estres, la tasa de invencion de fecha sube al 25%.
- Idiomas limitados: solo ingles, hindi y hinglish; no se documenta soporte para otras lenguas.
- Dependencia del modelo base: el adaptador requiere cargar Qwen/Qwen3.5-2B; no es un modelo autonomo.
- Falsas alarmas de estafa: aunque bajas en la prueba dificil (1%), en las filas Adaption retenidas alcanzan el 14,6%.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- No se documentan sesgos conocidos ni limitaciones de contexto en la informacion disponible.
- El ejemplo de la model card aparece truncado en la informacion proporcionada, por lo que no se puede verificar la salida completa.

## Enlaces

- Hugging Face: https://huggingface.co/wst2002rk/yournoticedecoder-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
