# Swarit2711/adaption_sheru_v5_reason

## Resumen

Sheru-70B es un adaptador LoRA de rango 16 entrenado sobre meta-llama/Llama-3.3-70B-Instruct para responder preguntas sobre las tres nuevas leyes penales de India: Bharatiya Nyaya Sanhita (BNS), Bharatiya Nagarik Suraksha Sanhita (BNSS) y Bharatiya Sakshya Adhiniyam (BSA), que sustituyeron al IPC, CrPC y la Indian Evidence Act el 1 de julio de 2024. Lo desarrolla Swarit Sharma para la Adaption Adaptive Intelligence Challenge (HackCulture, diciembre de 2026) usando Adaption AutoScientist y Adaptive Data.

Su tarea principal es resolver la pregunta que los modelos generales fallan: que ley aplica segun la fecha del incidente y cual es la seccion equivalente en el nuevo articulado, indicando pena, si el delito es cognoscible y excarcelable, y los pasos siguientes. Si falta la fecha, devuelve ambas secciones posibles y la solicita. El adaptador pesa 1,0 GB y se distribuye como pesos PEFT en safetensors, no como modelo completo.

La relevancia practica esta en la combinacion de datos curados desde tablas oficiales de correspondencia y aumentacion de datos: segun el autor, el entrenamiento solo con el nucleo de datos hacia que el modelo empeorase en preguntas legales generales, y la aumentacion lo corrigio hasta una tasa de victoria del 89,4% frente al modelo base en ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3 70B Instruct) con adaptador LoRA (rango 16, alpha 32) en proyecciones q, k, v, o, gate, up y down |
| Parametros totales | 70B en el modelo base; el adaptador LoRA pesa 1,0 GB (repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite cuantizacion estandar (bf16, int8, int4) mediante herramientas habituales |
| Idiomas soportados | Preguntas en ingles, hindi y hinglish; respuestas mayoritariamente en ingles (tags de la model card: en, hi; metadatos de la ficha: en, so, cy) |
| Licencia | llama3.3 (Llama 3.3 Community Licence) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; pesos LoRA guardados en fp32) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante LoRA sobre Llama 3.3 70B Instruct. El adaptador tiene rango 16, alpha 32 y dropout 0, aplicado a las proyecciones q, k, v, o, gate, up y down. El entrenamiento se hizo en bf16 con pesos LoRA en fp32, 3 epocas (834 pasos registrados), learning rate pico de 1e-4 con warmup del 5% y decaimiento coseno hasta 1e-5, weight decay 0,05 y norma maxima de gradiente 1,0. La perdida paso de 1,26 inicial a aproximadamente 0,78, 0,71 y 0,66 al final de cada epoca, con norma maxima de gradiente de 1,26.

Los datos de entrenamiento son `sheru_v5_reason (augmented)`, con 30.421 filas (30.045 usadas tras el split de validacion de Adaption): 9.076 filas nucleo propias mas filas generadas por Adaptive Data. La mezcla final es 72% legal y el resto escritura, codigo, cultura, matematicas y otros temas generales. Las respuestas nucleo se generaron con un script a partir de las tablas oficiales de correspondencia entre IPC/CrPC/Evidence Act y BNS/BNSS/BSA, con un verificador que rechaza respuestas cuyos numeros de seccion no coincidan con las tablas o cuya ley no corresponda a la fecha del incidente (IPC antes del 1 de julio de 2024, BNS desde esa fecha; manda la fecha del incidente, no la de la FIR). Se anadieron pasos de razonamiento breves antes de la respuesta, que en pruebas A/B internas elevaron las preguntas dificiles del 79% al 88%. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en el dominio del derecho penal indiano (BNS, BNSS, BSA) y su correspondencia con IPC, CrPC y Evidence Act.
- Identificacion de la ley aplicable segun la fecha del incidente y de la seccion equivalente antigua o nueva.
- Informacion sobre pena, caracter cognoscible y excarcelable del delito, y pasos siguientes.
- Manejo de fechas ausentes: devuelve ambas secciones posibles y pregunta por la fecha.
- Razonamiento breve previo a la respuesta (pasos de razonamiento) para preguntas dificiles.
- Preguntas en ingles, hindi y hinglish; respuestas principalmente en ingles.
- Capacidades generales heredadas del base y reforzadas con datos aumentados: escritura, codigo, cultura, matematicas y temas generales.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (solo se documentan pasos de razonamiento breves).
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Consulta de correspondencia de secciones: un abogado o estudiante pregunta por un delito del IPC y el modelo devuelve la seccion equivalente en BNS, la pena y si es cognoscible y excarcelable, gracias a que las respuestas nucleo se generaron desde las tablas oficiales de correspondencia.
- Determinacion de ley aplicable por fecha: ante un incidente ocurrido antes o despues del 1 de julio de 2024, el modelo indica que ley rige (IPC o BNS) y la seccion correcta, usando la fecha del incidente y no la de la FIR.
- Asistencia en servicios de ayuda legal: integrado en un chatbot de orientacion para ciudadanos que preguntan en hindi o hinglish que articulo les aplica y que pasos seguir, con la advertencia de que no es asesoramiento legal.
- Formacion y divulgacion juridica: generacion de explicaciones comparativas IPC/BNS para materiales docentes o notas de prensa, aprovechando el formato de respuesta con seccion nueva, equivalente antigua y pena.
- Clasificacion preliminar de denuncias: un sistema de triaje que recibe la descripcion de un hecho y pide al modelo la seccion candidata y su caracter cognoscible, para derivar la consulta a un profesional.
- Evaluacion de calidad de datos legales: uso del adaptador como referencia para comparar respuestas de otros modelos sobre el nuevo articulado, replicando el esquema de evaluacion con juez automatico descrito por el autor.
- Aplicaciones generales de generacion de texto: el modelo conserva capacidades de escritura, codigo y matematicas gracias al 28% de datos generales de la mezcla, aunque con el foco puesto en el dominio legal.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo y datos | Win rate global | Preguntas legales generales |
|---|---|---|
| Sheru-70B, datos aumentados (este modelo) | 92,6% (173 victorias, 7 derrotas, 15 empates) | 89,4% (83 victorias, 5 derrotas) |
| Llama 3.3 70B, solo datos nucleo | 92,1% | 0% (perdio las 100) |
| gpt-oss 20B, solo datos nucleo (mejores ajustes) | 90,6% | 1% (perdio 98 de 100) |
| Qwen3.5-4B, solo datos nucleo | 85% | no medido |

