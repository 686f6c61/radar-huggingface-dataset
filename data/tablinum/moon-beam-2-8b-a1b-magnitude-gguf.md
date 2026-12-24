# tablinum/Moon-Beam-2-8B-A1B-Magnitude-GGUF

## Resumen

Moon-Beam 2 · 8B-A1B · Magnitude GGUF es una cuantización Q4_K_M del modelo base tablinum/Moon-Beam-2-8B-A1B, convertida al diseño de tensores que espera el motor de inferencia Magnitude. El modelo pertenece a la familia Moon-Beam 2 (BailingMoE3, arquitectura MoE con capas de atención latente y capas recurrentes) y deriva de inclusionAI/Ling-3.0-tiny. Su relevancia es limitada: no se trata de una versión de inferencia estándar, sino de un build técnico preparado específicamente para un motor en desarrollo, lo que restringe sus usuarios potenciales a entornos de pruebas de Magnitude.

La cuantización reduce el modelo desde los 7.898.504.608 parámetros originales hasta un repositorio de 4,9 GB en formato GGUF. Mantiene metadatos de contexto largo con YaRN ×24 (3.145.728 tokens) y el tokenizador y plantilla de chat originales. El autor advierte explícitamente de que este fichero no debe usarse con llama.cpp, LM Studio ni terrabeam, porque modifica dos formas de tensor que esos motores no esperan.

La utilidad práctica de este modelo concreto es, por tanto, acotada: sirve para validar el soporte de BailingMoE3 en versiones de desarrollo de Magnitude sobre CPU, no para despliegues de producción ni como sustituto del repositorio GGUF estándar de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo BailingMoE3 (capas de atencion latente y capas recurrentes, segun model card) |
| Parametros totales | 7.898.504.608 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 3.145.728 tokens (YaRN ×24, segun metadatos del GGUF) |
| Tipos de cuantizacion | Q4_K_M (Magnitude) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (disposicion de tensores Magnitude; Q8_0 en 27 tensores de 9 capas recurrentes) |

## Arquitectura y entrenamiento

El modelo original sigue una arquitectura MoE de tipo BailingMoE3, con 6 capas de atención latente y 18 capas recurrentes según los detalles descritos en la model card. El autor deriva el modelo de inclusionAI/Ling-3.0-tiny, lo que sugiere reutilización de un entrenamiento previo de esa base, pero no se publican datos sobre volumen de tokens, composición del dataset, procesos de RLHF/DPO ni detalles de entrenamiento.

La conversión a Magnitude modifica en las 6 capas de atención latente los tensores `attn_k_b` y `attn_v_b`, extendiéndolos para cubrir las columnas rotatorias y almacenándolos en F32. En 9 de las 18 capas recurrentes, donde el original guarda `attn_v` como Q6_K junto a `attn_q` y `attn_k` en Q4_K, los tres se recodifican como Q8_0 (27 tensores, con un cambio RMS relativo máximo del 0,55%). El resto de tensores (487) y todos los metadatos, incluido el tokenizador y la plantilla de chat, son idénticos al original Q4_K_M. Las comprobaciones del autor indicaron 98 de 100 tokens coincidentes con una implementación NumPy de referencia leyendo los pesos originales.

## Capacidades

- Generacion de texto en ingles con pipeline `text-generation`.
- Modo de razonamiento ("thinking"), citado en las comprobaciones del autor (prompts con thinking off y thinking on).
- Conversacional: la model card menciona plantilla de chat y el tag `conversational`.
- Contexto largo teorico de 3.145.728 tokens via YaRN ×24 segun metadatos (no verificado por el autor).
- Soporte de codigo y aritmetica basica segun las pruebas de token-by-token con prompts en ingles, chino, codigo y aritmetica.
- Tool calling y function calling: no disponible (no se menciona en la model card).
- Capacidades de agente, vision o audio: no disponibles.

## Casos de uso

