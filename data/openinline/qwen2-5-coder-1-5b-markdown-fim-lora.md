# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA es un adaptador LoRA experimental (version v0.1.0-rc1) entrenado sobre el modelo base Qwen/Qwen2.5-Coder-1.5B para tareas de fill-in-the-middle (FIM) en documentos Markdown en ingles. Su proposito es completar huecos cortos en READMEs, notas y reportes usando el texto que rodea al cursor, integrándose en editores que emplean el esquema de marcadores FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`).

El adaptador anade 18.464.768 parametros entrenables (rango 16, alpha 32, siete proyecciones de atencion y feed-forward por capa en 28 capas) y se distribuye como un paquete PEFT de unos 79,1 MB, sin incluir los pesos del modelo base. Esta disenado para el proyecto OpenInline y para editores de completado FIM en general, y se ofrece en variantes BF16, MLX-8bit, MLX-4bit y GGUF ademas de la LoRA.

Es relevante ahora como ejemplo temprano de adaptacion ligera orientada a escritura tecnica en Markdown, pero debe considerarse estrictamente experimental: la propia model card advierte que el modelo casi siempre propone texto cuando falta evidencia o esta es contradictoria, por lo que su uso recomendado es el borrador con revision humana y nunca la insercion automatica sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-Coder-1.5B |
| Parametros totales | 18.464.768 parametros entrenables en el adaptador (modelo base no incluido en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, MLX-8bit, MLX-4bit, GGUF (variantes publicadas aparte) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); variantes GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B Base congelado en BF16, con factores LoRA entrenados en FP32. La configuracion LoRA usa rango 16, alpha 32 y siete proyecciones de atencion y feed-forward en cada una de las 28 capas del transformer. El paquete contiene unicamente el adaptador y archivos de soporte; el modelo base debe cargarse por separado con la revision fijada `df3ce67c0e24480f20468b6ef2894622d69eb73b`.

El entrenamiento (receta R5) uso semilla 702 y entropia cruzada sobre tokens de completado. Hasta el paso 52 de 104, el optimizador proceso 4.120 ejemplos con 29.040 tokens supervisados, que incluian 2.444 inserciones naturales, 1.451 respuestas escritas por autores y 225 paradas inmediatas. El paso 52 se eligio sobre un panel de desarrollo de 120 prompts; el paso 104 tenia menor perdida de validacion pero produjo menos sugerencias utiles. Los datasets declarados son OpenInline/OpenInline-FIM y OpenInline/Markdown-Decisions, ambos en ingles.

## Capacidades

