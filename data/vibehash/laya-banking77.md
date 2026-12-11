# VibeHash/laya-banking77

## Resumen

laya-banking77 es un ajuste fino del modelo Laya (convaiinnovations/laya) especializado en clasificación de intenciones para mensajes de clientes bancarios. Lo desarrolla VibeHash y resuelve un problema muy concreto: enrutar automaticamente las consultas de clientes de banca hacia una de las 77 intenciones del conjunto de datos Banking77, devolviendo una distribucion de probabilidad sobre todas ellas en un unico pase hacia delante. Su interes principal no es tanto la precision bruta como la calibracion: el modelo esta disenado para que su confianza sea fiable, de modo que pueda responder por si mismo los mensajes de los que esta seguro y derivar el resto a un agente humano.

El modelo cuenta con 421.293.830 parametros (segun los pesos en safetensors) y se distribuye bajo licencia Apache 2.0. Esta entrenado exclusivamente en ingles y su unico proposito es la clasificacion de texto; no es un modelo generativo de proposito general. La innovacion practica es el mecanismo de prediccion selectiva: durante el ajuste fino se fijo un umbral de confianza de 0.979 que, aplicado al conjunto de test, permite responder automaticamente el 49,4% de los mensajes con un 98,8% de acierto.

Es relevante ahora porque demuestra un patron de despliegue realista para IA en produccion: en lugar de perseguir la maxima precision, prioriza la calibracion y la abstención controlada, lo que reduce el coste de revision humana y limita el riesgo de respuestas erroneas en un dominio sensible como la banca. El repositorio ocupa 0,8 GB y el modelo se ejecuta en una sola GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de convaiinnovations/laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ajuste usa `head_max_len` de 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base Laya; esta ficha solo puede confirmar que laya-banking77 es un ajuste fino supervisado sobre convaiinnovations/laya con una cabeza de clasificacion sobre las 77 intenciones de Banking77. El entrenamiento se realizo con `laya.train.finetune` en sus ajustes por defecto: 4 epocas, tamano de lote efectivo de 64 y funcion de perdida RLCD. Se introdujeron dos cambios fijados antes de evaluar ningun modelo ajustado, entre ellos un `head_max_len` de 512.

El elemento tecnico mas destacable es la prediccion selectiva con calibracion. Durante el ajuste fino se reservaron 400 mensajes de entrenamiento para ajustar un umbral de confianza orientado a alcanzar el 99% de acierto entre las respuestas aceptadas; el umbral resultante fue 0.979. El modelo produce una probabilidad para cada una de las 77 intenciones en un unico pase hacia delante, lo que permite tanto la clasificacion directa como la abstención. El ajuste se realizo con una sola semilla (seed 0) sobre una RTX 4070 SUPER el 2026-11-13. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de Banking77.

## Capacidades

- Clasificacion de intenciones en 77 categorias de banca (Banking77) con una distribucion de probabilidad completa por mensaje.
- Calibracion de confianza: el error de calibracion esperado (ECE) es de 0.0355, lo que hace que la confianza declarada sea interpretable (cuando indica 0.92, acierta aproximadamente el 92% de las veces).
- Prediccion selectiva: devuelve una etiqueta de abstención cuando la confianza no supera el umbral configurado (`min_confidence`), permitiendo el enrutamiento a revision humana.
- Inferencia por lotes mediante `predict_batch(texts, questions, batch_size=32)` para procesar muchos mensajes en pases compartidos.
- Verificacion de integridad de pesos mediante `expected_sha256` y el fichero `SHA256SUMS`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un clasificador, no un generador).
- Capacidades multilingues: no disponible; solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Enrutamiento automatico de tickets en atencion al cliente bancaria: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y, con el umbral de 0.979, responde automaticamente cerca del 49% con un 98,8% de acierto, derivando el resto a un agente humano con la mejor conjetura adjunta.
- Triaje y priorizacion de colas de soporte: al conocer la intencion y la confianza, el sistema puede agrupar consultas por tipo (por ejemplo, cargos, tarjetas, transferencias) y asignarlas al equipo adecuado, reduciendo el tiempo de primera respuesta.
- Deteccion de mensajes fuera de alcance: aunque el modelo siempre elige una de las 77 intenciones, la confianza media sobre consultas fuera de dominio de CLINC150 es de 0.165 y solo el 0,7% supera el umbral, lo que permite filtrar mensajes no bancarios antes de procesarlos.
- Automatizacion de respuestas frecuentes en la app del banco: para intenciones claras y de alta confianza (activacion de tarjeta, cargos por retirada de efectivo, pago rechazado), el modelo puede disparar respuestas predefinidas o flujos de autoservicio sin intervencion humana.
- Analitica de motivos de contacto: clasificar grandes volumenes de mensajes historicos para cuantificar que intenciones generan mas contactos, alimentando decisiones de producto y de contenido en centros de ayuda.
- Control de calidad y auditoria: ejecutar el clasificador sobre transcripciones o correos ya resueltos para verificar que la intencion asignada por el agente coincide con la del modelo y detectar desviaciones sistematicas.
- Integracion en pipelines de CI/CD para evaluacion de modelos: usar el umbral y las metricas de calibracion como referencia reproducible al comparar nuevos ajustes finos antes de desplegarlos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de Banking77 (3.080 mensajes, 40 por intencion):

