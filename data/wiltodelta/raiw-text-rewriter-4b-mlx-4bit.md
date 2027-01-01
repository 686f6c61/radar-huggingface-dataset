# wiltodelta/raiw-text-rewriter-4b-mlx-4bit

## Resumen

raiw-text-rewriter-4b-mlx-4bit es una cuantizacion MLX de 4 bits del modelo wiltodelta/raiw-text-rewriter-4b, un reescritor de texto orientado a "humanizar" borradores generados por IA. Lo desarrolla Victor Kuznetsov (wiltodelta) y parte de una adaptacion de google/gemma-4-E4B-it bajo licencia Apache-2.0. El checkpoint indicado en la model card es gemma4-e4b-v11-2-dpo, lo que sugiere un ajuste fino con DPO sobre la familia Gemma 4.

El modelo resuelve un problema concreto: reescribir texto manteniendo fielmente los hechos, cifras y relaciones (fechas, porcentajes, sujetos) mientras reduce las marcas estilisticas tipicas de texto generado por IA, etiquetadas por el autor como "ai watermarks". La cuantizacion de 4 bits con grupo de 64 ocupa 3,94 GiB en disco, lo que permite ejecutarlo en Macs con 8 GB de memoria unificada mediante Apple Silicon y la libreria MLX.

Es relevante ahora porque combina tres cosas poco frecuentes en un mismo paquete: cuantizacion nativa para Apple Silicon, soporte multilingue en nueve idiomas (en, ru, de, fr, es, pt, zh, ja, ko) y un ecosistema de herramientas asociado (CLI, GGUF para Ollama/llama.cpp, leaderboard y demo). Su tamano compacto lo hace apto para edicion de texto local sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4 E4B; detalles completos no disponibles) |
| Parametros totales | 4B segun la nomenclatura del ID; recuento sin verificar y no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits MLX (q_bits=4, q_group_size=64); versiones bf16 y GGUF disponibles en otros repos del autor |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX); GGUF en repos separados |

## Arquitectura y entrenamiento

La model card indica que se trata de una cuantizacion de 4 bits con grupo de 64 de wiltodelta/raiw-text-rewriter-4b, a su vez derivado de google/gemma-4-E4B-it (Apache-2.0). El tag "gemma4" y el checkpoint gemma4-e4b-v11-2-dpo apuntan a una arquitectura transformer de la familia Gemma 4 con ajuste posterior mediante DPO (Direct Preference Optimization) sobre el modelo base instruido. El tamano de 3,94 GiB corresponde a los pesos cuantizados a 4 bits.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). El dataset asociado es wiltodelta/ai-text-humanizer-bench, que parece ser el banco de evaluacion del proyecto mas que el corpus de entrenamiento, aunque esto no se confirma explicitamente.

## Capacidades

