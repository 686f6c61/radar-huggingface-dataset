# unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b-GGUF

## Resumen

SamosaTex LaTeX fixer es un ajuste fino (LoRA) del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario unwary9532, especializado en una tarea muy concreta: reparar documentos LaTeX que no compilan aplicando el minimo numero de ediciones posible. El modelo no reescribe el texto ni reformula el contenido; se limita a sustituir las lineas erroneas por versiones corregidas, lo que lo hace util como motor de autocorreccion dentro de un editor LaTeX, en este caso el editor SamosaTex.

El modelo base es un transformer decoder-only de Qwen con 1.543.714.304 parametros (aproximadamente 1,5 mil millones), licencia Apache 2.0 y una ventana de contexto heredada de la familia Qwen2.5. El ajuste se realizo con LoRA de rango 32 sobre todas las capas lineales, usando Unsloth y TRL, durante una epoca sobre 50.000 pares sinteticos generados a partir de cuerpos LaTeX de arXiv.

Su relevancia practica es acotada pero clara: es un modelo pequeno, que cabe en cualquier GPU de consumo, disenado para una unica tarea de reparacion de codigo LaTeX. En la evaluacion del autor pasa de un 5,0% de correcciones exactas en el modelo base (zero-shot) a un 90,5% con el ajuste, lo que ilustra como un modelo de 1,5B puede superar a alternativas mucho mayores en un dominio estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA r=32 sobre capas lineales |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF (el repo contiene pesos en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo GGUF); el ajuste original se entreno como LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de 1,5B parametros. Sobre el se aplico un adaptador LoRA de rango 32 sobre todas las capas lineales, entrenado con Unsloth y TRL durante una epoca sobre 50.000 pares sinteticos, en una unica GPU T4. Los pares se construyen a partir de cuerpos LaTeX reales de arXiv (dataset EleutherAI/proof-pile-2) a los que se inyectan entre 1 y 3 errores: comandos y entornos mal escritos, llaves de mas o de menos, simbolos `$` desbalanceados, `\end{}` que no coinciden o faltan, caracteres `& _ # %` sin escapar y `\right` ausentes. Aproximadamente el 8% de las ventanas son limpias y la respuesta esperada es `NO_CHANGES`. El generador de datos es el fichero `data.py` del repositorio.

La innovacion tecnica no esta en la arquitectura sino en el formato de salida: el modelo emite cabeceras `@@ <linea>` o `@@ <primera>-<ultima>` seguidas de las lineas de reemplazo, de modo que el editor aplica parches minimos en lugar de regenerar el documento completo. El prompt de sistema fija esa restriccion de edicion minima y prohibe reformular texto. El entrenamiento es puramente supervisado (pares sinteticos); no se documenta RLHF ni DPO.

## Capacidades

