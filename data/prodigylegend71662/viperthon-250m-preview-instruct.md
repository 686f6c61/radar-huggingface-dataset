# prodigylegend71662/viperthon-250m-preview-instruct

## Resumen

Viperthon 0.2 Preview Instruct es un modelo de lenguaje de 250 millones de parametros entrenado desde cero (sin backbone preentrenado ni destilacion) por Sinople, un proyecto de investigacion independiente fundado y dirigido por Pratham Sharma. Se publica como preview con el objetivo declarado de dejar constancia del pipeline de entrenamiento, el trabajo de corpus y las cifras de evaluacion antes de la ejecucion completa. La arquitectura es un transformer decoder-only de 16 capas con RMSNorm, SwiGLU, grouped-query attention (16 cabezas de atencion, 8 KV heads), embeddings rotatorios con base RoPE 1.000.000 y embeddings de entrada/salida atados.

El diseno prioriza la baja verbosidad: respuestas cortas y directas en lugar de parrafos largos con matices. La model card indica que el modelo tiende a admitir incertidumbre en lugar de inventar respuestas, un comportamiento reforzado explicitamente durante el ajuste. El contexto es de 2.048 tokens en la version instruct (el checkpoint base solo soporta 256), y el modelo es exclusivamente en ingles.

La relevancia de esta ficha es acotada y conviene ser honesto: con un mean de 37,4% en el conjunto de benchmarks reportados y un consumo de aproximadamente 54 tokens por parametro durante el preentrenamiento, Viperthon 0.2 Preview Instruct es un ejercicio de reproducibilidad de entrenamiento from-scratch en hardware gratuito (Kaggle TPU v5e-8 y 2x Tesla T4), no un modelo competitivo para produccion. Su interes esta en el pipeline y en servir de baseline para futuras ejecuciones con mas datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, SwiGLU, grouped-query attention y embeddings rotatorios |
| Parametros totales | 249.696.256 (250M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (instruct); 256 tokens (base) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere trust_remote_code) |

Otros detalles arquitectonicos: 16 capas, d_model de 1.024, 16 cabezas de atencion con 8 KV heads, FFN de anchura 3.008, vocabulario BPE de 50.275 tokens, base RoPE 1.000.000 y embeddings de entrada/salida atados. El repo ocupa 2,0 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 250M parametros. La combinacion de RMSNorm, SwiGLU, grouped-query attention y RoPE con base 1.000.000 es una eleccion moderna para un modelo de este tamano; el uso de GQA con 8 KV heads reduce el coste de atencion en inferencia. Los embeddings de entrada y salida estan atados, lo que ahorra parametros en el vocabulario de 50.275 tokens.

El entrenamiento tuvo dos etapas. La primera fue un preentrenamiento desde cero sobre 12.400 millones de tokens de texto web en ingles, ejecutado en Kaggle TPU v5e-8 a aproximadamente 360.000 tokens por segundo. La segunda fue un ajuste supervisado de unos 136 millones de tokens (el 1% del presupuesto de preentrenamiento) sobre 2x Tesla T4, usando HuggingFaceTB/smoltalk como fuente general de instrucciones, un pequeno conjunto de identidad (nombre, creador y limites del modelo) y un conjunto corto de preguntas factuales para recall directo. El ajuste empleo una escalera de contexto de 512 a 1.024 y 2.048 tokens con 32.768 tokens por paso, batching por longitud y politica de descartar en lugar de truncar. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y continuacion de texto en ingles.
- Respuestas cortas a preguntas factuales simples.
- Conversacion breve de pocos turnos.
- Identificacion de si mismo como Viperthon, su creador y sus limites (conjunto de identidad).
- Tendencia a admitir incertidumbre en lugar de inventar, entrenada explicitamente.
- Aritmetica simple y recall factual directo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No soporta vision, audio ni modo thinking.
- No soporta otros idiomas distintos del ingles.

## Casos de uso

