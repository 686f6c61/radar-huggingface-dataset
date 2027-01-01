# unified-analytics/ops-coach-gemma-4-31b-MLX-8bit

## Resumen

`ops-coach-gemma-4-31b-MLX-8bit` es un ajuste fino del modelo `google/gemma-4-31B-it` publicado por Unified Analytics, orientado a coaching operativo, liderazgo de equipos, comunicacion laboral y mejora continua. El modelo se distribuye en formato MLX de 8 bits con cuantizacion afin (grupo 64, 8,65 bits por peso) y ocupa 31,0 GB en disco, lo que permite ejecutarlo completamente en local sobre Apple Silicon de alta memoria (Mac Studio y portatiles con 48-64 GB o mas de memoria unificada) sin enviar datos a la nube.

Su relevancia reside en dos factores: por un lado, hereda del modelo base una ventana de contexto nativa de 262.144 tokens y soporte nativo de modo pensamiento, lo que habilita sesiones largas de analisis documental y conversaciones multi-turno complejas; por otro, cubre diez idiomas europeos (noruego, sueco, danes, neerlandes, aleman, polaco, frances, espanol, italiano e ingles), algo poco frecuente en modelos ajustados de este tamano. El ajuste esta disenado para que el asistente pregunte primero sobre el contexto real del usuario antes de proponer planes genericos.

Las cifras de descargas (41) y likes (13) son muy bajas, lo que indica que se trata de un lanzamiento reciente (creado el 28 de diciembre de 2026) con validacion limitada por la comunidad. No se ha publicado informacion sobre la licencia del ajuste, lo que debe tenerse en cuenta antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo derivado de Gemma 4 (soporte de modo pensamiento nativo); arquitrectura exacta no disponible |
| Parametros totales | 31B segun el modelo base `google/gemma-4-31B-it` (recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base) |
| Tipos de cuantizacion | MLX 8-bit afin, group size 64, 8,65 bits por peso |
| Idiomas soportados | en, nb, sv, da, nl, de, pl, fr, es, it |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX), 31,0 GB en disco |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un modelo de 31.000 millones de parametros con soporte nativo de pensamiento y una ventana de contexto de 262.144 tokens. Sobre esa base se aplico un ajuste fino orientado a dominios de liderazgo operativo, gestion de turnos, comunicacion interna y mejora continua en diez idiomas europeos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste.

La innovacion tecnica principal es la cuantizacion MLX de 8 bits con parametros afin y group size 64, que mantiene 8,65 bits por peso y, segun el autor, se comporta de forma casi sin perdidas frente al BF16 original. El autor indica que Gemma 4 requiere `mlx-vlm` (no `mlx-lm`) para obtener soporte nativo de arquitectura en Apple Silicon. El ajuste se orienta a un estilo de respuesta que pregunta antes de proponer, con la etiqueta de pensamiento activada por defecto para favorecer la curiosidad disciplinada en conversaciones multi-turno.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, con soporte nativo de etiquetas think y opcion de desactivarlo.
- Coaching operativo: exploracion del contexto laboral del usuario y cocreacion de pasos siguientes.
- Soporte multilingue en diez idiomas europeos (en, nb, sv, da, nl, de, pl, fr, es, it), con instancias de documentacion y conversacion en espanol incluido.
- Gestion de contexto largo (hasta 262.144 tokens) para sesiones con historial extenso o documentos.
- Servidor local compatible con la API de OpenAI mediante `mlx-vlm.server`.
- Integracion con LM Studio y ejecucion via lineas de comandos de `mlx-vlm`.
- Capacidad de respuesta en el mismo idioma que el usuario, segun el prompt de sistema sugerido.
- No se documenta soporte especifico de tool calling, vision, audio ni uso de agentes multi-paso, aunque el modelo base y la libreria `mlx-vlm` podrian habilitar vision; no disponible en la informacion proporcionada.

## Casos de uso

