# ridloabelian/nusaedu-qwen3-8b-lora

## Resumen

NusaEdu-8B v1.0 LoRA es un adaptador PEFT (LoRA, r=32) sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario ridloabelian. Su objetivo es especializar un modelo de razonamiento generalista en tareas educativas y de oposición en indonesio: UTBK-SNBT, CPNS/PPPK (TIU/TWK/TKP), currículo Merdeka (STEM y fiscalidad para pymes), olimpiadas OSN y pedagogía con abstención. El adaptador impone un flujo de razonamiento en indonesio puro mediante etiquetas think y un formato de salida estandarizado con la línea "Jawaban Akhir: ...".

El modelo resuelve un problema concreto: los LLM generalistas tienden a derivar al inglés durante el razonamiento y a producir respuestas no verificables en dominios de examen indonesios. NusaEdu mide y corrige esa deriva (del 56,94% al 0,28%) y mejora la precisión exacta verificable del 42,78% al 69,72% en un conjunto de evaluación no visto de 360 preguntas.

Es relevante ahora porque combina un modelo base pequeño (8B) con un adaptador ligero (repo de 0,4 GB), lo que permite desplegarlo en hardware modesto y publicar una versión GGUF cuantizada Q4_K_M con el adaptador fusionado en f16 para uso con Ollama. La licencia Apache-2.0 del base y del adaptador facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=32) sobre Qwen/Qwen3-8B |
| Parametros totales | 8B en el modelo base; tamano del adaptador no disponible (repo de 0,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | GGUF Q4_K_M con adaptador lora-f16 (version standalone publicada) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repo standalone |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 entrenado sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento se realizo en una NVIDIA L4 con 22,0 GB de VRAM en modo native_bf16_lora, durante 2 epocas, con 226 pasos de optimizador, tamano de lote efectivo de 16 y tasa de aprendizaje de 0,00015, alcanzando una val_loss de 1,3.

El dataset de entrenamiento y evaluacion es ridloabelian/nusaedu-bench, descrito como "clean-room" y verificable: 2.340 preguntas validadas con SymPy y Python exacto, sin fuga de datos entre particiones (0 leakage). El adaptador impone un flujo de razonamiento en indonesio mediante etiquetas think y un formato de respuesta final estandarizado. No se especifica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales.

## Capacidades

- Razonamiento educativo en indonesio para UTBK-SNBT y pruebas de acceso universitario.
- Resolucion de ejercicios de CPNS/PPPK en las categorias TIU, TWK y TKP.
- Contenido STEM y fiscalidad para pymes segun el curriculo Merdeka.
- Problemas de olimpiada cientifica (OSN).
- Pedagogia con abtencion: el modelo reconoce cuando no puede responder con fiabilidad (abstention accuracy del 76,67%).
- Razonamiento en indonesio puro mediante etiquetas think, con una pureza medida del 99,44%.
- Formato de salida estandarizado con linea "Jawaban Akhir: ...".
- Generacion de texto conversacional (pipeline text-generation).
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.
- Capacidades multilingues: limitadas al indonesio; el entrenamiento penaliza explicitamente la deriva a otros idiomas.

## Casos de uso

- Preparacion de examenes UTBK-SNBT: el modelo resuelve preguntas de las seis areas evaluadas con razonamiento en indonesio y respuesta final verificable, adecuado para plataformas de simulacro con correccion automatica.
- Tutoria para oposiciones CPNS/PPPK: genera explicaciones paso a paso de preguntas TIU (cuantitativo y logico), TWK (conocimiento del Estado) y TKP (juicio situacional), con formato consistente para su integracion en un LMS.
- Apoyo docente en curriculo Merida: los profesores pueden generar ejercicios STEM y de fiscalidad para pymes con soluciones verificadas, reduciendo el tiempo de preparacion de material.
- Entrenamiento para olimpiadas OSN: el modelo aborda problemas de mayor dificultad con cadenas de razonamiento largas en indonesio, util para clubes de estudio y academias.
- Evaluacion automatica con abtencion: en pipelines de correccion, el modelo puede declinar responder cuando la confianza es baja (abstention accuracy del 76,67%), lo que reduce falsos positivos en entornos de alto riesgo.
- Asistente conversacional educativo en indonesio: al mantener el razonamiento en el idioma del usuario (99,44% de pureza) y evitar la deriva al ingles (0,28%), es adecuado para chatbots de atencion a estudiantes en Indonesia.
- Despliegue en hardware modesto: la version GGUF Q4_K_M permite ejecutar el modelo con Ollama en equipos de gama media, lo que facilita prototipos y demos sin GPU de datacenter.

## Benchmarks y rendimiento

Evaluacion sobre conjunto no visto (n = 360, 60 preguntas por cada uno de 6 dominios):

| Metrica (n = 360 no visto) | Qwen/Qwen3-8B sin ajustar | NusaEdu-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exact Verifiable Answer Accuracy | 42,78% | 69,72% | +26,94 pp |
| Bahasa Indonesia Reasoning Purity | 0,00% | 99,44% | +99,44 pp |
| Non-Indonesian Drift Rate (menor es mejor) | 56,94% | 0,28% | -56,66 pp |
| Rubric Step Completeness | 36,69% | 82,85% | +46,16 pp |
| Abstention Accuracy (n = 60) | 58,33% | 76,67% | +18,34 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: realizado en una NVIDIA L4 con 22,0 GB de VRAM en bf16 con LoRA nativo.
- Inferencia con el adaptador PEFT sobre el base en bf16: se requiere cargar los 8B parametros del base, aproximadamente 16 GB en bf16, mas el adaptador; se recomienda GPU con 24 GB o mas (RTX 3090, RTX 4090, A10, L4, A100).
- Inferencia con la version GGUF Q4_K_M: cabe en GPU de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), y puede ejecutarse parcialmente en CPU.
- Despliegue: Ollama con el repo GGUF standalone (Q4_K_M + lora-f16), llama.cpp para GGUF, y vLLM o TGI para el adaptador PEFT sobre el base en entornos de servidor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaEdu-8B v1.0 LoRA | 8B (base) + LoRA r=32 | no disponible | Razonamiento educativo en indonesio | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3-8B (base sin ajustar) | 8B | no disponible | Razonamiento generalista multilingue | Apache-2.0 | Hugging Face |
| Alternativas especializadas en indonesio de 7-8B | no disponible | no disponible | Ajuste general en indonesio | no disponible | no disponible |

