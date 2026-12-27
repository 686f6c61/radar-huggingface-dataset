# shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF

## Resumen

Muse Q ZChip Glimmer 1.5 30B GGUF es un ajuste fino experimental en formato GGUF del modelo base shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF, desarrollado por Shafaet Brady Hussain en el marco de los proyectos TalkToAI, ZChip y ZMath. Se trata de un fine-tune solo de texto que continua un adaptador LoRA previo sobre dos GPU Tesla T4 y que actualiza las proyecciones de attention en los bloques 40 a 51, junto con 4.992 angulos de circuito para los valores de escala finales.

El propio autor lo presenta como un resultado negativo de investigacion: la perdida de desarrollo disminuyo, pero la precision en respuestas cortas tambien bajo. En una prueba de 200 preguntas con decodificacion voraz, la version anterior anotaba 144/200 y la actualizacion conjunta 139/200. Por ello, la model card recomienda autor usa la version Q5 anterior si la distribucion de preguntas se parece a la de la evaluacion.

Su relevancia es metodologica mas que de rendimiento: sirve como control para estudiar la relacion entre la perdida de entrenamiento y la exactitud en respuestas cortas, y distribuye cuantizaciones GGUF con matrices de attention en FP16 y escalas finales en FP32 para practicas locales de matematica y razonamiento logico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Muse Glimmer 1.5 30B), con adaptador LoRA aplicado en las proyecciones query, key, value y output de los bloques 40 a 51 |
| Parametros totales | 30B segun la nomenclatura del modelo; recuento de parametros sin verificar; no disponible el desglose exacto |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M y Q5_K_M; matriz de attention en FP16 y valores de escala finales en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano total del repositorio 66,2 GB |

Tamanos de descarga de los ficheros GGUF (GB decimales, sin memoria de trabajo):

| Variante | Tamano | Uso |
|---|---:|---|
| Q2_K | 12,04 GB | Precision alternativa |
| Q3_K_M | 15,15 GB | Precision alternativa |
| Q4_K_M | 18,16 GB | Precision alternativa |
| Q5_K_M | 20,77 GB | Por defecto en la aplicacion de Windows |

## Arquitectura y entrenamiento

El modelo parte de Meta Muse Glimmer 1.5 30B y aplica un ajuste fino sobre un adaptador Muse Q previo, entrenado en dos GPU Kaggle Tesla T4. El experimento actualiza las proyecciones query, key, value y output de los bloques 40 a 51 (3.391.488 parametros de attention) y aprende 4.992 angulos de circuito para 832 grupos de ocho valores de escala finales. Todas las 48 matrices de attention entrenadas permanecen en FP16 y los 6.656 valores finales de escala en FP32, mientras que el resto de los pesos se comprimen con la receta de cuantizacion mixta propia de cada variante.

El hallazgo central del autor es que la perdida de desarrollo bajo mientras la precision en respuestas cortas tambien descendio. En la comparativa Q5 con 200 preguntas, decodificacion voraz y limite de 24 tokens por respuesta, la configuracion de attention actualizada obtiene 139/200 frente a 144/200 de la anterior; el cambio de attention explica la bajada y el entrenamiento de las escalas no altero las calificaciones en ninguna de las dos configuraciones. El articulo adjunto describe reemplazos controlados en memoria sobre el modelo original y no establece una mejora general. El modelo esta etiquetado como experimental y texto unicamente; la entrada de imagen queda fuera del estudio. No consta informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con plantilla de chat conversacional.
- Razonamiento matematico y logico de respuesta corta, orientado a dominios de simulacion cuantica y ZMath segun las etiquetas del modelo.
- Calculo aritmetico complementario en la aplicacion ZChip de Windows: el motor ZMath resuelve expresiones como "38 * 57" localmente antes de cargar el modelo.
- Verificacion de integridad de pesos en la aplicacion ZChip: compara las escalas entrenadas en cada decision de token y las matrices antes de mostrar una respuesta; si detecta cambios regarga una vez desde el fichero verificado.
- Uso como peso GGUF en lectores compatibles con la arquitectura Muse Glimmer y su plantilla de chat (solo el modelo, sin calculadora ni comprobaciones en vivo).
- Compatible con endpoints conversacionales.
- No incluye tool calling, function calling, agentes, modo de razonamiento explicito, vision, audio ni capacidades multilingues segun la informacion disponible.

