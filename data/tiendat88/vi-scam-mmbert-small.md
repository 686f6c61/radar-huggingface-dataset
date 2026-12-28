# Tiendat88/vi-scam-mmbert-small

## Resumen

vi-scam-mmbert-small es un clasificador de texto multi-etiqueta en vietnamita especializado en la deteccion de mensajes fraudulentos (SMS y conversaciones de varios turnos). Lo desarrolla el usuario Tiendat88 sobre el modelo base jhu-clsp/mmBERT-small, un transformer encoder de la familia ModernBERT orientado a idiomas con representacion limitada en los modelos habituales. El modelo no se limita a una etiqueta binaria: devuelve una etiqueta principal (`SCAM`, `SPAM_AD`, entre otras) y un conjunto de etiquetas de tipo de fraude (`BANK`, `AUTHORITY`, `JOB_TASK`, `LOAN`, `INVESTMENT`, `PRIZE`) y de señales de aviso, lo que permite construir avisos accionables y no solo alarmas.

El modelo tiene 140.648.466 parametros y una ventana de 512 tokens, con pesos en safetensors y una variante ONNX cuantizada en int8 (142 MB frente a 563 MB en precision completa). Su relevancia practica es acotada pero clara: es una pieza de guardrail barata, ejecutable en CPU, para filtrar y etiquetar spam y fraude en vietnamita en plataformas de mensajeria, moderacion de comunidades o pipelines de atencion al cliente.

El propio autor la declara experimental (v0.2) y no alcanza su objetivo interno de F1 en SMS reales (0,857 frente a 0,90). Aproximadamente el 44% de los datos de entrenamiento fueron generados por IA y ningun etiquetado ha sido revisado por personas, por lo que debe usarse como ayuda de aviso y nunca como mecanismo de bloqueo automatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.648.466 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX cuantizado); pesos completos en safetensors |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX (incluye `onnx/model_quantized.onnx`) |
| Tarea | clasificacion de texto multi-etiqueta |
| Etiquetas | `SCAM`, `SPAM_AD`, `BANK`, `AUTHORITY`, `JOB_TASK`, `LOAN`, `INVESTMENT`, `PRIZE` y señales de aviso |
| Umbrales recomendados | SCAM 0,35; SPAM_AD 0,7; señales 0,4 |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

Se trata de un encoder ModernBERT (familia mmBERT-small, de jhu-clsp) afinado como clasificador multi-etiqueta con cabeza sigmoide, en lugar de softmax: cada etiqueta se predice de forma independiente y se aplica un umbral propio. La entrada admite tanto un SMS suelto como una conversacion formateada linea a linea con el patron `Nombre: contenido`, con un maximo de 512 tokens. El modelo puede ejecutarse con `transformers` (pipeline de `text-classification`), con el helper incluido `vi_scam.py` (que aplica umbrales y devuelve un veredicto con `label`, `advice`, `risky`, `scam_score`, `spam_ad_score`, `type` y `signals`) o con la variante ONNX.

Los datos de entrenamiento provienen de varios conjuntos publicos en vietnamita: `trannguyenthaituan/vietnamese_sms_dataset`, `huyleit/vietnamese-social-moderation`, `5CD-AI/Vietnamese-Multi-turn-Chat-Alpaca`, `adamtc/scam_dialogues` y un banco propio, `Tiendat88/vi-scam-bench`. Segun el autor, cerca del 44% de los datos de entrenamiento fueron escritos o generados por IA, las etiquetas fueron asignadas por IA y las pruebas manuales tambien las escribio una IA sin revision humana. No se especifica el numero total de tokens de entrenamiento ni si se empleo RLHF, DPO u otra fase de ajuste por preferencias.

La cuantizacion int8 de ONNX reduce el peso de 563 MB a 142 MB y, segun el autor, duplica la velocidad en CPU (Apple M3 Max, 4 hilos). La diferencia observada en F1 sobre SMS reales entre el modelo completo y el cuantizado (0,857 frente a 0,905) procede de solo 7 mensajes mal clasificados y no debe interpretarse como superioridad del modelo cuantizado, que ademas no se ha evaluado en el conjunto cerrado.

## Capacidades

