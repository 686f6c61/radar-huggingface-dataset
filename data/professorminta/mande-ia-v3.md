# Professorminta/mande-ia.v3

## Resumen
Mande-IA v3 es un asistente conversacional orientado a usuarios de Malí que responde en bambara (bamanankan), francés e inglés y está pensado para ejecutarse en local sin conexión a internet. Lo desarrolla el profesor Issa Minta a través de Minta Services y se publica en Hugging Face bajo el identificador `Professorminta/mande-ia.v3`.

Técnicamente no es un modelo entrenado: reutiliza los pesos sin modificar de `meta-llama/Llama-3.2-3B-Instruct` (un transformer decoder-only de aproximadamente 3.200 millones de parámetros, el 3B de Meta) y solo aporta un prompt de sistema propio y unos ajustes de generación (temperatura 0,5 y `num_ctx` de 4.096 tokens). La distribución se hace vía Ollama (~2 GB en Q4_K_M) y hay una demo WebGPU en Spaces.

Su relevancia no está en el rendimiento, que no ha sido evaluado ni comparado con el modelo base, sino en la empaquetación: ofrece una vía de despliegue reproducible y offline para un contexto lingüístico (bambara) con muy pocos recursos abiertos, pensada como paso previo a un fine-tuning real (previsto en una futura v5 con LoRA).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, pesos sin modificar) |
| Parametros totales | ~3.200 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens configurados (`num_ctx 4096`); el modelo base admite más, pero no es el valor usado |
| Tipos de cuantizacion | Q4_K_M (formato Ollama, ~2 GB) |
| Idiomas soportados | Bambara (bm), francés (fr), inglés (en) |
| Licencia | Llama 3.2 Community License (built with Llama) |
| Formato de pesos | Ollama (Modelfile + pesos cuantizados); no se publican safetensors propios |

## Arquitectura y entrenamiento
El modelo es exactamente el checkpoint de instructivo de Llama 3.2 3B de Meta, sin cambios en los pesos ni incremento de vocabulario para bambara. La única diferencia es el `Modelfile`, que fija un prompt de sistema con instrucciones básicas (responder en el idioma del mensaje, frases cortas y decir "no lo sé" en lugar de inventar) y unos hiperparámetros de generación conservadores (temperatura 0,5) sobre una ventana de 4.096 tokens.

No hubo entrenamiento adicional: no se usan datos de entrenamiento específicos del proyecto ni técnicas de ajuste como RLHF, DPO o SFT sobre bambara. La model card lo declara explícitamente como "prompt-configured release". El proyecto sí dispone de material para una futura versión v5, que sería el primer experimento de fine-tuning con LoRA sobre Llama 3.2 3B y se publicaría solo si superase a v3 en evaluación.

## Capacidades
- Generación de texto conversacional multi-turno en francés, inglés y, de forma limitada, bambara.
- Respuestas en el idioma del mensaje del usuario (instrucción del prompt de sistema).
- Restricción explícita en el prompt para admitir desconocimiento en lugar de alucinar contenido.
- Ejecución totalmente offline dentro de Ollama, sin llamadas a red.
- Demo web con WebGPU en un Space de Hugging Face, sin instalación local.
- Soporte de cuantización Q4_K_M para equipos con recursos modestos.
- No dispone de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso
- Consultas en lengua materna: usuarios bambarahablantes pueden plantear preguntas cotidianas en bambara y recibir respuestas también en bambara, aunque con errores; es útil como primer contacto con IA local en zonas con conectividad intermitente.
- Despliegue local sin internet en administraciones o ONG de Malí: con Ollama y 8 GB de RAM se puede instalar el modelo en un equipo modesto y usarlo para tareas de redacción o resumen en francés sin depender de la nube.
- Formación técnica: el proyecto incluye un módulo académico (Minta Academy, módulo 8) para enseñar a instalar y construir asistentes con Ollama, de modo que v3 sirve como modelo de referencia docente.
- Punto de partida reproducible para investigación en lenguas africanas: al fijar un `Modelfile` concreto y una vía de evaluación pública en GitHub, permite comparar una línea base antes de hacer fine-tuning con LoRA en v5.
- Traducción sencilla entre francés, inglés y bambara de mensajes cortos, con precaución y revisión humana, útil en atención primaria o administrativa.
- Chat web sin instalación en equipos donde no se puede instalar Ollama: la demo Space con WebGPU permite probar el modelo en el navegador para validación rápida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica expresamente que no existe evaluación cuantitativa y que la metodología de evaluación está en el repositorio de GitHub, con resultados pendientes de que al menos dos hablantes independientes de bambara puntúen las respuestas.