- Baseline reproducible para investigacion: sirve como referencia para comparar ejecuciones de entrenamiento from-scratch en hardware gratuito, ya que el pipeline completo (TPU v5e-8 y 2x T4) y las cifras estan documentados.
- Demostracion de ajuste instructivo de bajo coste: util para estudiar como un modelo de 250M con 2.048 tokens de contexto se comporta tras SFT sobre smoltalk y un conjunto de identidad.
- Pruebas de pipelines de inferencia: su tamano permite validar integraciones con transformers, cuantizacion y despliegue en entornos de desarrollo sin gran infraestructura.
- Generacion de texto corto y continuacion: adecuado para tareas de completado breve en ingles donde la verbosidad es un coste.
- Educacion y divulgacion: ejemplo didactico de arquitectura decoder-only moderna (RMSNorm, SwiGLU, GQA, RoPE) con pesos abiertos y licencia permisiva.
- Prototipado de asistentes conversacionales muy acotados: conversaciones de pocos turnos con respuestas directas, siempre que el dominio sea simple y el riesgo bajo.

## Benchmarks y rendimiento

Resultados zero-shot (acc_norm donde se indica) segun el protocolo de EleutherAI lm-evaluation-harness, reportados en la model card:

| Benchmark | Viperthon 0.2 Preview Instruct |
|---|---|
| PIQA | 58,7% |
| WinoGrande | 49,6% |
| BoolQ | 43,7% |
| ARC-Easy | 39,9% |
| HellaSwag | 29,1% |
| MMLU (acc_norm) | 27,3% |
| OpenBookQA (acc_norm) | 26,4% |
| ARC-Challenge (acc_norm) | 24,8% |
| Media | 37,4% |

El propio autor advierte que WinoGrande (49,6%) esta en el nivel de azar y BoolQ (43,7%) por debajo, por lo que no reflejan capacidad real. Las puntuaciones significativamente por encima del azar son PIQA, ARC-Easy y MMLU. El modelo vio aproximadamente 54 tokens por parametro en preentrenamiento, frente a los 730-10.000 de modelos publicados de tamano similar.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 1 GB para los pesos (250M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM; tambien en CPU para pruebas.
- GPU recomendadas: cualquier RTX 3060 o superior; el modelo se entreno en 2x Tesla T4 y Kaggle TPU v5e-8, y la inferencia no requiere hardware especializado.
- Opciones de despliegue: transformers con trust_remote_code (metodo documentado); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia, el preentrenamiento se ejecuto a unos 360.000 tokens por segundo en TPU v5e-8, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viperthon 0.2 Preview Instruct | 250M | 2.048 | 29,1% | Apache 2.0 | Hugging Face |
| GPT-2 124M | 124M | 1.024 | 28,9% | MIT | Abierto |
| Modelos de ~250M publicados | ~250M | Variable | No disponible | Variable | Variable |

La model card senala que Viperthon iguala a GPT-2 124M en HellaSwag (29,1% frente a 28,9%) habiendo visto aproximadamente 15 veces menos datos por parametro. No se dispone de comparaciones adicionales con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido: 250M parametros, aproximadamente 1/40 del modelo mas pequeno fiable en preguntas de conocimiento abierto.
- Limitado por datos, no por arquitectura: la restriccion dominante es el numero de tokens vistos, segun el propio autor.
- Alucinacion: produce afirmaciones fluidas y seguras pero incorrectas; la tendencia a admitir incertidumbre no es fiable.
- Contexto practico de 2.048 tokens; la calidad se degrada a lo largo de una conversacion larga.
- Solo ingles.
- Estado preview: las cifras pueden moverse en cualquier direccion entre esta version y la release completa.
- Con un 37,4% de media en benchmarks, falla mas de lo que acierta en tareas de conocimiento; no debe usarse para consejo medico, legal o financiero ni donde una respuesta incorrecta con seguridad cause dano.
- No apto para razonamiento largo, uso de herramientas multi-paso, generacion de codigo ni matematicas mas alla de aritmetica simple.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas hacen desaconsejable su uso en produccion.
- Requiere trust_remote_code en transformers, lo que implica ejecutar codigo del autor del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/prodigylegend71662/viperthon-250m-preview-instruct
- Modelo base: https://huggingface.co/prodigylegend71662/viperthon-250m
- Sinople (proyecto): https://sinople.pages.dev
- Dataset de instrucciones: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