- Clasificacion multi-etiqueta de mensajes fraudulentos en vietnamita, con etiqueta principal y tipos de fraude (`BANK`, `AUTHORITY`, `JOB_TASK`, `LOAN`, `INVESTMENT`, `PRIZE`).
- Deteccion de señales de alarma concretas: peticion de OTP, peticion de transferencia, enlaces sospechosos, instalacion de aplicaciones.
- Analisis tanto de SMS individuales como de conversaciones multi-turno de hasta 512 tokens.
- Distincion entre fraude (`SCAM`) y promocion de apuestas o publicidad basura (`SPAM_AD`), con umbrales independientes.
- Soporte de cuantizacion int8 en ONNX para inferencia en CPU.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Filtro preliminar en plataformas de mensajeria: clasificar SMS entrantes en tiempo real con la variante ONNX int8 en CPU y marcar los de alta probabilidad para revision, gracias a sus 512 tokens de contexto y a la inferencia rapida y ligera.
- Avisos al usuario dentro de una app: usar `vi_scam.py` para mostrar un banner de advertencia con el tipo de fraude y las señales detectadas, en lugar de bloquear el mensaje de forma automatica.
- Moderacion de comunidades y comentarios: clasificar lotes de mensajes sospechosos en grupos de compraventa o foros, tratando `SPAM_AD` y `SCAM` como categorias separadas para los equipos de moderacion.
- Analisis de conversaciones multi-turno: pasar el hilo formateado como `Nombre: contenido` para detectar fraude solo visible a partir de la interaccion (por ejemplo, el clasico esquema de tareas remuneradas con pago anticipado).
- Sistemas de seguridad para banca y telecomunicaciones: enriquecer alertas antifraude con el tipo de fraude y la puntuacion por etiqueta, integrarlo como paso de premenu en una cola de revision humana.
- Investigacion y evaluacion de modelos: utilizarlo como linea base reproducible sobre `Tiendat88/vi-scam-bench` para comparar futuros clasificadores de fraude en vietnamita.
- Etiquetado asistido de datos: preclasificar corpus nuevos en vietnamita y acelerar el cribado humano, teniendo en cuenta que sus propias etiquetas provienen parcialmente de IA y requieren revision.

## Benchmarks y rendimiento

| Medida | Objetivo previo | Resultado |
|---|---|---|
| F1 SCAM en SMS reales (dev) | >= 0,90 | 0,857 (no cumplido; 5/62 fraudes omitidos, 10/378 legitimos señalados) |
| Recall SCAM, conjunto cerrado | >= 0,90 | 0,986 (cumplido) |
| Falsas alarmas sobre legitimos, conjunto cerrado | <= 8% | 2/67 = 3,0% (cumplido) |
| Macro F1 de tipo de fraude, conjunto cerrado | >= 0,75 | 0,858 (cumplido) |
| F1 SCAM frente a dos lineas base, conjunto cerrado | superior a ambas | 0,979 frente a 0,593 y 0,716 (cumplido) |

Segundo conjunto cerrado (124 muestras nuevas: 54 fraudes, 70 legitimos; escritas por IA, sin revision humana, generadas despues de entrenar este modelo):

| Modelo | Fraudes detectados | Falsas alarmas | F1 SCAM |
|---|---|---|---|
| vi-scam-mmbert-small | 54/54 | 2/70 | 0,982 |
| nxtcute/fine-tune-xlmr… | 42/54 | 13/70 | 0,771 |
| MinkPhc/visobert-scam-vn | 54/54 | 61/70 | 0,639 |

Macro F1 de tipo de fraude en ese conjunto: 0,878.

Desglose por etiqueta en el conjunto escrito a mano (dev) y en SMS reales (dev):

| Etiqueta | F1 escrito (dev) | n | F1 SMS real (dev) | n |
|---|---|---|---|---|
| `SCAM` | 0,981 | 108 | 0,857 | 62 |
| `SPAM_AD` | 0,667 | 14 | 0,845 | 40 |
| `BANK` | 0,783 | 13 | 0,903 | 15 |
| `AUTHORITY` | 0,800 | 14 | 0,696 | 9 |
| `JOB_TASK` | 0,960 | 12 | 0,778 | 8 |
| `LOAN` | 0,917 | 12 | 0,737 | 12 |
| `INVESTMENT` | 0,909 | 12 | 0,667 | 1 |
| `PRIZE` | no disponible | no disponible | no disponible | no disponible |

En el conjunto escrito a mano, `SCAM` por tipo de mensaje alcanza F1 0,992 en mensajes individuales y 0,965 en chats multi-turno. Comparacion del modelo completo con el ONNX int8 en F1 SCAM con umbral 0,35: conjunto escrito 0,981 frente a 0,977; SMS reales 0,857 frente a 0,905. El autor advierte que la mejora aparente en SMS reales proviene de 7 mensajes y que la version cuantizada no se ha evaluado en el conjunto cerrado.

