# phelix2027/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal de tipo denso (transformer) de 8.200 millones de parámetros, desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde a la réplica `phelix2027/Qwen3-8B`, un repositorio de terceros que redistribuye los pesos del modelo base oficial `Qwen/Qwen3-8B-Base` bajo licencia Apache 2.0. El modelo está pensado para generación de texto, razonamiento, código, matemáticas y conversación multi-turno, con soporte nativo de agentes y tool calling.

Su principal innovación es la capacidad de alternar entre un modo de razonamiento (thinking) y un modo directo (non-thinking) dentro del mismo modelo, controlable mediante el parámetro `enable_thinking` de la plantilla de chat. La ventana de contexto nativa es de 32.768 tokens, ampliable a 131.072 mediante YaRN. Con 36 capas, atención GQA (32 cabezas de consulta y 8 de clave/valor) y soporte declarado de más de 100 idiomas, es una opción relevante para despliegues en producción que requieren equilibrio entre tamaño, capacidades de razonamiento y coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 8.200 millones (8.190.735.360 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (soporte comunitario via GGUF, AWQ, GPTQ en el ecosistema Qwen3) |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

Qwen3-8B es un transformer causal denso con 36 capas, 8.200 millones de parámetros totales (6.950 millones sin contar embeddings) y atención con Grouped Query Attention (32 cabezas Q, 8 cabezas KV). Se entrenó en dos fases: preentrenamiento y postentrenamiento, partiendo del checkpoint `Qwen/Qwen3-8B-Base`. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

La innovación técnica más destacable es el cambio dinámico entre modo thinking y non-thinking dentro de un único modelo. En modo thinking, el modelo genera contenido de razonamiento envuelto en etiquetas think antes de la respuesta final; en modo non-thinking responde directamente. La model card recomienda para el modo thinking usar `Temperature=0.6`, `TopP=0.95`, `TopK=20` y `MinP=0`, y advierte explícitamente de no usar decodificación greedy por riesgo de degradación y repeticiones infinitas. El modelo declara mejoras en razonamiento matemático y de código frente a QwQ (en modo thinking) y Qwen2.5 instruct (en modo non-thinking).

## Capacidades

- Generación de texto en modo conversacional y de instrucciones.
- Razonamiento complejo con modo thinking activable por petición.
- Generación y comprensión de código.
- Razonamiento matemático y lógico.
- Tool calling / function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente y razonamiento multi-paso para tareas con herramientas externas.
- Soporte multilingüe con más de 100 idiomas y dialectos, incluyendo instrucciones y traducción.
- Alineación con preferencias humanas orientada a escritura creativa, role-playing y diálogos multi-turno.
- Compatibilidad con endpoints OpenAI a través de SGLang (`--reasoning-parser qwen3`) y vLLM (`--enable-reasoning --reasoning-parser deepseek_r1`).
- Integración con transformers (>= 4.51.0), Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo, suficiente para mantener el historial completo de una sesión de soporte sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar tests, revisar diffs o sugerir parches, alternando modo thinking para tareas complejas y modo directo para autocompletado.
- Agentes autónomos con herramientas externas: la model card destaca su rendimiento en tareas de agente; puede orquestar llamadas a APIs, búsqueda web y ejecución de código en flujos multi-paso.
- Asistentes de razonamiento matemático: en modo thinking el modelo descompone problemas paso a paso, útil para plataformas educativas o validación de cálculos.
- Traducción y procesamiento multilingüe: con más de 100 idiomas declarados, es adecuado para sistemas de traducción automática o atención al cliente en múltiples mercados.
- Generación de documentación técnica: con contexto largo (hasta 131.072 tokens con YaRN) puede resumir repositorios completos o contratos extensos y producir documentación estructurada.
- Role-playing y escritura creativa: la alineación con preferencias humanas está orientada a estos escenarios, útil en videojuegos narrativos o generación de contenido.
- Análisis de documentos largos: la extensión a 131.072 tokens con YaRN permite procesar informes o libros completos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog y la documentación oficial de Qwen3 para las evaluaciones, pero no incluye tablas numéricas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16-17 GB para los pesos (8.200 millones de parámetros) más memoria para KV cache y activaciones; en la práctica, 20-24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para producción en fp16 con contexto largo; una RTX 4090 (24 GB) es suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 y en tarjetas de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM (>= 0.8.5), SGLang (>= 0.4.6.post1), transformers (>= 4.51.0), Ollama, LMStudio, llama.cpp, MLX-LM y KTransformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-8B (este) | 8,2B denso | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, vLLM, SGLang, Ollama |
| Llama 3.1 8B | 8B denso | 128.000 | Llama 3.1 Community | Hugging Face y amplio ecosistema |
| Mistral 7B Instruct | 7,3B denso | 32.768 | Apache 2.0 | Hugging Face y amplio ecosistema |
| Qwen2.5-7B Instruct | 7,6B denso | 131.072 | Apache 2.0 | Hugging Face, vLLM, Ollama |

Qwen3-8B se posiciona frente a Llama 3.1 8B y Mistral 7B por su modo thinking integrado y su soporte de tool calling más avanzado; frente a Qwen2.5-7B destaca el cambio dinámico de modo de razonamiento y la mejora declarada en agentes. Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; como cualquier modelo entrenado con datos web, puede reproducir sesgos de género, etnia o idioma.
- Riesgo de alucinación: presente como en todos los modelos de lenguaje; el modo thinking no elimina el riesgo, solo lo hace más verificable al exponer el razonamiento.
- Limitaciones de contexto o idioma: la ventana nativa es de 32.768 tokens; para superar esa cifra es necesario activar YaRN, lo que puede degradar la calidad en contextos muy largos. El soporte de más de 100 idiomas es declarativo y no se detalla el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, este repositorio es una réplica de terceros (`phelix2027`) sin descargas ni validación, por lo que en producción se recomienda usar el repositorio oficial `Qwen/Qwen3-8B`.
- Caveats para producción: en modo thinking no usar decodificación greedy (la model card advierte de degradación y repeticiones infinitas); usar los parámetros de muestreo recomendados. Requiere transformers >= 4.51.0 o aparecerá el error `KeyError: 'qwen3'`. El repositorio de terceros tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/phelix2027/Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo oficial: https://huggingface.co/Qwen/Qwen3-8B
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Licencia: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
