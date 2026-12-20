# RedHatAI/granite-4.2-3b

## Resumen

Granite-4.2-3B es un modelo de lenguaje de 3B parámetros desarrollado por el equipo Granite de IBM, publicado bajo licencia Apache 2.0. Se trata de un transformer denso decoder-only (arquitectura GraniteForCausalLM) afinado a partir de Granite-4.1-3B-Base, con capacidad nativa de razonamiento mediante cadena de pensamiento (etiquetas think) y modos de pensamiento configurables (completo, sin pensamiento y de bajo esfuerzo).

El modelo está orientado a tareas de razonamiento, generación de código, tool calling y flujos agénticos multilingües. Su principal atractivo es la combinación de un tamaño compacto (3,66 mil millones de parámetros según metadatos del Hub) con una ventana de contexto nativa de 128K tokens, extensible a 512K, lo que permite desplegarlo en hardware modesto sin renunciar a contextos largos.

La relevancia actual radica en que ofrece razonamiento nativo y soporte de agentes en un formato pequeño y con licencia permisiva, lo que facilita su integración en producción empresarial y en entornos de investigación con recursos limitados. Soporta 12 idiomas declarados, entre ellos el español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (GraniteForCausalLM), GQA, RoPE (θ = 10.000.000), SwiGLU, RMSNorm |
| Parametros totales | 3.659.737.600 (aproximadamente 3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K nativo, extensible a 512K |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Granite-4.2-3B emplea una arquitectura transformer densa de solo decodificador con 40 capas, tamaño de embedding de 2560, 40 cabezas de atención y 8 cabezas KV (Grouped Query Attention), tamaño de cabeza de 64, MLP con activación SwiGLU y tamaño oculto de 8192, normalización RMSNorm con ε = 1e-5 y embeddings de entrada y salida separados (no atados). La precisión de los pesos publicados es bfloat16.

El modelo es un fine-tune de Granite-4.1-3B-Base e incorpora razonamiento nativo mediante cadena de pensamiento con etiquetas think, además de modos de pensamiento flexibles (completo, sin pensamiento y de bajo esfuerzo) seleccionables por consulta. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento paso a paso con cadena de pensamiento nativa (etiquetas think).
- Modos de pensamiento configurables: completo (por defecto), sin pensamiento y de bajo esfuerzo, para equilibrar profundidad y latencia.
- Generación de código y resolución de problemas matemáticos y lógicos de varios pasos.
- Tool calling y function calling aumentados con razonamiento: el modelo razona qué herramienta invocar y por qué.
- Soporte de flujos agénticos y razonamiento multi-paso.
- Capacidad multilingüe en 12 idiomas declarados (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino).
- Conversación multi-turno con ventana de contexto larga (128K nativo, hasta 512K).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128K tokens de ventana nativa, manteniendo el historial completo del cliente sin truncar información relevante.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas de análisis estático mediante function calling.
- Agentes autónomos de múltiples pasos: su razonamiento aumentado en tool calling permite orquestar secuencias de llamadas a APIs donde el modelo decide qué herramienta usar y en qué orden.
- Asistentes de razonamiento matemático y lógico: el modo de pensamiento completo mejora el rendimiento en problemas de varios pasos, útil en plataformas educativas o de análisis financiero.
- Procesamiento de documentos largos: con la extensión a 512K tokens puede resumir, extraer información o responder preguntas sobre contratos, informes o expedientes extensos en una sola pasada.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B en bfloat16, es adecuado para inferencia en una sola GPU de gama media o incluso en hardware de borde, manteniendo capacidades de razonamiento.
- Aplicaciones multilingües en Europa: con soporte declarado para español, francés, alemán, italiano, neerlandés, checo y portugués, encaja en productos que atienden a varios mercados con un único modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7,3 GB solo para pesos (3,66 mil millones de parámetros × 2 bytes), más memoria para la caché KV y activaciones.
- VRAM estimada con cuantización de 8 bits: aproximadamente 3,7 GB para pesos; con cuantización de 4 bits, aproximadamente 1,8-2 GB para pesos (estimaciones orientativas, no confirmadas en la información proporcionada).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en GPUs de consumo como RTX 3090 o RTX 4090 en bfloat16, y en GPUs profesionales como A100 o H100 para despliegues con contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-10 GB de VRAM en bfloat16 (estimación orientativa) y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: la model card indica transformers y compatibilidad con endpoints; no se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio modelo pertenece a la familia Granite 4.2, que incluye variantes densas de 8B y 30B con la misma arquitectura base (40 capas en 3B y 8B, 64 capas en 30B; embedding de 2560 en 3B frente a 4096 en 8B y 30B). No se conocen en la información disponible modelos comparables de otros fabricantes con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web, puede reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no se cuantifica en la model card; el modo de razonamiento puede reducir errores en tareas estructuradas, pero no los elimina.
- Limitaciones de contexto o idioma: los 12 idiomas declarados son los probados; otros idiomas pueden funcionar pero no han sido evaluados completamente. La extensión a 512K se presenta como extensión de contexto largo, no como capacidad nativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial y académico sin restricciones adicionales conocidas.
- Caveats para producción: no se publican benchmarks ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO), lo que dificulta evaluar su rendimiento frente a alternativas. El número de descargas (52) y likes (0) en el Hub es muy bajo en el momento de la consulta, lo que sugiere adopción temprana y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/granite-4.2-3b
- Colección Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
- Blog técnico: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio GitHub: https://github.com/ibm-granite/granite-4.2-language-models
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
