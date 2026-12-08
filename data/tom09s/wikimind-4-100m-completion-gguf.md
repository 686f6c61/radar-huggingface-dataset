# Tom09S/wikimind-4-100M-completion-GGUF

## Resumen

WikiMind 4 100M Completion GGUF es la versión cuantizada en formato GGUF de WikiMind 4 100M Completion, un pequeño modelo de lenguaje en francés desarrollado por Tom09S. Con 101.026.560 parámetros (aproximadamente 101 millones), está diseñado específicamente para tareas de completado de texto, es decir, la sugerencia del siguiente token o palabra en un contexto dado. No es un modelo de chat ni de instrucciones: su propósito es la predicción de continuación de texto.

El repositorio contiene 28 archivos GGUF con distintos niveles de cuantización, desde F16 (203 MB) hasta IQ2_XXS (35 MB), todos evaluados con un protocolo uniforme sobre CPU. Esta es la aportación principal del autor: una comparativa sistemática y medida de fidelidad, perplejidad, velocidad y latencia para cada nivel de cuantización, lo que permite elegir el archivo adecuado con criterios cuantitativos en lugar de heurísticos.

El modelo es relevante para quienes necesitan un completado de texto ligero, ejecutable en CPU sin GPU, con un consumo de memoria mínimo (desde 35 MB) y una licencia CC BY-SA 4.0. Su ámbito es el francés y su escala es muy reducida, por lo que su utilidad práctica se limita a autocompletado, experimentación con cuantizaciones y despliegues embebidos de muy bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según la model card: "petit modèle Llama français") |
| Parametros totales | 101.026.560 (101,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_1, Q5_K_M, Q5_K_S, Q5_0, Q4_1, Q4_K_M-imat, Q4_K_M, Q4_K_S, IQ4_NL, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M-imat, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K-imat, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS (28 archivos) |
| Idiomas soportados | francés (fr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como un "petit modèle Llama français", lo que sitúa la arquitectura en la familia transformer decoder-only con el diseño de Llama. El tensor de embedding, compartido con la capa de salida, tiene un peso proporcional elevado en un modelo de este tamaño, según señala el propio autor al explicar el cálculo de bits por peso (bpw). No se detallan en la información disponible el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto del modelo base.

Respecto al entrenamiento, la información proporcionada no incluye el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio GGUF se centra en el proceso de cuantización, no en el entrenamiento del modelo base. La innovación técnica destacable de este repositorio es el uso de imatrix (importance matrix) en varias cuantizaciones (Q4_K_M-imat, Q3_K_M-imat, Q2_K-imat), con ganancias medidas de KLD media de factor 1,18 en Q4_K_M, 1,16 en Q3_K_M y 1,29 en Q2_K respecto a las versiones sin imatrix. Además, se documenta que el tensor de embedding compartido con la salida influye de forma significativa en el tamaño final de los archivos.

## Capacidades

- Completado de texto en francés: predicción del siguiente token o de la siguiente palabra en un contexto dado, que es la función principal del modelo.
- Generación de texto corto: la model card reporta generación glotona de 5 tokens como protocolo de evaluación.
- Ejecución en CPU: todos los archivos están pensados para llama.cpp y fueron medidos en CPU (Intel Xeon a 2,20 GHz, 4 hilos).
- Compatibilidad con llama-server: la latencia reportada se midió mediante llama-server, lo que indica soporte para despliegue como servidor local.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: el modelo está etiquetado únicamente como francés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Autocompletado en editores de texto en francés: el modelo sugiere la siguiente palabra o token mientras el usuario escribe, con latencias medidas de 90-250 ms por sugerencia según la cuantización, adecuadas para asistencia en tiempo real en CPU.
- Despliegue en dispositivos de muy bajos recursos: con archivos desde 35 MB (IQ2_XXS) hasta 203 MB (F16), puede ejecutarse en entornos sin GPU, como Raspberry Pi o contenedores con memoria limitada, usando llama.cpp.
- Prototipado y experimentación con cuantizaciones: el repositorio ofrece 28 niveles medidos con el mismo protocolo (PPL, KLD, top-1, velocidad), lo que lo convierte en un banco de pruebas para estudiar el efecto de la cuantización en modelos pequeños.
- Servicio local de sugerencia de texto vía llama-server: integrable en aplicaciones de escritorio o web que necesiten un endpoint de completado sin dependencia de la nube.
- Filtrado y validación de texto en francés: la perplejidad medida (9,67 en wiki y 15,50 en web para F16) permite usar el modelo como estimador de fluidez para detectar texto anómalo o generado.
- Docencia e investigación sobre cuantización: los datos de KLD, acuerdo top-1 y ganancia de imatrix constituyen material cuantitativo para explicar el compromiso entre tamaño y fidelidad en modelos de 100 M de parámetros.
- Pruebas de integración de llama.cpp: al ser un GGUF pequeño con muchos niveles disponibles, sirve para validar pipelines de inferencia y comparar backends sin coste de hardware.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de cuantización sobre el modelo base, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan los resultados principales:

| Archivo | bpw | Tamano (MB) | PPL wiki | PPL web | KLD media | Top-1 = F16 (%) | Palabra siguiente (%) | Prompt (tok/s) | Gener. (tok/s) | Latencia (ms) |
|---|---|---|---|---|---|---|---|---|---|---|
| F16 | 16,05 | 202,7 | 9,67 | 15,50 | 0 | 100,0 | 19,3 | 445 | 86 | 137 |
| Q8_0 | 8,55 | 108,0 | 9,67 | 15,51 | 0,0003 | 98,8 | 19,0 | 402 | 137 | 122 |
| Q5_K_M | 5,87 | 74,1 | 9,73 | 15,58 | 0,0047 | 95,7 | 19,7 | 515 | 135 | 138 |
| IQ4_XS | 4,72 | 59,6 | 9,85 | 15,77 | 0,0183 | 91,9 | 20,4 | 488 | 143 | 139 |
| Q4_K_M | 5,17 | 65,3 | 9,83 | 15,76 | 0,0142 | 93,0 | 19,3 | 559 | 157 | 98 |
| IQ3_XS | 3,90 | 49,3 | 10,47 | 16,57 | 0,0742 | 85,0 | 19,7 | 517 | 75 | 174 |
| IQ2_XXS | 2,76 | 34,9 | 17,41 | 26,10 | 0,5560 | 62,8 | 12,8 | 523 | 90 | 159 |

Referencia del modelo base en transformers fp32: 19,3 % de palabra siguiente exacta. Las mediciones se realizaron en CPU Intel Xeon a 2,20 GHz con 4 hilos. El intervalo de confianza al 95 % para la métrica de palabra siguiente es de aproximadamente ±4,7 puntos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso base, ya que el modelo está diseñado para CPU. En GPU, el tamaño del archivo determina la memoria: desde 35 MB (IQ2_XXS) hasta 203 MB (F16).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre puede alojar el modelo completo; no se requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.), aunque su diseño está orientado a CPU.
- Opciones de despliegue: llama.cpp y llama-server (documentados), y por compatibilidad GGUF también Ollama y otros runners basados en llama.cpp. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput medidos en CPU (Xeon 2,20 GHz, 4 hilos): prompt de 402-584 tok/s, generación de 72-183 tok/s, latencia mediana por sugerencia de 90-248 ms según el archivo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (completado de texto en francés, ~100 M de parámetros, formato GGUF). La model card no incluye comparaciones con otros modelos.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| WikiMind 4 100M Completion GGUF | 101,0 M | no disponible | CC BY-SA 4.0 | GGUF | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de muy pequeño tamaño (101 M de parámetros): su capacidad de generar texto coherente es limitada; la métrica de palabra siguiente exacta ronda el 19-20 % incluso en F16, lo que refleja una tarea intrínsecamente difícil.
- Solo francés: no se documenta soporte de otros idiomas, por lo que su uso en castellano u otras lenguas no está validado.
- No es un modelo de instrucciones ni de chat: está diseñado para completado de texto, no para seguir instrucciones ni mantener conversaciones.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar continuaciones plausibles pero incorrectas; en este tamaño el riesgo es mayor.
- Cuantizaciones por debajo de 3 bits degradan gravemente la calidad: IQ2_XXS presenta PPL wiki de 17,41 frente a 9,67 de F16 y solo un 62,8 % de acuerdo top-1, por lo que el autor las describe como archivos principalmente para medición.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone compartir las obras derivadas bajo la misma licencia y atribuir al autor; conviene revisar las obligaciones de copyleft antes de integrarlo en productos propietarios.
- No se documentan sesgos conocidos del modelo base en la información disponible.
- No se documenta la longitud de contexto, lo que impide planificar usos con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Tom09S/wikimind-4-100M-completion-GGUF
- Modelo base: https://huggingface.co/Tom09S/wikimind-4-100M-completion
