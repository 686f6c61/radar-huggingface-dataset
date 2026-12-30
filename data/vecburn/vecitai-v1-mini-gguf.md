# Vecburn/VecitAI-V1-Mini-GGUF

## Resumen
VecitAI-V1-Mini-GGUF es la coleccion de versiones cuantizadas en formato GGUF del modelo VecitAI-V1-Mini, un transformer de arquitectura Llama con 99 millones de parametros desarrollado desde cero por Vecburn. El repositorio, publicado en Hugging Face, incluye 34 ficheros de pesos que cubren desde la referencia en FP32 hasta cuantizaciones experimentales de 1 bit, todas generadas con llama.cpp build b13810 a partir de la exportacion estandar de Transformers del modelo base.

El modelo no es un chatbot de proposito general. Su autor documenta explicitamente que esta muy poco entrenado, con apenas 8,39 millones de tokens de preentrenamiento, y que su alcance se limita a hechos de identidad propios de VecitAI, saludos breves, matematicas con plantilla y Python sencillo. Es relevante ahora como caso practico de pipeline completo de cuantizacion en llama.cpp sobre un modelo pequeno, y como ejemplo de los limites reales de las cuantizaciones de muy bajo bit en modelos de menos de 100 millones de parametros.

El modelo esta orientado a experimentacion con llama.cpp y con el ecosistema GGUF en hardware muy modesto, dado que la variante recomendada Q4_K_M ocupa unos 66 MB en disco. Los datos de contexto, idiomas soportados y licencia no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama |
| Parametros totales | 99 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el imatrix se calculo a contexto 512) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, Q2_K_S, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q2_0, TQ2_0, TQ1_0, PTQ1_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con llama.cpp build b13810) |

## Arquitectura y entrenamiento
VecitAI-V1-Mini es un transformer de arquitectura Llama con 99 millones de parametros y un ancho de capa feed-forward de 2112. El modelo base Vecburn/VecitAI-V1-Mini se exporto desde Transformers y se convirtio a GGUF con llama.cpp build b13810, que tambien genero las 34 variantes de cuantizacion.

El entrenamiento documentado es muy limitado: 8,39 millones de tokens de preentrenamiento, lo que explica que el autor lo describa como un modelo fuertemente subentrenado y no apto como chat general. Parte de las cuantizaciones de bajo bit se generaron con matriz de importancia (imatrix) calculada con llama-imatrix a partir de los textos de entrenamiento y validacion de SFT y del README del proyecto, con 202 fragmentos a contexto 512. Las variantes con imatrix son Q2_K_S, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S; el resto, incluidas IQ4_NL, IQ4_XS, IQ3_M e IQ3_S, se construyeron directamente sin imatrix. No se menciona uso de RLHF ni DPO.