## Requisitos de hardware
- VRAM/RAM: alrededor de 2 GB de descarga de pesos en Q4_K_M; la model card indica 8 GB de RAM para ejecución cómoda (16 GB recomendados para la versión v4).
- GPU recomendadas: el proyecto no lista GPU específicas; el tamaño (~3,2 B de parámetros en Q4_K_M) permite ejecutarlo tanto en CPU como en GPU consumer.
- GPU consumer: cabe en tarjetas con 4 GB o más de VRAM (por ejemplo RTX 3050, GTX 1660 con 6 GB, RTX 4060, RTX 4090 con holgura). También funciona en Apple Silicon por CPU/GPU unificada.
- Despliegue: `ollama run professor-minta/mande-ia.v3`. La demo web usa WebGPU en un Space de Hugging Face. No se documenta soporte concreto para vLLM, llama.cpp crudo ni TGI, aunque el formato base de Llama 3.2 3B sería compatible si se exportaran pesos.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mande-IA v3 | ~3,2 B | 4.096 tokens configurados | bm, fr, en | Llama 3.2 Community | Ollama, HF Space |
| Mande-IA v4 | ~8 B (Llama 3.1 8B Instruct) | 8.192 tokens configurados | bm, fr, en | Llama 3.1 Community (inferida por el base model) | Ollama |
| Llama 3.2 3B Instruct | ~3,2 B | 128k nominal del base | multilingüe (más de 8 idiomas oficiales de Llama 3.2) | Llama 3.2 Community | HF, Ollama y múltiples runtime |

Nota: v3 y v4 no están fine-tuned, por lo que su rendimiento efectivo en francés e inglés dependerá del modelo base y su calidad en bambara será limitada.

## Limitaciones y advertencias
- No es un modelo entrenado: el conocimiento del bambara proviene solo del Llama 3.2 base, con una instrucción de prompt; la model card advierte que el bambara es limitado y puede contener errores.
- Sin evaluación publicada: no hay métricas verificadas y el propio autor no garantiza la calidad hasta que dos hablantes independientes la puntúen.
- Offline: no conoce noticias, clima ni precios actuales; cualquier respuesta sobre esos temas será inventada o desactualizada.
- Riesgo de alucinación: el prompt de sistema pide decir "no lo sé" en lugar de inventar, pero no hay verificación externa.
- Advertencia explícita del autor para temas de salud, dinero o legales: verificar con profesionales.
- Licencia Llama 3.2 Community: uso comercial permitido con condiciones (atribución, aviso de "built with Llama" y restricciones de la política de uso aceptable de Meta).
- El contexto realmente configurado (4.096 tokens) es inferior al máximo del modelo base; la página de Ollama puede mostrar el máximo del base y no el valor efectivo.

## Enlaces
- Hugging Face: https://huggingface.co/Professorminta/mande-ia.v3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Ollama: https://ollama.com/professor-minta/mande-ia.v3
- Space de demo: https://huggingface.co/spaces/Professorminta/mande-ia-chat
- Versión v4: https://huggingface.co/Professorminta/mande-ia.v4
- Repositorio en GitHub (código y evaluación): https://github.com/Professor-minta/Mande-IA
- Notebook de entrenamiento (v5 experimental): https://github.com/Professor-minta/Mande-IA/tree/main/entrainement
- Dataset bambara: https://huggingface.co/datasets/Professorminta/mande-ia-bambara-lexicon
- Versión online con voz y fotos: https://ia.mintaservices.com
- Curso Minta Academy, módulo 8: https://mintaservices.com/academy/08-ollama-mande-ia.html
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Sitio del autor: https://mintaservices.com
- Contacto: issa@mintaservices.com / WhatsApp +223 77 29 52 59