- Reparacion de LaTeX que no compila mediante ediciones de linea minimas, con salida en formato de parche (`@@ linea` seguido de reemplazo).
- Deteccion de ventanas limpias: responde `NO_CHANGES` cuando no hay errores, lo que permite integrarlo como paso de validacion.
- Correccion de errores tipicos: comandos y entornos mal escritos, llaves desbalanceadas, `$` sin cerrar, `\end{}` ausente o descuadrado, caracteres especiales sin escapar y `\right` faltante.
- Procesamiento de ventanas de contexto de 20-60 lineas numeradas con los numeros de linea reales del fichero.
- Generacion de texto conversacional basica (pipeline text-generation, tag `conversational`), aunque no es su funcion principal.
- No dispone de tool calling, capacidades de agente, vision ni audio documentadas.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Autocorreccion en editores LaTeX: integrado en el editor SamosaTex, el modelo recibe una ventana de 20-60 lineas alrededor del error de compilacion y devuelve un parche que el editor aplica automaticamente, sin intervencion del usuario.
- Pre-commit hook en repositorios de papers: un script que compila el `.tex`, extrae los errores del log y envia ventanas al modelo para corregir antes de hacer commit, reduciendo iteraciones manuales de compilacion.
- Asistencia en plataformas de publicacion cientifica: correccion automatica de manuscritos enviados por autores antes de la revision editorial, limitando los cambios a errores de sintaxis para no alterar el contenido.
- Pipeline de conversion de documentos: tras convertir Markdown o HTML a LaTeX, el modelo corrige los errores de sintaxis generados por el conversor (llaves, entornos, caracteres escapados) antes de la compilacion final.
- Herramienta CLI de reparacion por lotes: procesar un directorio de ficheros `.tex` que fallan, aplicando parches linea a linea y registrando los cambios, aprovechando que el modelo cabe en GPU de consumo y puede ejecutarse en local.
- Educacion y formacion: un entorno de practicas que muestra al alumno el parche minimo que arregla su documento, util para aprender los errores sintacticos habituales de LaTeX.
- Servicio de bajo coste en produccion: al ser un modelo de 1,5B cuantizado en GGUF, puede servirse con llama.cpp u Ollama en CPU o GPU modesta, con coste por peticion muy bajo frente a modelos generalistas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre papers de arXiv reservados (held-out):

| Modelo | Corregido exactamente | Salida parseable | Entrada limpia respetada |
|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct zero-shot (n=100) | 5,0% | 92,0% | 55,6% |
| SamosaTex LaTeX fixer (n=400) | 90,5% | 100,0% | 97,3% |

"Corregido exactamente" significa que las ediciones reproducen linea por linea el fuente original de arXiv. Los resultados por tipo de error estan en `eval.json` del repositorio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-1,5 GB en cuantizacion de 4 bits, unos 3 GB en FP16 para los 1,5B parametros; el repo GGUF ocupa 2,6 GB, lo que sugiere cuantizaciones de 8 bits o superiores.
- GPU recomendadas: cualquier GPU de consumo moderna basta; T4, RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El propio autor entreno el adaptador en una unica T4.
- Cabe en GPU de consumo: si, en practicamente todas las GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF; vLLM o TGI si se sirve el modelo fusionado en safetensors; el tag `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, la inferencia en GPU de consumo deberia ser de decenas de tokens por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamosaTex LaTeX fixer (este) | 1,5B | no disponible | Reparacion LaTeX con parches minimos | Apache 2.0 | GGUF en HF |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | Modelo general de codigo e instrucciones | Apache 2.0 | safetensors y GGUF en HF |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible | Modelo general de codigo, mayor capacidad | Apache 2.0 | safetensors y GGUF en HF |

Frente al modelo base, este ajuste gana de forma clara en la tarea especifica (90,5% frente a 5,0% de correcciones exactas) pero pierde generalidad: no esta pensado para generar codigo arbitrario ni para conversacion general. Frente a un modelo mayor como Qwen2.5-Coder-7B, la ventaja es el coste y la latencia, no la capacidad bruta; no hay datos comparativos publicados entre ambos en esta tarea.

## Limitaciones y advertencias

- Solo se ha entrenado con errores sinteticos; el rendimiento ante errores reales de produccion puede ser inferior al reportado.
- No corrige errores de preambulo ni de paquetes; el autor indica que esos casos deben resolverse anadiendo el paquete correspondiente.
- Los parrafos largos en una sola linea se reemiten completos, lo que puede generar diffs grandes y ruido en el control de versiones.
- Solo soporta ingles segun la model card; el LaTeX con texto en otros idiomas puede degradar la calidad de las ediciones.
- Riesgo de alucinacion en ventanas con errores ambiguos: puede proponer parches que compilan pero alteran el contenido, aunque el prompt lo prohibe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- La fecha de creacion del repositorio (2026) y la ausencia de datos de contexto publicados obligan a verificar el comportamiento antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/EleutherAI/proof-pile-2
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
