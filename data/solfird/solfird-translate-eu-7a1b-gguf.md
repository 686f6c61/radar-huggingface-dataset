# solfird/Solfird-Translate-EU-7A1B-GGUF

## Resumen

Solfird-Translate-EU-7A1B-GGUF es la distribución en formato GGUF del modelo de traducción Solfird-Translate-EU-7A1B, desarrollado por el usuario solfird y orientado a la traducción entre las 24 lenguas oficiales de la Unión Europea. El modelo base se construye sobre Olala-v1.0-mini-7A1B-base de OVH, una arquitectura híbrida que combina capas Mamba-3 con capas de atención y un diseño de mezcla de expertos (MoE) de 256 expertos con 6 activos. El resultado es un modelo de aproximadamente 6.775 millones de parámetros totales con un rendimiento de inferencia eficiente.

La relevancia de esta ficha radica en que el repositorio proporciona pesos ya cuantizados en GGUF listos para su uso con llama.cpp, incluyendo una cuantización q8_0-safe2 específicamente adaptada a las peculiaridades numéricas de la arquitectura Mamba de OVH. El autor advierte que esta versión solo ha pasado pruebas de humo (smoke test) y que no se han ejecutado evaluaciones de calidad, por lo que debe tratarse como un artefacto de despliegue más que como un modelo validado para producción.

La licencia Apache-2.0 y el soporte de 24 idiomas europeos lo sitúan como una opción interesante para pipelines de traducción multilingüe en contextos institucionales o europeos, aunque la ausencia de benchmarks publicados limita seriamente cualquier afirmación sobre su calidad real de traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 + atención (29 capas Mamba-3, 7 capas de atención), MoE con 256 expertos y 6 activos |
| Parametros totales | 6.775.272.608 (aprox. 6,8 mil millones) |
| Parametros activos | 6 expertos activos de 256 (MoE); no se especifica el número exacto de parámetros activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y q8_0-safe2 (Q8_0 por defecto, con attn_output en BF16, ffn_down_exps en Q6_K, ffn_down_shexp en BF16, ffn_latent_up en BF16 y ffn_up_exps en Q8_0) |
| Idiomas soportados | 24 lenguas oficiales de la UE: en, bg, cs, da, de, el, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16 y q8_0-safe2) |

## Arquitectura y entrenamiento

El modelo se basa en Olala-v1.0-mini-7A1B-base de OVH, una arquitectura híbrida que intercala 29 capas Mamba-3 (modelo de espacio de estados) con 7 capas de atención tradicional. La componente MoE cuenta con 256 expertos de los que se activan 6 por token, lo que permite un total de 6,8 mil millones de parámetros con un coste computacional de inferencia menor que un modelo denso equivalente. Esta combinación busca eficiencia en secuencias largas y un buen comportamiento en tareas de generación condicionada como la traducción.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado específico para traducción. La model card del repositorio cuantizado no detalla el proceso de entrenamiento del modelo base, y el autor indica explícitamente que esta versión solo ha sido sometida a pruebas de humo. La innovación técnica destacable es la regla de cuantización por tensor definida por OVH para esta arquitectura, que evita los NaN que produce una cuantización Q8_0 convencional en este modelo.

## Capacidades

- Traducción entre las 24 lenguas oficiales de la Unión Europea, en las 552 direcciones posibles (24 × 23).
- Generación de texto conversacional con plantilla de chat compatible con llama.cpp y el parser Olala de OVH.
- Soporte de etiquetas think para modo de razonamiento, desactivable mediante `reasoning_effort: disabled`.
- Compatibilidad con tool calling a través de la plantilla de chat del modelo base (el fork de llama.cpp de OVH selecciona el parser Olala cuando la plantilla contiene el marcador correspondiente).
- Capacidades multilingües limitadas a las 24 lenguas europeas listadas; no se documentan otros idiomas.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Traducción institucional de documentos de la UE: el modelo cubre las 24 lenguas oficiales y puede traducir normativa, informes y comunicados entre cualquier par de idiomas, lo que lo hace adecuado para flujos de trabajo de instituciones europeas.
- Localización de productos multilingües: un equipo de producto puede integrar el modelo en un pipeline de localización para generar versiones en los 24 idiomas a partir de un texto fuente, usando la cuantización q8_0-safe2 para reducir requisitos de memoria.
- Traducción de correspondencia ciudadana: administraciones públicas que atienden a ciudadanos en distintas lenguas pueden desplegar el modelo en local con llama.cpp para traducir consultas y respuestas sin enviar datos a servicios externos.
- Subtitulado y transcripción multilingüe: combinado con un sistema de reconocimiento de voz, el modelo puede traducir transcripciones entre lenguas europeas para generar subtítulos en varios idiomas.
- Atención al cliente en mercados europeos: un chatbot puede usar el modelo para responder en el idioma del cliente y traducir internamente las consultas a un idioma común para su procesamiento.
- Investigación en traducción automática: el modelo sirve como base para experimentos de evaluación de traducción de bajo recurso entre lenguas europeas menos representadas (ga, mt, et, sl), aunque sin benchmarks publicados la comparación requerirá evaluación propia.
- Procesamiento de documentación legal y regulatoria: la ventana de contexto (no especificada) y el soporte de 24 idiomas permiten traducir fragmentos de legislación manteniendo terminología consistente cuando se acompaña de glosarios en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que esta versión solo ha pasado pruebas de humo (smoke test) y que no se ejecutaron evaluaciones de calidad. Las únicas métricas disponibles son de velocidad de generación:

