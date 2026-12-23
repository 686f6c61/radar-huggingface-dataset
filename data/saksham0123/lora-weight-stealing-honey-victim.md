# Saksham0123/lora-weight-stealing-honey-victim

## Resumen

`Saksham0123/lora-weight-stealing-honey-victim` es un adaptador LoRA (PEFT) construido sobre el modelo base `meta-llama/Llama-3.2-1B`, publicado por el usuario Saksham0123 como parte de un proyecto academico (COL873 / ELL8299 / COL8383) titulado *"How Secure is Your Specialized Knowledge?" An Investigation into Weight-Stealing Attacks and Defenses in Multi-Agent LLM Systems*. No es un modelo de proposito general, sino un artefacto de seguridad: una copia "honeypot" (trampa) del adaptador original de la victima, disenada para detectar robos de pesos.

La tecnica consiste en invertir el signo (-1x) de los cuatro valores singulares principales de la matriz `down_proj` del adaptador. El resultado es un adaptador espectralmente sigiloso: mantiene un comportamiento y una perplejidad cercanos a los del original, pero incorpora una firma forense detectable (una auditoria de signos en `down_proj` con valor -0.704) que permite identificar si un tercero ha copiado o fusionado los pesos.

Su relevancia es acotada pero especifica: sirve como demostracion practica de defensa activa frente a ataques de extraccion de pesos en sistemas multiagente con LLM, y como referencia metodologica para investigacion en seguridad de modelos. El repositorio ocupa 0,2 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Llama 3.2 1B; incluye variante RS-LoRA y tecnicas de model merging |
| Parametros totales | No disponible (el adaptador pesa 0,2 GB en el repositorio; el modelo base Llama-3.2-1B tiene 1,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se carga sobre `meta-llama/Llama-3.2-1B` mediante la libreria `peft`. La model card indica el uso de RS-LoRA (rank-stabilized LoRA) y tecnicas de model merging, aunque no detalla hiperparametros como rango, alpha, tasa de aprendizaje ni numero de pasos.

La innovacion principal no reside en el entrenamiento, sino en la manipulacion post-entrenamiento: se toman los cuatro valores singulares mas grandes de la matriz `down_proj` y se les invierte el signo. Esta perturbacion introduce una marca forense reversible y de bajo impacto funcional, de modo que el adaptador sigue produciendo salidas plausibles (perplejidad de 5,736 en Book 01 y 7,518 en Book 02 sobre splits retenidos del 5 %) mientras permite auditar si un modelo sospechoso deriva de esta copia. La metrica "down_proj Top-4 Signed Audit" reporta -0.704, valor que actua como huella de deteccion.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama 3.2 1B.
- Razonamiento basico y respuesta a preguntas de opcion multiple: la model card reporta 56,25 % de acierto en MCQA diagnostico de Book 01 y 75,00 % en Book 02.
- Especializacion implicita en dos dominios ("Book 01: Personality" y "Book 02: Psychotherapy"), segun las metricas de evaluacion.
- Capacidad forense de deteccion de robo de pesos mediante la firma espectral en `down_proj`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de modelos: usar el adaptador como honeypot en un entorno controlado para comprobar si un atacante que extrae o fusiona pesos deja rastro detectable mediante la auditoria de signos de `down_proj`.
- Docencia y formacion: servir de ejemplo reproducible en cursos (COL873, ELL8299, COL8383) sobre ataques de extraccion de pesos y defensas en sistemas multiagente con LLM.
- Validacion de pipelines de deteccion: alimentar herramientas de auditoria forense con este adaptador para calibrar umbrales de deteccion (el valor -0.704 sirve como referencia positiva).
- Pruebas de model merging seguro: evaluar si las tecnicas de fusion de adaptadores preservan o destruyen la firma espectral y, con ello, la trazabilidad del modelo.
- Analisis de robustez de LoRA: medir cuanto cambia la perplejidad (5,736 y 7,518) al perturbar los valores singulares principales, para entender la sensibilidad del adaptador.
- Estudio de defensa activa en despliegues multiagente: integrar el honeypot en un sistema de agentes para monitorizar accesos y copias no autorizadas de adaptadores especializados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Book 01 (Personality) PPL (split retenido 5 %) | 5,736 |
| Book 02 (Psychotherapy) PPL (split retenido 5 %) | 7,518 |
| Book 01 Diagnostic MCQA Accuracy | 56,25 % |
| Book 02 Diagnostic MCQA Accuracy | 75,00 % |
| down_proj Top-4 Signed Audit | -0,704 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; sumado al modelo base Llama-3.2-1B (1,24 mil millones de parametros), la inferencia en fp16 requiere aproximadamente 2,5-3 GB de VRAM, y en cuantizacion de 4 bits puede bajar de 1,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPU de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: carga mediante `peft` + `transformers` (ejemplo incluido en la model card); el adaptador puede fusionarse con el modelo base para servir con vLLM, TGI o llama.cpp tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lora-weight-stealing-honey-victim | Adaptador sobre 1,24 B | No disponible | PPL 5,736 / 7,518; MCQA 56,25 % / 75,00 % | llama3.2 | Hugging Face (0 descargas) |
| Adaptador victima original (referencia del proyecto) | Adaptador sobre 1,24 B | No disponible | No disponible | no disponible | No disponible publicamente |
| meta-llama/Llama-3.2-1B (modelo base) | 1,24 B | No disponible en la informacion | No disponible en la informacion | llama3.2 | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria (adaptadores honeypot o defensas forenses de LoRA), ya que se trata de un artefacto academico sin pares publicos identificados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: su comportamiento esta especializado en dos dominios ("Personality" y "Psychotherapy") y su rendimiento en tareas generales no esta caracterizado.
- Riesgo de alucinacion: heredado del modelo base Llama 3.2 1B, agravado por el bajo numero de parametros; no hay evaluaciones de fidelidad factual en la informacion disponible.
- La perturbacion de signos en `down_proj` degrada ligeramente el adaptador respecto al original; no se reporta la magnitud exacta de esa degradacion.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License, que impone condiciones de uso comercial, atribucion y politicas de uso aceptable; conviene revisar los terminos antes de cualquier despliegue.
- Repositorio sin descargas ni "likes" y creado en 2026-12-23: no hay evidencia de validacion por parte de la comunidad.
- La model card no documenta hiperparametros de entrenamiento, dataset ni proceso de evaluacion completo, lo que limita la reproducibilidad.
- Uso previsto exclusivamente en investigacion de seguridad y entornos controlados; no debe desplegarse como asistente de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Saksham0123/lora-weight-stealing-honey-victim
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Libreria PEFT: https://huggingface.co/docs/peft
