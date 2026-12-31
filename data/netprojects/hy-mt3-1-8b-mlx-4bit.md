# netprojects/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una cuantizacion en 4 bits del modelo de traduccion multilingue Hy-MT3-1.8B de Tencent, convertida a MLX y empaquetada por NetProjects (Internet Projects Ltd) para ejecutarse en Apple Silicon. El modelo base es el miembro mas pequeno de la familia Hy-MT3 (1.8B, 7B y 30B-A3B), publicada el 24 de noviembre de 2026, que traduce entre unos 100 idiomas y dialectos, incluidos los 33 idiomas de Hy-MT2, cinco lenguas minoritarias chinas y 64 idiomas anadidos como griego, rumano, hungaro y las lenguas nordicas y balticas.

La relevancia de este build concreto reside en su huella: ocupa 1.0 GB en disco y la propia documentacion lo recomienda para equipos con 8 GB de memoria unificada, lo que permite ejecutar una tarea de traduccion profesional en un portatil Apple sin GPU dedicada. Segun Tencent, frente a Hy-MT2 el modelo reduce un 43% los errores de traduccion, un 74% las omisiones o anadidos y un 40% los fallos de seguimiento de instrucciones, y afirman que incluso la variante de 1.8B supera a servicios comerciales como Microsoft Translator y Qwen-MT-Flash en traduccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hunyuan v1 dense (transformer denso, 32 capas) |
| Parametros totales | 1.8B (etiqueta del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entradas de hasta ~8K tokens; hasta 4096 tokens nuevos generados (recomendacion de Tencent) |
| Tipos de cuantizacion | 4-bit affine, group 64 (MLX); existe tambien un build de 8-bit |
| Idiomas soportados | ~100 idiomas y dialectos (documentado en la model card del modelo base; el listado de idiomas no esta detallado en la ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), repositorio de 1.0 GB |

## Arquitectura y entrenamiento

Hy-MT3-1.8B es un transformer denso de 32 capas, identificado en la metadata con la arquitectura `hunyuan_v1_dense`, orientado exclusivamente a traduccion automatica multilingue. El build de NetProjects no reentrena el modelo: toma la revision `57bf8ed` de `tencent/Hy-MT3-1.8B`, la convierte con `mlx-lm` y aplica cuantizacion affine de 4 bits con grupos de 64. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos detalles corresponden al informe tecnico de Tencent (arXiv 2611.27673), que no se reproduce en la ficha.

La validacion del build se documenta de forma concreta: se verificaron las hashes SHA-256 de todos los archivos del revision fijado; la concordancia del token mas probable frente a bf16 fue del 100.0% en el build de 8 bits y del 93.4% en el de 4 bits (211 posiciones evaluadas); y la prueba de humo de traduccion (10 prompts hacia griego, chino, japones, aleman, frances, espanol, arabe y ruso, y desde griego y chino hacia ingles) supero 10/10. La model card incluye plantillas de prompt para listas de terminologia, estilo obligatorio, preferencias personales y traduccion de datos estructurados (JSON, XML) con delimitadores.

## Capacidades

- Traduccion automatica entre aproximadamente 100 idiomas y dialectos, con soporte de scripts no latinos (griego, chino, japones, arabe, ruso) segun las pruebas documentadas.
- Traduccion de datos estructurados (JSON, XML) preservando delimitadores.
- Seguimiento de instrucciones de formato: salida solo con la traduccion, sin explicaciones adicionales.
- Soporte de listas de terminologia mediante plantillas de prompt del tipo `term` se traduce como `translation`.
- Control de estilo y preferencias del usuario mediante prompts de sistema o de usuario (el modelo no tiene system prompt por defecto).
- Capacidad de manejar entradas de hasta unos 8K tokens y generar hasta 4096 tokens nuevos.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento agente en la informacion disponible.

## Casos de uso

- Traduccion local en portatil Apple: con un peso de 1.0 GB y las 10/10 de la prueba de humo, se puede traducir documentos y correos en un Mac de 8 GB sin conexion a servicios externos ni coste por token.
- Traduccion de documentacion tecnica con terminologia controlada: las plantillas de lista de terminos permiten fijar equivalencias recurrentes y evitar traducciones divergentes a lo largo de un manual.
- Traduccion de datos estructurados en pipelines de software: la preservacion de delimitadores en JSON y XML permite traducir cadenas de interfaces de localizacion sin romper la sintaxis.
- Atencion al cliente multilingue: la ventana de entrada de ~8K tokens admite historiales de conversacion largos y el prompt de solo traduccion reduce explicaciones no deseadas en la salida.
- Localizacion de contenidos editoriales: la combinacion de unos 100 idiomas, incluidos griego, rumano, hungaro y lenguas nordicas y balticas, cubre mercados que los modelos de traduccion pequenos suelen omitir.
- Traduccion por lotes en investigacion: la API de Python de `mlx-lm` y el servidor compatible con OpenAI (`mlx_lm.server`) permiten automatizar evaluaciones de traduccion con temperatura 0.7, top_p 0.6 y top_k 20, los ajustes recomendados por Tencent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU) en la informacion disponible. Los unicos datos cuantitativos publicados son los de Tencent sobre Hy-MT3 frente a Hy-MT2 y los de validacion del build de NetProjects:

