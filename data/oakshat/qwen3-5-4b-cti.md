# Oakshat/Qwen3.5-4B-CTI

## Resumen

Qwen3.5-4B-CTI es un ajuste fino (SFT con LoRA, fusionado en los pesos base) de Qwen/Qwen3.5-4B, publicado por el usuario Oakshat y orientado a inteligencia de amenazas (CTI). El modelo resuelve dos tareas concretas sobre descripciones de vulnerabilidades CVE: mapear la descripcion a su causa raiz CWE (CTI-RCM) y predecir el vector de severidad CVSS v3.1 (CTI-VSP). Responde de forma directa, sin fase de razonamiento, con salidas de aproximadamente 130 tokens en RCM y 230 tokens en VSP, lo que abarata el procesamiento masivo de CVEs en local.

El entrenamiento parte de 44.406 ejemplos CVE construidos a partir de NVD con las herramientas Adaption Adaptive Data y Adaption Visualize, y se ejecuta mediante Adaption AutoScientist. La relevancia actual reside en que un modelo de 4.000 millones de parametros supera en CTIBench a GPT-4o-mini reportado (73,0 frente a 65,5 en RCM; 0,543 frente a 0,79 de MAD en VSP) y mantiene la mejora en CVEs nuevos de octubre y noviembre de 2026 no vistos durante el entrenamiento.

El modelo conserva la arquitectura, los ficheros y el pipeline del base, por lo que se despliega con las mismas herramientas (vLLM, transformers) y con el mismo coste de inferencia que Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tipo qwen3_5, image-text-to-text) heredada de Qwen/Qwen3.5-4B |
| Parametros totales | 4B (segun denominacion del modelo base; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los ejemplos de evaluacion usan max_model_len=6144 en vLLM |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan cuantizaciones GGUF o AWQ propias) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 9,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal con soporte de entrada imagen-texto (pipeline image-text-to-text), aunque el ajuste fino se ha realizado exclusivamente sobre texto y la evaluacion se ejecuta desactivando las modalidades de imagen y video (`limit_mm_per_prompt={"image": 0, "video": 0}`). El ajuste se realizo con LoRA SFT (rango r64) sobre Adaption AutoScientist, con los adaptadores fusionados en los pesos base mediante `code/merge.py` del repositorio del dataset.

Los datos de entrenamiento son 44.406 ejemplos CVE derivados de NVD, generados con Adaption Adaptive Data y verificados con Adaption Visualize. La seleccion de hiperparametros se hizo en tres rondas sobre un conjunto de desarrollo propio (1.000 + 1.000 CVEs de 2023, sin solapamiento con entrenamiento) y un segundo conjunto dev2 usado solo para puntuar. La ronda final (44.406 filas, incluidas 17.892 filas nuevas de mezcla natural, lr 1e-4) fue la mejor en las cuatro metricas de desarrollo. No se documenta RLHF ni DPO, ni innovaciones de decodificacion especulativa o atencion lineal. El modelo se evalua con la fase de razonamiento desactivada (`enable_thinking: False`); existe una variante con razonamiento en Oakshat/Qwen3.5-4B-CTI-Think.

## Capacidades

- Clasificacion de causa raiz: mapeo de una descripcion CVE a su CWE, con justificacion breve y el identificador CWE en la ultima linea.
- Prediccion de severidad: generacion del vector CVSS v3.1 a partir de la descripcion CVE, con el vector en la ultima linea.
- Generacion de texto y conversacion en ingles con formato chat (chat template de Qwen3.5).
- Respuesta directa sin fase de pensamiento, con salidas cortas (aproximadamente 130 tokens en RCM y 230 en VSP), lo que reduce coste y latencia en lotes grandes.
- Procesamiento de texto en ingles orientado a dominio de ciberseguridad (CVE, CWE, CVSS).
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: la arquitectura base es image-text-to-text, pero el ajuste y la evaluacion son solo texto y se recomienda desactivar las modalidades multimodales.

## Casos de uso

- Triaje masivo de CVEs en un feed de vulnerabilidades: el modelo procesa descripciones NVD en lote y devuelve el CWE y el vector CVSS v3.1 con salidas de 130-230 tokens, lo que permite clasificar miles de CVEs por hora en una sola GPU consumer.
- Enriquecimiento de inventarios de vulnerabilidades: integrado en un pipeline que ingiere avisos NVD o de fabricante, anade la causa raiz CWE y la severidad CVSS a cada registro para priorizar parches por riesgo.
- Priorizacion de parcheo en operaciones de seguridad: al predecir el vector CVSS v3.1 con un error absoluto medio de 0,543 en CTIBench, el modelo sirve para ordenar colas de remediacion cuando el vector oficial aun no esta publicado.
- Analisis de vulnerabilidades recien publicadas: en el conjunto fresco de octubre y noviembre de 2026 obtiene 61,0 de accuracy en RCM y 0,889 de MAD en VSP, por lo que es util para alertar sobre CVEs del dia con antelacion a la publicacion del analisis oficial.
- Generacion de informes tecnicos de amenazas: el modelo produce una justificacion breve junto al CWE, aprovechable como borrador de explicacion de causa raiz para boletines internos o tickets de seguridad.
- Clasificacion automatica en plataformas de bug bounty o gestion de vulnerabilidades: como componente de un servicio que etiqueta cada reporte con CWE y severidad estimada antes de la revision humana.
- Evaluacion comparativa de modelos de seguridad: al estar ajustado sobre CTIBench y publicar resultados con intervalos de confianza, sirve como linea base reproducible para experimentos de CTI en entornos academicos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre CTIBench (NeurIPS 2024), con 1.000 items RCM y 1.000 items VSP. RCM es accuracy (mayor es mejor); VSP es la diferencia absoluta media entre la puntuacion CVSS base predicha y la real (menor es mejor).

