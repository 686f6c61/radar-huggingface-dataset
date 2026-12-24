# shreyanth/qwen3-8b-abliterated

## Resumen

Qwen3-8B-abliterated es una variante "abliterated" del modelo Qwen3-8B desarrollada por el usuario shreyanth, publicada en Hugging Face. Se trata de un modelo de lenguaje causal denso de 8,2 mil millones de parametros (6,95B sin embeddings) construido sobre la arquitectura Qwen3, con 36 capas y atencion GQA (32 cabezas de consulta y 8 de clave/valor). El proceso de "abliteration" elimina o suprime direcciones de activacion asociadas al rechazo, de modo que el modelo responde a solicitudes que el modelo original tenderia a declinar.

El modelo base, Qwen3-8B, destaca por su soporte nativo de cambio entre modo de razonamiento y modo directo dentro de un mismo modelo, una ventana de contexto de 32.768 tokens ampliable a 131.072 mediante YaRN, y capacidades mejoradas de agentes, tool calling y multilingue (mas de 100 idiomas segun la model card original). Al ser una modificacion comunitaria de un modelo Apache 2.0, su relevancia radica en el interes por variantes sin rechazo para investigacion sobre alineacion y seguridad, aunque con caveats importantes sobre uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 8,19B (8.190.735.360 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | No disponible (no se especifican en la informacion proporcionada) |
| Idiomas soportados | Mas de 100 idiomas y dialectos segun la model card del modelo base; no detallado para la variante abliterated |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 para la variante densa de 8B: transformer causal con 36 capas, atencion con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor) y 8,2B de parametros totales (6,95B sin contar embeddings). El modelo original Qwen3-8B fue entrenado en dos fases (pretraining y post-training) con datos de amplia cobertura multilingue segun indica la model card, aunque no se detallan el numero de tokens ni la composicion exacta del dataset en la informacion disponible.

Sobre el modelo base Qwen3-8B-Base, el autor shreyanth aplico una tecnica de "abliteration", que consiste en identificar y suprimir direcciones en el espacio de activaciones responsables del comportamiento de rechazo, modulando los pesos correspondientes. No se proporcionan detalles sobre el procedimiento exacto, hiperparametros ni datos adicionales de entrenamiento. La model card disponible es la del modelo base Qwen3, no una descripcion tecnica de la modificacion abliterated.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento en modo think (etiquetas think) o modo directo, conmutables mediante el parametro `enable_thinking` del chat template; la variante abliterated hereda esta estructura.
- Generacion de codigo, matematicas y razonamiento logico, con mejoras respecto a Qwen2.5 y QwQ segun la model card del base.
- Soporte de tool calling y function calling en ambos modos (think y no-think).
- Capacidades de agente y razonamiento multi-paso para integracion con herramientas externas.
- Multilingue: mas de 100 idiomas y dialectos con instrucciones y traduccion (heredado del base).
- Compatibilidad con endpoints OpenAI-compatibles via SGLang y vLLM.
- Comportamiento de rechazo reducido o eliminado respecto al modelo original, por la modificacion abliterated.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM cuando se suprimen las direcciones de rechazo, comparando respuestas frente a Qwen3-8B original en bancos de pruebas de seguridad.
- Red teaming y evaluacion de riesgos: uso controlado en entornos de prueba para generar casos adversarios y medir la robustez de filtros externos o tutors de contenido.
- Generacion de texto creativo sin restricciones excesivas en entornos de escritura profesional, con revision humana obligatoria.
- Asistente conversacional tecnico en local (descarga de 16,4 GB en safetensors) para desarrolladores que quieran probar el modelo en su propia infraestructura con transformers, vLLM o llama.cpp.
- Generacion de codigo en pipelines experimentales: la variante hereda tool calling y contextos de 32K, adecuados para tareas de sintesis de codigo y explicaciones largas.
- Analisis de documentos extensos: la ventana de 32.768 tokens (ampliable a 131.072 con YaRN) permite procesar contratos, informes o articulos largos en una sola pasada.
- Despliegue via SGLang o vLLM con reasoning parser para servir endpoints OpenAI-compatibles en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para la variante abliterated. La model card del modelo base Qwen3-8B cita mejoras en razonamiento, matematicas y codigo respecto a Qwen2.5 y QwQ, pero no se aportan cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- Modelo de ~8,2B parametros en safetensors (16,4 GB de repo): requiere aproximadamente 16-17 GB de VRAM en FP16/BF16 para inferencia completa.
- En cuantizacion de 8 bits se estiman ~9-10 GB de VRAM; en 4 bits, ~5-6 GB, siempre que se aplique cuantizacion (la informacion disponible no enumera formatos pre-cuantizados para esta variante).
- GPU recomendadas: A100 40GB, H100, L40S, RTX 4090 (24 GB) para FP16; RTX 3090/4080 o superiores para cuantizacion 4-8 bits.
- Cabe en GPU de consumo RTX 4090 en FP16 y en GPUs de 8-12 GB solo con cuantizacion.
- Despliegue: vLLM (>=0.8.5) y SGLang (>=0.4.6.post1) segun la model card; tambien Ollama, LMStudio, llama.cpp, MLX-LM y KTransformers para uso local.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| shreyanth/qwen3-8b-abliterated | 8,19B | 32.768 (131.072 con YaRN) | Apache 2.0 | Variante abliterated del Qwen3-8B; comportamiento de rechazo reducido |
| Qwen/Qwen3-8B (base original) | 8,2B | 32.768 (131.072 con YaRN) | Apache 2.0 | Modelo oficial, con alineacion y rechazo estandar |
| Qwen/Qwen3-8B-Base | 8,2B | 32.768 | Apache 2.0 | Modelo pre-entrenado sin post-training de chat |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 | Apache 2.0 | Generacion anterior; sin modo think nativo |

No se dispone de datos de rendimiento comparativo para la variante abliterated en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion del comportamiento de rechazo puede facilitar la generacion de contenido danino o inapropiado; se recomienda supervisar con filtros externos y usar solo en contextos de investigacion o con revision humana.
- Riesgo de alucinacion inherente a los LLM de 8B; validar siempre salidas factuales.
- No hay datos detallados de evaluacion de seguridad ni de rendimiento especificos para esta variante.
- La model card del repositorio corresponde al modelo base Qwen3, no describe la modificacion abliterated ni sus hiperparametros.
- Uso comercial permitido por licencia Apache 2.0, pero el autor no ofrece garantias sobre el comportamiento resultante tras la modificacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria.
- En modo think, la model card original advierte de no usar decodificacion greedy (recomienda Temperature=0.6, TopP=0.95, TopK=20, MinP=0) para evitar degradacion y repeticiones infinitas.

## Enlaces

- Hugging Face: https://huggingface.co/shreyanth/qwen3-8b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Licencia: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
