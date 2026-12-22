# ynashat/Zill-Core-4B-GGUF

## Resumen

Zill Core 4B v1 es un ajuste fino (fine-tune) en arabe egipcio de Huihui-Qwen3.5-4B-abliterated, que a su vez deriva de Qwen3.5-4B de Alibaba (licencia Apache-2.0). Lo desarrolla un unico desarrollador independiente (ynashat) y se distribuye en formato GGUF cuantizado Q4_K_M, pensado para ejecutarse en dispositivos moviles sin conexion a internet. El modelo no se entrena desde cero: hereda la arquitectura y el conocimiento base de Qwen3.5-4B y anade un ajuste orientado a conversacion en arabe egipcio, con respuestas mas calidas y uso natural de emojis.

La propuesta de valor es un asistente conversacional pequeno, bilingue (arabe y ingles), con soporte de tool calling y razonamiento escrito en arabe. Segun las pruebas propias del autor, alcanza un 57,9 en MMLU en arabe egipcio, un 89,2 en matematicas en ingles y un 99,2 % de acierto al elegir la herramienta correcta. Es una version beta: el propio autor advierte de que puede inventar hechos y de que el rendimiento en matematicas en arabe egipcio ha bajado respecto a la version 0.9.

El modelo es relevante porque cubre un nicho poco atendido: inferencia local en arabe egipcio sobre hardware modesto, con cuantizacion Q4_K_M y un tamano de repositorio de 5,5 GB. La etiqueta de parametros no esta verificada y no debe usarse para inferir el tamano real de los pesos ni la VRAM necesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-4B; no se detalla en la model card) |
| Parametros totales | no disponible (etiqueta de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso fija `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | arabe (ar), ingles (en); enfasis en arabe egipcio |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-4B. Se sabe que Zill Core 4B v1 es un fine-tune de Huihui-Qwen3.5-4B-abliterated, una variante "abliterated" (con refusals reducidos) del Qwen3.5-4B de Alibaba. El autor indica que gran parte de los datos de entrenamiento es sintetica, generada y filtrada con modelos Gemma 4 y Qwen. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Como innovaciones destacables, la model card menciona que el modelo escribe su razonamiento en arabe (etiquetas think) en el 98,4 % de las pruebas de matematicas en arabe, y que mejora la seleccion de herramientas y la correccion de argumentos respecto a la version 0.9. Las etiquetas de metrica poetica arabe del dataset de entrenamiento provienen de MetRec (CC BY 4.0, Al-shaibani, Alyafeai y Ahmad, 2020).

## Capacidades

- Generacion de texto conversacional en arabe egipcio e ingles, con tono calido y uso natural de emojis en algunas respuestas.
- Razonamiento con etiquetas think escritas en arabe (98,4 % en las pruebas de matematicas en arabe del autor).
- Matematicas: 89,2 en el test de matematicas en ingles y 77,2 en el de arabe egipcio (pruebas propias del autor).
- Tool calling / function calling: 99,2 % de acierto al elegir la herramienta correcta y 96,8 % en argumentos correctos.
- Capacidades multilingues limitadas a arabe (con foco en egipcio) e ingles.
- Comportamiento mas prudente ante preguntas sobre entidades inexistentes en una comprobacion manual pequena (no es un benchmark).
- Entrada de imagen: no probada segun la model card.

## Casos de uso

- Asistente conversacional offline en movil: el modelo esta pensado para ejecutarse en el telefono sin conexion, con cuantizacion Q4_K_M y una ventana configurada de 4096 tokens en el ejemplo de `llama-server`.
- Atencion al cliente en arabe egipcio: puede gestionar conversaciones multi-turno en dialecto egipcio con respuestas naturales y uso de emojis, adecuado para canales de mensajeria.
- Agentes con tool calling: el 99,2 % de acierto en seleccion de herramienta lo hace util para pipelines donde el modelo decide que funcion invocar y con que argumentos.
- Tutoria de matematicas en ingles: con 89,2 en el test de matematicas en ingles, sirve para explicar ejercicios y resolver problemas paso a paso.
- Razonamiento en arabe: al escribir las etiquetas think en arabe en el 98,4 % de los casos, es adecuado para aplicaciones educativas que quieran mostrar el razonamiento en ese idioma.
- Prototipado local de chat bilingue ar/en: el formato GGUF permite desplegarlo con llama.cpp, Ollama o llama-server en equipos sin GPU dedicada.
- Filtrado y generacion de texto sintetico en arabe egipcio: su ajuste en dialecto lo hace util para aumentar datasets en ese registro.

## Benchmarks y rendimiento

Pruebas propias del autor, antes de la cuantizacion:

| Metrica | Zill Core 4B 0.9 | Zill Core 4B v1 |
|---|---|---|
| MMLU en arabe egipcio | 56,5 | 57,9 |
| Matematicas en arabe egipcio | 85,3 | 77,2 (peor) |
| Matematicas en ingles | 88,4 | 89,2 |
| Razonamiento escrito en arabe (matematicas en arabe) | 99,6 % | 98,4 % |
| Herramienta correcta elegida | 98,0 | 99,2 |
| Argumentos de herramienta correctos | 96,5 | 96,8 |

No se han publicado resultados de benchmarks estandar (MMLU global, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones internas del autor, no comparables directamente con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 5,5 GB y la unica cuantizacion publicada es Q4_K_M; la etiqueta de parametros no esta verificada y no debe usarse para estimar el tamano de los pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el autor indica que el modelo esta pensado para ejecutarse en movil sin conexion, lo que sugiere que cabe en hardware de gama baja, pero no se dan cifras concretas.
- Opciones de despliegue: llama.cpp / llama-server (ejemplo del autor: `llama-server -m Zill-Core-4B-v1-Q4_K_M.gguf --jinja -c 4096`), Ollama y cualquier runtime compatible con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zill Core 4B v1 | no disponible (etiqueta sin verificar) | no disponible | Apache-2.0 | GGUF en Hugging Face | Fine-tune en arabe egipcio, beta |
| Huihui-Qwen3.5-4B-abliterated | no disponible | no disponible | no disponible | Hugging Face | Modelo base directo, sin ajuste en arabe egipcio |
| Qwen3.5-4B | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo original de Alibaba |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Version beta: el autor advierte de que puede inventar hechos; hay que verificar nombres, fechas, libros e historia.
- Matematicas en arabe egipcio mas debiles que en la version 0.9 (77 frente a 85 en la prueba del autor).
- No identifica de forma fiable los metros de la poesia arabe (5 % en la prueba del autor).
- Poemas y relatos son debiles, y las explicaciones pueden contener pasos erroneos.
- El modelo base tiene refusals reducidos (variante abliterated): el usuario es responsable de su uso y las aplicaciones publicas deben anadir sus propias salvaguardas.
- No sustituye consejo medico, legal ni religioso.
- La entrada de imagen no ha sido probada.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base abliterated reduce los rechazos, lo que exige controles adicionales en produccion.
- Idiomas: solo arabe (egipcio) e ingles; no hay soporte declarado para otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/ynashat/Zill-Core-4B-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- MetRec (referencia de etiquetas de metrica poetica, CC BY 4.0, Al-shaibani, Alyafeai y Ahmad, 2020): no disponible como enlace en la informacion proporcionada.
