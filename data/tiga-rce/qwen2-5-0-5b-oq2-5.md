# TiGa-RCE/Qwen2.5-0.5B-oQ2.5

## Resumen

Qwen2.5-0.5B-oQ2.5 es una version cuantizada del modelo base Qwen2.5-0.5B de Alibaba Qwen, publicada por el usuario TiGa-RCE en Hugging Face. Se trata de un checkpoint de 494.032.768 parametros (0,494B) sometido a cuantizacion de precision mixta mediante la herramienta oQ de oMLX (version v0.8.6rc1), que combina distintos esquemas de cuantizacion afín (affine) por grupo para reducir el peso del modelo manteniendo la mayor parte de la informacion.

El resultado es un checkpoint de tan solo 0,190 GiB (0,204 GB) con un promedio efectivo de 3,302 bits por peso, lo que lo hace especialmente atractivo para entornos con memoria muy limitada, como equipos Apple Silicon donde MLX es la libreria nativa de inferencia. La mayor parte de los pesos (69,760%) se almacena en formato affine de 3 bits con grupo de 128, mientras que un 27,556% adicional usa 3 bits con grupo de 64, y solo una fraccion minima (2,646%) recurre a 2 bits.

La relevancia de esta ficha radica en que documenta un caso practico de cuantizacion agresiva sobre un modelo pequeno de la familia Qwen2.5, pensado para despliegue local en hardware modesto. No obstante, la informacion publicada por el autor es muy escasa: no se declaran licencia, idiomas ni pipeline, y el modelo cuenta con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5, segun tags del repo) |
| Parametros totales | 494.032.768 (0,494B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 2-bit grupo 64, affine 3-bit grupo 128, affine 3-bit grupo 64, affine 6-bit grupo 64 y BF16; promedio efectivo 3,302 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5. La model card no aporta detalles sobre la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de atencion, etc.), por lo que estos datos deben consultarse en la ficha oficial de Qwen2.5-0.5B.

Lo que si documenta el autor es el proceso de cuantizacion: se aplico oQ (herramienta de cuantizacion de precision mixta de oMLX v0.8.6rc1) sobre el checkpoint original. La distribucion de bits es la siguiente: un 2,646% de los pesos logicos (0,013B) se almacena en affine 2-bit con grupo 64 (2,50 bits/peso efectivos); un 69,760% (0,345B) en affine 3-bit con grupo 128 (3,25 bits/peso); un 27,556% (0,136B) en affine 3-bit con grupo 64 (3,50 bits/peso); un 0,023% en affine 6-bit con grupo 64; y un 0,014% se mantiene en BF16. El promedio efectivo resultante es de 3,302 bits por peso. No se dispone de informacion sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto: hereda las capacidades del modelo base Qwen2.5-0.5B, orientado a generacion de texto general.
- Razonamiento basico y respuesta a instrucciones: el modelo base Qwen2.5 esta afinado para seguir instrucciones, aunque el tamano de 0,5B limita la profundidad del razonamiento.
- Codigo y matematicas: el modelo base declara capacidades de codigo y matematicas, si bien a esta escala los resultados son limitados.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el tamano del modelo lo hace poco adecuado para tareas agenticas complejas.
- Capacidades multilingues: no disponibles en la ficha; deben consultarse en el modelo base.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido en Apple Silicon: gracias a su formato MLX y su tamano de 0,190 GiB, permite cargar el modelo en un Mac con memoria unificada modesta para probar pipelines de generacion de texto sin apenas consumo de recursos.
- Clasificacion y etiquetado de texto ligero: su reducido coste de inferencia lo hace util para tareas de clasificacion, extraccion de entidades o filtrado de contenido en lotes grandes donde el throughput prima sobre la calidad.
- Generacion de texto en dispositivos con memoria muy limitada: al ocupar menos de 0,2 GB, cabe en entornos embebidos o en segundo plano junto a otras aplicaciones sin competir por VRAM.
- Educacion y experimentacion con cuantizacion: sirve como caso de estudio para comparar la degradacion de calidad entre el modelo base BF16 y esta version de 3,302 bits/peso efectivos.
- Pruebas de integracion con MLX: util para validar flujos de trabajo con la libreria MLX y la herramienta oMLX en pipelines de investigacion.
- Generacion de borradores y autocompletado: para tareas de baja exigencia cognitiva donde la latencia y el consumo importan mas que la precision factual.
- Base para fine-tuning ligero: al ser un checkpoint pequeno, puede servir de punto de partida para ajustes especificos en dominios acotados, aunque la cuantizacion agresiva puede complicar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB para los pesos en el formato cuantizado; el consumo real anadira memoria para el contexto y el estado de activaciones, por lo que conviene reservar al menos 1-2 GB en funcion de la longitud de contexto.
- GPU recomendadas: al ser un checkpoint MLX, esta pensado para Apple Silicon (series M1, M2, M3, M4). En GPU NVIDIA no es directamente compatible sin conversion a otro formato.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; en el ecosistema NVIDIA requeriria conversion previa a GGUF u otro formato.
- Opciones de despliegue: MLX (libreria nativa), oMLX; para otros entornos seria necesaria una conversion a GGUF (llama.cpp, Ollama) o a safetensors estandar (vLLM, TGI), no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-oQ2.5 (este) | 0,494B | no disponible | oQ mixta, 3,302 bits/peso | no disponible | Hugging Face, formato MLX |
| Qwen2.5-0.5B (base) | 0,494B | 32.768 tokens (segun ficha oficial de Qwen) | BF16 | Apache 2.0 (segun ficha oficial) | Hugging Face, safetensors |
| Qwen2.5-0.5B-Instruct | 0,494B | 32.768 tokens (segun ficha oficial) | BF16 | Apache 2.0 (segun ficha oficial) | Hugging Face, safetensors |

Nota: los datos del modelo base corresponden a la ficha oficial de Qwen2.5-0.5B y no han sido verificados en esta consulta; se incluyen como referencia. Para esta variante cuantizada no se dispone de datos de contexto, licencia ni rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: el autor no especifica licencia, lo que impide confirmar si el uso comercial esta permitido. Se recomienda consultar la licencia del modelo base Qwen2.5-0.5B antes de cualquier uso en produccion.
- Cuantizacion agresiva: con 3,302 bits/peso efectivos, es previsible una degradacion de calidad respecto al modelo base en BF16, especialmente en tareas de razonamiento, matematicas y codigo. No se han publicado evaluaciones que cuantifiquen esta perdida.
- Riesgo de alucinacion: al tratarse de un modelo de 0,5B, la tendencia a generar informacion incorrecta es alta; no debe usarse como fuente de verdad sin verificacion.
- Idiomas no declarados: no se especifica que idiomas soporta; debe asumirse el comportamiento del modelo base, que prioriza ingles y chino.
- Contexto no declarado: se desconoce la longitud de contexto efectiva tras la cuantizacion.
- Formato MLX: solo es directamente utilizable en el ecosistema MLX (Apple Silicon); requiere conversion para otros entornos.
- Sin adopcion: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Sin benchmarks: no hay evidencia publicada del rendimiento real de esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/Qwen2.5-0.5B-oQ2.5
- Repositorio de oMLX (herramienta de cuantizacion oQ): https://github.com/jundot/omlx