| Modelo | CTI-RCM | CTI-VSP (MAD) |
|---|---|---|
| GPT-4o-mini (reportado) | 65,5 | 0,79 |
| Qwen3.5-4B, base | 57,0 | 1,319 |
| Qwen3.5-4B-CTI (este modelo) | 73,0 (IC 95%: 70,2 a 75,7) | 0,543 (IC 95%: 0,485 a 0,601) |
| Qwen3.5-4B-CTI-Think | 74,4 | 0,677 |

Conjunto fresco de CVEs publicados en octubre y noviembre de 2026, posteriores a todos los datos de entrenamiento (1.000 RCM y 550 VSP):

| Modelo | Fresh RCM | Fresh VSP (MAD) |
|---|---|---|
| Qwen3.5-4B, base | 30,3 (estricto 28,6) | 1,345 (estricto 2,053) |
| Qwen3.5-4B-CTI | 61,0 | 0,889 |

El autor indica que todas las mejoras sobre el modelo base son estadisticamente significativas (McNemar emparejado p < 1e-36 para RCM; intervalos bootstrap alejados de cero para VSP). En la evaluacion "estricta", las respuestas no parseables del base se cuentan como incorrectas (53 items RCM y 165 VSP sin respuesta valida); este modelo responde de forma valida en todos los items.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 9,7 GB en safetensors (pesos en precision de publicacion); el autor no documenta requisitos de VRAM por cuantizacion.
- GPU recomendadas: no disponibles de forma explicita. El autor evalua con vLLM y `max_model_len=6144`, configuracion compatible con GPU de gama alta y, probablemente, con GPU consumer de 24 GB en cuantizacion reducida, aunque este dato no esta confirmado.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: vLLM (documentado con ejemplo de codigo), transformers (libreria declarada) y cualquier entorno compatible con Qwen3.5-4B, ya que el modelo tiene la misma arquitectura y ficheros que el base. No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo senala que las salidas son cortas (aproximadamente 130 tokens en RCM y 230 en VSP), lo que abarata el procesado de muchos CVEs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CTI-RCM | CTI-VSP (MAD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-CTI | 4B | no disponible (evaluado con 6144) | 73,0 | 0,543 | apache-2.0 | Hugging Face (repo Oakshat) |
| Qwen3.5-4B (base) | 4B | no disponible | 57,0 | 1,319 | apache-2.0 (heredada) | Hugging Face (Qwen) |
| Qwen3.5-4B-CTI-Think | 4B | no disponible | 74,4 | 0,677 | apache-2.0 | Hugging Face (Oakshat) |
| GPT-4o-mini (reportado) | no disponible | no disponible | 65,5 | 0,79 | propietaria | API de OpenAI |

La variante Think obtiene mayor accuracy en RCM (74,4 frente a 73,0) pero peor MAD en VSP (0,677 frente a 0,543) y requiere fase de razonamiento, por lo que es mas costosa por item. El modelo base queda claramente por debajo en ambas tareas y, ademas, falla en dar respuesta valida en 53 items RCM y 165 VSP.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con datos NVD, el modelo puede heredar los sesgos de etiquetado y la cobertura del NVD (por ejemplo, descripciones escasas o CWE asignados de forma inconsistente).
- Riesgo de alucinacion: el modelo genera una justificacion textual antes del CWE o del vector; esa justificacion puede contener afirmaciones no sustentadas en la descripcion CVE aunque la etiqueta final sea correcta. Se recomienda extraer solo la ultima linea y validar el formato.
- Limitaciones de idioma: solo ingles declarado; las descripciones CVE en otros idiomas no estan cubiertas.
- Limitaciones de contexto: no se documenta la longitud de contexto nativa; la evaluacion usa 6144 tokens y descripciones CVE muy largas podrian truncarse.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-4B y conviene verificar las condiciones de la licencia del base.
- Caveat de evaluacion: los resultados de CTIBench y del conjunto fresco son declarados por el autor y no estan verificados (`verified: false` en el model-index). El propio autor senala que el modelo base obtiene puntuaciones infladas bajo la regla oficial de CTIBench porque se excluyen las respuestas no parseables; las comparaciones deben hacerse en modo estricto.
- Modo de pensamiento: debe mantenerse desactivado (`enable_thinking: False`) para este modelo; activarlo degrada el resultado en VSP y aumenta el coste.
- Uso en produccion: el modelo esta especializado exclusivamente en mapeo CVE a CWE y CVE a CVSS; no debe emplearse como asistente general ni como fuente de verdad sin revision humana, dado que la severidad CVSS predicha tiene un error absoluto medio de 0,543 en CTIBench y 0,889 en CVEs nuevos.
- Multimodalidad: aunque la arquitectura base admite imagen y texto, el ajuste es solo texto; no hay evidencia de rendimiento en tareas de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oakshat/Qwen3.5-4B-CTI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Oakshat/cti-nvd-sft
- Variante con razonamiento: https://huggingface.co/Oakshat/Qwen3.5-4B-CTI-Think
- Dataset de evaluacion CTIBench: https://huggingface.co/datasets/AI4Sec/cti-bench
