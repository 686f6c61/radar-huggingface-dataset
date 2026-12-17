# UGREENDEV/LLM-Qwen3.5-35B-A3B-T20

## Resumen

LLM-Qwen3.5-35B-A3B-T20 es un paquete de despliegue en formato RKNN del componente de generacion de texto del modelo Qwen3.5-35B-A3B, un modelo de arquitectura mixture-of-experts (MoE) desarrollado originalmente por Alibaba Cloud. Lo publica el usuario UGREENDEV en Hugging Face bajo licencia Apache 2.0, con el objetivo de ejecutar el modelo sobre chips Rockchip RK1828 mediante el runtime RKNN v1.2.0.

El repositorio no contiene pesos en safetensors ni GGUF estandar, sino artefactos convertidos y cuantizados especificamente para aceleradores NPU de Rockchip. La configuracion disponible segmenta el modelo en cinco tarjetas (llm_seg0 a llm_seg4), cada una con 8 nucleos NPU, cuantizacion w4a16 en los pesos y KVCache en int4, con una longitud de contexto de 21.504 tokens por segmento. El tamano total del repositorio es de 23,5 GB.

Su relevancia radica en que demuestra la viabilidad de desplegar un modelo MoE de 35.000 millones de parametros totales en hardware de borde (edge) con NPUs de bajo consumo, algo poco habitual fuera de los ecosistemas x86/GPU. No obstante, la informacion publicada es limitada: no se detallan parametros activos, idiomas soportados, benchmarks ni el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun la model card del modelo origen |
| Parametros totales | 35B (indicado en el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | 21.504 tokens por segmento (5 segmentos) |
| Tipos de cuantizacion | Pesos w4a16; KVCache int4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (artefactos de despliegue para Rockchip RK1828); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo origen es `Qwen/Qwen3.5-35B-A3B`, un modelo de lenguaje de tipo mixture-of-experts. El paquete publicado no contiene el modelo original, sino su conversion y cuantizacion para el runtime RKNN de Rockchip, segmentado en cinco bloques (`llm_seg0` a `llm_seg4`) que se reparten entre cinco tarjetas, cada una con 8 nucleos NPU. Cada segmento mantiene una ventana de contexto de 21.504 tokens y una KVCache cuantizada a int4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas del modelo origen (como decodificacion especulativa o atencion lineal). Tampoco se detalla el esquema exacto de expertos ni el numero de parametros activos por token. La unica innovacion documentada es la propia cadena de conversion a RKNN con cuantizacion w4a16 y KVCache int4 para ejecucion en NPU.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede ejecutarse en chips Rockchip RK1828 con NPUs dedicadas, lo que permite integrar un LLM de 35B en equipos de bajo consumo sin depender de la nube, gracias a la cuantizacion w4a16 y a la KVCache int4.
- Procesamiento de documentos largos en local: la ventana de 21.504 tokens por segmento permite resumir o analizar contratos, informes o transcripciones en entornos con requisitos de privacidad, sin enviar datos a servidores externos.
- Automatizacion de atencion al cliente en kioscos o terminales: al soportar conversacion multi-turno y estar empaquetado para NPU, puede desplegarse en terminales fisicos con latencia predecible y sin coste de API.
- Generacion de texto en entornos industriales o de automocion: la combinacion de cuantizacion agresiva y ejecucion en NPU encaja en escenarios con restricciones termicas y de consumo energetico.
- Prototipado de pipelines RAG en hardware de borde: el modelo puede servir como generador en un sistema de recuperacion aumentada desplegado en un dispositivo local, siempre que el contexto total no exceda los 21.504 tokens.
- Evaluacion de despliegues MoE en NPU: investigadores y desarrolladores pueden usar este paquete para medir rendimiento, latencia y calidad de un MoE de 35B cuantizado a w4a16 sobre RK1828, comparandolo con despliegues en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El despliegue no usa GPU, sino NPUs Rockchip RK1828.
- GPU recomendadas: no aplica; el paquete esta orientado exclusivamente a chips RK1828 con runtime RKNN v1.2.0.
- Compatibilidad con GPU de consumo: no disponible; los artefactos RKNN no son ejecutables en GPUs convencionales.
- Opciones de despliegue: runtime RKNN v1.2.0 sobre Rockchip RK1828. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de hardware: cinco tarjetas, cada una con 8 nucleos NPU (40 nucleos NPU en total), con 21.504 tokens de contexto y KVCache int4 por segmento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLM-Qwen3.5-35B-A3B-T20 | 35B totales (activos no disponibles) | 21.504 tokens por segmento | RKNN (w4a16, KV int4) | Apache 2.0 | Hugging Face, 252 descargas |
| Qwen/Qwen3.5-35B-A3B (origen) | 35B totales (activos no disponibles) | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo origen) |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento con modelos alternativos. La unica comparacion posible es con el modelo origen, del que este paquete es una conversion cuantizada para NPU.

## Limitaciones y advertencias

- El repositorio contiene artefactos RKNN especificos para chips Rockchip RK1828; no es utilizable en GPUs ni en CPUs convencionales sin una conversion adicional.
- No se declaran los idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano u otros idiomas distintos de los del modelo origen.
- No hay benchmarks publicados que permitan estimar la perdida de calidad introducida por la cuantizacion w4a16 y la KVCache int4.
- No se especifican los parametros activos del MoE, dato clave para estimar coste computacional por token.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion de Alibaba Cloud y el aviso de copyright; el runtime RKNN y el SDK de Rockchip se distribuyen bajo terminos separados.
- El numero de descargas (252) y de likes (0) es bajo, lo que sugiere poca validacion comunitaria del paquete.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La ventana de contexto de 21.504 tokens es por segmento; no queda claro si el contexto efectivo total es la suma de los cinco segmentos o si cada uno opera de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/LLM-Qwen3.5-35B-A3B-T20
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Configuracion de despliegue: https://huggingface.co/UGREENDEV/LLM-Qwen3.5-35B-A3B-T20/tree/main/Qwen3.5-35B-A3B-w4a16-8-21504-normal-kv-int4-5cards
- Documentacion en chino: https://huggingface.co/UGREENDEV/LLM-Qwen3.5-35B-A3B-T20/blob/main/README_CN.md