## Casos de uso

- Evaluacion de metodologia de fine-tuning: sirve como control para medir el desacople entre perdida de entrenamiento y exactitud en respuestas cortas, replicando la comparativa 200 preguntas / 144 frente a 139 con decodificacion voraz.
- Practica local de matematicas y aritmetica: mediante la aplicacion ZChip en Windows x64, el motor ZMath resuelve operaciones como "38 * 57" sin Python, API key ni instalacion separada de ZMath, y despues el modelo responde preguntas breves.
- Experimentos de investigacion sobre escalas de salida: el modelo aprende 4.992 angulos de circuito para 832 grupos de ocho valores de escala finales, util para estudiar el efecto de escalas entrenadas en attention.
- Punto de partida para nuevos adaptadores: el adaptador previo ya actualiza proyecciones de attention en los bloques 40 a 51, y el mismo esquema de entrenamiento sobre GPU T4 se puede reutilizar para continuar el ajuste.
- Analisis de cuantizacion mixta: las variantes Q2_K, Q3_K_M, Q4_K_M y Q5_K_M comparten matrices de attention en FP16 y escalas en FP32, por lo que permiten comparar recetas de compresion sobre el mismo modelo.
- Verificacion de integridad en pipelines de despliegue de GGUF: la aplicacion ZChip comprueba las escalas y matrices entrenadas antes de mostrar cada respuesta y recarga el fichero verificado ante cambios en los bytes, un patron reutilizable en despliegues locales auditables.
- Exploracion de razonamiento logico y matematico en ingles con respuestas cortas de hasta 24 tokens, la configuracion usada en la evaluacion del autor.

## Benchmarks y rendimiento

La model card incluye una comparativa Q5 con 200 preguntas, decodificacion voraz y limite de 24 tokens por respuesta:

| Comparativa Q5 en vivo | Correctas / 200 | Matematicas / 40 | Logica / 40 |
|---|---:|---:|---:|
| Muse Q anterior | 144 | 15 | 31 |
| Attention anterior con escalas aprendidas | 144 | 15 | 31 |
| Attention actualizada sola | 139 | 13 | 31 |
| Attention actualizada con escalas aprendidas | 139 | 13 | 31 |