| Archivo | Tokens por segundo (1 petición, RTX PRO 4500 Blackwell 32 GB) |
|---|---|
| BF16 | 170,1 |
| q8_0-safe2 | 149,9 |

El smoke test consistió en 92 peticiones (2 por dirección de inglés a las 23 lenguas restantes) desde FLORES+ dev y legislación europea reciente, con respuestas correctas en el idioma destino y sin texto de canal espurio.

## Requisitos de hardware

- VRAM estimada: el archivo BF16 ocupa 13,59 GB y el q8_0-safe2 ocupa 6,88 GB; se recomienda al menos 16 GB de VRAM para BF16 y 8-10 GB para q8_0-safe2, dejando margen para el contexto y el estado de Mamba.
- GPU recomendadas: el autor verificó el funcionamiento en una NVIDIA RTX PRO 4500 Blackwell de 32 GB; por tamaño, cabría en RTX 4090 (24 GB), RTX 4080 (16 GB) para q8_0-safe2, y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, la cuantización q8_0-safe2 (6,88 GB) entra en GPUs consumer de 8 GB o más, aunque el contexto y el estado de Mamba consumen memoria adicional.
- Opciones de despliegue: requiere el fork de llama.cpp de OVH (commit `55c22dca0c987f247c21b427c3b3a09e1a28187f`), ya que la arquitectura Mamba-3 y el parser Olala no están en llama.cpp upstream. No se documenta soporte en vLLM, TGI ni Ollama para estos archivos GGUF.
- Latencia y throughput: 170,1 tok/s en BF16 y 149,9 tok/s en q8_0-safe2 para una petición única en RTX PRO 4500 Blackwell; no se proporcionan datos de throughput con lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Solfird-Translate-EU-7A1B-GGUF | 6,8 mil millones (MoE, 6 activos) | no disponible | 24 lenguas UE | Apache-2.0 | GGUF |
| Olala-v1.0-mini-7A1B-base (OVH) | 6,8 mil millones (MoE) | no disponible | no especificado | no disponible en esta ficha | safetensors |
| NLLB-200 (Meta) | 600 M a 54 mil millones | 512 tokens | 200 idiomas | CC-BY-NC (no comercial) | safetensors |
| M2M-100 (Meta) | 418 M a 12 mil millones | 1024 tokens | 100 idiomas | MIT | safetensors |

La comparación con NLLB-200 y M2M-100 es orientativa: son modelos dedicados a traducción con más cobertura de idiomas pero licencias distintas (NLLB-200 no permite uso comercial). No se dispone de datos de rendimiento del modelo Solfird que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El autor advierte que esta versión solo ha pasado pruebas de humo y que no se han ejecutado evaluaciones de calidad; no debe asumirse una calidad de traducción determinada.
- No se han publicado benchmarks de traducción (BLEU, COMET, chrF) ni comparaciones con otros sistemas.
- La cuantización Q8_0 convencional produce NaN en esta arquitectura; solo debe usarse la variante q8_0-safe2 proporcionada.
- Los pesos BF16 son necesarios porque las activaciones de las capas Mamba 1, 7 y 23 alcanzan valores de hasta aproximadamente 1e16, fuera del rango de F16.
- La longitud de contexto no está documentada, lo que dificulta planificar el despliegue para documentos largos.
- El modelo solo cubre las 24 lenguas oficiales de la UE; no se documenta soporte para otras lenguas ni para variantes dialectales.
- Requiere un fork específico de llama.cpp (OVHai-LLM/llama.cpp) y no funciona con llama.cpp upstream, lo que limita la portabilidad y el soporte de la comunidad.
- No se documentan sesgos conocidos, pero al ser un modelo derivado de un base sin evaluación publicada, el riesgo de alucinación y de traducciones incorrectas en dominios especializados no puede descartarse.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Olala de OVH y los archivos LICENSE y NOTICE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/solfird/Solfird-Translate-EU-7A1B-GGUF
- Modelo base: https://huggingface.co/solfird/Solfird-Translate-EU-7A1B
- Modelo original de OVH: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B-base
- Fork de llama.cpp de OVH: https://github.com/OVHai-LLM/llama.cpp
- Commit del fork: `55c22dca0c987f247c21b427c3b3a09e1a28187f`
