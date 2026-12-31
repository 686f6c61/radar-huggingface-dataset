# netprojects/Hy-MT3-30B-A3B-MLX-6bit

## Resumen

Hy-MT3-30B-A3B es el modelo mas grande de la familia Hy-MT3 de Tencent, especializada en traduccion automatica multilingue. Se trata de un modelo de mezcla de expertos (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, distribuidos en 128 expertos. La familia se publico el 24 de noviembre de 2026 en tamanos de 1,8B, 7B y 30B-A3B.

El modelo cubre traduccion entre unos 100 idiomas y dialectos, incluyendo los 33 idiomas de Hy-MT2, cinco lenguas minoritarias y dialectos chinos, y 64 idiomas nuevos como griego, rumano, hungaro y las lenguas nordicas y balticas. Frente a Hy-MT2, Tencent reporta un 43% menos de errores de traduccion, un 74% menos de omisiones o adiciones y un 40% menos de errores de seguimiento de instrucciones.

La ficha que nos ocupa es la conversion a formato MLX cuantizada a 6 bits realizada por NetProjects, pensada para ejecucion en Apple Silicon. Incluye una implementacion propia de la arquitectura `hy_v3` (no incluida en mlx-lm) y ocupa 24,4 GB en disco, con un 100,0% de coincidencia en el siguiente token respecto al modelo bf16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`hy_v3`), 128 expertos, un experto compartido, primera capa densa |
| Parametros totales | 30B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible de forma explicita; la model card recomienda entradas de hasta ~8K tokens y hasta 4.096 tokens nuevos |
| Tipos de cuantizacion | 6-bit (affine, group 64); existen builds de 4-bit y 8-bit del mismo autor |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas minoritarias chinas, 64 nuevos) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (24,4 GB) |
| Libreria | mlx-lm (>= 0.32.2) |
| Modelo base | tencent/Hy-MT3-30B-A3B (revision 08ae9ac) |

## Arquitectura y entrenamiento

Hy-MT3-30B-A3B emplea una arquitectura MoE denominada `hy_v3` que mlx-lm no incluye de serie. La implementacion aportada por NetProjects en `hy_v3.py` incluye normalizacion RMSNorm q/k por cabeza, un router sigmoide con sesgo de puntuacion por experto, un experto compartido y una primera capa densa. Los pesos del router permanecen en float32 sin cuantizar. La implementacion se verifico contra la referencia `HYV3` de Hugging Face Transformers sobre un modelo aleatorio pequeno, con una diferencia relativa maxima de 3e-7 y decodificacion con cache identica a un forward completo.

La cuantizacion es affine de 6 bits con grupo de 64. El proceso de conversion parte de la revision fijada `08ae9ac` del modelo original, verificando los hashes SHA-256 de todos los ficheros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tencent publica un informe tecnico en arXiv (2611.27673) con los resultados completos.

## Capacidades

- Traduccion automatica multilingue entre aproximadamente 100 idiomas y dialectos.
- Traduccion con listas de terminologia mediante plantillas de prompt (`term` traduce a `translation`).
- Control de estilo requerido y preferencias personales mediante instrucciones en el prompt.
- Traduccion que preserva delimitadores y datos estructurados (JSON, XML).
- Seguimiento de instrucciones de formato, incluyendo la restriccion de devolver solo la traduccion sin explicaciones adicionales.
- Modo thinking y modo no-thinking; Tencent reporta los mejores resultados globales en modo no-thinking entre los modelos evaluados.
- Soporte de plantilla de chat mediante `apply_chat_template`; no hay system prompt por defecto.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento agentico en la informacion disponible.

## Casos de uso

- Traduccion local en Mac con Apple Silicon: el build de 6 bits ocupa 24,4 GB y esta pensado para equipos con 48 GB o mas de memoria unificada, permitiendo traduccion sin conexion a servicios en la nube.
- Traduccion de documentacion tecnica con terminologia controlada: las plantillas de lista de terminos permiten fijar equivalencias y mantener consistencia terminologica en manuales y guias.
- Localizacion de aplicaciones con ficheros JSON o XML: el modelo preserva delimitadores y estructuras, lo que facilita traducir recursos de interfaz sin romper el formato.
- Traduccion de atencion al cliente multilingue: con prompts de hasta ~8K tokens y salidas de hasta 4.096 tokens, puede traducir conversaciones e hilos de correo completos entre idiomas europeos y asiaticos.
- Traduccion de contenido editorial y marketing con control de estilo: las instrucciones de estilo y preferencias permiten adaptar el registro del texto traducido.
- Servidor compatible con OpenAI en local: `mlx_lm.server` expone el modelo en el puerto 8000, lo que permite integrarlo en pipelines internos que ya hablan la API de OpenAI.
- Traduccion de lenguas minoritarias y de paises nordicos y balticos: el modelo cubre 64 idiomas anadidos respecto a Hy-MT2, incluyendo griego, rumano, hungaro, nordicos y balticos, escenarios donde muchos modelos genericos tienen cobertura limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita mejoras relativas de Tencent frente a Hy-MT2 (43% menos errores de traduccion, 74% menos omisiones o adiciones, 40% menos errores de seguimiento de instrucciones) y remite al informe tecnico arXiv 2611.27673 para resultados completos, pero no incluye cifras de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

