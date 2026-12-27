# tinyopsec/PYRAX-2.5-GGUF

## Resumen
PYRAX-2.5-GGUF es la distribucion cuantizada en formato GGUF del modelo de codigo ZYR3/PYRAX-2.5, un ajuste fino de 4.022.468.096 parametros (aproximadamente 4B) derivado de Qwen/Qwen3-4B-Instruct-2507. Lo publica el usuario tinyopsec el 27 de diciembre de 2026 bajo licencia Apache 2.0 y esta orientado a la generacion de funciones Python a partir de una descripcion y a la correccion de errores, incluidos parches que abarcan varios archivos. El modelo hereda de la base Qwen3 la etiqueta de familia qwen3 y una ventana de contexto de 262.144 tokens, lo que resulta poco habitual en un modelo de este tamano y lo hace interesante para tareas de refactorizacion sobre repositorios completos sin trocear el codigo en exceso. La publicacion en GGUF es relevante porque permite ejecutar el modelo con llama.cpp, llama-cpp-python, LM Studio u Ollama en hardware de consumo, con cuantizaciones que van de 16 a 2 bits y archivos de entre 8,05 GB y 1,67 GB. El repositorio tiene actualmente 0 descargas y 0 likes, y ocupa 24,8 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de la familia Qwen3 (segun la model card, heredada de Qwen/Qwen3-4B-Instruct-2507); el detalle interno de capas y atencion no consta en la informacion disponible |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica: no se indica que sea un modelo MoE |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | F16 (16 bits, 8,05 GB), Q8_0 (8 bits, 4,28 GB), Q6_K (6 bits, 3,31 GB), Q5_K_M (5 bits, 2,89 GB), Q4_K_M (4 bits, 2,50 GB), Q3_K_M (3 bits, 2,08 GB), Q2_K (2 bits, 1,67 GB) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base ZYR3/PYRAX-2.5 no incluidos en este repositorio) |

## Arquitectura y entrenamiento
La model card indica que PYRAX-2.5 es un modelo de codigo de 4B de la familia Qwen3, ajustado sobre Qwen/Qwen3-4B-Instruct-2507, y que la version publicada en este repositorio es una cuantizacion GGUF del ajuste fino ZYR3/PYRAX-2.5. La arquitectura corresponde, por tanto, a un transformer decodificador con parametros densos, con una ventana de contexto de 262.144 tokens y comportamiento conversacional (etiquetas `conversational` y `text-generation` en el Hub). No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras tecnicas de alineamiento posteriores al ajuste fino.

Tampoco consta informacion sobre innovaciones tecnicas adicionales propias del ajuste (decodificacion especulativa, atencion lineal, modos de razonamiento) mas alla de las heredadas del modelo base Qwen3-4B-Instruct-2507. La model card recomienda usar decodificacion greedy (temperatura 0) para generacion de codigo y los valores por defecto de Qwen para chat (temperatura 0,7, top_p 0,8, top_k 20), asi como presupuestos de 2.048 a 4.096 tokens nuevos para correcciones multiarchivo y problemas complejos.

## Capacidades
- Generacion de codigo Python a partir de una descripcion en lenguaje natural.
- Correccion de errores, incluidos parches que afectan a varios archivos.
- Generacion de texto conversacional sobre codigo y explicaciones tecnicas.
- Contexto extendido de 262.144 tokens para introducir archivos completos o repositorios medianos.
- Uso en modo conversacional (`create_chat_completion` en llama-cpp-python, chat templates en Ollama y LM Studio).
- Soporte de los parametros de muestreo habituales: temperatura, top_p, top_k.
- No consta soporte de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- No consta soporte de vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo en ingles.

