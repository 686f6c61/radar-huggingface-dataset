# SZLHOLDINGS/brain-navigator-r2-GGUF

## Resumen

brain-navigator-r2-GGUF es un artefacto cuantizado en formato GGUF (Q4_K_M) derivado del adaptador fuente SZLHOLDINGS/brain-navigator-r2, publicado por SZLHOLDINGS. Se trata de un modelo de generacion de texto conversacional con 752.393.024 parametros en pesos completos, distribuido bajo licencia Apache 2.0 y pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).

La relevancia de este artefacto reside en su empaquetado: la cuantizacion Q4_K_M reduce el tamano del repositorio a aproximadamente 0,5 GB, lo que permite desplegar el modelo en hardware modesto manteniendo una ventana de contexto de 8192 tokens segun el ejemplo de arranque de la model card. El modelo se enmarca en la campana interna "estate acceleration campaign 1" ejecutada sobre un cluster de A6000 el 2 de diciembre de 2026.

No obstante, la propia model card advierte de que no se ha publicado ninguna evaluacion por cuantizacion para este artefacto, por lo que cualquier afirmacion de calidad en produccion debe validarse contra el adaptador fuente antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de texto; arquitectura base no especificada en la informacion proporcionada) |
| Parametros totales | 752.393.024 (metadatos del Hub para pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de arranque con `-c 8192` en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium); no se listan otras variantes en el repo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo fuente (no se especifica si es un transformer denso, MoE, SSM o hibrido), ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Lo unico documentado es que el artefacto GGUF se obtuvo cuantizando el adaptador fuente SZLHOLDINGS/brain-navigator-r2 mediante Q4_K_M, un esquema de cuantizacion de 4 bits con K-quants de calidad media, descrito por el autor como el punto estandar de equilibrio entre calidad y tamano.

El proceso de cuantizacion se ejecuto en la "estate acceleration campaign 1" sobre un cluster de A6000 el 2 de diciembre de 2026. La model card indica que Q4_K_M sacrifica un margen pequeno de precision a cambio de una reduccion de tamano de aproximadamente 4x respecto a fp16, y recomienda usar el adaptador fuente en casos criticos para la precision.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con clientes OpenAI a traves del endpoint `/v1` de `llama-server`.
- Ejecucion en runtimes GGUF: llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- Soporte de contexto de hasta 8192 tokens segun el ejemplo de arranque documentado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: el modelo puede servirse con `llama-server` en `127.0.0.1:8080` y consumirse desde cualquier cliente compatible con OpenAI, lo que permite integrarlo en herramientas internas sin dependencia de la nube gracias a su tamano reducido (0,5 GB en Q4_K_M).
- Prototipado rapido de aplicaciones de chat: al caber en memoria de una GPU de consumo o incluso en CPU, permite iterar sobre prompts y flujos conversacionales antes de decidir si se escala al adaptador fuente en fp16.
- Despliegue en entornos con recursos limitados: el formato GGUF Q4_K_M facilita ejecutar el modelo en portatiles o servidores sin GPU dedicada mediante llama.cpp u Ollama, con una ventana de contexto de 8192 tokens.
- Evaluacion comparativa de cuantizaciones: el artefacto sirve como referencia para medir la degradacion de Q4_K_M frente al adaptador fuente en las pruebas propias del equipo, tal como recomienda la model card.
- Integracion en pipelines de generacion de texto por lotes: el endpoint compatible con OpenAI permite conectar el modelo a orquestadores existentes sin adaptadores personalizados.
- Experimentacion academica o interna con modelos de ~752M de parametros: util para estudiar el comportamiento de modelos pequenos cuantizados en tareas conversacionales dentro de un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe una evaluacion por cuantizacion publicada para este artefacto y recomienda evaluar el modelo cuantizado contra el adaptador fuente en las pruebas propias antes de emitir cualquier afirmacion de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q4_K_M (tamano del repo), mas overhead de contexto y runtime; el modelo de 752M de parametros en 4 bits ocupa del orden de 0,4-0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor menciona que la cuantizacion se genero en un cluster de A6000, pero no se documentan requisitos minimos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui y mlc-llm, segun la model card.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- No existe una evaluacion por cuantizacion publicada para este artefacto; la model card prohibe explicitamente emitir afirmaciones de calidad de despliegue sin validar contra el adaptador fuente.
- Q4_K_M introduce una perdida de precision frente a fp16; para casos criticos en exactitud se recomienda el adaptador fuente SZLHOLDINGS/brain-navigator-r2.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue.
- Arquitectura, datos de entrenamiento y proceso de alineacion no documentados, lo que dificulta evaluar sesgos conocidos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al tratarse de un modelo de ~752M de parametros, la fiabilidad factual debe validarse en el caso de uso concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda del banner original sin cambios; conviene revisar el repositorio fuente para condiciones adicionales.
- La model card incluye referencias a auditorias y gobernanza interna del estate SZLHOLDINGS (fechas de auditoria, recibos en wave-logs) que no aportan garantias tecnicas verificables sobre el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2-GGUF
- Repositorio fuente en GitHub: https://github.com/szl-holdings/szl-forge
- Adaptador fuente: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2
- Ledger de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
