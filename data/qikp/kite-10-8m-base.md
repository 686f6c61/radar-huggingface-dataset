# qikp/kite-10-8m-base

## Resumen

Kite 10 8M base es un modelo de lenguaje de tipo transformer decoder-only con 8,4 millones de parametros, desarrollado por el usuario qikp. Se trata de la decima iteracion de la familia Kite, una linea de modelos experimentales de muy pequeno tamano entrenados sobre el primer shard del shuffle de Andrej Karpathy del dataset nvidia/Nemotron-ClimbMix. El modelo emplea el tokenizador pika 6 del mismo autor e incorpora un token BOS, novedad respecto a versiones anteriores.

El modelo resuelve el problema de disponer de un punto de partida minimo y reproducible para experimentacion con pipelines de transformers, ajuste fino y pruebas de infraestructura de inferencia. Por su tamano (8M de parametros) es adecuado como banco de pruebas, no como modelo de produccion. La model card es explicita: "due to its size, the model is not suitable for production workloads".

Es relevante ahora por su licencia CC0-1.0, que permite uso sin restricciones, y por su compatibilidad con text-generation-inference y endpoints compatibles, lo que facilita desplegarlo en entornos de prueba. No se dispone de informacion sobre arquitectura interna detallada, contexto maximo ni composicion exacta del dataset mas alla del shard citado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (family Qwen3 segun tags) |
| Parametros totales | 8.409.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc0-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only etiquetado con la familia qwen3 en Hugging Face, con 8,4 millones de parametros totales. La model card menciona "pika 6 and depth-friendly hyperparameters", lo que sugiere ajustes de hiperparametros orientados a la profundidad de la red, aunque no se detalla la configuracion de capas, dimensiones ocultas ni cabezas de atencion. Incorpora un token BOS, ausente en versiones previas de la familia.

El entrenamiento se realizo sobre el primer shard del shuffle de Andrej Karpathy del dataset nvidia/Nemotron-ClimbMix, con 1 epoca, batch size de 10 y learning rate de 0.001, usando el tokenizador pika 6. No se especifica el numero total de tokens procesados, la composicion del dataset ni si hubo fases de RLHF o DPO. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, limitada por el reducido tamano del modelo.
- Razonamiento basico y continuacion de texto a corto plazo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan modos especiales (thinking, vision, audio).
- Compatible con text-generation-inference y endpoints compatibles.

## Casos de uso

- Banco de pruebas de pipelines de transformers: permite validar flujos de carga, tokenizacion e inferencia con un modelo minimo antes de escalar a modelos mayores.
- Pruebas de integracion en CI/CD: su tamano de 8M de parametros permite ejecutar tests de extremo a extremo en runners modestos sin GPU dedicada.
- Experimentacion con el tokenizador pika 6: util para estudiar el comportamiento del tokenizador del autor en tareas de tokenizacion y detokenizacion.
- Ajuste fino educativo: sirve para demostrar tecnicas de fine-tuning sobre un modelo pequeno con licencia CC0, sin restricciones de uso.
- Evaluacion de infraestructura de serving: valido para comparar latencias y throughput de vLLM, TGI o llama.cpp con un modelo de referencia minimo.
- Demostraciones y prototipos docentes: adecuado para explicar el funcionamiento interno de un transformer generativo sin coste computacional apreciable.
- Generacion de texto de relleno en pruebas de UI: util para simular respuestas de un chatbot en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (8,4M de parametros en fp32 ocupan aproximadamente 34 MB de pesos); en la practica, el consumo lo dominan el runtime y el tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: transformers, text-generation-inference (segun tags), endpoints compatibles. No se documenta soporte explicito de GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia sera muy baja en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kite 10 8M base | 8,4M | no disponible | cc0-1.0 | Hugging Face |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no es adecuado para cargas de produccion por su tamano.
- Riesgo elevado de alucinacion y de generacion incoherente en textos largos.
- Capacidad limitada al ingles; no se documenta soporte de otros idiomas.
- No se documenta la longitud de contexto, lo que impide planificar usos con ventanas largas.
- Sesgos conocidos: no documentados; al entrenarse sobre un shard de Nemotron-ClimbMix, puede heredar sesgos del dataset, pero no se detalla.
- Licencia CC0-1.0: sin restricciones para uso comercial, aunque la calidad del modelo limita su aplicabilidad.
- No se documentan cuantizaciones ni formatos alternativos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/qikp/kite-10-8m-base
- Tokenizador pika 6: https://huggingface.co/qikp/pika-6
- Dataset nvidia/Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
