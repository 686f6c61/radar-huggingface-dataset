# victiny1223/hat-w3

## Resumen

Hat Model Weights (W3) es un paquete de pesos en formato de *forward hooks* denominado `zeroskip_clean_v1`, publicado por el usuario victiny1223 en Hugging Face. No se trata de un modelo completo e independiente, sino de un conjunto de actualizaciones residuales y de proyección que se aplican en tiempo de inferencia sobre el modelo base público `allenai/Olmo-3-1025-7B` (BF16, revisión fijada `a81bae42db3975be1671e27b9c9a56da1a9f980f`), sin modificar los pesos del modelo base en disco. El objetivo declarado es dotar al modelo base de un personaje concreto, el "Hat Game character model", mediante un formato de prompt compacto `YOU:` / `HAT:`.

El artefacto pesa 402.658.863 bytes (aproximadamente 0,4 GB) y se distribuye como un único fichero `.pt` (`hat7b_w3_frozenqk_sinkhorno_j8k.pt`) que contiene un diccionario de tensores puro cargable con `weights_only=True`. La relevancia de esta publicación es limitada y muy específica: no aporta un modelo nuevo entrenado de cero, sino un mecanismo de personalización ligera por *hooks* sobre un modelo de 7B de la familia OLMo 3 de AI2, lo que lo sitúa en la órbita de técnicas de adaptación eficiente distintas del fine-tuning tradicional (LoRA, adapters) y del *steering* por activaciones.

La información pública disponible es escasa: la model card describe el formato del bundle, las capas donde se aplican los hooks y el procedimiento de ejecución mediante scripts propios (`gu_v2_box.py`, `local_bridge.py`), pero no detalla el proceso de entrenamiento de esos tensores, el dataset utilizado, los idiomas soportados ni la licencia. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `allenai/Olmo-3-1025-7B`); el bundle aplica actualizaciones aditivas residuales/de proyección sobre 12 sitios de capa |
| Parametros totales | No disponible para el bundle (0,4 GB de tensores); el modelo base OLMo-3-1025-7B tiene 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base OLMo-3-1025-7B) |
| Tipos de cuantizacion | No disponible; el bundle se publica en BF16 y el modelo base se referencia en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `.pt` (formato `zeroskip_clean_v1`, diccionario de tensores puro, `weights_only=True`); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El bundle no define una arquitectura propia: se apoya en el transformer decoder-only de OLMo-3-1025-7B y actúa mediante *forward hooks* que inyectan actualizaciones aditivas en dos tipos de puntos. Por un lado, en `post_feedforward_layernorm` aplica `o -> o + o @ W` (etiquetado como `mlp_out`) en las capas 7, 9, 11, 14, 18, 22 y 26. Por otro, en `self_attn.o_proj` aplica `o -> o + x @ W` en las capas 7, 11, 15, 19 y 23. En total, 12 sitios de capa distribuidos a lo largo de la profundidad del modelo, con solapamiento en las capas 7 y 11 donde se aplican ambos tipos de actualización.

El nombre del fichero (`frozenqk_sinkhorno_j8k`) sugiere, por la terminología empleada, que las matrices QK permanecen congeladas y que existe algún mecanismo de *sink* o *horno* (probablemente referido a la normalización o al tratamiento de activaciones), aunque la model card no desarrolla estos detalles. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni ninguna innovación técnica adicional más allá del propio esquema de inyección por hooks. Tampoco se indica cómo se obtuvieron los tensores W ni con qué objetivo de pérdida.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base OLMo-3-1025-7B, modulados por las actualizaciones del bundle.
- Interpretación del formato de prompt compacto `YOU:` / `HAT:` para el rol de personaje ("Hat Game character model").
- Personalización de comportamiento mediante hooks sin reescribir los pesos del modelo base en disco.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación con personalización ligera por hooks: el bundle permite estudiar cómo 12 actualizaciones aditivas sobre un OLMo-3-1025-7B modifican el comportamiento del modelo sin alterar el checkpoint base, útil para investigación en adaptación eficiente.
- Prototipado de personajes conversacionales: el formato `YOU:` / `HAT:` está pensado para diálogos de rol acotados, adecuado para demos de personaje en entornos controlados.
- Reproducibilidad de experimentos: la fijación de la revisión del modelo base y el checksum SHA-256 permiten replicar exactamente el entorno de inferencia.
- Investigación en interpretabilidad: los sitios de hook documentados (capas 7, 9, 11, 14, 15, 18, 19, 22, 23, 26) ofrecen puntos de intervención bien localizados para análisis de activaciones.
- Despliegue en GPU de 24 GB: la model card indica que el bundle se ejecuta con `gu_v2_box.py` en una GPU de 24 GB o más, lo que permite probarlo en hardware de consumo alto (p. ej. RTX 3090/4090) o profesional.
- Integración con backend propio (`loomapi`): el script `local_bridge.py` permite conectar el modelo a un servidor local mediante socket Unix, útil para pipelines de demostración internos.
- Verificación de integridad en producción: el flujo de staging con `sha256sum -c SHA256SUMS` facilita la validación del artefacto antes de cargarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica explícitamente "24 GB+ GPU" para ejecutar `gu_v2_box.py` con W3 sobre el modelo base en BF16.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 24 GB encajan A100 40/80 GB, H100, L40S, RTX 3090, RTX 4090 y RTX A6000.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) según el requisito declarado, siempre que se use el motor `torch` del script proporcionado.
- Opciones de despliegue: el autor proporciona `serve/gu_v2_box.py` (motor `torch`) y `serve/local_bridge.py` para conectar con `loomapi`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hat Model Weights W3 (victiny1223) | Bundle de 0,4 GB sobre OLMo-3-1025-7B | No disponible | No disponible | Hugging Face (0 descargas) | Personalización por hooks, formato `zeroskip_clean_v1` |
| allenai/Olmo-3-1025-7B | 7B | No disponible | No disponible | Hugging Face (modelo base público) | Modelo base sin modificar; el bundle depende de su revisión fijada |
| Alternativas de adaptación ligera (LoRA/adapters sobre modelos 7B) | Típicamente 10-100M de parámetros adaptadores | Depende del base | Depende del base | Amplia | Metodología estándar y ampliamente soportada por vLLM, TGI, PEFT |

No se dispone de datos de rendimiento comparativo entre el bundle y otras alternativas.

## Limitaciones y advertencias

- El bundle no es un modelo autónomo: requiere descargar y cargar `allenai/Olmo-3-1025-7B` en la revisión exacta `a81bae42db3975be1671e27b9c9a56da1a9f980f`; otra revisión puede invalidar los hooks.
- La licencia no está declarada en la información disponible, lo que impide evaluar su uso comercial.
- No se especifican los idiomas soportados ni el dataset de entrenamiento de los tensores, por lo que el comportamiento fuera del formato `YOU:` / `HAT:` es incierto.
- El repositorio registra 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- No hay benchmarks publicados: no es posible cuantificar la mejora o degradación respecto al modelo base.
- El formato `zeroskip_clean_v1` y los scripts `gu_v2_box.py` / `local_bridge.py` son propietarios del autor; no hay soporte declarado en frameworks estándar (vLLM, TGI, llama.cpp).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben asumirse los del modelo base OLMo-3-1025-7B.
- El nombre del fichero sugiere QK congeladas, lo que puede limitar la adaptabilidad de la atención a dominios distintos del personaje previsto.
- Uso previsto aparentemente lúdico/experimental ("Hat Game character model"); no hay evidencia de validación para producción.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/victiny1223/hat-w3
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
