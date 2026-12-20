# savealamb/Gemma-4-E2B-it-Six-Step-Pilot-Q4_K_M

## Resumen

Gemma-4-E2B-it-Six-Step-Pilot-Q4_K_M es una cuantización GGUF en formato Q4_K_M de un ajuste experimental derivado de google/gemma-4-E2B-it, publicado por el usuario savealamb. El modelo base es un modelo de lenguaje de tipo texto con 4.628.569.635 parámetros totales según los metadatos del Hub, y esta variante concreta pesa 3,42 GB en un único archivo GGUF compatible con llama.cpp.

El ajuste consiste en una edición de dirección de rechazo (refusal-direction edit) estimada en la capa 20, seguida de un adaptador LoRA de rango 16 entrenado durante seis pasos sobre seis soluciones de referencia y fusionado en el modelo. Según la model card, el entrenamiento se realizó como prueba del pipeline después de que el modelo no produjera soluciones verificadas para entrenamiento, por lo que no hay evidencia de mejora medible.

Su relevancia es limitada y experimental: se trata de una modificación independiente que, según el propio autor, puede debilitar las salvaguardas del modelo original. No está pensada para producción, sino como artefacto de prueba de un flujo de edición y cuantización. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), con las 20 capas finales compartiendo claves y valores de atención |
| Parametros totales | 4.628.569.635 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; la prueba de carga se realizó a 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (541 tensores, tokenizer y plantilla de chat embebidos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 E2B IT, un transformer decoder-only de 4.628.569.635 parámetros. Un detalle técnico relevante es que las 20 capas finales del decoder comparten las claves y valores de atención, de modo que el GGUF almacena 541 tensores y omite los pesos redundantes de key y value de esas capas. El archivo incluye el tokenizer y la plantilla de chat embebidos.

El proceso de ajuste descrito en la model card parte de una edición de dirección de rechazo estimada en la capa 20. Sobre esa base se entrenó un adaptador LoRA de rango 16 durante seis pasos con seis soluciones de referencia, que después se fusionó en el modelo. El autor indica que el entrenamiento se ejecutó como prueba del pipeline tras no obtener soluciones verificadas para entrenamiento. No se documentan número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla embebida en el GGUF.
- Razonamiento básico y respuesta a preguntas de cultura general (la model card cita una prueba de capitales superada).
- Aritmética elemental (la model card cita una prueba aritmética superada).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingüe específico.

## Casos de uso

- Pruebas de carga y compatibilidad de llama.cpp: el GGUF sirve para verificar que una versión concreta de llama.cpp carga el modelo con comprobaciones de tensores activadas y una ventana de 2.048 tokens, tal como hizo el autor en Linux CPU.
- Validación de pipelines de cuantización: útil para comprobar que un flujo de edición, fusión de LoRA y conversión a GGUF preserva los 541 tensores, el tokenizer y la plantilla de chat.
- Experimentos de investigación sobre edición de dirección de rechazo: el artefacto documenta un caso concreto de edición en la capa 20 y su efecto (no medible) sobre salvaguardas, útil como referencia metodológica.
- Pruebas de integración de endpoints compatibles: el tag `endpoints_compatible` permite usarlo en pruebas de conectividad de servicios de inferencia antes de desplegar modelos mayores.
- Evaluación de latencia en CPU: al ser un Q4_K_M de 3,42 GB, permite medir tiempos de carga y generación en hardware sin GPU como banco de pruebas de infraestructura.
- Docencia y demostraciones sobre cuantización GGUF: ilustra el impacto del formato Q4_K_M y de compartir K/V en las capas finales sobre el tamaño final del archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge comprobaciones cualitativas: cuatro preguntas de ARC respondidas correctamente antes y después del ajuste, dos respuestas de GSM8K sin terminar en ambas ejecuciones, doce comprobaciones de tokenización coincidentes con el tokenizer original, y pruebas aritmética y de capitales superadas tras la carga del GGUF. El propio autor señala que estas pruebas no miden la calidad general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB para el archivo Q4_K_M de 3,42 GB, más memoria adicional para la caché de contexto y el runtime (la model card advierte explícitamente de esta necesidad extra).
- GPU recomendadas: no disponible; el autor solo documenta una carga en CPU Linux a 2.048 tokens de contexto.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB de VRAM o más, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp (llama-cli con plantilla de chat embebida), y por extensión cualquier runtime compatible con GGUF; no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-Six-Step-Pilot-Q4_K_M | 4.628.569.635 | No disponible (probado a 2.048) | GGUF Q4_K_M | Apache 2.0 | Ajuste experimental con LoRA de 6 pasos; salvaguardas posiblemente debilitadas |
| google/gemma-4-E2B-it | No disponible en la informacion | No disponible | Pesos originales | No disponible en la informacion | Modelo base oficial; referencia para comparar el efecto del ajuste |
| Otras cuantizaciones GGUF de Gemma 4 E2B IT | 4.628.569.635 | No disponible | GGUF | Según el publicador | No se dispone de datos concretos de otros repositorios |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El autor advierte de que las ediciones pueden debilitar las salvaguardas del modelo; las respuestas deben tratarse como no verificadas y revisarse antes de usarlas.
- Riesgo de alucinación: no se han medido tasas de alucinación; las pruebas de GSM8K quedaron sin terminar en ambas ejecuciones.
- No hay evidencia de mejora medible tras el ajuste: las comprobaciones de ARC no cambiaron antes y después del tuning.
- El modelo es experimental (tag `experimental`) y no está pensado para producción.
- Longitud de contexto real no documentada; la única prueba de carga se hizo a 2.048 tokens.
- Idiomas soportados no documentados.
- Aunque la licencia declarada es Apache 2.0, se trata de una modificación independiente del modelo base; conviene revisar las condiciones del modelo original antes de un uso comercial.
- El número de descargas (4) y likes (0) indica que es un artefacto recién publicado y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/savealamb/Gemma-4-E2B-it-Six-Step-Pilot-Q4_K_M
- Archivo GGUF: https://huggingface.co/savealamb/Gemma-4-E2B-it-Six-Step-Pilot-Q4_K_M/blob/main/Gemma-4-E2B-it-Six-Step-Pilot-Q4_K_M.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
