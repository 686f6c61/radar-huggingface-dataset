# notnaurw/Qwen3.8-27B-oQ5e-SAGE-mtp

## Resumen

Qwen3.8-27B-oQ5e-SAGE-mtp es una cuantizacion de precision mixta de 5 bits en formato MLX del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario notnaurw. El checkpoint conserva la arquitectura de vision original y la cabeza MTP (multi-token prediction) en bf16, y esta pensado para servirse con Lightning MTP habilitado en el runtime oMLX sobre Apple Silicon. Con 27.781.427.952 parametros reales y un repositorio de 31,7 GB, es una alternativa orientada a preservar fidelidad frente al modelo fuente, no a reducir capacidades.

La innovacion principal es el pipeline SAGE (Streamed Activation-guided Grid-allocated Error-compensation), construido sobre el backend oQe de oMLX. En lugar de repartir la precision de forma uniforme entre tensores, SAGE mide la sensibilidad a la cuantizacion mediante calibracion, asigna un presupuesto de bits restringido con una rejilla guiada por activaciones y aplica compensacion de error de segundo orden capa por capa sobre el modelo ya cuantizado. El objetivo declarado es preservar el comportamiento del modelo bf16 dentro de un presupuesto de precision practico.

Es relevante ahora porque permite ejecutar un modelo vision-lenguaje de 27B en hardware Apple Silicon con un peso manejable, manteniendo la torre de vision y la cabeza MTP que muchas cuantizaciones descartan. La licencia Apache 2.0 y el pipeline image-text-to-text lo situan como candidato para prototipos locales de inferencia multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con cabeza MTP; derivado de Qwen3.8-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits, precision mixta (pipeline SAGE sobre backend oQe); pesos en safetensors MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 31,7 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.8-27B, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP), ambas preservadas en el proceso de cuantizacion: la vision se mantiene y la cabeza MTP se conserva en bf16. El pipeline SAGE combina tres etapas: calibracion con activaciones, asignacion de presupuesto de bits mediante una rejilla restringida guiada por sensibilidad, y compensacion de error de segundo orden capa por capa sobre el modelo cuantizado resultante. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica destacable es el propio metodo SAGE, que mide donde la cuantizacion introduce mas error en lugar de distribuir la precision de forma uniforme, ajustando el layout de precision, los tamanos de grupo y el tamano final del checkpoint. El resultado es un artefacto disenado para el runtime oMLX con decodificacion especulativa via MTP, lo que puede mejorar el throughput en Apple Silicon.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Comprension de imagen y texto (image-text-to-text) gracias a la torre de vision preservada.
- Razonamiento generalista de texto, con fidelidad objetivo respecto al modelo bf16.
- Prediccion multi-token (MTP) para decodificacion especulativa en oMLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede responder preguntas sobre imagenes y mantener conversaciones multi-turno ejecutandose en Apple Silicon mediante MLX, sin depender de servicios en la nube.
- Prototipado de aplicaciones vision-lenguaje: util para validar pipelines de image-text-to-text en local antes de escalar a infraestructura GPU, gracias a la torre de vision preservada.
- Analisis de documentos con imagenes: extraccion y descripcion de contenido en capturas, diagramas o PDFs renderizados, combinando entrada visual y texto.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica del pipeline SAGE para comparar fidelidad frente al modelo bf16 en tareas generalistas.
- Inferencia con decodificacion especulativa: al conservar la cabeza MTP, es adecuado para medir ganancias de throughput en oMLX con Lightning MTP habilitado.
- Desarrollo y pruebas offline: el formato MLX y el peso de 31,7 GB permiten trabajar en entornos sin conectividad, con licencia Apache 2.0 para uso comercial.
- Chat conversacional de proposito general: su naturaleza generalista de texto lo hace util como asistente local para tareas de redaccion y resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 31,7 GB en safetensors de 5 bits; se recomienda al menos 32 GB de memoria unificada y, para margen de contexto y cache KV, 48-64 GB.
- Hardware objetivo: Apple Silicon con MLX (familias M-series con memoria unificada amplia); no esta pensado para CUDA.
- GPU consumer: no aplica en el sentido habitual; en Apple Silicon cabe en equipos con 32 GB o mas de memoria unificada, con limitaciones de contexto en configuraciones ajustadas.
- Despliegue: runtime oMLX (backend oQe) con Lightning MTP habilitado; otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ5e-SAGE-mtp (este) | 27,78 B | no disponible | MLX safetensors 5 bits | Apache 2.0 | Vision y MTP preservados, pipeline SAGE |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | safetensors bf16 | Apache 2.0 | Modelo fuente sin cuantizar |
| Otras cuantizaciones MLX de Qwen3.8-27B | 27,78 B (aprox.) | no disponible | MLX | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 5 bits: introduce perdida de fidelidad respecto al modelo bf16, aunque el pipeline SAGE busca minimizarla.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas de este checkpoint.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto e idiomas soportados no documentados en la model card.
- Dependencia del runtime oMLX y del ecosistema MLX; no es directamente portable a vLLM o llama.cpp.
- Requiere hardware Apple Silicon con memoria unificada suficiente; el rendimiento en otras plataformas no esta soportado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B.
- Modelo con pocas descargas (46) y 2 likes: madurez y validacion comunitaria limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/notnaurw/Qwen3.8-27B-oQ5e-SAGE-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio oMLX: https://github.com/jundot/omlx
