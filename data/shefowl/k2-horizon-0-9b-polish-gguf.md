# shefowl/K2-Horizon-0.9B-Polish-GGUF

## Resumen

K2-Horizon-0.9B-Polish-GGUF es la colección de cuantizaciones GGUF del modelo K2-Horizon-0.9B-Polish, una adaptación al polaco del modelo base K2-Horizon-0.9B. El autor de esta conversión es el usuario shefowl, que la distribuye como trabajo no oficial y sin afiliación con IFM (el desarrollador del modelo original). El modelo base incorpora un tokenizador extendido que reduce el consumo de tokens en texto polaco en un 44%, lo que abarata el coste por token en inferencia y permite cubrir más texto dentro de la misma ventana de contexto.

El modelo resuelve el problema de disponer de un modelo conversacional pequeño (1.102.861.824 parámetros reales según safetensors, comercializado como "0.9B") con soporte nativo de polaco e inglés, empaquetado en formato GGUF para su uso directo en llama.cpp y herramientas derivadas. La relevancia actual radica en que permite desplegar generación de texto en hardware muy modesto, incluidos móviles, con licencia Apache 2.0 y compatibilidad con llama.cpp mainline desde la release b11454.

La ficha describe únicamente lo declarado en la model card y los metadatos de Hugging Face; no se dispone de información sobre arquitectura interna, dataset de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base K2-Horizon-0.9B; familia K2-Horizon) |
| Parametros totales | 1.102.861.824 (dato real, safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 4096` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (con importance matrix calculada sobre texto polaco) |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf); modelo base en safetensors/BF16 |
| Tamano del repo | 3,6 GB |
| Compatibilidad | llama.cpp mainline desde b11454; probado con b12233 |
| Plantilla de chat | Jinja (`--jinja`), con `reasoning_effort` configurable |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna (tipo de transformer, número de capas, dimensiones ocultas ni mecanismo de atención) en la información proporcionada. Se sabe que el modelo base K2-Horizon-0.9B-Polish es una adaptación al polaco del K2-Horizon-0.9B con un tokenizador extendido que reduce el número de tokens necesarios para texto polaco en un 44%, lo que constituye la innovación técnica más destacada documentada.

Respecto al proceso de cuantización, el autor calculó la importance matrix sobre texto polaco, lo que explica que la pérdida de calidad sea menor en polaco que en inglés a igual tamaño de cuantización. La model card indica que el modelo fue ajustado y evaluado con "reasoning effort low" y decodificación greedy (`--temp 0`), lo que sugiere la existencia de un modo de razonamiento configurable en la plantilla de chat. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en polaco e inglés, con tokenizador optimizado para polaco.
- Modo de razonamiento configurable mediante `reasoning_effort` en la plantilla de chat Jinja (el autor recomienda el valor `low`).
- Decodificación greedy recomendada por el autor para reproducir las condiciones de evaluación.
- Soporte de plantilla de chat Jinja (`--jinja`) en llama.cpp.
- Compatibilidad con endpoints y herramientas construidas sobre llama.cpp (Ollama, LM Studio) una vez actualizadas a b11454 o superior.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Generación de texto en polaco en dispositivos móviles: la cuantización Q5_K_M (0,79 GB) está etiquetada por el autor como "phones", lo que permite ejecutar el modelo en smartphones con llama.cpp y un tokenizador que consume un 44% menos de tokens en polaco.
- Asistentes conversacionales locales de bajo coste: con Q8_0 (1,2 GB) se obtiene la cuantización recomendada por el autor, adecuada para prototipos de chat en hardware de gama baja sin conexión a la nube.
- Procesamiento de texto polaco en pipelines por lotes: el tokenizador extendido reduce el coste por token y permite procesar más documentos en la misma ventana de contexto (el ejemplo de uso fija 4096 tokens).
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KLD, acuerdo de top-token y perplejidad frente a la conversión BF16 en polaco e inglés, útiles para elegir el equilibrio tamaño/calidad en producción.
- Integración en herramientas de escritorio basadas en llama.cpp (LM Studio, Ollama): una vez actualizadas a b11454 o superior, cargan estos ficheros sin modificaciones.
- Experimentación académica con modelos pequeños multilingües: el tamaño de 1.102.861.824 parámetros y la licencia Apache 2.0 permiten usarlo como baseline reproducible en investigación sobre cuantización y adaptación lingüística.
- Despliegue en entornos con recursos limitados: Q4_K_M (0,68 GB) es la opción más pequeña, aunque el autor advierte que la calidad empeora de forma notable (KLD pl 0,052; perplejidad +4,0%).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización frente a la conversión BF16 sobre texto retenido en polaco e inglés, con contexto 2048:

| Fichero | Tamano | KLD pl | Same top token pl | Perplejidad pl | KLD en | Uso recomendado |
|---|---:|---:|---:|---:|---:|---|
| Q8_0 | 1,2 GB | 0,002 | 96,6% | +0,1% | 0,002 | recomendado |
| Q6_K | 0,91 GB | 0,016 | 91,6% | +1,1% | 0,011 | más pequeño, poca pérdida |
| Q5_K_M | 0,79 GB | 0,022 | 91,0% | +2,2% | 0,016 | móviles |
| Q4_K_M | 0,68 GB | 0,052 | 85,6% | +4,0% | 0,036 | el más pequeño, notablemente peor |

El autor señala que el polaco pierde más calidad que el inglés en todos los tamaños y que, a 0,9B parámetros, las cuantizaciones pequeñas cuestan más que en modelos mayores, por lo que recomienda Q8_0 o Q6_K.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del fichero más el overhead de contexto y KV cache. Q8_0 ronda 1,2 GB de pesos; Q4_K_M, 0,68 GB. Con contexto 4096 el consumo adicional de KV cache es moderado pero no se documenta en la información disponible.
- GPU recomendadas: no se especifican en la model card. Por tamaño, cualquier GPU consumer con 2-4 GB de VRAM libre debería poder cargar las cuantizaciones; también es viable en CPU.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, así como en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (mainline b11454 o superior; probado con b12233) mediante `llama-server`; Ollama y LM Studio una vez actualizados por encima de b11454.
- Comando de referencia del autor: `llama-server -m K2-Horizon-0.9B-Polish-Q8_0.gguf --jinja --chat-template-kwargs '{"reasoning_effort":"low"}' --temp 0 -c 4096`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio repositorio permite comparar entre cuantizaciones del mismo modelo (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en términos de tamaño, KLD y perplejidad, según la tabla de la sección de benchmarks. Para alternativas de otros autores con tamaño y licencia similares, la información disponible es "no disponible".

## Limitaciones y advertencias

- Conversión no oficial: el autor declara explícitamente que no está afiliado con IFM, desarrollador del modelo original.
- El polaco pierde más calidad que el inglés en todas las cuantizaciones; a 0,9B parámetros la degradación es mayor que en modelos de mayor tamaño.
- Q4_K_M presenta una pérdida notable (KLD pl 0,052, perplejidad +4,0%, acuerdo de top-token 85,6%); el autor recomienda evitarla salvo necesidad de tamaño.
- Requiere llama.cpp b11454 o superior; versiones anteriores de Ollama y LM Studio no cargarán los ficheros hasta actualizarse.
- El modelo fue ajustado y evaluado con `reasoning_effort` en `low` y decodificación greedy; otros ajustes pueden degradar la calidad respecto a las métricas publicadas.
- Idiomas limitados a polaco e inglés; no se documenta soporte de otros idiomas.
- No se documentan sesgos conocidos, riesgo de alucinación ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base y citar adecuadamente.
- El tamaño de contexto máximo real no se especifica; el ejemplo de uso fija 4096 tokens, que no debe interpretarse como el límite del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shefowl/K2-Horizon-0.9B-Polish-GGUF
- Modelo base: https://huggingface.co/shefowl/K2-Horizon-0.9B-Polish
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: no disponible enlace directo en la información proporcionada (se cita la release b11454 y la build b12233).
