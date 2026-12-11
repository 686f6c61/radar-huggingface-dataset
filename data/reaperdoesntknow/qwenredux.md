# reaperdoesntknow/qwenredux

## Resumen

qwenredux es un checkpoint de lenguaje publicado por el usuario reaperdoesntknow bajo la arquitectura propietaria `Qwen3Redux`, construida sobre el backbone de `Qwen/Qwen3-0.6B` (revision `c1899de289a04d12100db370d81485cdf75e47ca`). No se trata de un Qwen3 estandar ni de un reemplazo directo: la configuracion anade capas simbolicas, un modulo de memoria y un bucle de razonamiento iterativo con tres pasos configurados, lo que lo aleja del transformer denso convencional sobre el que se apoya.

El modelo cuenta con 601.188.367 parametros totales segun los pesos en safetensors, 28 capas transformer, hidden size de 1024 y 16 cabezas de atencion (8 cabezas key/value, GQA). A esto se suman 2 capas simbolicas de dimension 256 con 4 cabezas, una memoria de 256 unidades y tres pasos de razonamiento. El contexto maximo configurado es de 40.960 posiciones y el vocabulario de 151.936 tokens.

Su relevancia actual es limitada y fundamentalmente de investigacion: el repositorio no incluye la implementacion personalizada de `Qwen3Redux`, no declara licencia, no documenta el entrenamiento ni publica evaluaciones. Resulta util como artefacto para estudiar la arquitectura propuesta, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3Redux (transformer con capas simbolicas, memoria e iteracion de razonamiento) |
| Parametros totales | 601.188.367 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 posiciones (maximo configurado) |
| Tipos de cuantizacion | no disponible (pesos en float32; sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La configuracion declara `model_type: qwen3_redux` y una arquitectura `Qwen3Redux` que envuelve el backbone Qwen3-0.6B con componentes adicionales: 2 capas simbolicas (dimension 256, 4 cabezas), un modulo de memoria de tamano 256, profundidad de pensamiento 3, 3 pasos de razonamiento, 8 muestras de discrepancia y 6 intenciones. El transformer base mantiene 28 capas, hidden size 1024, intermediate size 3072, 16 cabezas de atencion y 8 cabezas key/value, con vocabulario de 151.936 tokens y embeddings posicionales hasta 40.960. El dtype configurado es float32 y se registra compatibilidad con Transformers 4.57.6, con cache activada.

No hay informacion sobre el entrenamiento: ni volumen de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o ajuste por preferencias, ni hardware, ni criterios de seleccion de checkpoint. La model card lo indica explicitamente: el repositorio no documenta una receta de entrenamiento completa ni un informe de evaluacion reproducible. Tampoco se incluye en el listado de ficheros la implementacion de las clases personalizadas, y `config.json` carece de entrada `auto_map`, por lo que la carga con `AutoModelForCausalLM` no es una receta soportada.

## Capacidades

- Generacion de texto autoregresiva sobre el backbone Qwen3-0.6B, sujeta a la implementacion personalizada.
- Razonamiento iterativo configurado con 3 pasos y profundidad de pensamiento 3 (bucle interno de refinamiento).
- Capas simbolicas y memoria interna de 256 unidades como mecanismo de estado adicional, segun la configuracion publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; la iteracion de razonamiento es interna, no un protocolo de agente.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles.
- No se declaran capacidades demostradas ni puntuaciones que respalden ninguna de las anteriores.

## Casos de uso

- Investigacion de arquitecturas hibridas: el checkpoint permite estudiar como se integran capas simbolicas y memoria en un transformer Qwen3-0.6B, siempre que se obtenga la implementacion de `Qwen3Redux` y sus dependencias.
- Reproduccion de configuraciones: util para validar el comportamiento de los campos `symbolic_layers`, `memory_size`, `thought_depth` y `reasoning_steps` en un entorno controlado de laboratorio.
- Experimentos de razonamiento iterativo: comparar el bucle de 3 pasos con el backbone base para medir si la iteracion aporta mejoras en tareas de logica, con evaluacion propia.
- Analisis de checkpoints comunitarios: estudiar practicas de publicacion en Hugging Face (ausencia de licencia, falta de implementacion, trazabilidad del backbone) como caso de auditoria de artefactos.
- Fine-tuning exploratorio: punto de partida para ajuste sobre el backbone de 0,6B en tareas acotadas, asumiendo que hay que reconstruir las clases personalizadas.
- Docencia y formacion: ejemplo practico de arquitectura no estandar y de los requisitos de empaquetado (falta de `auto_map`, dependencias no incluidas) para que un checkpoint sea cargable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,4 GB solo de pesos (601 M de parametros), mas activaciones, cache KV y estado de los modulos simbolicos y de memoria. En la practica, reservar entre 4 y 6 GB para el proceso completo con contexto moderado.
- El contexto maximo configurado de 40.960 posiciones incrementa de forma notable el consumo de cache KV; con 28 capas y 8 cabezas KV de dimension 128, la cache crece de forma lineal con la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) deberia bastar para inferencia en precision completa; A100/H100 no son necesarias por tamano, aunque pueden acelerar experimentos por lotes.
- Cabe en GPU consumer: si, con margen amplio en modelos de 8 GB o superiores.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI no son compatibles de forma directa sin la implementacion personalizada de `Qwen3Redux`; el repositorio no incluye pesos en GGUF ni adaptadores para estos motores. La unica via documentada es cargar las clases custom con Transformers 4.57.6 o superior.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwenredux (Qwen3Redux) | 601 M | 40.960 configurado | no disponible | Pesos en HF, sin implementacion | Arquitectura custom, sin benchmarks |
| Qwen3-0.6B (Alibaba) | 596 M aprox. | 32.768 | Apache 2.0 | Pesos, implementacion y documentacion completas | Backbone del anterior; modelo estandar y evaluado |
| Qwen2.5-0.5B (Alibaba) | 494 M | 32.768 | Apache 2.0 | Completo | Alternativa densa de tamano similar, ampliamente soportada |
| SmolLM2-360M (Hugging Face) | 362 M | 8.192 | Apache 2.0 | Completo | Alternativa pequena con benchmarks publicados |

