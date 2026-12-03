# netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit es una cuantizacion y fusion de pesos publicada por el usuario netprojects a partir del modelo base harness-hub/Inkling-2-Mini-codex-adapted, que a su vez es una adaptacion mediante LoRA del Inkling 2 Mini de Thinking Machines orientada a tareas de generacion de codigo (estilo Codex). El artefacto resultante integra los pesos del adaptador LoRA directamente en el checkpoint, de modo que no requiere cargar un adaptador separado, y los reempaqueta en el formato LayerFit de MLX con cuantizacion mixta de 4 bits.

La relevancia de esta ficha es practica: permite ejecutar un modelo multimodal de 26.388 millones de parametros en Apple Silicon mediante la libreria mlx-vlm, con un endpoint compatible con la API de OpenAI. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto, y conserva vision, tokenizer, chat template y los assets de borrador (draft) del modelo original.

Conviene subrayar que se trata de una publicacion de comunidad con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados. La model card describe las comprobaciones como "smoke checks", no como una evaluacion de calidad. El modelo base pertenece a Thinking Machines, pero esta ficha se limita a los datos disponibles en el repositorio consultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); variante interna inkling2_loop segun tags; detalles de capas no disponibles |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en formato LayerFit MLX; checkpoint de precision mixta con atencion afin de 8 bits y group size 64 en los objetivos del adaptador |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 17,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con pipeline image-text-to-text, etiquetado internamente como inkling2_loop y compatible con mlx-vlm. La publicacion no documenta el numero de capas, dimensiones ocultas, mecanismo de atencion ni la composicion del dataset de entrenamiento original. Lo que si se detalla es el proceso de esta build concreta: se fusionaron 96 pesos de atencion del LoRA de Codex en BF16 y se recuantizaron dentro del layout LayerFit existente, con atencion en 8 bits afinada y group size 64 para esos objetivos. El fichero autoquant-recipe.json describe la asignacion de precision heredada, no una calibracion nueva del adaptador.

El entrenamiento original del adaptador Codex (LoRA) no se describe en la informacion disponible: no se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La model card indica que los 96 objetivos LoRA pasaron una comprobacion independiente de fusion en BF16 y que la build supero un fixture de vision y una prueba de API local con una llamada a herramienta estructurada, argumentos exactos y un turno de seguimiento que usaba el resultado de la herramienta. Tambien advierte de que el cliente Codex y las puntuaciones del benchmark de agentes del modelo original no se volvieron a probar.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (pipeline conversational).
- Entrada de imagen y texto (image-text-to-text), con vision preservada del modelo original.
- Llamada a herramientas (tool calling) con argumentos estructurados, validada en la prueba de API local descrita en la model card.
- Uso del resultado de una herramienta en un turno posterior (seguimiento validado en la prueba).
- Orientacion a tareas de codigo por herencia del adaptador Codex del modelo base.
- Servidor compatible con la API de OpenAI mediante mlx_vlm.server (endpoint /v1).
- Decodificacion especulativa: los assets de borrador upstream se conservan, pero la model card recomienda arrancar sin decodificacion especulativa porque no se valido contra esta adaptacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo hereda el adaptador Codex y puede desplegarse con mlx_vlm.server en un Mac con chip Apple, sirviendo un endpoint compatible con OpenAI para autocompletar, explicar o refactorizar codigo sin enviar datos a la nube.
- Agente con tool calling en prototipos: la build supero una prueba de llamada a herramienta con argumentos exactos y seguimiento, por lo que sirve para validar flujos de agentes de un solo paso con funciones externas antes de escalar a un modelo mayor.
- Procesamiento de capturas y diagramas: al aceptar imagen y texto, puede extraer informacion de capturas de pantalla de errores, diagramas de arquitectura o interfaces para generar explicaciones o codigo asociado.
- Evaluacion de tecnicas de cuantizacion: al ser una build LayerFit de 4 bits con precision mixta, es util para comparar calidad frente al modelo base en BF16 en tareas concretas de codigo y vision.
- Entornos con requisitos de privacidad: la licencia Apache-2.0 y la ejecucion local permiten integrarlo en estaciones de trabajo sin conexion para tareas de asistencia tecnica sobre repositorios privados.
- Pruebas de integracion con clientes OpenAI: el endpoint /v1 permite conectar herramientas que ya hablan el protocolo de OpenAI y comprobar compatibilidad de chat, vision y tool calling en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona comprobaciones de humo (fusion BF16 de los 96 objetivos, un fixture de vision y una prueba de API con tool calling) y advierte explicitamente de que no son una clasificacion de calidad. Las puntuaciones del benchmark de agentes del modelo original no se volvieron a probar en esta build.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio pesa 17,2 GB en safetensors de 4 bits; se necesita al menos esa cifra mas overhead de runtime, por lo que un equipo con 24 GB de memoria unificada o mas es el minimo practico razonable.
- Plataforma: Apple Silicon exclusivamente, ya que la libreria es mlx y el formato es MLX LayerFit; no es ejecutable directamente en CUDA sin conversion.
- GPU recomendadas: no aplica en el sentido habitual; el objetivo son chips Apple (series M). No hay datos de rendimiento en A100, H100 ni RTX 4090 para este formato.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se especifica el minimo exacto validado.
- Despliegue: mlx_vlm.server (probado con mlx-vlm==0.8.2), endpoint compatible con OpenAI en http://127.0.0.1:8000/v1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit (esta ficha) | 26,39 B | no disponible | MLX 4 bits, Apple Silicon | Apache-2.0 | Repositorio de comunidad, 0 descargas |
| harness-hub/Inkling-2-Mini-codex-adapted (modelo base) | no disponible | no disponible | safetensors (adaptador LoRA separado) | no disponible en esta ficha | Referenciado como base |
| netprojects/Inkling-2-Mini-MLX-4-8bit (fuente de atencion fijada) | no disponible | no disponible | MLX 4/8 bits | Apache-2.0 | Referenciado en la model card |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Publicacion de comunidad sin validacion externa: cero descargas y cero likes en el momento de la consulta; las pruebas descritas son smoke checks, no una evaluacion de calidad.
- El cliente Codex y las puntuaciones del benchmark de agentes del modelo original no se volvieron a probar tras la fusion y recuantizacion.
- La decodificacion especulativa no esta validada contra esta adaptacion; la model card recomienda arrancar sin ella.
- autoquant-recipe.json describe la asignacion de precision heredada, no una calibracion nueva; la precision mixta puede degradar la calidad frente al modelo base en BF16.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta build.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo con garantias.
- Dependencia de mlx-vlm y de Apple Silicon: no hay ruta documentada para CUDA ni para otros runtimes.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse LICENSE y NOTICE con la atribucion y las modificaciones indicadas.
- El modelo base pertenece a Thinking Machines y el adaptador a Harness Hub; esta build solo modifica el empaquetado y la cuantizacion, por lo que cualquier limitacion del modelo original se hereda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit
- Modelo base (adaptador Codex): https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Revision fijada del modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted/tree/a82c463b5c7715d35baed9a9d58b155756c84ef5
- Fuente de atencion fijada (stock MLX 4/8 bits): https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit/tree/493859941fcdecc60a8357571a49f191bb337d8d
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