| Metrica | Resultado |
|---|---|
| Reduccion de errores de traduccion frente a Hy-MT2 (Tencent) | 43% menos |
| Reduccion de omisiones o anadidos frente a Hy-MT2 (Tencent) | 74% menos |
| Reduccion de errores de seguimiento de instrucciones frente a Hy-MT2 (Tencent) | 40% menos |
| Concordancia del siguiente token con bf16 (build 4-bit) | 93.4% sobre 211 posiciones |
| Concordancia del siguiente token con bf16 (build 8-bit) | 100.0% |
| Prueba de humo de traduccion (4-bit) | 10/10 |
| Prueba de humo de traduccion (8-bit y bf16) | 10/10 |

## Requisitos de hardware

- Memoria unificada recomendada en Mac: 8 GB o mas para el build de 4 bits (1.0 GB de descarga); la documentacion recomienda dejar al menos unos 2 GB libres sobre el pico medido para documentos largos.
- Tamano en disco: 1.0 GB (4-bit) frente a 1.9 GB (8-bit) y 4.2 GB (7B 4-bit), segun la tabla de seleccion de builds del autor.
- GPU compatibles: Apple Silicon exclusivamente (M1, M2, M3, M4, M5); las pruebas se realizaron en un MacBook Pro con M5 Max y 128 GB con `mlx-lm` 0.32.2.
- Cabe en GPU consumer: si, en cualquier Mac con 8 GB o mas de memoria unificada; no es ejecutable en GPUs NVIDIA o AMD mediante este build, que es especifico de MLX.
- Opciones de despliegue: `mlx_lm.generate` por linea de comandos, API de Python de `mlx-lm` y servidor compatible con OpenAI mediante `mlx_lm.server --port 8000`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajustes de generacion recomendados por Tencent: temperatura 0.7, top_p 0.6, top_k 20, penalizacion de repeticion 1.05, hasta 4096 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Tamano | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|---|
| Hy-MT3-1.8B-MLX-4bit (este) | 1.8B | MLX 4-bit | 1.0 GB | Apache-2.0 | Apple Silicon | 93.4% concordancia con bf16 |
| Hy-MT3-1.8B-MLX-8bit | 1.8B | MLX 8-bit | 1.9 GB | Apache-2.0 | Apple Silicon | 100.0% concordancia, recomendado por el autor |
| Hy-MT3-7B (builds MLX 4/6/8-bit) | 7B | MLX 4-8-bit | 4.2-8.0 GB | Apache-2.0 | Apple Silicon | Mayor fidelidad, requiere 8-16 GB |
| Hy-MT3-30B-A3B (MoE) | 30B totales, 3B activos (segun el nombre) | MLX 4-8-bit | 16.9-32.0 GB | Apache-2.0 | Apple Silicon | Mayor calidad, requiere 32 GB+ |
| Microsoft Translator, Qwen-MT-Flash | No disponible | Servicio/API | No aplica | No disponible | Nube | Tencent afirma que el 1.8B supera a ambos en traduccion general |

## Limitaciones y advertencias

- Modelo especializado en traduccion: no se documentan capacidades de vision, audio, tool calling ni razonamiento agente, por lo que no debe usarse como modelo generalista.
- La cuantizacion de 4 bits introduce divergencias medibles: un 6.6% de posiciones con token distinto frente a bf16; para usos sensibles a la fidelidad linguistica, el build de 8 bits (1.9 GB) mantiene el 100.0% de concordancia.
- La longitud de contexto practica es moderada (entradas de hasta ~8K tokens y hasta 4096 tokens generados); los documentos extensos deben trocearse.
- La lista completa de idiomas soportados no esta detallada en la ficha; las pruebas de humo se limitaron a griego, chino, japones, aleman, frances, espanol, arabe y ruso.
- El modelo no tiene system prompt por defecto; las instrucciones de formato deben ir en el prompt de usuario, como en los ejemplos del autor.
- Riesgo de alucinacion en textos muy tecnicos o con terminologia fuera de las listas de terminos proporcionadas; las plantillas de terminologia amortiguan este riesgo pero no lo eliminan.
- La licencia es Apache-2.0, la misma que el modelo base; el archivo `LICENSE.txt` es el de Tencent sin cambios y el autor pide citar el trabajo original.
- El build es exclusivo de Apple Silicon mediante MLX; no es directamente portable a GPUs NVIDIA/AMD ni a servidores Linux sin GPU Apple.
- El recuento de parametros aparece sin verificar en la metadata de Hugging Face y no se garantiza el tamano de pesos a partir de el; el tamano real del repositorio es 1.0 GB.
- NetProjects no esta afiliado a Tencent; el mantenimiento y la correccion del build dependen de NetProjects, no del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Build de 8 bits recomendado: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build 7B 4-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build 7B 6-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build 7B 8-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build 30B-A3B 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build 30B-A3B 6-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 30B-A3B 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
- Informe tecnico de Tencent: arXiv 2611.27673
