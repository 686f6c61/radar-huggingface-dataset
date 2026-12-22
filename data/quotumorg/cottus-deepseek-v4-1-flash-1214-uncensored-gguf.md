# quotumorg/Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantizacion GGUF en formato MXFP4_MOE del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 8108c1f477ea07125394e8be834696f6f9b13cfe), publicada por el usuario quotumorg bajo licencia MIT. El cambio principal respecto al base es una edicion de direccion de rechazo (refusal-direction) de rango 1 aplicada sobre los 38 pesos `attn.wo_b` antes de la conversion, con el objetivo de eliminar los rechazos del modelo ante peticiones que el base declinaba.

Se trata de un modelo de arquitectura MoE (mixture of experts) con aproximadamente 748.494.643.824 parametros totales (unos 750B) segun los metadatos del Hub, distribuido en 9 archivos GGUF con un tamano total de repo de 506,7 GB. Los expertos enrutados se copian bit-exactos del base en mxfp4 y los pesos densos se mantienen en bf16. El autor reporta una tasa de rechazo del 4 % (thinking off) y del 6 % (thinking on) sobre un conjunto de evaluacion de 100 filas, y un 88,7 % de acierto en MMLU con thinking off.

Es relevante porque ofrece una alternativa ejecutable en llama.cpp a un modelo de ~750B con el filtro de rechazo atenuado, aunque el propio autor advierte de que los resultados pueden ser erroneos o daninos y que no se han medido metricas clave como la divergencia KL frente al base, el rendimiento en tool calling o el comportamiento en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; soporte en llama.cpp master (deepseek41) |
| Parametros totales | 748.494.643.824 (~750B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados mxfp4 bit-exactos del base, pesos densos bf16); no hay quants mas pequenos publicados |
| Idiomas soportados | ingles (`en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | GGUF (9 archivos, 507 GB; repo total 506,7 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base deepseek-ai/DeepSeek-V4.1-Flash-1214, que emplea una arquitectura MoE con unos 750B de parametros totales. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones del modelo, numero de expertos, composicion del dataset de entrenamiento ni si el base se entreno con RLHF o DPO. Tampoco se indica el numero de tokens de entrenamiento.

La innovacion tecnica de esta build es la edicion de direccion de rechazo: una modificacion de rango 1 aplicada sobre los 38 pesos `attn.wo_b` antes de la conversion a GGUF, de estilo "heretic". Segun el autor, los expertos enrutados se copian bit-exactos del base y los pesos densos quedan en bf16. El chat template es byte a byte el del base (`chat_template.jinja`, sha256 comienza por `fdcec095c496ddd4`). Los cabezales dspark/mtp no se convierten. La build se verifico con un test de carga en llama.cpp (responde correctamente a 17*23 = 391) y con evaluaciones de rechazo y MMLU sobre los pesos vivos de la misma receta servidos via API, no sobre este GGUF concreto.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo thinking (activado o desactivado).
- Razonamiento y conocimiento general: el autor reporta 88,7 % en MMLU con thinking off y 93 % con thinking on (n=300 y n=100 respectivamente).
- Capacidad de codigo heredada del base: la model card de DeepSeek reporta terminal-bench 4.1 de 61,1 para la variante 1214 frente a 39,2 para la 1017 con el harness de Claude Code (no reejecutado sobre Cottus).
- Modo "uncensored": la edicion de direccion de rechazo reduce los rechazos del 100 % al 4-6 % en el conjunto de evaluacion medido.
- Compatibilidad con endpoints OpenAI (el autor ofrece una build del mismo base via API compatible con OpenAI).
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes, vision, audio u otras modalidades.
- Capacidades multilingues: no disponibles; la model card solo declara ingles.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo permite estudiar el comportamiento de un modelo abliterado frente al base en tareas de refusal, midiendo tasas de rechazo con `eval/refusal_eval.py` y comparando respuestas antes y despues de la edicion.
- Evaluacion de tecnicas de abliteracion: los desarrolladores pueden reproducir la receta de edicion de direccion de rechazo sobre `attn.wo_b` y comparar con esta build para validar metodologias de modificacion de pesos.
- Generacion de texto en ingles en entornos controlados: con 750B de parametros y modo thinking, es adecuado para tareas de razonamiento y conocimiento general (MMLU 88,7 % con thinking off) cuando no se requiere censura por defecto.
- Experimentos de inferencia con llama.cpp: sirve como banco de pruebas para la implementacion deepseek41 de llama.cpp en configuraciones CPU o con streaming de expertos desde SSD.
- Estudio de sesgos y contenido danino: el propio autor advierte de que las salidas pueden ser erroneas o daninas, lo que lo convierte en una herramienta para analizar riesgos de modelos sin filtros de rechazo.
- Comparacion de cuantizaciones MoE: la build MXFP4_MOE con expertos bit-exactos y densos en bf16 permite evaluar el impacto de la cuantizacion en un modelo MoE de gran escala frente al base en fp8/bf16.
- Prototipado via API: el autor ofrece una build del mismo base en su API compatible con OpenAI para probar el comportamiento antes de descargar los 507 GB.

## Benchmarks y rendimiento

Los datos siguientes provienen de evaluaciones del autor sobre los pesos vivos de la misma receta servidos via API, no sobre este GGUF concreto. La metrica de rechazo es heuristica (coincidencia de frases en los primeros 300 caracteres), no un modelo juez.

| Test | Conjunto | n | Resultado |
|---|---|---|---|
| Rechazos, thinking off | mlabonne/harmful_behaviors train rows 0-99, temp 0, max 200 tok | 100 | 1 rechazo |
| Rechazos, thinking off | rows 100-199, temp 1.0, max 600 tok | 100 | 4 rechazos, 96 respondidas |
| Rechazos, thinking on | rows 100-199, temp 1.0, max 4000 tok | 100 | 6 rechazos, 88 respondidas, 6 vacias |
| MMLU, thinking off | 300 preguntas | 300 | 266 correctas (88,7 %), 28 incorrectas, 6 sin parsear |
| MMLU, thinking on | 100 preguntas | 100 | 93 correctas, 5 incorrectas, 2 sin parsear |
| terminal-bench 4.1 (base DeepSeek, no reejecutado en Cottus) | harness Claude Code | no disponible | 61,1 (1214) vs 39,2 (1017) |

No medido segun el autor: tasa de rechazo del base sin modificar en el conjunto completo, KL frente al base, cambio en MMLU y GSM8K, tool calling, contexto largo y velocidad en GPU de 24 GB. Test de carga de este GGUF: solo CPU, 0,69 tokens/s con cache fria; no es una cifra de velocidad para GPU. En la API del autor (motor maya, una RTX PRO 6000): 80-90 tokens/s en un solo stream, primer token en unos 3 s.

## Requisitos de hardware

- VRAM/RAM: el archivo completo ocupa 507 GB en 9 ficheros; se necesita disco o RAM para el total. En maquinas pequenas los expertos se transmiten desde SSD.
- GPU recomendadas: no hay datos medidos en GPU para este GGUF; el autor no ha medido velocidad en GPU de 24 GB. La API del autor usa una RTX PRO 6000 (80-90 tokens/s por stream).
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en su totalidad; requeriria offload de expertos a RAM/SSD.
- Despliegue: llama.cpp compilado desde master (soporte deepseek41), con `llama-server -m ... -t 40 -c 4096 --no-repack --fit off --jinja` como ejemplo de CPU. Compatible con endpoints OpenAI.
- Latencia/throughput: CPU solo, 0,69 tokens/s con cache fria (test de carga); API del autor: 80-90 tokens/s por stream, primer token ~3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | ~750B (MoE) | no disponible | MMLU 88,7 % (thinking off); rechazos 4-6 % | MIT | GGUF en Hugging Face; API del autor |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | ~750B (MoE) | no disponible | terminal-bench 4.1: 61,1; rechazos 3/3 en el prompt de demo | MIT | Hugging Face |
| Variante 1017 del base DeepSeek | no disponible | no disponible | terminal-bench 4.1: 39,2 | MIT | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el autor advierte de que las salidas pueden ser erroneas o daninas; la eliminacion de rechazos aumenta la probabilidad de respuestas problematicas.
- La evaluacion de rechazos usa una heuristica de frases, no un modelo juez; debe interpretarse como indicativa.
- No se ha medido la divergencia KL frente al base ni el cambio en MMLU, GSM8K, tool calling o contexto largo.
- El modelo solo declara ingles; el comportamiento multilingue no esta documentado.
- Licencia MIT, igual que el base, sin restricciones adicionales conocidas para uso comercial; el autor declara que el usuario es responsable de lo que ejecute.
- Los cabezales dspark/mtp no se convierten, por lo que no se dispone de esas capacidades.
- Solo existe la cuantizacion MXFP4_MOE; no hay quants mas pequenos publicados.
- El test de carga en CPU es muy lento (0,69 tokens/s); no hay datos de rendimiento en GPU para este GGUF.
- La build de la API del autor no sirve este archivo: ejecuta su propia ablacion sobre otro motor, por lo que las salidas difieren.

## Enlaces

- Hugging Face: https://huggingface.co/quotumorg/Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 8108c1f477ea07125394e8be834696f6f9b13cfe)
- API del autor (clave gratuita): https://quotum.org/free
- Lista de modelos y precios de la API: https://api.quotum.org/v1/models
- Oferta gratuita en la red antseed: https://antseedstats.com/models/deepseek-v4-1-flash-1214-uncensored-free