## Casos de uso
- Generacion de funciones Python en desarrollo: el modelo escribe funciones a partir de una descripcion breve; con temperatura 0 ofrece salidas deterministas adecuadas para integrarlas en plantillas o pruebas automaticas.
- Correccion de errores en un archivo concreto: se le facilita el codigo y la traza de error; los 262.144 tokens de contexto permiten pasar el archivo completo sin recortes y obtener un parche directamente aplicable.
- Correcciones multiarchivo: la model card contempla parches que abarcan varios archivos con un presupuesto de 2.048 a 4.096 tokens nuevos; encaja en revisiones sobre repositorios pequenos o medianos.
- Asistente integrado en pipelines de CI/CD: la cuantizacion Q4_K_M (2,50 GB) se ejecuta con llama-cpp-python en un contenedor con CPU o GPU modesta; se usaria como paso de analisis de fallos de test para proponer parches antes de la revision humana.
- Entorno local de desarrollo sin GPU dedicada: con Q2_K (1,67 GB) o Q3_K_M (2,08 GB) el modelo cabe en equipos de consumo y con llama.cpp o LM Studio ofrece autocompletado y explicaciones de codigo sin enviar datos a la nube.
- Despliegue en Ollama o LM Studio: la model card incluye Modelfile y ajustes por defecto; es util para prototipado rapido de asistentes de codigo sobre Python con un system prompt fijado.
- Analisis de fragmentos largos de codigo: la ventana de 262.144 tokens permite cargar varios archivos de un proyecto pequeno y pedir sumarios o refactorizaciones, aunque en hardware de consumo habra que reducir `n_ctx` a valores como 8192, como muestra el ejemplo de llama-cpp-python.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM aproximada para inferencia (considerando solo pesos, sin cache KV): 8,05 GB en F16, 4,28 GB en Q8_0, 3,31 GB en Q6_K, 2,89 GB en Q5_K_M, 2,50 GB en Q4_K_M, 2,08 GB en Q3_K_M y 1,67 GB en Q2_K.
- Con contexto real de 8.192 a 32.768 tokens hay que anadir la cache KV; el ejemplo oficial de llama-cpp-python usa `n_ctx=8192`, muy por debajo de los 262.144 tokens maximos.
- GPU recomendadas para un despliegue con contexto amplio: A100, H100 o L40S por la memoria disponible para la cache KV; una RTX 4090 (24 GB) soporta apenas las cuantizaciones altas con margen de contexto reducido, especialmente en F16 (8,05 GB) con 32.768 tokens o menos.
- En GPU de consumo: Q4_K_M (2,50 GB) cabe con holgura en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y RTX 4090; Q2_K y Q3_K_M incluso permiten ejecucion parcial en CPU con llama.cpp.
- Opciones de despliegue documentadas en la model card: llama.cpp (`llama-cli`), llama-cpp-python, LM Studio y Ollama. No se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PYRAX-2.5-GGUF | 4,02B | 262.144 tokens | Codigo Python, correccion de errores | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-4B-Instruct-2507 (base) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Instrucciones generales, codigo | No disponible en la informacion proporcionada | Hugging Face |
| ZYR3/PYRAX-2.5 (ajuste fino original) | 4,02B | 262.144 tokens | Codigo Python, correccion de errores | Apache 2.0 | Hugging Face, safetensors |

El modelo comparado mas directo es ZYR3/PYRAX-2.5, del que este repositorio es solo una cuantizacion; frente a el, PYRAX-2.5-GGUF anade versiones comprimidas (Q8_0 a Q2_K) pero no cambia capacidades ni licencia. Frente a Qwen3-4B-Instruct-2507 la comparativa es la del ajuste fino frente a la base: no hay datos de benchmarks en la informacion disponible para cuantificar la mejora en codigo Python. Otros modelos de codigo de 4B (por ejemplo, de familias Code Llama o Mistral) no aparecen referenciados en la informacion proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado en la informacion disponible; el modelo solo esta etiquetado en ingles, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion: no hay evaluaciones publicadas; en tareas de correccion de errores conviene revisar los parches generados antes de integrarlos.
- Contexto: la ventana declarada es de 262.144 tokens, pero en consumo conviene reducir `n_ctx` (el ejemplo oficial usa 8192) para no agotar la memoria de la cache KV.
- Licencia: Apache 2.0, permisiva y compatible con uso comercial, pero cada despliegue debe cumplir tambien la licencia del modelo base Qwen3-4B-Instruct-2507, que no se detalla en la informacion disponible.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el autor no ha publicado benchmarks ni documentacion adicional sobre el ajuste fino.
- Cuantizaciones de baja precision: Q2_K y Q3_K_M pueden degradar la calidad de generacion de codigo; la propia model card recomienda Q4_K_M como equilibrio.
- En produccion: el modelo es de 4B, por lo que las tareas de razonamiento complejo y los parches que afectan a muchos archivos pueden requerir presupuestos de salida mayores o validacion manual.
- No hay soporte documentado de tool calling ni de agentes, lo que limita su integracion directa en pipelines que dependan de llamadas a herramientas.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/tinyopsec/PYRAX-2.5-GGUF
- Ajuste fino original: https://huggingface.co/ZYR3/PYRAX-2.5
- Modelo base Qwen3: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