- Generacion y reescritura de texto en modo conversacional (pipeline text-generation).
- Reescritura preservando hechos: la model card insiste en mantener sujetos, fechas, cifras y relaciones entre ellos (por ejemplo, distinguir si una revision ya ocurrio o esta pendiente).
- Eliminacion de "marcas de agua" estilisticas de texto IA segun la terminologia del autor (tags humanizer, ai-text-humanizer, remove-ai-watermarks).
- Soporte multilingue en nueve idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Integracion con la CLI remove-ai-watermarks mediante el backend MLX.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento o "thinking mode": no disponible.
- Capacidades de vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Edicion local de borradores en Mac: con 3,94 GiB de pesos, un Mac de 8 GB puede reescribir documentos markdown a traves de remove-ai-watermarks text con el backend MLX, sin conexion a la nube ni GPU dedicada.
- Normalizacion de textos corporativos generados por IA: reescribir comunicaciones internas o informes para reducir el tono formulaico manteniendo cifras y fechas, que es exactamente el caso que la model card expone (revision de 40 solicitudes y el 25% pendiente).
- Redaccion multilingue: al cubrir en, ru, de, fr, es, pt, zh, ja y ko, permite adaptar un mismo texto a varios mercados sin cambiar de modelo.
- Preprocesado en pipelines editoriales: integrar el modelo como paso de post-procesado antes de publicar contenido generado, verificando que no se alteren nombres propios ni datos numericos.
- Prototipado de agentes conversacionales en local: al ser un modelo de 4 bits para Apple Silicon, sirve para probar flujos conversacionales en desarrollo sin coste de API.
- Evaluacion comparativa de humanizadores: el propio proyecto publica un leaderboard (wiltodelta/ai-text-humanizer-leaderboard) y un benchmark (ai-text-humanizer-bench) donde este modelo puede usarse como referencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card menciona el dataset wiltodelta/ai-text-humanizer-bench y un leaderboard interactivo, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K ni metricas propias del proyecto) en el texto disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos cuantizados a 4 bits ocupan 3,94 GiB; con overhead de ejecucion cabe en un Mac de 8 GB de memoria unificada, segun indica la model card.
- GPU recomendadas: no se especifican modelos concretos. El modelo esta pensado para Apple Silicon; las versiones GGUF del autor permiten ejecucion en CPU/GPU con llama.cpp y Ollama.
- Cabe en hardware consumer: si, en Mac con Apple Silicon de 8 GB o mas; para GPU NVIDIA/AMD consumer habria que recurrir a los repositorios GGUF o bf16.
- Opciones de despliegue: libreria MLX (via Python 3.11-3.14 y la CLI remove-ai-watermarks[text-mlx]); GGUF para Ollama (ollama.com/wiltodelta/ai-text-humanizer:4b) y llama.cpp. Soporte de vLLM o TGI: no disponible.
- Latencia y throughput: no disponibles.
- Entorno: macOS sobre Apple silicon, Python 3.11-3.14.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raiw-text-rewriter-4b-mlx-4bit | 4B (recuento sin verificar), 4 bits | No disponible | Reescritura/humanizacion, 9 idiomas | Apache-2.0 | HF, MLX, GGUF, Ollama |
| wiltodelta/raiw-text-rewriter-12b-mlx-4bit | 12B, 4 bits (6,27 GiB) | No disponible | Version flagship del mismo proyecto | Apache-2.0 (segun proyecto) | HF, MLX |
| wiltodelta/raiw-text-rewriter-4b | 4B, bf16 | No disponible | Pesos completos y benchmarks del mismo modelo | Apache-2.0 | HF |
| google/gemma-4-E4B-it | Familia Gemma 4 E4B | No disponible | Modelo base instruido | Apache-2.0 | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la model card solo indica que se elija el 4B cuando la memoria sea escasa y el 12B como version flagship.

## Limitaciones y advertencias

- Riesgo de alteracion de significado: la propia model card advierte de que reescribir puede cambiar el sentido aunque coincidan todos los numeros (por ejemplo, convertir "necesita otra revision" en "ya se reviso"). "Either model can make mistakes".
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: existe, como en cualquier modelo generativo; el autor recomienda revisar que se preserven hechos y cifras.
- Restriccion de plataforma: esta cuantizacion MLX requiere macOS sobre Apple silicon; no funciona directamente en Linux ni en GPU NVIDIA.
- Contexto e idioma: longitud de contexto no especificada; aunque se listan nueve idiomas, no hay datos de calidad por idioma.
- Licencia: Apache-2.0, permisiva para uso comercial; cualquier restriccion adicional del modelo base Gemma 4 no se detalla mas alla de indicar Apache-2.0.
- Parámetros sin verificar: el recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano real de los pesos del modelo bf16 a partir del ID.
- Uso etico: el proposito declarado de "eliminar marcas de agua de IA" puede entrar en conflicto con politicas de transparencia en algunos contextos; conviene evaluar el uso en produccion y la normativa aplicable.
- Ecosistema joven: el modelo tiene 176 descargas y 1 like en el momento de la consulta, con lo que el soporte comunitario es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Modelo base bf16: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer:4b
- Flagship 12B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Leaderboard: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- GitHub (proyecto): https://github.com/wiltodelta/ai-text-humanizer
- GitHub (CLI): https://github.com/wiltodelta/remove-ai-watermarks
- Pagina del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Herramientas alojadas: https://raiw.cc
- Sitio del autor: https://wiltodelta.com/