Conclusion del autor: el cambio de attention explica el descenso de totales y entrenar las escalas no modifico las calificaciones en ninguna de las dos configuraciones de attention. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Tamano de los ficheros de descarga, sin contar memoria de trabajo: 12,04 GB (Q2_K), 15,15 GB (Q3_K_M), 18,16 GB (Q4_K_M) y 20,77 GB (Q5_K_M).
- Para Q5_K_M: aproximadamente 21 GB solo de pesos; el propio autor pide espacio adicional para el sistema operativo, el contexto y los buffers de inferencia. Mi estimacion es que se necesitan al menos 21-23 GB de VRAM o memoria unificada solo para el modelo, mas el contexto.
- El entrenamiento del ajuste se realizo en dos GPU Kaggle Tesla T4 (16 GB cada una); no se especifica la configuracion de inferencia.
- GPU recomendadas: no dispone de datos de VRAM medidas ni de GPU recomendadas por el autor; por tamano del fichero, Q2_K y Q3_K_M son las unicas variantes plausibles en GPU de consumo con 16 GB de VRAM (RTX 4060 Ti, RTX 4070 Ti Super, RTX 4080), y Q5_K_M no cabe en una GPU de consumo tipica de 24 GB (RTX 3090, RTX 4090) sin offload parcial de capas.
- Opciones de despliegue: llama.cpp (lector compatible con Muse Glimmer y su plantilla de chat), aplicacion ZChip para Windows x64 con soporte Vulkan, y la variante llamada "llama-cpp" en las etiquetas; se estudia el soporte de Vulkan en la aplicacion. Dispone de pasos de busqueda: no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Cuantizacion mixta con las 48 matrices de attention en FP16 y los 6.656 valores finales de escala en FP32, lo que fija un suelo de precision que afecta a la huella de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Q ZChip Glimmer 1.5 30B GGUF | 30B (recuento sin verificar) | no disponible | 139/200 en la prueba de 200 preguntas | Apache 2.0 | Hugging Face, GGUF Q2/Q3/Q4/Q5 |
| Muse Q anterior (shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF) | 30B | no disponible | 144/200 en la misma prueba | Apache 2.0 | Hugging Face, GGUF |
| Meta Muse Glimmer 1.5 30B | 30B | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es la version Muse Q anterior del mismo autor, que supera al presente modelo en 5 respuestas correctas totales y 2 en matematica con la misma decodificacion. Los datos de Meta Muse Glimmer 1.5 30B, el modelo base, no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en el objetivo: la actualizacion reduce las respuestas correctas de 144/200 a 139/200 y la precision en matematicas de 15/40 a 13/40; el propio autor recomienda la version Q5 anterior.
- Desacople entre perdida y rendimiento: la perdida de entrenamiento descendio sin mejorar la exactitud, por lo que no es un indicador fiable de calidad para este ajuste.
- Etiqueta experimental: se distribuye como resultado de investigacion, no como modelo validado para produccion.
- Solo ingles y solo texto; sin capacidades multilingues ni de vision, y la entrada de imagen queda explicitamente fuera del estudio.
- Evaluacion limitada: la comparativa se basa en 200 preguntas con decodificacion voraz y un maximo de 24 tokens, lo que no representa tareas abiertas de generacion larga.
- Comprobaciones de integridad acotadas: verifican pesos y matrices entrenadas, no la veracidad de la respuesta; un fichero danado en disco requiere una descarga limpia.
- Dependencia de recetas: matrices de attention en FP16 y escalas en FP32 fijan un minimo de precision; una receta de compresion distinta puede cambiar tanto la salida como la velocidad.
- El modelo base declara un tamano de 30B en la nomenclatura, pero el recuento de parametros no esta verificado; no se infiere el tamano real de los pesos a partir de esa cifra.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el estado experimental y la falta de evaluacion independiente desaconsejan su uso directo en produccion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos automatizados que dependan de esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF
- Modelo base en HF: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF
- Modelo Meta Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Articulo (PDF): https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/blob/main/paper.pdf
- Articulo (texto): https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/blob/main/paper.md
- Sumas de verificacion: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
- Manifiesto de verificacion: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/blob/main/verification-manifest.json
- Aplicacion ZChip (Windows x64): https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/resolve/main/ZChip-Windows-x64.zip?download=true
- GGUF Q5_K_M: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/resolve/main/Muse-Q-ZChip-Glimmer-1.5-30B-Q5_K_M.gguf?download=true
- GGUF Q4_K_M: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/resolve/main/Muse-Q-ZChip-Glimmer-1.5-30B-Q4_K_M.gguf?download=true
- GGUF Q3_K_M: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/resolve/main/Muse-Q-ZChip-Glimmer-1.5-30B-Q3_K_M.gguf?download=true
- GGUF Q2_K: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF/resolve/main/Muse-Q-ZChip-Glimmer-1.5-30B-Q2_K.gguf?download=true
- Autor (ORCID): https://orcid.org/0009-0003-3420-7544
- TalkToAI: https://talktoai.org/
- ZChip (GitHub): https://github.com/ResearchForumOnline/ZChip
- ZMath Code (GitHub): https://github.com/ResearchForumOnline/ZMath-Code