Datos de verificacion propios del build MLX (MacBook Pro M5 Max, 128 GB, mlx-lm 0.32.2):

| Build | Tamano | Coincidencia siguiente token vs bf16 | Smoke test de traduccion | Memoria Mac sugerida |
|---|---|---|---|---|
| MLX 4-bit | 16,9 GB | 97,1% | 10/10 | 32 GB+ |
| MLX 6-bit (este) | 24,4 GB | 100,0% | 10/10 | 48 GB+ |
| MLX 8-bit | 32,0 GB | 100,0% | 10/10 | 48 GB+ |

La coincidencia se midio sobre 204 posiciones generadas con decodificacion greedy hasta 128 tokens, en 10 prompts que cubren griego, chino, japones, aleman, frances, espanol, arabe y ruso, ademas de traduccion desde griego y chino hacia ingles.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24,4 GB de pesos en 6 bits; se recomienda un Mac con 48 GB o mas de memoria unificada para dejar margen a macOS y a prompts largos.
- Equipos Apple Silicon recomendados: MacBook Pro M5 Max de 128 GB (equipo de validacion); cualquier Mac con 48 GB+ de memoria unificada.
- Cabe en GPU consumer: no esta pensado para GPU NVIDIA; el formato MLX es especifico de Apple Silicon. En Mac de 32 GB se sugiere el build 4-bit (16,9 GB) o el modelo 7B.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python `mlx_lm.load`/`generate`), `mlx_lm.server` como servidor compatible con OpenAI. Requiere `--trust-remote-code` o `trust_remote_code=True` por la arquitectura `hy_v3` personalizada.
- Ajustes recomendados por Tencent: temperatura 0,7, top_p 1,0, top_k desactivado, repetition penalty 1,0, hasta 4.096 tokens nuevos, entradas de hasta ~8K tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B (MLX 6-bit) | 30B totales / ~3B activos | ~8K de entrada (recomendado) | Traduccion multilingue (~100 idiomas) | Apache 2.0 | Hugging Face, formato MLX |
| Hy-MT3-30B-A3B (bf16 original) | 30B totales / ~3B activos | ~8K de entrada (recomendado) | Traduccion multilingue | Apache 2.0 | Hugging Face, Transformers |
| Hy-MT3-7B | 7B | no disponible | Traduccion multilingue | Apache 2.0 | Builds MLX de 4, 6 y 8 bits |
| Hy-MT3-1.8B | 1,8B | no disponible | Traduccion multilingue | Apache 2.0 | Builds MLX de 4 y 8 bits |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La arquitectura `hy_v3` no esta incluida en mlx-lm; es obligatorio pasar `--trust-remote-code` o `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- El modelo esta especializado en traduccion; no se documentan capacidades generales de razonamiento, codigo o tool calling.
- Entradas recomendadas de hasta ~8K tokens y salidas de hasta 4.096 tokens nuevos; textos mas largos requieren troceado.
- No hay system prompt por defecto; el comportamiento depende del prompt de usuario.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero al ser un modelo de traduccion conviene validar terminologia especializada.
- La cuantizacion a 6 bits mantiene el 100,0% de coincidencia en el siguiente token frente a bf16 en la prueba realizada, pero la prueba es limitada (204 posiciones, 10 prompts); no garantiza equivalencia en todos los dominios.
- El build 4-bit reduce la coincidencia al 97,1%, con mayor riesgo de degradacion en traduccion sensible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 30B/3B activos proviene de la model card del autor.
- La model card original de este repositorio aparece truncada en la informacion disponible; pueden faltar detalles de verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build MLX 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-4bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Hy-MT3-7B MLX 4-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Hy-MT3-7B MLX 6-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Hy-MT3-7B MLX 8-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Hy-MT3-1.8B MLX 4-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Hy-MT3-1.8B MLX 8-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Perfil del autor: https://huggingface.co/netprojects
- Informe tecnico: arXiv 2611.27673 (citado en la model card)