La evaluacion la realizo Adaption AutoScientist sobre preguntas retenidas no vistas en entrenamiento, con un juez automatico que elige la mejor respuesta de cada par (los empates cuentan medio). El conjunto de test es el split retenido de `sheru_v5_reason (augmented)`. El autor advierte que estas cifras son puntuaciones de preferencia de un juez automatico sobre preguntas parecidas a los datos de entrenamiento y que repetir el mismo montaje puede mover las puntuaciones hasta unos 4 puntos. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 1,0 GB, pero la inferencia requiere cargar el modelo base Llama 3.3 70B Instruct.
- VRAM estimada para inferencia del base en bf16: aproximadamente 140 GB de pesos, por encima de 160 GB contando cache KV y activaciones para contextos largos.
- En cuantizacion de 4 bits el base ronda los 35-40 GB de pesos, viable en una A100 80GB o H100 80GB con margen; en 8 bits ronda los 70 GB.
- No cabe en GPUs de consumo como la RTX 4090 (24 GB) en precision completa; en 4 bits puede requerir descarga a CPU o reparto entre varias GPUs, con latencia alta.
- GPU recomendadas: H100 80GB, A100 80GB o un nodo multi-GPU (por ejemplo, 2 x A100 40GB en 4 bits o configuraciones equivalentes).
- Opciones de despliegue: vLLM o TGI para servir el base con el adaptador LoRA; llama.cpp u Ollama solo si se fusiona el adaptador con el base y se cuantiza a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sheru-70B (este modelo) | 70B + LoRA r16 | no disponible | 92,6% win rate vs base; 89,4% en legal general | llama3.3 | Hugging Face (55 descargas) |
| Llama 3.3 70B Instruct | 70B | no disponible en la ficha | base de referencia; 0% en legal general con datos nucleo | llama3.3 | Hugging Face |
| gpt-oss 20B (con datos nucleo) | 20B | no disponible | 90,6% global; 1% en legal general | no disponible en la informacion | no disponible en la informacion |
| Qwen3.5-4B (con datos nucleo) | 4B | no disponible | 85% global; legal general no medido | no disponible en la informacion | no disponible en la informacion |

La comparativa relevante es frente al propio base sin ajustar y frente a modelos mas pequenos entrenados con el mismo nucleo de datos: segun el autor, el tamano por si solo no resolvio el fallo en preguntas legales generales (el 70B con datos nucleo perdio las 100), mientras que la aumentacion de datos si lo hizo.

## Limitaciones y advertencias

- No es asesoramiento legal: el propio autor indica que el modelo da informacion legal general y recomienda consultar a un abogado o llamar al 15100 (NALSA) para casos propios.
- Riesgo de alucinacion en numeros de seccion y penas fuera del dominio cubierto por las tablas oficiales; el verificador solo actuo sobre los datos nucleo, no sobre las respuestas en produccion.
- Sesgo de dominio: el 72% de los datos es legal indiano, lo que puede empujar preguntas generales hacia el formato de "que seccion aplica ahora".
- Cobertura limitada a las leyes penales indianas; no cubre derecho civil, procesal no penal ni jurisdicciones distintas de India.
- Idiomas: preguntas en ingles, hindi y hinglish, pero respuestas mayoritariamente en ingles; los metadatos de la ficha listan en, so y cy, en discrepancia con la model card (en, hi), lo que conviene verificar antes de asumir cobertura multilingue.
- Licencia llama3.3: el uso comercial esta sujeto a la Llama 3.3 Community Licence, con sus condiciones de atribucion y restricciones habituales; el adaptador no puede separarse de esas condiciones.
- Las metricas son puntuaciones de preferencia de un juez automatico sobre preguntas parecidas a los datos de entrenamiento, con variacion de hasta 4 puntos al repetir el montaje; no son benchmarks estandarizados.
- El adaptador requiere el modelo base; no es un modelo autonomo y su despliegue implica los requisitos de hardware de un 70B.
- Repositorio con muy poca traccion (55 descargas, 0 likes) y creado en diciembre de 2026; no hay senales de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Swarit2711/adaption_sheru_v5_reason
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Licencia Llama 3.3: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/blob/main/LICENSE
- Adaption (plataforma citada por el autor): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
