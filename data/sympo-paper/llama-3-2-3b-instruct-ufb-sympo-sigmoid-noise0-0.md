# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.0

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.0 es un ajuste fino de Llama-3.2-3B-Instruct publicado por el grupo sympo-paper como artefacto experimental del artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica SymPO (Symmetric Preference Optimization) con una funcion de perdida sigmoide sobre el conjunto UltraFeedback binarizado, partiendo del checkpoint SFT del mismo autor y sin inyectar ruido de etiquetas (configuracion de referencia noise 0.0).

Se trata de un transformer decoder-only de 3.212.749.824 parametros, con pesos en safetensors y bfloat16, pensado para generacion de texto conversacional con la plantilla de chat de Llama 3. Su relevancia es metodologica: sirve como linea base limpia para estudiar la robustez de optimizadores de preferencias frente a ruido en las anotaciones, y como punto de comparacion reproducible dentro del repositorio de codigo del paper.

No es un modelo orientado a produccion ni a despliegue generalista: es un checkpoint de investigacion con 0 descargas y 0 likes en el Hub en el momento de la consulta, y su interes se limita a la evaluacion experimental de metodos de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible en los metadatos del Hub |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.200 millones de parametros con atencion causal estandar. El ajuste se realiza en dos etapas: primero un SFT sobre UltraFeedback binarizado (checkpoint sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT) y despues la optimizacion de preferencias con SymPO y perdida sigmoide, con beta = 0.1 y recorte de la recompensa implicita beta·log(pi/pi_ref) al intervalo [−20, 20].

Los hiperparametros documentados son: 1 epoca sobre el split train_prefs de HuggingFaceH4/ultrafeedback_binarized, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, precision bfloat16 y semilla 0. La innovacion tecnica del trabajo es el uso de funciones de perdida simetricas en la optimizacion de politicas para mantener consistencia bajo preferencias ruidosas; este checkpoint concreto, al tener noise 0.0, actua como control sin ruido inyectado. No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su identificador.

## Capacidades

- Generacion de texto conversacional en formato chat mediante la plantilla de Llama 3, conservada en el tokenizer.
- Razonamiento de un solo turno y multi-turno dentro de los limites de la ventana de contexto del modelo base.
- Generacion de codigo y matematicas heredada de Llama-3.2-3B-Instruct, aunque no se reportan evaluaciones especificas para este checkpoint.
- Ajuste de estilo y preferencias de respuesta derivado del entrenamiento con UltraFeedback (preferencias humanas y de modelos).
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible en los metadatos; las capacidades linguisticas son las del modelo base.
- Modo de pensamiento con etiquetas think: no disponible.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Reproduccion de experimentos de alineacion: el checkpoint permite replicar las cifras del articulo SymPO en la configuracion sin ruido y servir de control frente a las variantes con ruido de etiquetas.
- Investigacion sobre robustez a ruido en preferencias: comparar directamente la curva de rendimiento de SymPO con perdidas sigmoide frente a DPO o IPO bajo el mismo dataset y semilla.
- Estudio de metodos de preferencia en modelos pequenos: con 3.200 millones de parametros, el entrenamiento y la evaluacion caben en una sola GPU de 24 GB, lo que facilita barridos de hiperparametros.
- Evaluacion de deriva de alineacion: medir cuanto cambia el comportamiento respecto al Llama-3.2-3B-Instruct original tras una epoca de optimizacion de preferencias con beta bajo (0.1).
- Generacion de texto conversacional en entornos de laboratorio: uso como linea base de chat para pruebas internas de pipelines de generacion con plantilla de Llama 3.
- Analisis de recorte de recompensa: estudiar el efecto del clipping [−20, 20] sobre la estabilidad del entrenamiento en tareas de resumen o dialogo del split train_prefs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 6,5 GB solo para pesos, mas overhead de activaciones; en la practica unos 8-10 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits (si se aplica carga dinamica con bitsandbytes): aproximadamente 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB de pesos.
- GPU recomendadas para entrenamiento o evaluacion completa: A100 40/80 GB, H100, o GPUs de 24 GB (RTX 4090, A10G) para inferencia y ajustes ligeros.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en bfloat16 y en 6 GB o superiores con cuantizacion de 8 bits.
- Opciones de despliegue: transformers (ruta oficial documentada), text-generation-inference (etiqueta text-generation-inference en el Hub), endpoints compatibles; llama.cpp y Ollama no estan documentados para este checkpoint, aunque serian viables tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.0 | 3,21 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de investigacion SymPO sin ruido |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K tokens (segun documentacion de Meta) | llama3.2 | Hugging Face oficial | Modelo base instructivo de referencia |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,21 B | no disponible | llama3.2 | Hugging Face | Checkpoint SFT previo del que parte este ajuste |
| Otros ajustes DPO/IPO sobre Llama-3.2-3B | 3,21 B | variable | llama3.2 | Comunidad | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Riesgo de alucinacion propio de un modelo de 3.200 millones de parametros; no se han medido tasas de factualidad para este ajuste.
- La optimizacion de preferencias con beta = 0.1 y una sola epoca puede inducir cambios de estilo y sesgos derivados de UltraFeedback, sin documentarse analisis de sesgo.
- Ventana de contexto efectiva: la model card no la especifica; el entrenamiento se hizo con max length 512, por lo que el comportamiento mas alla de esa longitud no esta validado.
- Idiomas soportados no documentados en el Hub; el comportamiento multilingue depende del modelo base y no ha sido evaluado.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial requiere cumplir ambas.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling sin evaluacion previa.
- La tokenizacion y plantilla de chat deben usarse tal como se distribuyen (plantilla de Llama 3); un formateo incorrecto degrada la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Paper (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