- Validacion de soporte BailingMoE3 en Magnitude: el modelo sirve para comprobar que el motor en desarrollo carga correctamente este layout de tensores y produce tokens coerentes frente a la implementacion de referencia NumPy, en un entorno CPU y sin aceleracion GPU.
- Pruebas de regresion de tokenizacion y plantilla de chat: al conservar intactos el tokenizador y la plantilla del modelo base, puede utilizarse para verificar que el motor aplica correctamente el prompt de chat.
- Comparacion de layouts GGUF: util para desarrolladores que quieran contrastar diferencias entre el GGUF estandar (para llama.cpp) y el adaptado a Magnitude sobre los mismos pesos cuantizados.
- Experimentos exploratorios de contexto largo: pese a que el autor no lo verifica en contexto largo, el modelo declara 3.145.728 tokens con YaRN ×24, lo que permite diseñar pruebas de validacion futura en ese regimen.
- Integracion en pipelines de investigacion offline: dado que es CPU-only y reproducible (greedy decoding sobre 256 tokens), encaja en tests deterministas de laboratorio.
- No es adecuado como sustituto del GGUF estándar en produccion con llama.cpp, LM Studio o terrabeam, segun la propia advertencia del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones de fidelidad numérica (98/100 tokens coincidentes con la referencia NumPy; diferencia máxima de 0,094 en logits en los dos tokens discrepantes) sobre 5 prompts cortos en un build de desarrollo de Magnitude en Windows ARM64 CPU, con decodificacion greedy y contexto de 256 tokens.

## Requisitos de hardware

- Inferencia solo en CPU: Magnitude no soporta Metal, CUDA ni Vulkan para esta arquitectura segun la model card.
- Memoria necesaria: el repositorio ocupa 4,9 GB en disco; se espera un requisito de RAM del orden de esa cifra para cargar el Q4_K_M, aunque no se publica una cifra exacta.
- GPU recomendadas: no aplicable (CPU only en Magnitude).
- Compatibilidad con GPU de consumo: no aplicable por la limitacion anterior.
- Despliegue: solo Magnitude en version de desarrollo (soporte BailingMoE3 no presente hasta 0.3.51 inclusive). No compatible con llama.cpp, LM Studio ni terrabeam en este fichero. Para esos motores, el autor remite a Moon-Beam-2-8B-A1B-GGUF.
- Latencia y throughput: no disponibles (no medidos por el autor).
- Advertencia funcional: version single-pass (loop-off). Los ficheros `-LOOP` de dos pasadas no se ejecutan en Magnitude.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso recomendado |
|---|---|---|---|---|---|
| tablinum/Moon-Beam-2-8B-A1B-Magnitude-GGUF (este) | ~7,9 mil millones | 3.145.728 (YaRN ×24) | GGUF layout Magnitude | MIT | Solo dev builds de Magnitude en CPU |
| tablinum/Moon-Beam-2-8B-A1B-GGUF | ~7,9 mil millones | no disponible en la informacion | GGUF estandar | MIT | llama.cpp, LM Studio, terrabeam |
| tablinum/Moon-Beam-2-8B-A1B (base) | ~7,9 mil millones | no disponible en la informacion | no disponible en la informacion | MIT | Referencia para cuantizar |
| inclusionAI/Ling-3.0-tiny | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | MIT (segun model card) | Modelo base de la familia |

## Limitaciones y advertencias

- No usable en ninguna versión publicada de Magnitude: el soporte de BailingMoE3 no está incluido hasta 0.3.51.
- No compatible con llama.cpp, LM Studio ni terrabeam: dos formas de tensor cambian respecto al GGUF estandar.
- Limitado a CPU: no hay backend GPU operativo para esta arquitectura en Magnitude.
- Solo single-pass: la variante de dos pasadas (`-LOOP`) no se ejecuta en Magnitude.
- Contexto largo no probado: las comprobaciones se hicieron con prompts cortos y 256 tokens; la calidad a contexto largo está sin verificar.
- Solo inglés: el campo `language` de la model card indica `en`.
- Decodificacion greedy desaconsejada: puede producir bucles de repeticion; el autor recomienda temperature 1.0, top_p 0.95, top_k 20.
- Riesgo de alucinacion: no evaluado por el autor; sin benchmarks de calidad publicados.
- Sesgos: no documentados.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo está pensado como herramienta de desarrollo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Magnitude-GGUF
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- GGUF estandar (para llama.cpp, LM Studio, terrabeam): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Modelo base de inclusionAI: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Motor Magnitude (repositorio): https://github.com/magnitudedev/magnitude