## Capacidades
- Generacion de texto basica en modo completado, con resultados reconocibles para prompts cortos y de plantilla.
- Respuesta a hechos de identidad de VecitAI y Vecburn, con saludos breves entrenados.
- Aritmetica con plantilla, segun la descripcion del autor.
- Generacion de codigo Python sencillo.
- Compatibilidad con llama.cpp y su plantilla de chat integrada en el GGUF, que requiere el flag `--jinja` para aplicarse correctamente.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso
- Verificacion de pipelines de cuantizacion en llama.cpp: el repositorio permite reproducir y comparar 34 variantes de cuantizacion sobre un unico modelo de 99 M, lo que facilita medir el impacto de cada tipo en el mismo prompt de control.
- Pruebas de integracion y pruebas unitarias de servidores de inferencia: con ficheros de entre 34 MB y 396 MB, se puede desplegar el modelo en contenedores de CI para validar endpoints, plantillas de chat y flags como `--jinja` sin consumo relevante de memoria.
- Demostraciones educativas de GGUF e imatrix: el autor documenta que 9 cuantizaciones usaron matriz de importancia, lo que permite ilustrar en clase como `llama-imatrix` afecta a la calidad en bits bajos.
- Validacion de conversion de tokenizador: los checks del autor comparan los IDs de `llama-tokenize` con el tokenizer de Hugging Face sobre 5 cadenas para el fichero F16, util para depurar discrepancias de tokenizacion en herramientas propias.
- Seleccion empirica de cuantizacion: los resultados de la prueba de humo de identidad muestran que Q2_0 da una respuesta incorrecta y que TQ1_0 y TQ2_0 acortan la respuesta, lo que sirve como guia practica de que tipos evitar en modelos de este tamano.
- Ejecucion en hardware de muy baja capacidad: los ficheros Q4_K_M (aproximadamente 66 MB) o Q3_K_S (aproximadamente 51 MB) permiten ejecutar inferencia en telefonos, Raspberry Pi o contenedores sin GPU, aunque la calidad del modelo base ya es muy limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion citada es una prueba de humo de identidad con el prompt `Who are you?`, en la que el fichero F16 y el Q4_K_M replican la respuesta de Hugging Face con la plantilla de chat exacta y `repetition_penalty=1.05`. Sin `--jinja`, el autor reporta que la salida fue `ary is the founder of Vecburn and VecitAI.` en lugar de la respuesta entrenada. En esa misma prueba, Q2_0 produjo una respuesta incorrecta y TQ1_0 y TQ2_0 una respuesta acortada.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el fichero F32 ocupa 396.598.560 bytes y el Q4_K_M, 66.478.016 bytes.
- GPU recomendadas: no disponible, ya que el modelo cabe en cualquier GPU y en CPU sin aceleracion.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 0,5 GB de memoria libre, incluidas graficas integradas; tambien en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-completion` (se recomienda `--jinja` para activar la plantilla de chat del GGUF) y cualquier herramienta compatible con GGUF; el repositorio no documenta despliegues con vLLM ni TGI.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares
No se dispone de datos suficientes para una comparativa numerica. A continuacion se indican los aspectoss documentados frente a alternativas de tamano comparable, con datos no disponibles donde no hay fuente.

| Aspecto | VecitAI-V1-Mini-GGUF | SmolLM2-135M (referencia externa) | Qwen2.5-0.5B (referencia externa) |
|---|---|---|---|
| Parametros | 99 M | 135 M | 500 M |
| Contexto | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| Formatos GGUF | 34 variantes | disponible en el ecosistema | disponible en el ecosistema |
| Datos de entrenamiento | 8,39 M tokens | no disponible en esta ficha | no disponible en esta ficha |
| Licencia | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| Uso como chat general | no apto segun el autor | no disponible en esta ficha | no disponible en esta ficha |

La comparativa con los modelos externos se incluye solo como referencia de categoria; los datos de esos modelos no provienen de la informacion suministrada y no deben tomarse como verificados en esta ficha.

## Limitaciones y advertencias
- Modelo fuertemente subentrenado: 8,39 millones de tokens de preentrenamiento, insuficientes para el uso como chatbot de proposito general.
- Riesgo elevado de alucinacion y respuestas incoherentes fuera de los dominios entrenados (identidad, saludos, aritmetica con plantilla y Python sencillo).
- Las cuantizaciones de muy bajo bit (IQ1_*, IQ2_*, Q2_0, TQ*, PTQ1_0) son experimentales y degradan la calidad; el autor documenta fallos concretos en la prueba de identidad con Q2_0, TQ1_0 y TQ2_0.
- Requiere activar la plantilla de chat con `--jinja` en llama.cpp; sin ese flag las respuestas son incorrectas.
- No se puede generar Q1_0 porque el ancho feed-forward (2112) no es divisible por 128 y llama.cpp no tiene alternativa para ese tipo; MXFP4_MOE no aplica por no ser un modelo MoE.
- Licencia no disponible: no hay base documentada para autorizar uso comercial.
- Idiomas soportados no disponibles; no hay evidencia de soporte multilingue.
- Longitud de contexto no disponible; el imatrix se calculo a 512 tokens, lo que sugiere un contexto de entrenamiento corto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion externa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Vecburn/VecitAI-V1-Mini-GGUF
- Modelo base: https://huggingface.co/Vecburn/VecitAI-V1-Mini
- Herramienta de cuantizacion: llama.cpp (build b13810 citado en la model card)
- Papers, blogs y demos adicionales: no disponible
