# TardedBigfoot/dolphin-2_6-phi-2-GGUF

## Resumen

Dolphin 2.6 Phi 2 es un ajuste fino (fine-tuning) sin censura del modelo Phi-2 de Microsoft, desarrollado por Cognitive Computations (Eric Hartford). El modelo parte de los 2.779.683.840 parámetros (aproximadamente 2,8 mil millones) de Phi-2 y se entrena sobre una mezcla de datasets conversacionales y de instrucciones de alta calidad, incluyendo Dolphin, Airoboros 2.2.1, Dolphin Coder, OpenHermes, Magicoder y Capybara. El objetivo es ofrecer un asistente conversacional alineado, con buen rendimiento en código y matemáticas, pero sin las restricciones de rechazo típicas de los modelos comerciales.

Esta ficha corresponde a la cuantización GGUF publicada por el usuario TardedBigfoot, que convierte los pesos originales en formato GGUF para su uso con llama.cpp y otros motores de inferencia local en CPU y GPU. El repositorio ocupa 21,7 GB e incluye múltiples niveles de cuantización. El modelo está pensado para despliegue local en hardware de consumo, dado su reducido tamaño, y solo soporta inglés según la model card.

La relevancia de esta variante radica en que permite ejecutar un modelo conversacional afinado sobre Phi-2 en equipos modestos, con licencia de investigación de Microsoft que condiciona el uso comercial. Al ser una cuantización de un modelo de 2023, no incorpora innovaciones recientes como atención lineal o decodificación especulativa, pero sigue siendo útil para prototipado y experimentación local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (phi-msft, familia Phi-2) |
| Parametros totales | 2.779.683.840 (~2,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Phi-2 base soporta 2048 tokens) |
| Tipos de cuantizacion | GGUF en 2, 3, 4, 5, 6 y 8 bits (Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0, entre otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | microsoft-research-license |
| Formato de pesos | GGUF (GGUFv2) |

## Arquitectura y entrenamiento

El modelo base Phi-2 es un transformer decoder-only de aproximadamente 2,8 mil millones de parámetros desarrollado por Microsoft Research. Emplea atención multi-cabeza estándar y una arquitectura densa (no MoE). La model card no detalla el número exacto de tokens de entrenamiento del ajuste fino ni la composición porcentual de cada dataset, pero sí enumera las fuentes utilizadas: ehartford/dolphin, jondurbin/airoboros-2.2.1, ehartford/dolphin-coder, teknium/openhermes, ise-uiuc/Magicoder-OSS-Instruct-75K, ise-uiuc/Magicoder-Evol-Instruct-110K y LDJnr/Capybara. Esta mezcla combina instrucciones generales, conversación, código y razonamiento.

No se especifica en la información disponible si el ajuste empleó RLHF, DPO u otra técnica de alineación, ni el número total de tokens vistos durante el fine-tuning. El proceso de cuantización a GGUF fue realizado con hardware de Massed Compute y sigue el esquema estándar de llama.cpp. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento general y respuesta a instrucciones.
- Generación y explicación de código, reforzada por los datasets Magicoder y Dolphin Coder.
- Resolución de problemas matemáticos de nivel básico e intermedio.
- Respuestas sin rechazo (uncensored) ante peticiones que otros modelos alineados bloquearían, dentro de los límites legales.
- Soporte del formato de prompt ChatML con etiquetas im_start e im_end.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües limitadas al inglés según la model card.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener diálogos multi-turno en inglés sobre un equipo de sobremesa, usando cuantizaciones Q4_K o Q5_K que caben en 4-6 GB de VRAM o RAM, adecuado para prototipos de chatbot sin conexión.
- Generación de código en entornos de desarrollo: gracias al entrenamiento con Magicoder y Dolphin Coder, puede autocompletar funciones, explicar fragmentos y sugerir refactorizaciones en inglés, integrándose en editores mediante llama.cpp o llama-cpp-python.
- Tutoría de programación: sirve para explicar conceptos de Python, JavaScript o C a estudiantes, con la ventaja de ejecutarse en local y sin coste por token.
- Experimentación en investigación sobre alineación: al ser un modelo sin censura, permite estudiar comportamientos de modelos afinados con datasets abiertos y comparar con variantes alineadas.
- Procesamiento por lotes de texto en CPU: con cuantizaciones Q2_K o Q3_K puede ejecutarse en servidores sin GPU para tareas de resumen, reescritura o clasificación simple en inglés.
- Base para fine-tuning adicional: al estar disponible en GGUF y en el modelo original en PyTorch, puede servir como punto de partida para ajustes específicos de dominio con LoRA, aunque la licencia de investigación limita el uso comercial.
- Demostraciones educativas de LLM: su tamaño reducido permite desplegarlo en aulas o talleres con hardware modesto para ilustrar el funcionamiento de un transformer conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en Q2_K, 2-2,5 GB en Q3_K, 2,5-3,5 GB en Q4_K, 3,5-4,5 GB en Q5_K, 4,5-5,5 GB en Q6_K y 6-7 GB en Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4 o superiores; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para Q8_0 se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650 (4 GB) con Q4_K, RTX 3060 (12 GB) con Q8_0, o incluso en iGPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (CLI y servidor), text-generation-webui, KoboldCpp, GPT4All, LM Studio, LoLLMS Web UI, Faraday.dev, llama-cpp-python y candle. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada. En la práctica, un modelo de 2,8 B en Q4_K suele generar decenas de tokens por segundo en GPU de consumo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dolphin 2.6 Phi 2 (esta ficha) | ~2,8 B | no disponible (base 2048) | microsoft-research-license | GGUF | Ajuste sin censura de Phi-2, solo inglés |
| Phi-2 (Microsoft) | ~2,8 B | 2048 | microsoft-research-license | safetensors | Modelo base, no conversacional |
| TinyLlama 1.1B Chat | ~1,1 B | 2048 | Apache 2.0 | GGUF, safetensors | Menor tamaño, licencia permisiva, multilingüe parcial |
| StableLM 2 1.6B | ~1,6 B | 4096 | Stability AI Community | GGUF, safetensors | Contexto mayor, licencia con restricciones comerciales |

La comparativa se basa en datos públicos de los modelos citados; no se dispone de resultados de benchmarks de esta cuantización concreta para comparar rendimiento numérico.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre datasets abiertos en inglés, puede reproducir sesgos de género, raza o ideología presentes en Dolphin, OpenHermes y Airoboros.
- Riesgo de alucinación: como todo modelo de 2,8 B, tiende a inventar hechos, citas y APIs, especialmente en dominios especializados.
- Limitaciones de contexto: la información disponible no confirma la longitud de contexto; el modelo base Phi-2 soporta 2048 tokens, lo que limita conversaciones largas y documentos extensos.
- Limitaciones de idioma: solo inglés según la model card; el rendimiento en castellano u otros idiomas será deficiente.
- Restricciones de licencia: la microsoft-research-license permite uso de investigación y no comercial; el uso comercial requiere revisar los términos y posiblemente obtener licencia de Microsoft.
- El modelo es "uncensored": puede generar contenido ofensivo, ilegal o peligroso si se le solicita; no es apto para producción sin filtros adicionales.
- Al ser una cuantización de un tercero (TardedBigfoot), no hay garantía de que los pesos coincidan exactamente con el modelo original; conviene verificar el hash si la reproducibilidad es crítica.
- No se documenta soporte de tool calling, agentes ni funciones avanzadas, lo que limita su uso en pipelines automatizados complejos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/TardedBigfoot/dolphin-2_6-phi-2-GGUF
- Modelo original Dolphin 2.6 Phi 2: https://huggingface.co/cognitivecomputations/dolphin-2_6-phi-2
- Cuantización GGUF de TheBloke (referencia): https://huggingface.co/TheBloke/dolphin-2_6-phi-2-GGUF
- Cuantización GPTQ de TheBloke: https://huggingface.co/TheBloke/dolphin-2_6-phi-2-GPTQ
- Creador Cognitive Computations: https://huggingface.co/cognitivecomputations
- llama.cpp: https://github.com/ggerganov/llama.cpp
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- KoboldCpp: https://github.com/LostRuins/koboldcpp
- GPT4All: https://gpt4all.io/index.html
- LM Studio: https://lmstudio.ai/
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- candle: https://github.com/huggingface/candle