## Requisitos de hardware

- VRAM para inferencia en precision completa: del orden de 0,6 GB en FP32 (563 MB de pesos ONNX de referencia), con pico adicional por activaciones y batch pequeño; no se publican cifras oficiales.
- VRAM para ONNX int8: aproximadamente 142 MB de pesos, ejecutable integramente en CPU.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; en entornos de servidor, A100 o H100 no son necesarias, el modelo rinde mejor en CPU o en GPU de gama baja por su tamaño.
- Cabe en cualquier GPU consumer actual; tambien en Apple Silicon, donde el autor reporta aproximadamente el doble de velocidad en CPU con 4 hilos usando la variante int8 frente al modelo completo.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`, ONNX Runtime (variante int8), `text-embeddings-inference` y endpoints compatibles.
- Latencia y throughput: no publicados de forma cuantitativa, salvo la relacion aproximada de 2x en CPU (Apple M3 Max, 4 hilos) entre el modelo cuantizado y el completo. No hay datos de vLLM, llama.cpp ni Ollama, ya que no es un modelo generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 SCAM (conjunto cerrado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vi-scam-mmbert-small | 140,6 M | 512 tokens | 0,982 | MIT | Hugging Face (Tiendat88) |
| nxtcute/fine-tune-xlmr… | no disponible | no disponible | 0,771 | no disponible | Hugging Face |
| MinkPhc/visobert-scam-vn | no disponible | no disponible | 0,639 | no disponible | Hugging Face |

Los datos comparativos proceden del propio autor del modelo, que evaluo las dos lineas base en su segundo conjunto cerrado. No se dispone de parametros, contexto ni licencia de las alternativas en la informacion disponible, por lo que la comparacion debe tomarse con cautela.

## Limitaciones y advertencias

- Version experimental (v0.2): no alcanza el objetivo de F1 0,90 en SMS reales (0,857); se le escapan 5 de 62 fraudes y señala 10 de 378 mensajes legitimos.
- Uso previsto solo como ayuda de aviso: el autor prohibe explicitamente emplearlo para bloquear o eliminar mensajes automaticamente, bloquear cuentas o concluir que alguien es criminal.
- Un mensaje no señalado no implica que sea seguro.
- Sesgo de etiqueta conocida: las promociones de apuestas suelen recibir `SPAM_AD` y no `SCAM`; si se quiere cubrir ambos casos hay que considerar la etiqueta `risky` (SCAM o SPAM_AD) y aplicar umbrales distintos.
- Calidad de datos: aproximadamente el 44% de los datos de entrenamiento fueron escritos o generados por IA, las etiquetas las asigno IA y las pruebas manuales las escribio IA sin revision humana.
- Brecha entre dominios: las puntuaciones en mensajes escritos a mano son muy superiores a las de SMS reales; el autor recomienda tomar el dato de SMS reales como expectativa realista.
- Rendimiento debil en etiquetas poco representadas en SMS reales: `INVESTMENT` (n=1), `AUTHORITY` (F1 0,696), `LOAN` (0,737) y `JOB_TASK` (0,778).
- `SPAM_AD` muestra recall bajo en el conjunto escrito a mano (0,500).
- La version cuantizada int8 no se ha evaluado en el conjunto cerrado.
- Solamente vietnamita; ventana de 512 tokens, insuficiente para hilos muy largos salvo que se resuman o trunquen.
- Licencia MIT, por lo que el uso comercial esta permitido, pero la responsabilidad sobre el uso en produccion y sobre las consecuencias de falsos positivos y negativos recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/vi-scam-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset usado: https://huggingface.co/datasets/trannguyenthaituan/vietnamese_sms_dataset
- Dataset usado: https://huggingface.co/datasets/huyleit/vietnamese-social-moderation
- Dataset usado: https://huggingface.co/datasets/5CD-AI/Vietnamese-Multi-turn-Chat-Alpaca
- Dataset usado: https://huggingface.co/datasets/adamtc/scam_dialogues
- Dataset de evaluacion: https://huggingface.co/datasets/Tiendat88/vi-scam-bench
- Linea base comparada: nxtcute/fine-tune-xlmr (repositorio no verificado en la informacion disponible)
- Linea base comparada: https://huggingface.co/MinkPhc/visobert-scam-vn