- Coaching operativo en almacen o produccion: el modelo guia al supervisor para identificar cuellos de botella en el turno, preguntas sobre turnos, personas y tareas concretas y propone cambios incrementales. Su tamano de 31B y contexto de 262k permiten incorporar partes de turno e historiales largos.
- Comunicacion interna multilingue: un equipo con personal en Noruega, Suecia, Dinamarca y Espana puede mantener conversaciones en su idioma de trabajo, ya que el modelo cubre los diez idiomas europeos y responde en el idioma del usuario.
- Preparacion de reuniones y retroalimentacion: sesiones con un directivo o coordinador para ensayar conversaciones dificiles, con preguntas guia y planes de accion realistas a partir del contexto laboral aportado.
- Documentacion operativa y procedimientos: con 262.144 tokens de contexto, se pueden cargar manuales de turno, politicas internas y actas para redactar resumenes o proponer mejoras sobre ese material local.
- Mejora continua en equipos pequenos: analisis de rutinas diarias y propuesta de experimentos incrementales sin enviar datos sensibles a servidores externos.
- Asistencia local para datos sensibles: al ejecutarse en un Mac con MLX, las notas internas y planes permanecen en el dispositivo, adecuado para entornos con requisitos de privacidad ligados a confidencialidad de negocio.
- Prototipado de asistentes de direccion: desarrollo de demos locales en Apple Silicon con servidor OpenAI-compatible para integrar en herramientas internas.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la model card es la velocidad de generacion en un Apple M5 Max con 128 GB de memoria unificada: aproximadamente 12-13 tokens por segundo usando `mlx-vlm 0.8.6` y `mlx 0.33.0`.

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparativas cuantitativas).

## Requisitos de hardware

- VRAM o memoria unificada estimada: 48-64+ GB de memoria unificada en Apple Silicon para este build de 8 bits de 31,0 GB en disco; el margen restante cubre el contexto largo y la sobrecarga de MLX.
- GPU recomendadas: Apple M5 Max con 128 GB (medido), y Apple Silicon con al menos 48-64 GB de memoria unificada.
- No cabe en GPU consumer con 24 GB o menos (como RTX 4090) en esta cuantizacion; para NVIDIA, AMD o CPU hay que usar la variante GGUF del mismo autor (`ops-coach-gemma-4-31b-GGUF`, 18,7-32,6 GB en Q4_K_M a Q8_0).
- Opciones de despliegue: `mlx-vlm` (CLI y Python), `mlx-vlm.server --port 8080` con API compatible con OpenAI, LM Studio con motor MLX; para otras plataformas, los builds GGUF del autor con Ollama o llama.cpp.
- Rendimiento: ~12-13 tokens/s en Apple M5 Max (128 GB); latencia no disponible.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Contexto | Rendimiento publicado | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `ops-coach-gemma-4-31b-MLX-8bit` | MLX 8-bit, 31,0 GB | 262.144 tokens | 12-13 tok/s en M5 Max; sin benchmarks de tareas | No disponible | Apple Silicon 48-64+ GB |
| `ops-coach-gemma-4-31b-MLX-4bit` | MLX 4-bit mixto 4-6, 18,0 GB | 262.144 tokens (modelo base) | No disponible | No disponible | Apple Silicon 32+ GB |
| `ops-coach-gemma-4-31b-GGUF` | GGUF Q4_K_M a Q8_0, 18,7-32,6 GB | 262.144 tokens (modelo base) | No disponible | No disponible | NVIDIA, AMD, CPU, Mac |
| `ops-coach-gemma-4-12b-MLX-8bit` | MLX 8-bit, 12,0 GB | No disponible | No disponible | No disponible | Apple Silicon 24+ GB |
| `google/gemma-4-31B-it` | Base BF16 (modelo de referencia) | 262.144 tokens | No disponible | No disponible | Multiplataforma |

No se dispone de datos de rendimiento en benchmarks de tareas para ninguna de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara licencia, lo que impide conocer las condiciones de uso comercial y de redistribucion. Es un riesgo relevante para produccion.
- No sustituye a asesoramiento legal certificado, atencion medica o clinica ni evaluaciones formales de salud laboral, segun la model card.
- Riesgo de alucinacion: no se publican evaluaciones cuantitativas; como modelo generativo de 31B, puede producir afirmaciones inexactas sobre procedimientos o normativa.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar ajustado a un dominio concreto, puede mostrar sesgos por sobre-ajuste a practicas operativas europeas.
- Cobertura idiomatica: diez idiomas europeos, pero no se documenta el nivel de calidad por idioma ni su rendimiento fuera de ese conjunto.
- Advertencia tecnica de ejecucion: Gemma 4 necesita `mlx-vlm` (no `mlx-lm`) en Apple Silicon; esto limita las herramientas compatibles.
- Memoria: 31,0 GB de pesos y margen para contexto largo exigen 48-64 GB de memoria unificada; en equipos de 32 GB no es viable sin recurrir a la variante de 4 bits.
- Verificacion de parametros: el recuento de parametros no esta verificado y no debe usarse para inferir VRAM; los datos de memoria proceden de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Demo: https://coach.unifiedanalytics.no
- Organizacion: https://unifiedanalytics.no
- Variante MLX 4-bit 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-4bit
- Variante GGUF 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Variante MLX 8-bit 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-8bit
- Variante MLX 4-bit 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-4bit
- Variante GGUF 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