La comparacion relevante es con Qwen3-0.6B: mismo backbone y tamano practicamente identico, pero con licencia clara, implementacion incluida y evaluaciones publicadas. qwenredux anade componentes experimentales sin evidencia de mejora.

## Limitaciones y advertencias

- No se declara licencia: no hay terminos claros para uso comercial, redistribucion ni despliegue; hay que confirmarlos con el propietario del repositorio.
- La implementacion de `Qwen3Redux` no esta incluida y `config.json` no tiene `auto_map`; la carga con clases estandar de Transformers no funciona y sustituir `model_type` por `qwen3` no reproduce la arquitectura.
- Sin receta de entrenamiento ni evaluacion reproducible: se desconoce el dataset, su licencia, el numero de tokens y el proceso de alineacion.
- Sin benchmarks: no hay evidencia de calidad en razonamiento, codigo, matematicas ni multilingue.
- Riesgo de alucinacion y sesgos inherente a cualquier modelo de lenguaje; la model card recomienda evaluar exactitud, sesgo, memorizacion y seguridad antes de usar las salidas en una aplicacion.
- Contexto maximo configurado de 40.960 posiciones sin evidencia de calidad en contexto largo; un limite configurado no equivale a rendimiento probado.
- Idiomas soportados no declarados; no se puede asumir un comportamiento multilingue concreto.
- Artefacto de investigacion: no es production-ready y no deberia usarse en decisiones con consecuencias sin verificacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/qwenredux
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/qwenredux/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/qwenredux/blob/main/config.json
- Backbone Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