- Completado fill-in-the-middle de huecos cortos en Markdown en ingles, usando contexto a izquierda y derecha del cursor.
- Empleo de los marcadores FIM nativos de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`) sin formateo de chat.
- Generacion con decodificacion greedy y limite corto de tokens (la model card recomienda 24 tokens).
- Capacidad de devolver una respuesta vacia (parada inmediata) cuando no hay evidencia suficiente, aunque en evaluacion propuso texto en 72/72 casos sin resolver.
- Integracion como adaptador PEFT con Transformers y PyTorch en dispositivos BF16 (CUDA o MPS).
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Autocompletado en editores Markdown: el modelo completa huecos cortos en READMEs y notas tecnicas usando el texto previo y posterior al cursor, integrándose en editores que implementan marcadores FIM como OpenInline.
- Borrador asistido de documentacion: ayuda a redactar frases o fragmentos en guias tecnicas en ingles, siempre con revision humana de numeros, comandos, enlaces y fechas antes de aceptar la sugerencia.
- Relleno de plantillas de notas de proyecto: permite mantener consistencia de estilo entre secciones de un documento cuando ya existe contexto a ambos lados del hueco.
- Prototipado de funciones de completado en editores propios: sirve como referencia para desarrolladores que quieran construir un flujo FIM con Qwen2.5-Coder-1.5B y un adaptador ligero intercambiable.
- Evaluacion de tecnicas LoRA para escritura tecnica: util como caso de estudio de adaptacion de rango 16 sobre un modelo de 1.5B con un dataset pequeno y controlado.
- Generacion de sugerencias en pipelines de documentacion: puede proponer fragmentos en procesos de revision donde un humano valida cada insercion, manteniendo desactivada la insercion automatica.

## Benchmarks y rendimiento

| Modelo | Huecos naturales /72 | Huecos escritos /36 | Total util /108 | Errores factuales /108 |
|---|---:|---:|---:|---:|
| Base (MLX Q8) | 28 | 17 | 45 | 25 |
| LoRA sobre MLX Q8 | 33 | 19 | 52 | 26 |

Los datos provienen de una evaluacion sobre 72 documentos en ingles ausentes de las recetas de entrenamiento y validacion R5, mas 36 prompts escritos nuevos, equilibrados entre documentacion, notas y reportes. La generacion fue serial con decodificacion greedy, limite de 24 tokens y filtros de completado de OpenInline 0.10.0. El adaptador de 1.5B gano 15 y perdio 8 sugerencias utiles frente al base sin adaptar (p exacto pareado = 0,21). El adaptador de 7B obtuvo 69/108 en el mismo panel.

En una comprobacion separada con 18 briefs ficticios con evidencia ausente o contradictoria, la LoRA ofrecio texto en 72/72 casos sin resolver y acerto 92/216 respuestas respaldadas.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 79,1 MB; el modelo base Qwen2.5-Coder-1.5B debe cargarse en BF16 (aproximadamente 3 GB de pesos).
- GPU recomendadas: cualquier GPU con soporte BF16; la model card usa CUDA o MPS (Apple Silicon) como dispositivos.
- Cabe en GPU de consumo con al menos 4-6 GB de VRAM en BF16; las variantes MLX-8bit y MLX-4bit reducen el requisito en Apple Silicon.
- Opciones de despliegue: Transformers + PEFT (recomendado en la model card), MLX (variantes 8bit y 4bit), llama.cpp (variante GGUF).
- Latencia y throughput: no disponibles; la model card indica que la comparacion no mide latencia de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM (panel /108) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Markdown-FIM 1.5B LoRA | 18,46 M entrenables sobre 1.5B | no disponible | 52 | apache-2.0 | Hugging Face (LoRA, BF16, MLX, GGUF) |
| OpenInline Markdown-FIM 7B LoRA | no disponible | no disponible | 69 | no disponible | Hugging Face |
| Qwen2.5-Coder-1.5B Base (MLX Q8) | 1.5B | no disponible | 45 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo casi siempre propone texto cuando falta evidencia o esta es contradictoria; en la prueba de briefs ficticios ofrecio sugerencia en 72/72 casos sin resolver.
- Riesgo de errores factuales: la evaluacion registro 26 errores factuales sobre 108 casos, incluyendo adiciones no respaldadas.
- Puede proponer acciones destructivas o incorrectas: en desarrollo sugirio eliminar una carpeta compartida cuando el autor solo queria quitar un acceso directo de la barra lateral.
- Riesgo de bucles: incluso una respuesta de 24 tokens puede repetir digitos; la model card recomienda rechazar secuencias largas del mismo digito y spans repetidos.
- Solo soporta ingles; no hay datos de otros idiomas.
- Debe aplicarse unicamente al Qwen2.5-Coder-1.5B Base original; aplicarlo a un modelo fusionado duplica la actualizacion.
- No es fiable para entrada de datos desatendida, extraccion factual ni resolucion de conflictos; mantener la insercion automatica desactivada.
- Version experimental v0.1.0-rc1, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- Licencia apache-2.0 permite uso comercial, pero la fiabilidad del adaptador es limitada segun su propia evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Adaptador 7B: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA/tree/v0.1.0-rc1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline
