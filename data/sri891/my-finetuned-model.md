# sri891/my-finetuned-model

## Resumen

`sri891/my-finetuned-model` es un modelo de generacion de texto derivado de `Qwen/Qwen2.5-0.5B-Instruct` mediante un ajuste fino con LoRA (rango 16, alpha 32, cuantizacion 4-bit NF4) sobre un conjunto de datos propio de 40 filas denominado `kaveri_kirana_items_train_40.jsonl`. El autor, el usuario `sri891`, lo publica bajo licencia Apache 2.0 con la libreria `transformers` y la tarea `text-generation`.

El repositorio se encuentra en estado de staging: la model card indica que el entrenamiento en GPU esta despachado pero no completado, y que los pesos `.safetensors` definitivos se subiran automaticamente al finalizar el worker. En el momento de la consulta el modelo acumula 0 descargas y 0 likes, y no declara idiomas soportados.

Su relevancia es limitada y de caracter experimental: se trata de un adaptador LoRA de muy bajo presupuesto de computo (Kaggle Spot T4) sobre un modelo base de 0,5 mil millones de parametros, con un dataset de 40 ejemplos. Resulta util como plantilla reproducible de pipeline BYOC (bring your own compute) con controles de privacidad DPDP, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 0,5B; el adaptador LoRA no se cuantifica en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4; exportacion prevista en `model.safetensors` (float16 en el ejemplo de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (pesos completos tras el merge); el repositorio incluye `Modelfile` para Ollama y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5 mil millones de parametros, y aplica un ajuste fino con LoRA de rango 16 y alpha 32 sobre pesos cuantizados en 4-bit NF4. El entrenamiento se configura a 3 epocas sobre el dataset `kaveri_kirana_items_train_40.jsonl`, de 40 filas, con un filtro de PII basado en la comprobacion de Verhoeff de 12 digitos (0 tokens redactados segun el informe del autor).

El pipeline se ejecuta mediante el script `train_byoc.py` sobre un Kaggle Spot T4 GPU, con un motor denominado Kaveri Crash-Immune BYOC Engine. El repositorio incluye artefactos de gobernanza y trazabilidad (`trust_certificate.json`, `bla_defense_certificate.json`, `EU_AI_ACT_MODEL_CARD.md`, `byoc_sync_manifest.json`, `dataset_filter_report.json`) y una firma `BLA-MODEL-SHIELD-2D0878558E636667`. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el modelo base Qwen2.5-0.5B-Instruct si incorpora ajuste por instrucciones en su origen, pero este adaptador no detalla su procedimiento.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base.
- Razonamiento basico y respuesta a instrucciones de un solo turno o multi-turno, limitado por el tamano de 0,5B.
- Generacion de codigo y matematicas sencillas, acotada al rendimiento del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no se documenta en este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Integracion con Ollama mediante el `Modelfile` incluido en el repositorio.

## Casos de uso

- Prototipado de pipelines de ajuste fino LoRA en entornos BYOC: el repositorio sirve como plantilla reproducible para ejecutar `train_byoc.py` en una GPU T4 gratuita y validar el flujo completo de entrenamiento, merge de adaptadores y publicacion en Hugging Face.
- Clasificacion o etiquetado de un catalogo de productos de tienda de proximidad (kirana): el dataset de 40 filas sugiere un caso de dominio muy acotado; el modelo podria usarse para generar descripciones breves o normalizar nombres de articulos si el ajuste se completa.
- Demostracion de controles de privacidad DPDP: los artefactos de limpieza de PII (Verhoeff 12 digitos) permiten ilustrar un flujo de anonimizacion antes del entrenamiento en un contexto regulatorio indio.
- Chatbot de baja latencia en dispositivos con recursos limitados: al derivar de un modelo de 0,5B, puede ejecutarse en CPU o en GPU consumer con cuantizacion, adecuado para asistentes simples sin requisitos de razonamiento complejo.
- Evaluacion comparativa de adaptadores LoRA: util como caso de estudio para medir el efecto de 3 epocas y rango 16 sobre un dataset minimo frente al modelo base sin ajustar.
- Generacion de texto auxiliar en scripts de automatizacion (resumenes cortos, reformulacion de mensajes) donde no se requiere alta precision y se prioriza el coste cero de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en float16 para un modelo de 0,5B (0,5B x 2 bytes), y menos de 1 GB con cuantizacion de 4 u 8 bits; el adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entrena en una Kaggle Spot T4. Tambien cabe en CPU.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares, con margen amplio.
- Opciones de despliegue: `transformers` (ejemplo incluido en la model card), Ollama mediante el `Modelfile` del repositorio, y potencialmente llama.cpp o vLLM si se exporta a GGUF o se sirve el modelo completo tras el merge.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| sri891/my-finetuned-model | 0,5B (base Qwen2.5-0.5B-Instruct) + LoRA | No disponible | Apache 2.0 | Staging, entrenamiento pendiente |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32K (segun documentacion del modelo base) | Apache 2.0 | Publicado y estable |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion del modelo base) | Apache 2.0 | Publicado y estable |
| SmolLM2-360M-Instruct | 360M | 8K (segun documentacion del modelo) | Apache 2.0 | Publicado y estable |

El adaptador no aporta ventajas medibles frente al modelo base Qwen2.5-0.5B-Instruct, que ya esta disponible y con pesos completos; su interes es exclusivamente metodologico (pipeline BYOC y trazabilidad). Los datos de contexto de los modelos comparables provienen de la documentacion publica de sus respectivos proyectos y no de la informacion proporcionada en esta ficha.

## Limitaciones y advertencias

- Estado incompleto: la model card indica que el entrenamiento esta despachado pero no finalizado; los pesos `.safetensors` definitivos pueden no estar disponibles o no corresponder al adaptador entrenado.
- Dataset extremadamente pequeno (40 filas): alto riesgo de sobreajuste y de degradacion del rendimiento general del modelo base.
- Riesgo de alucinacion elevado, agravado por el tamano de 0,5B y por un ajuste fino con tan pocos ejemplos.
- Idiomas no declarados: no hay garantia de comportamiento multilingue; se recomienda asumir ingles o el idioma predominante del dataset.
- Sin benchmarks publicados: no existe evidencia cuantitativa de calidad frente al modelo base.
- Sesgos: no documentados; hereda los sesgos del modelo base Qwen2.5-0.5B-Instruct y los del dataset propio.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion y el estado de staging desaconsejan su uso en produccion sin validacion previa.
- Los artefactos de gobernanza (certificados, firmas, EU AI Act model card) son generados por el pipeline del autor y no constituyen una certificacion regulatoria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sri891/my-finetuned-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
