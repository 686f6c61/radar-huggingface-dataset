# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit es una version cuantizada a 8 bits del modelo OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16, un ajuste fino (LoRA fusionado) del base Qwen2.5-Coder-1.5B Base orientado a tareas de fill-in-the-middle (FIM) sobre documentos Markdown en ingles. El modelo completa un hueco corto en un README, nota o informe usando el texto que aparece a ambos lados del cursor, y esta pensado para integrarse en editores FIM como OpenInline.

Se distribuye en formato MLX con cuantizacion afin de 8 bits en grupos de 64, lo que permite ejecucion local en Apple silicon. El proyecto se encuentra en estado experimental (v0.1.0-rc1) y su uso previsto es la redaccion asistida con revision humana, no la insercion automatica ni la extraccion factual sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de Qwen2.5-Coder-1.5B Base) con LoRA fusionado |
| Parametros totales | No disponible (el recuento no esta verificado; el adaptador LoRA tiene 18.464.768 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afin (MLX), grupos de 64; existen variantes BF16, MLX-4bit y GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base y aplica un adaptador LoRA de rango 16, alpha 32, sobre siete proyecciones de atencion y feed-forward en cada una de las 28 capas. El adaptador se fusiono en FP32 sobre el base y el resultado se redondeo a BF16; posteriormente se convirtio a pesos MLX de 8 bits con cuantizacion afin en grupos de 64.

El entrenamiento (receta R5, semilla 702) optimizo la entropia cruzada sobre tokens de completado. Hasta el paso 52 de 104, el optimizador vio 4.120 ejemplos con 29.040 tokens supervisados: 2.444 inserciones naturales, 1.451 respuestas autoradas y 225 paradas inmediatas. El paso 52 se eligio sobre un panel de desarrollo de 120 prompts porque el paso 104, aunque tenia menor perdida de validacion, producia menos sugerencias utiles. Los datos provienen de los conjuntos OpenInline-FIM y Markdown-Decisions.

## Capacidades

- Generacion de texto en ingles orientada a completar huecos cortos en Markdown (README, notas, informes).
- Relleno con marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), sin formateo de chat.
- Capacidad de emitir respuesta vacia cuando falta evidencia o hay contradicciones (aunque en desarrollo solo lo logro de forma fiable en una fraccion de los casos).
- Modo de decodificacion codiciosa recomendado para resultados deterministas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Autocompletado en editores FIM: el modelo recibe el texto a izquierda y derecha del cursor y devuelve una insercion corta; encaja en flujos tipo OpenInline con un limite de generacion recomendado de 24 tokens.
- Redaccion asistida de documentacion tecnica: completar rutas, comandos o referencias en README en ingles, con revision humana obligatoria antes de aceptar.
- Borradores de notas e informes: generar frases o fragmentos entre dos secciones ya escritas, manteniendo coherencia con el contexto inmediato.
- Prototipado local en Apple silicon: su formato MLX 8-bit permite ejecucion sin GPU dedicada en equipos con chips Apple, util para pruebas de integracion en editores.
- Evaluacion de pipelines FIM: sirve como checkpoint de referencia para medir filtros de completado (rechazo de repeticiones, duplicados de sufijo, runs de digitos).
- Generacion de sugerencias parciales en herramientas de documentacion: el modelo puede producir inserciones parciales utiles, aunque se recomienda mantener la insercion automatica desactivada.

## Benchmarks y rendimiento

Evaluacion de escritura publicada en la model card (panel de 72 documentos naturales + 36 prompts autorados; total util sobre 108 y errores factuales sobre 108):

| Modelo | Huecos naturales /72 | Huecos autorados /36 | Total util /108 | Errores factuales /108 |
|---|---:|---:|---:|---:|
| Base (MLX Q8) | 28 | 17 | 45 | 25 |
| MLX-8bit | 35 | 19 | 54 | 26 |

En una comprobacion de desarrollo con 18 briefs ficticios (evidencia ausente o contradictoria, donde lo correcto era el silencio), MLX-8bit ofrecio texto en 72/72 casos no resueltos y acerto 97/216 respuestas soportadas. La ganancia del adaptador de 1.5B frente al base sin adaptar fue de +15 y -8 sugerencias utiles (p exacta pareada = 0,21). El adaptador de 7B obtuvo 69/108 en el mismo panel. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el tamano del repositorio es de 1,7 GB y la model card indica 1,66 GB para el checkpoint MLX-8bit.
- GPU recomendadas: no disponible; el modelo esta pensado para Apple silicon mediante MLX.
- Compatibilidad con GPU de consumo: no confirmada para CUDA; las variantes GGUF y MLX-4bit facilitan despliegue en equipos con menos memoria.
- Opciones de despliegue: `mlx-lm` (recomendado en Apple silicon), llama.cpp para la variante GGUF; no se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la comparativa no mide latencia de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (panel OpenInline /108) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline MLX-8bit (este) | No disponible (base 1.5B) | No disponible | 54 utiles, 26 errores factuales | Apache 2.0 | Hugging Face, MLX |
| OpenInline Base (MLX Q8) | No disponible (base 1.5B) | No disponible | 45 utiles, 25 errores factuales | Apache 2.0 | Hugging Face, MLX |
| OpenInline 7B adapter | No disponible (base 7B) | No disponible | 69 utiles | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B Base | 1.5B (nominal) | No disponible en la informacion | No evaluado en este panel | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo casi siempre inventa cuando falta evidencia o esta es contradictoria: ofrecio texto en 72/72 casos no resueltos en la comprobacion de desarrollo.
- Riesgo de alucinacion factual alto: 26 errores factuales sobre 108 en el panel de evaluacion; revisar numeros, comandos, enlaces y fechas antes de aceptar.
- Puede sugerir acciones destructivas por error (en desarrollo propuso borrar una carpeta compartida cuando solo se queria quitar un acceso directo).
- Tendencia a bucles en respuestas cortas, incluso con limite de 24 tokens; se recomienda rechazar runs largos de digitos y spans repetidos.
- Solo soporta ingles; no hay datos de otros idiomas.
- Estado experimental (v0.1.0-rc1): no apto para entrada de datos desatendida, extraccion factual ni resolucion de conflictos.
- Licencia Apache 2.0, pero el modelo base Qwen tiene su propia licencia que debe revisarse para uso comercial.
- No aplicar el LoRA sobre el modelo fusionado: duplicaria la actualizacion.
- El contexto maximo no esta documentado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Adaptador 7B: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA/tree/v0.1.0-rc1
- Qwen2.5-Coder-1.5B Base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions/tree/294804040390f78853808f6e389fa7e356254cfe
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline
