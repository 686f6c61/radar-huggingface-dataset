# seenuvasan1947/adaption_security_alert_triage

## Resumen

`adaption_security_alert_triage` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `seenuvasan1947` y entrenado con la herramienta AutoScientist de Adaption Labs mediante ajuste supervisado (SFT). Su proposito es concreto: dado un aviso de seguridad breve, el activo afectado y el estado del incidente, sugiere una severidad (Low, Medium, High o Critical) y los siguientes pasos recomendados para un analista humano. No es un modelo autonomo de respuesta automatica, sino una primera pasada de triaje.

El adaptador es pequeno (repo de 0,1 GB) y se distribuye en formato safetensors con pesos LoRA en FP32, entrenados en BF16 con rango 16 y alpha 32. Los datos de entrenamiento son completamente sinteticos y generados por plantillas, en ingles, con 994 filas con distribucion de dominio 100 % governance. El modelo base Qwen3.5-2B aporta la arquitectura, el contexto y el multilingue; el adaptador solo anade la especializacion de triaje.

Su relevancia es limitada pero ilustrativa: muestra el flujo de trabajo de adaptacion de modelos pequenos con AutoScientist para tareas de seguridad operativa, y sirve como ejemplo de evaluacion mediante win rate con juez automatico. No obstante, el propio autor advierte que la precision de severidad no se ha medido en un conjunto de test independiente y que el win rate no demuestra correccion de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en FP32; base segun Qwen3.5-2B) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-2B |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Metodo de entrenamiento | SFT con LoRA (r=16, alpha=32, dropout=0.05) |
| Modulos entrenados | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3.5-2B, un transformer de 2.000 millones de parametros. El entrenamiento se realizo con SFT en precision mixta BF16, manteniendo los pesos entrenables como maestros FP32 y guardando el adaptador directamente en FP32 sin cuantizacion. La configuracion de AutoScientist indica rango LoRA 16, alpha 32, dropout 0.05, learning rate 5e-5, 2 epocas, batch size 8, scheduler coseno con 0.5 ciclos, warmup ratio 0.05, weight decay 0.01, max grad norm 1 y `train_on_inputs=false`. Se entrenaron los modulos de proyeccion de atencion y MLP (q, k, v, o, gate, up, down).

Los datos son 994 filas adaptadas con distribucion 100 % governance, aunque la seccion de datos menciona 1.215 filas de entrenamiento cubriendo 15 tipos de alerta. Los datos son completamente sinteticos y generados por plantillas, sin logs reales ni datos de empresa. El paso de adaptacion de Adaption modifico algunas etiquetas de severidad respecto a la rubrica original del proyecto. No se menciona RLHF, DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles orientada a triaje de alertas de seguridad.
- Sugerencia de severidad en cuatro niveles: Low, Medium, High y Critical.
- Propuesta de siguientes pasos recomendados a partir del aviso, el activo afectado y el estado.
- Formato de chat (`data_format: chat`) compatible con pipelines de `transformers`.
- Capacidades heredadas del modelo base Qwen3.5-2B (razonamiento, codigo, etc.) no documentadas en la model card.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Triaje inicial de alertas en un SOC: el adaptador recibe un aviso breve, el activo y el estado, y devuelve una severidad y pasos siguientes como primera sugerencia para el analista. Es adecuado porque el entrenamiento se ha centrado precisamente en esa tarea y el modelo base de 2B permite desplegarlo en hardware modesto.
- Clasificacion de severidad en pipelines de ingestacion: puede integrarse como paso previo a la cola de analisis para etiquetar alertas con Low/Medium/High/Critical antes de la revision humana, siempre con verificacion obligatoria.
- Generacion de borradores de respuesta operativa: el modelo propone siguientes pasos que el analista puede editar, reduciendo el tiempo de redaccion en alertas repetitivas.
- Asistencia en formacion de analistas junior: sirve como ejemplo de razonamiento guiado sobre alertas sinteticas, mostrando como se estructura una recomendacion de triaje.
- Prototipado de flujos de seguridad con datos sinteticos: al no usar logs reales, es util para experimentar con pipelines de triaje sin exponer datos sensibles.
- Evaluacion comparativa de adaptadores LoRA: el modelo documenta configuracion, hiperparametros y win rate, por lo que sirve como referencia para reproducir experimentos de adaptacion con AutoScientist.
- Clasificacion de alertas en entornos con requisitos de privacidad: al poder ejecutarse en local con un modelo de 2B, evita enviar alertas a servicios externos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Win rate vs. modelo base (dominio governance, juez IA) | 41 % |
| Win rate en ejecucion posterior (modelo entrenado vs. base) | 84 % vs. 16 % |
| Ejecucion anterior con respuestas cortas de dos lineas | 26 % vs. 75 % del base en esa comparativa |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que las puntuaciones de las dos ejecuciones no son comparables directamente y que la precision de severidad no se ha medido en un conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 2B en FP16 se situa en torno a 4-6 GB, y en cuantizacion 4-bit alrededor de 2-3 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPU consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, previsiblemente, al tratarse de un modelo de 2B.
- Opciones de despliegue: `transformers` + `peft` + `accelerate` segun el ejemplo de la model card; el adaptador puede fusionarse con `merge_and_unload()` para inferencia mas rapida. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_security_alert_triage | 2B (base) + LoRA | No disponible | Triaje de alertas de seguridad | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B | 2B | No disponible | Modelo base generalista | No disponible | Hugging Face |
| Adaptadores LoRA de dominio especifico | Variable | No disponible | Especializacion por tarea | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas de la misma categoria; la informacion proporcionada no incluye otros modelos de triaje de seguridad comparables.

## Limitaciones y advertencias

- La precision de severidad no se ha medido en un conjunto de test independiente; el win rate con juez IA no demuestra que las etiquetas sean correctas.
- Los datos son sinteticos y generados por plantillas, por lo que el rendimiento en alertas reales sera probablemente inferior.
- El modelo solo soporta ingles; no se documenta comportamiento en otros idiomas.
- La licencia es "other", sin detalle de restricciones comerciales en la informacion disponible; debe revisarse antes de uso en produccion.
- El propio autor indica que es una sugerencia de primera pasada para un analista humano y no debe usarse para acciones de respuesta automaticas.
- El paso de adaptacion de Adaption modifico algunas etiquetas de severidad respecto a la rubrica original, lo que puede introducir desviaciones respecto a criterios establecidos.
- El modelo tiene 0 descargas y 0 likes, sin validacion comunitaria.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, aunque al ser un modelo generativo de 2B existe riesgo de respuestas plausibles pero incorrectas.

## Enlaces

- Hugging Face: https://huggingface.co/seenuvasan1947/adaption_security_alert_triage
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