| Metrica | Laya sin ajustar | laya-banking77 |
|---|---|---|
| Aciertos | 1.354 de 3.080 (44,0%) | 2.817 de 3.080 (91,5%) |
| Intervalo de confianza al 95% | 42,2 a 45,7% | 90,4 a 92,4% |
| Confianza media declarada | 0,566 | 0,917 |
| Error de calibracion (ECE, menor es mejor) | 0,160 | 0,035 |

Rendimiento con prediccion selectiva (umbral 0.979 fijado en entrenamiento, aplicado una vez al test):

| Escenario | Cobertura | Precision entre respuestas |
|---|---|---|
| Umbral fijado en entrenamiento (0.979) | 49,4% (1.523 de 3.080) | 98,8% (1.505 correctas) |
| Corte elegido sobre el propio test (optimista) | 91,9% | 95% |
| Corte elegido sobre el propio test (optimista) | 70,2% | 98% |
| Corte elegido sobre el propio test (optimista) | 46,3% | 99% |

Comparacion con resultados publicados en el paper de Banking77 (Casanueva et al. 2020, Tabla 3, datos completos de entrenamiento): BERT ajustado alcanza 93,66% y USE+ConveRT 93,36%. laya-banking77 queda unos dos puntos por debajo en precision pura y todo su intervalo al 95% queda por debajo de 93,66%; el paper no reporta calibracion ni prediccion selectiva.

Rendimiento de inferencia en RTX 4070 SUPER: mediana de 22 ms por mensaje individual (percentil 95 de 24 ms) y aproximadamente 10 ms por mensaje en lotes de 32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 421 millones de parametros en safetensors, los pesos en precision completa rondan 1,7 GB en FP32 y unos 0,85 GB en FP16/BF16, a lo que hay que sumar el estado de inferencia y los buffers.
- GPU recomendadas: el autor valido el modelo en una RTX 4070 SUPER; cualquier GPU consumer con suficiente VRAM para los pesos deberia poder ejecutarlo.
- Cabe en GPU consumer: si, segun la evidencia del autor en RTX 4070 SUPER.
- Opciones de despliegue: la libreria oficial es `laya` (version 0.4.31 o superior) mediante `laya.load(REPO)` y `model.predict`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 22 ms por mensaje individual, percentil 95 de 24 ms, y aproximadamente 10 ms por mensaje en lotes de 32 (RTX 4070 SUPER).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en Banking77 | Calibracion / selectiva | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| laya-banking77 | 421 M | no disponible | 91,5% (test completo) | ECE 0,0355; umbral 0.979 con 98,8% a 49,4% de cobertura | apache-2.0 | Hugging Face |
| BERT ajustado (paper Banking77) | no disponible | no disponible | 93,66% | no reportada | no disponible | referencia bibliografica |
| USE+ConveRT (paper Banking77) | no disponible | no disponible | 93,36% | no reportada | no disponible | referencia bibliografica |
| Laya sin ajustar | 421 M (base) | no disponible | 44,0% | ECE 0,160 | no disponible | Hugging Face |

No se dispone de datos de calibracion ni de prediccion selectiva para los modelos comparables, por lo que la ventaja de laya-banking77 en ese aspecto no puede contrastarse numericamente con alternativas.

## Limitaciones y advertencias

- Dominio restringido: entrenado con mensajes de clientes bancarios en ingles al estilo de la app de un unico banco; otros bancos, otros productos y otros idiomas no fueron probados.
- Siempre elige una de las 77 intenciones: Banking77 no incluye una categoria "ninguna de estas", por lo que el umbral es la unica barrera frente a mensajes fuera de tema; en la prueba con CLINC150, el 0,7% de las consultas fuera de alcance supero el umbral.
- Precision inferior a las referencias publicadas: 91,5% frente a 93,66% de BERT ajustado; el intervalo al 95% queda enteramente por debajo de esa cifra.
- Debilidades por intencion: soporte de moneda fiat (75% de acierto), transferencia rechazada, transferencia pendiente y saldo no actualizado tras transferencia (77,5% cada una); confusiones frecuentes entre pares plausibles como soporte de moneda fiat y cambio via app, o llegada de tarjeta y estimacion de entrega.
- Una sola semilla de ajuste: no se midio la variabilidad entre semillas, por lo que la robustez del resultado es incierta.
- Umbral ajustado sobre 400 mensajes: en test dio 98,8% de acierto frente al 99% objetivo; los cortes elegidos sobre el propio test son optimistas para mensajes nuevos.
- Riesgo de alucinacion de etiqueta: al no poder abstenerse por diseno, un mensaje ambiguo siempre recibe una de las 77 etiquetas, aunque con baja confianza.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base convaiinnovations/laya antes de un despliegue en produccion.
- Dependencia de la libreria `laya`: el uso requiere instalar `laya==0.4.31` y respetar exactamente el formato de `questions.json` (misma instruccion y mismas 77 opciones en el mismo orden).
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-banking77
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Sitio del autor (servicios de ajuste fino): https://vibehash.org
- Paper de Banking77 (Casanueva et al. 2020): no disponible en la informacion proporcionada (referenciado en la model card como Tabla 3)
