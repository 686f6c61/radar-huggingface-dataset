# SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2-GGUF

## Resumen

khipu-abstain-retrain-1.5b-r2-GGUF es un artefacto cuantizado en formato GGUF (Q4_K_M) derivado del adaptador fuente SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2, publicado por la organizacion SZLHOLDINGS. El nombre del modelo ("abstain") sugiere un entrenamiento orientado a la abstención, es decir, a que el modelo decline responder cuando no dispone de informacion fiable, aunque la model card no documenta explicitamente esa capacidad ni el procedimiento de entrenamiento.

El modelo cuenta con 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y esta pensado para generacion de texto conversacional en entornos compatibles con llama.cpp y runtimes GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm). La cuantizacion Q4_K_M reduce el tamano del repositorio a 1,0 GB, lo que facilita su despliegue en hardware modesto. La model card es deliberadamente escueta y no incluye datos sobre arquitectura, datos de entrenamiento, idiomas ni evaluaciones de rendimiento.

Su relevancia actual es limitada pero practica: se trata de un artefacto ligero y ejecutable en CPU o GPU consumer, distribuido con un enfoque de trazabilidad ("measured truth doctrine") que documenta la procedencia de la cuantizacion, aunque sin publicar resultados de evaluacion por cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de 1,5B; probablemente transformer decoder-only, no confirmado) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | other (no se especifican terminos) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo fuente ni el proceso de entrenamiento. No se indica si es un transformer decoder-only, un modelo hibrido o de otra familia, ni se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de tecnicas como RLHF o DPO.

La unica informacion tecnica disponible sobre el artefacto es el proceso de cuantizacion: se genero mediante Q4_K_M (4-bit K-quant medium) a partir del adaptador fuente SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2, en la "estate acceleration campaign 1" sobre un cluster "Massed A6000", con fecha 2026-12-02. La model card advierte explicitamente de que no se ha publicado ninguna evaluacion por cuantizacion y que Q4_K_M sacrifica un pequeno margen de precision a cambio de una reduccion de tamano de aproximadamente 4x frente a fp16.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation; tag: conversational).
- Compatibilidad con llama.cpp y runtimes GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).
- Exposicion mediante API compatible con OpenAI a traves de `llama-server` (`/v1`).
- Posible comportamiento de abstencion ante falta de informacion fiable, sugerido por el nombre "abstain" del modelo fuente; no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: con 1,0 GB de pesos en Q4_K_M y 1,5B de parametros, el modelo puede ejecutarse en un portatil o una GPU consumer para iterar sobre prompts y flujos conversacionales sin coste de API.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M permite servir el modelo en CPU o en GPUs de gama baja, adecuado para demos internas o entornos de desarrollo sin acceso a hardware de datacenter.
- Integracion en pipelines compatibles con OpenAI: mediante `llama-server` con `--host 127.0.0.1 --port 8080`, cualquier cliente OpenAI-compatible puede consumir el endpoint `/v1`, lo que facilita sustituir APIs de terceros en pruebas.
- Aplicaciones de abstención controlada (si se confirma la capacidad): en escenarios donde el coste de una respuesta incorrecta es alto, un modelo entrenado para abstenerse puede usarse como filtro previo o como asistente que derive a un humano cuando no tiene certeza.
- Evaluacion comparativa de cuantizaciones: el artefacto sirve como caso de estudio para medir la degradacion de calidad de Q4_K_M frente al adaptador fuente en tareas concretas, tal como recomienda la propia model card.
- Educacion e investigacion sobre trazabilidad de modelos: la documentacion de procedencia (receipts, wave-logs, auditorias de cobertura) lo convierte en un ejemplo de gobernanza de artefactos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe una evaluacion por cuantizacion publicada para este artefacto y recomienda evaluar el modelo cuantizado frente al adaptador fuente antes de hacer afirmaciones de calidad para despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB en Q4_K_M (tamano del repo 1,0 GB mas overhead de contexto y KV cache).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien ejecutable en CPU.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm; endpoint compatible con OpenAI en `/v1`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo fuente que permitan una comparativa rigurosa con alternativas de la misma categoria (modelos de 1,5B en GGUF Q4_K_M).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| khipu-abstain-retrain-1.5b-r2-GGUF | 1,5B | no disponible | other | Hugging Face (GGUF) |
| Alternativas de 1,5B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no haber informacion sobre datos de entrenamiento ni evaluaciones, no es posible caracterizar sesgos.
- Riesgo de alucinacion: no evaluado; la model card no publica resultados de fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la model card (el ejemplo de servidor usa 8192); los idiomas soportados no se indican.
- Restricciones de licencia: licencia "other" sin terminos explicitos; es necesario consultar el repositorio fuente o contactar con el autor antes de cualquier uso comercial.
- Caveat de produccion: la model card advierte de que Q4_K_M sacrifica precision frente a fp16 y que no hay evaluacion publicada del artefacto cuantizado; para casos criticos en precision recomienda usar el adaptador fuente.
- Gobernanza: el modelo se describe como activo de SZLHOLDINGS bajo "measured truth doctrine"; la documentacion de procedencia es parte del artefacto, pero no sustituye a una evaluacion tecnica independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2-GGUF
- Adaptador fuente: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2
- Receipts ledger (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Estate receipts home: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
