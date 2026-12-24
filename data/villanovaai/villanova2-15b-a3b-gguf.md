# VillanovaAI/Villanova2-15B-A3B-GGUF

## Resumen

Villanova2-15B-A3B-GGUF es la distribucion en formato GGUF del modelo Villanova2-15B-A3B, desarrollado por VillanovaAI. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 15.496 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B del identificador). El modelo esta disenado para generar texto conversacional y soporta tool calling, con foco en cinco idiomas europeos: ingles, italiano, aleman, espanol y frances.

El lanzamiento es relevante porque combina una arquitectura MoE dispersa con cuantizaciones GGUF optimizadas para inferencia en el borde (edge), incluyendo ejecucion en NPU de Android (Snapdragon 8 Elite) y en GPU de consumo. El repositorio GGUF ocupa 110,6 GB e incluye multiples niveles de cuantizacion; los pesos completos ocupan unos 15.496 millones de parametros. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La model card reporta mediciones de rendimiento con llama-bench tanto en movil como en escritorio, lo que permite evaluar el despliegue practico con datos concretos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer (detalles internos no disponibles) |
| Parametros totales | 15.496.409.024 (~15,5 B) |
| Parametros activos | ~3 B (indicado en el identificador A3B; ratio exacto no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card reporta pruebas con 16.384 tokens de KV prefill, lo que sugiere soporte al menos de 16K |
| Tipos de cuantizacion | Q4_0, Q8_0, Q4_K_M (mencionadas en la model card); el repo incluye otras cuantizaciones GGUF no listadas |
| Idiomas soportados | Ingles (en), italiano (it), aleman (de), espanol (es), frances (fr); tags del Hub incluyen arabe (ar), no confirmado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 15,5 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Esta dispersion reduce el coste computacional por token frente a un modelo denso del mismo tamano, lo que explica el rendimiento de 147,4 tokens/s en una RTX 4080 SUPER con cuantizacion Q4_K_M y Flash Attention activado.

No se dispone de informacion detallada sobre el conjunto de datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF, DPO o PPO. El paper asociado (arXiv:2612.35911, "Villanova2: Building Competitive Open LLMs for Five European Languages") es la referencia indicada por los autores para detalles tecnicos. La model card tambien menciona soporte de tool calling como capacidad entrenada, aunque no detalla el metodo.

## Capacidades

- Generacion de texto conversacional multi-turno (tags: chat, conversational).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: confirmado por el tag `tool-calling`.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Multilingue en cinco idiomas europeos: ingles, italiano, aleman, espanol y frances.
- Inferencia en el borde: disenado para ejecucion en llama.cpp, con soporte en NPU de Snapdragon 8 Elite y GPU Vulkan.
- No se reportan capacidades de vision, audio ni modos de pensamiento extendido.

## Casos de uso

- **Asistente conversacional en espanol para atencion al cliente**: el modelo habla espanol nativamente y soporta conversaciones multi-turno. Con 15,5 B totales y unos 3 B activos, puede ejecutarse en una RTX 4080 SUPER con 126 tokens/s a 16K de contexto, suficiente para historiales de conversacion largos.
- **Aplicaciones moviles de asistente personal**: la cuantizacion Q4_0 ocupa 8,85 GB y funciona en un OnePlus 13 con 16 GB de RAM a 15,3 tokens/s en NPU, lo que permite asistentes locales sin conexion.
- **Agentes con tool calling en pipelines internos**: el soporte de function calling permite integrar el modelo en flujos que invocan APIs o bases de datos. La licencia Apache 2.0 y el formato GGUF facilitan servir con `llama-server` en modo compatible con OpenAI.
- **Generacion de contenido multilingue en Europa**: para redaccion de respuestas o borradores en aleman, frances, italiano y espanol dentro de aplicaciones empresariales, evitando depender de modelos cerrados con restricciones regionales.
- **Despliegue en entornos sin GPU dedicada**: las cuantizaciones GGUF de bajo bit permiten ejecutar el modelo en CPUs y hardware integrado, adecuado para prototipos o edicion en dispositivo.
- **Investigacion en modelos MoE eficientes**: el par de modelos Villanova2-2B y Villanova2-15B-A3B permite comparar el impacto de la dispersion MoE en calidad y latencia sobre el mismo SoC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta unicamente metricas de velocidad con `llama-bench` (batch 1, prompt de 512 tokens, 128 tokens generados, 3 repeticiones):

| Hardware | Modelo | Cuantizacion | PP (t/s) | TG (t/s) | KV prefill |
|---|---|---|---|---|---|
| Snapdragon 8 Elite (Hexagon NPU) | Villanova2-2B | Q4_0 | 913 | 27,4 | - |
| Snapdragon 8 Elite (Hexagon NPU) | Villanova2-2B | Q8_0 | 883 | 17,6 | - |
| Snapdragon 8 Elite (Hexagon NPU) | Villanova2-15B-A3B | Q4_0 | 378 | 15,3 | - |
| RTX 4080 SUPER (Vulkan) | Villanova2-15B-A3B | Q4_K_M, Flash Attention | 5.647 | 147,4 | 0 |
| RTX 4080 SUPER (Vulkan) | Villanova2-15B-A3B | Q4_K_M, Flash Attention | 5.672 | 146,7 | 4.096 |
| RTX 4080 SUPER (Vulkan) | Villanova2-15B-A3B | Q4_K_M, Flash Attention | 4.912 | 126,4 | 16.384 |

Consumo en movil para el 15B-A3B Q4_0: 0,60 J/token con 9,24 W en el dispositivo a 15,3 t/s (potencia de dispositivo completo, no solo NPU). Huella de pesos: 8,85 GB (15B-A3B Q4_0) y 1,45 GB (2B Q4_0).

## Requisitos de hardware

- **VRAM estimada**: Q4_0 del 15B-A3B ocupa 8,85 GB de pesos; con overhead de contexto y KV cache, se recomienda al menos 12-16 GB de VRAM o memoria unificada. Q8_0 y cuantizaciones mayores requieren mas.
- **GPU recomendadas**: RTX 4080 SUPER funciona con Q4_K_M y Flash Attention (147,4 t/s sin KV prefill). En inferencia de servidor se espera buen rendimiento en A100, H100 o L40S con cuantizaciones de mas bit, aunque no hay mediciones publicadas para esas GPU en la informacion disponible.
- **Consumer GPU**: cabe en GPUs con 12-16 GB o mas (RTX 4080 SUPER, 4090, tarjetas de 16 GB). En cuantizaciones bajas puede caber en 12 GB.
- **Dispositivos moviles**: OnePlus 13 (16 GB) ejecuta Q4_0 en NPU a 15,3 t/s; Galaxy S25 (12 GB) ejecuta el modelo 2B.
- **Opciones de despliegue**: llama.cpp (`llama cli -hf VillanovaAI/Villanova2-15B-A3B-GGUF:Q8_0`), `llama-server` con API compatible con OpenAI (`--port 8080`). vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- **Latencia y throughput**: 15,3 t/s en movil (15B-A3B Q4_0), 147,4 t/s en RTX 4080 SUPER (Q4_K_M, batch 1, contexto vacio) y 126,4 t/s con 16.384 tokens de KV prefill.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad que permitan comparar directamente. La unica comparacion cuantitativa disponible es interna al propio proyecto:

| Modelo | Parametros | Contexto | TG (t/s) en Snapdragon 8 Elite, Q4_0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Villanova2-15B-A3B | 15,5 B totales / ~3 B activos | No disponible (al menos 16K) | 15,3 | Apache 2.0 | Hugging Face (GGUF y base) |
| Villanova2-2B | 2 B | No disponible | 27,4 | No disponible en la informacion | Hugging Face |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay datos publicados de evaluacion de calidad; el rendimiento en tareas complejas de razonamiento, codigo o matematicas es desconocido.
- La model card no detalla el conjunto de entrenamiento ni el metodo de alineacion, por lo que no se puede evaluar sesgo sistematico ni riesgo de alucinacion.
- El foco de idiomas son cinco lenguas europeas; el tag del Hub incluye arabe pero la model card no lo confirma. Idiomas no listados (incluido portugues o ruso) no estan soportados oficialmente.
- El repositorio GGUF ocupa 110,6 GB por acumular multiples cuantizaciones; hay que seleccionar un unico archivo para descargar.
- Licencia Apache 2.0: uso comercial permitido, pero debe incluirse el aviso de licencia.
- Los datos de rendimiento son de batch 1 (un usuario), no de servidores concurrentes; el throughput con batching no esta medido.
- La longitud maxima de contexto no esta documentada oficialmente; las pruebas con 16.384 tokens de KV prefill no garantizan esa ventana nominal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-GGUF
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B
- Paper: https://arxiv.org/abs/2612.35911
- llama.cpp: https://github.com/ggerganov/llama.cpp
