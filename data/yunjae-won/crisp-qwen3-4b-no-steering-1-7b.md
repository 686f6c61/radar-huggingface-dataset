# yunjae-won/CRISP-Qwen3-4B-No-Steering-1.7B

## Resumen

CRISP-Qwen3-4B-No-Steering-1.7B es un ajuste fino por destilacion contrastiva del modelo Qwen3-4B, publicado por el usuario yunjae-won. El modelo aplica el metodo CRISP (Contrastive Rewards from Instruction-Steered Policies), descrito en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027), mediante el cual el estudiante (Qwen3-4B) aprende de la diferencia de log-probabilidades por token entre un profesor fuerte (Qwen3-14B) y un profesor debil de referencia (Qwen3-1.7B).

La variante "No Steering (1.7B)" usa ambos profesores con el prompt estandar de matematicas, sin inducir una respuesta sesgada en ninguno de ellos. El entrenamiento se realiza sobre 30.000 problemas del split de matematicas de OpenThoughts y consta de tan solo 50 pasos de optimizacion, con un coeficiente KL inverso (beta = 1) que regulariza al estudiante hacia su politica inicial. El resultado reportado es una Accuracy@12 media del 31,33 % en cinco conjuntos de competicion (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre), evaluando sin modo de razonamiento activado y con 12 muestras por problema.

Su interes radica en ser un ejemplo reproducible de destilacion contrastiva de bajo coste (50 pasos, un solo estudiante de 4B) para mejorar el razonamiento matematico de un modelo ya competente sin necesidad de un dataset de preferencias ni de RL a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B, con modos thinking y no-thinking en el modelo base) |
| Parametros totales | 4.022.468.096 (aprox. 4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision completa; el repo ocupa 40,2 GB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.022.468.096 parametros, y se le aplica un ajuste fino por destilacion contrastiva con recompensa definida como la diferencia de log-probabilidades por token entre Qwen3-14B (numerador) y Qwen3-1.7B (denominador). Se utiliza el prompt estandar de matematicas en ambas politicas de recompensa, sin steerings especificos, de ahi el nombre "No Steering". El coeficiente de penalizacion KL inversa (beta) es 1, lo que mantiene al estudiante cerca de su politica inicial, y el entrenamiento dura 50 pasos sobre el conjunto OpenThoughts math split (yunjae-won/openthoughts_math_30k_opsd_split, 30.000 ejemplos aproximadamente).

El checkpoint principal `main` apunta a `step-50`, con checkpoints intermedios etiquetados cada 10 pasos (`step-10` a `step-50`). No se especifica en la informacion disponible si el entrenamiento incluye RLHF, DPO u otras fases adicionales, ni el numero total de tokens procesados. La evaluacion se realiza desactivando el modo thinking y muestreando 12 completions por problema con temperatura 1.0, top-p 1.0, sin top-k y un limite de 16.384 tokens nuevos, promediando Accuracy@12 sobre cinco benchmarks de competicion.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas exactos no disponibles en la informacion proporcionada).
- Razonamiento matematico orientado a competicion, reforzado especificamente mediante el ajuste CRISP sobre problemas de AMC, AIME y HMMT.
- Generacion de cadenas de razonamiento en modo thinking y modo no-thinking heredados del modelo base Qwen3-4B.
- Soporte de tool calling / function calling (heredado de Qwen3-4B, no verificado en esta variante).
- Capacidad conversacional multi-turno (la model card etiqueta el pipeline como conversational).
- Razonamiento multi-paso y resolucion de problemas aritmeticos y algebraicos.
- Capacidad multilingue no documentada de forma especifica para esta variante.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo ha sido entrenado y evaluado precisamente sobre AMC23, AIME24, AIME25 y HMMT25, por lo que es adecuado para generacion asistida de soluciones y para experimentos reproducibles de razonamiento matematico.
- Generacion de soluciones paso a paso con verificacion: al heredar el modo thinking de Qwen3-4B, puede generar trazas de razonamiento extensas (hasta 16.384 tokens nuevos) utiles en entornos de educacion matematica.
- Investigacion en destilacion contrastiva: al estar acompanado de articulo (arXiv 2612.15491), checkpoints intermedios cada 10 pasos y dataset publico, sirve como base para reproducir o extender el metodo CRISP con otros pares de profesores.
- Evaluacion comparativa de tecnicas de alineacion: permite contrastar la variante "No Steering" frente a variantes con steering del mismo autor en la coleccion CRISP.
- Tutorizacion automatica en un entorno controlado: su tamano (4B) permite desplegarlo como servicio de generacion de respuestas matematicas en aplicaciones educativas con capacidad de self-host.
- Integracion en pipelines de experimentacion con transformers: el repo es compatible con text-generation-inference y endpoints-compatible, lo que facilita montar una API interna compatible con OpenAI para pruebas A/B de calidad matematica.
- Generacion de problemas derivados o reformulaciones: puede emplearse para reescribir o parafrasear enunciados matematicos dentro de pipelines de aumento de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 31,33 % (step-50) |
| Modo de evaluacion | thinking desactivado, 12 muestras, temp 1.0, top-p 1.0, sin top-k, max 16.384 tokens nuevos |

No se han publicado en la informacion disponible resultados desglosados por benchmark ni comparativas con modelos similares (por ejemplo, Qwen3-4B base o variantes CRISP con steering). No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8 GB de pesos (4,022 B x 2 bytes) mas overhead de cache KV; el repo completo ocupa 40,2 GB porque incluye todos los checkpoints `step-10` a `step-50`.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues de produccion con contexto largo (hasta 16.384 tokens nuevos en evaluacion); tambien funciona en GPU consumer de 16 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con al menos 12-16 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) usando cuantizacion o precision bf16 con contexto reducido; en 24 GB (RTX 4090) sin problemas en bf16.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference`), endpoints-compatible; no se mencionan en la informacion disponible integraciones con vLLM, llama.cpp u Ollama, aunque el formato safetensors es compatible con vLLM/TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-No-Steering-1.7B | 4,02 B | no disponible | 31,33 % Accuracy@12 (media 5 benchmarks) | no disponible | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | aprox. 4 B | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B (profesor debil) | aprox. 1,7 B | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Qwen/Qwen3-14B (profesor fuerte) | aprox. 14 B | no disponible | no disponible en la informacion | no disponible | Hugging Face |

Los tres modelos de referencia se citan unicamente porque aparecen en la model card; no se dispone de datos comparativos de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar de Qwen3-4B, arrastra los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM; en contextos matematicos puede producir derivaciones plausibles pero incorrectas, especialmente con thinking desactivado, como indica la propia evaluacion del autor.
- Limitaciones de contexto o idioma: la longitud de contexto y la lista de idiomas no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia no aparece en los metadatos del Hub; antes de uso comercial debe verificarse la licencia del modelo base (Qwen3-4B) y la de los datos de entrenamiento.
- Caveat de evaluacion: las cifras reportadas (31,33 % Accuracy@12) son medias de 12 muestras por problema, no una metrica de una sola pasada; comparar con benchmarks de un solo intento no es directamente equivalente.
- Checkpoints: el repo incluye checkpoints intermedios que consumen 40,2 GB, por lo que descargar el repo completo no es necesario si solo se usa `step-50` (rama `main`).
- Tamano de datos: el ajuste se realiza con 50 pasos sobre 30.000 problemas, lo que hace altamente dependiente del metodo (pares de profesores y prompt) el efecto observado; no se garantiza generalizacion fuera de tareas matematicas.
- Reproducibilidad: los resultados dependen de la configuración de muestreo (temperatura 1.0, top-p 1.0, sin top-k, 16.384 tokens), por lo que variaciones en el decode pueden modificar la Accuracy@12.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-1.7B
- Checkpoint `step-50`: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-1.7B/tree/step-50
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