La comparacion directa con otros adaptadores educativos en indonesio no esta disponible en la informacion proporcionada. El unico punto de referencia cuantificado es el propio modelo base, frente al que el adaptador mejora 26,94 puntos porcentuales en precision exacta y reduce la deriva idiomatica en 56,66 puntos.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en indonesio; su uso en castellano u otros idiomas no esta validado y el entrenamiento penaliza la deriva idiomatica.
- La evaluacion se limita a 360 preguntas no vistas del dataset nusaedu-bench; no hay resultados en benchmarks academicos estandar, por lo que la generalizacion fuera de ese dominio es incierta.
- Riesgo de alucinacion en preguntas fuera de los dominios entrenados (UTBK-SNBT, CPNS/PPPK, Merdeka, OSN); la abtencion solo alcanza el 76,67%, por lo que aproximadamente una de cada cuatro preguntas sin respuesta fiable no se detecta.
- El adaptador depende del modelo base Qwen/Qwen3-8B; cualquier actualizacion o retirada del base afecta a su reproducibilidad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta en la informacion disponible garantias sobre exactitud en produccion ni sobre el tratamiento de datos personales de estudiantes.
- El contexto maximo no se especifica en la ficha; conviene verificar la configuracion del base antes de disenar flujos con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Version GGUF standalone: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusaedu-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaedu
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
