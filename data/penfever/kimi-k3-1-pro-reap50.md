# penfever/Kimi-K3.1-Pro-REAP50

## Resumen

Kimi-K3.1-Pro-REAP50 es un artefacto de investigación derivado de Kimi K3.1 Pro, el modelo de mezcla de expertos (MoE) de Moonshot AI. En concreto, se trata de la variante REAP50 v2 de un proceso de poda de expertos enrutados: frente a los 896 expertos por capa del modelo original, retiene los 448 con mayor puntuación REAP en cada una de las 92 capas MoE, reduciendo a la mitad la carga de cómputo de los expertos.

Lo publica el usuario penfever dentro del ecosistema Marin (los avisos de la model card mencionan dicho proyecto), bajo la licencia OpenMDW 1.1 para las contribuciones y la licencia Kimi K3.1 Pro para los pesos heredados. El objetivo declarado es estudiar si se puede reducir el coste de inferencia de un MoE de gran escala sin perder capacidades agénticas: en la evaluación de tareas agénticas reservadas, esta versión acierta 18/20 frente a 17/20 del modelo original, y mantiene 255 de 256 llamadas a herramienta válidas.

Es relevante ahora porque demuestra una vía práctica de compresión de MoE mediante puntuación de enrutamiento (REAP, arXiv:2510.13999) con validación explícita de formato de tool calling y de tareas multi-paso, algo poco habitual en modelos podados que circulan por la comunidad. El autor la etiqueta explícitamente como "artefacto de investigación", sin pruebas de seguridad ni de producción completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas MoE de expertos enrutados (448 de 896 expertos por capa, 92 capas MoE); tipo de atención no disponible |
| Parametros totales | No disponible (el recuento de parámetros de la plataforma no está verificado; la model card no publica el conteo total) |
| Parametros activos | 448 expertos enrutados por capa sobre 896; el número de parámetros activos en inferencia no está disponible |
| Longitud de contexto | 131.072 tokens (valor usado en evaluación con vLLM); el contexto máximo nativo del modelo base no está publicado aquí |
| Tipos de cuantizacion | Pesos MXFP4 preexistentes (propios del modelo base) conservados para los expertos retenidos; sin GGUF ni cuantizaciones de la comunidad en el repositorio |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | OpenMDW 1.1 para las contribuciones de Marin; Kimi K3.1 Pro License para los pesos |
| Formato de pesos | safetensors (librería transformers, código personalizado kimi_k31) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Kimi K3.1 Pro: un transformer con 92 capas MoE, cada una con 896 expertos enrutados. REAP50 v2 aplica poda estructurada de expertos puntuando cada experto por la media del peso de enrutamiento renorm alizado multiplicado por la norma L2 de su salida, agregada sobre los tokens que le fueron enrutados. En cada capa se conservan los 448 expertos con mayor puntuación, manteniendo sus pesos y escalas MXFP4 originales y las filas del router correspondientes. Los índices originales de los expertos se registran en `reap_manifest.json` (SHA-256 `9be0edbc99e96df9d2f352230e9d06c41b55d319359ce235cb410ac8abea3fe2`).

La calibración se hizo con 357 trayectorias generadas por el modelo completo: 261 agénticas y 96 de chat. El replay cubrió 24.609.342 TIDs de token en 1.648 secuencias, con el 98,08 % de los tokens provenientes de trayectorias agénticas. Se conservaron declaraciones de herramientas, razonamiento, llamadas nativas de Kimi y resultados de herramientas cuando estaban presentes. Las 20 tareas agénticas de evaluación quedaron reservadas fuera del conjunto de calibración. No se indica si hubo posteriores etapas de RLHF o DPO propias de esta variante.

## Capacidades

- Generación de texto condicional en modo chat multi-turno, con 131.072 tokens de contexto en la configuración de evaluación.
- Razonamiento agéntico multi-paso: 18 de 20 tareas agénticas reservadas superadas, incluyendo 8/10 de math_tir, 5/5 de SWE-Rebench y 5/5 de CLI-Gym.
- Llamadas a herramienta nativas en formato Kimi, con parser `kimi_k3` en vLLM; 255 de 256 llamadas parseadas, todas con JSON válido según el esquema.
- Resolución de tareas de edición de código y de terminal (SWE-Rebench, CLI-Gym).
- Razonamiento matemático evaluado en Math500 (resultado cualitativo: mejora respecto a la variante v1).
- Capacidades multilingües: sin datos publicados en la model card.
- Atributos de generación: temperatura 0,6 y top-p 0,95 en la configuración del repositorio, con el token de fin de turno de Kimi incluido en la lista EOS.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Pilotos de agentes de codificación autónoma sobre repositorios: el modelo resuelve tareas de modificación de código (5/5 en SWE-Rebench) con tool calling nativo, lo que permite integrarlo en centros de evaluación tipo SWE-bench antes de desplegarlo en pipelines internos de resolución de incidencias.
- Automatización de operaciones por línea de comandos: 5/5 en CLI-Gym sugiere uso en agentes que ejecutan comandos en terminal y leen su salida; adecuado para tareas de diagnóstico y remediación que exigen varios pasos consecutivos.
- Generación de llamadas a función en servicios backend: al mantener 255/256 llamadas parseables, puede integrarse tras un gateway que valide JSON contra el esquema antes de disparar la acción.
- Investigación comparativa de poda de MoE: el repositorio ofrece el manifiesto de mapeo de expertos y dos versiones (v1 y v2) con resultados emparejados, útil para reproducir trabajo experimental sobre puntuación de enrutamiento.
- Prototipado de asistentes con contexto largo (131.072 tokens) en entornos con presupuesto de GPU limitado: permite probar prompts que incluyen documentación extensa o historiales largos de herramientas sin servir el modelo original completo.
- Evaluación de formatos de tool calling con vLLM: el repositorio declara las banderas necesarias (`--enable-auto-tool-choice --tool-call-parser kimi_k3`) y sus tasas de parseo, por lo que sirve como banco de pruebas para el parser de Kimi K3 antes de llevar un modelo mayor a producción.

## Benchmarks y rendimiento

Resultados de la evaluación emparejada publicada en la model card:

| Evaluacion | Kimi K3.1 Pro completo | REAP50 v1 | REAP50 v2 |
|---|---:|---:|---:|
| Tareas agenticas reservadas | 17/20 | 7/20 | 18/20 |
| Llamadas a herramienta parseadas por vLLM | 256/256 | 186/256 | 255/256 |
| Sanity de chat (media de 13 metricas) | 82,95 % | 76,02 % | 73,70 % |
| WinoGrande | 26/32 | 27/32 | 23/32 |

La comprobación de chat usó los mismos 416 ítems en los tres checkpoints (32 por benchmark). V2 mejora en Math500, empata con v1 en cinco benchmarks y puntúa más bajo en siete; la mayor caída respecto a v1 es WinoGrande (de 27/32 a 23/32). No se publican MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 1.671,7 GB y la model card advierte que el recuento de parámetros no está verificado, por lo que no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La evaluación se ejecutó con vLLM usando paralelismo de tensores 4 y paralelismo de pipeline 2, lo que implica al menos 8 GPU para el checkpoint evaluado.
- GPU recomendadas: no disponible en la información publicada.
- Encaje en GPU de consumo: no disponible; el tamaño del repositorio hace inviable un despliegue monorepo en una sola tarjeta.
- Opciones de despliegue: vLLM con las banderas `--enable-auto-tool-choice --tool-call-parser kimi_k3`; el repositorio es de tipo transformers con código personalizado `kimi_k31`. No se mencionan GGUF, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-REAP50 (v2) | No disponible (448/896 expertos por capa en 92 capas MoE) | 131.072 evaluados | 18/20 agenticas; 255/256 tool calls; 73,70 % sanity | OpenMDW 1.1 + Kimi K3.1 Pro License | Hugging Face, transformers |
| Kimi-K3.1-Pro-REAP50 v1 (revision `5bab3858`) | Misma arquitectura, version anterior del manifiesto | No publicado | 7/20 agenticas; 186/256 tool calls; 76,02 % sanity | OpenMDW 1.1 + Kimi K3.1 Pro License | Hugging Face, revision histórica |
| Kimi K3.1 Pro completo (`moonshotai`) | 896 expertos por capa en 92 capas MoE; total no publicado | No publicado en esta información | 17/20 agenticas; 256/256 tool calls; 82,95 % sanity | Kimi K3.1 Pro License | Hugging Face |

No se han identificado otros modelos podados comparables en la información disponible.

## Limitaciones y advertencias

- El autor declara que es un artefacto de investigación "no probado ni evaluado adecuadamente" y "no necesariamente seguro"; el uso en producción queda a riesgo del usuario.
- La poda degrada la sanity de chat respecto al modelo completo (73,70 % frente a 82,95 %) y respecto a la propia v1 (76,02 %), con caídas en siete de trece benchmarks.
- WinoGrande cae de 27/32 en v1 a 23/32 en v2, la mayor regresión entre variantes.
- En la evaluación agéntica, una de las 256 llamadas alcanzó el límite de longitud de salida en una petición financiera de primer turno, lo que indica riesgo de bucles o respuestas truncadas en prompts concretos.
- Aviso de sesgos: no se publican análisis de sesgo para esta variante; al derivar del modelo base, hereda los suyos.
- Riesgo de alucinación: no evaluado específicamente; la sanity de chat es parcial y muestral (32 ítems por benchmark).
- Idiomas soportados: no disponibles; no hay garantías documentadas de cobertura multilingüe.
- Restricciones de licencia: los pesos están bajo la Kimi K3.1 Pro License, por lo que las condiciones comerciales dependen de ese texto y no solo de OpenMDW 1.1; debe revisarse antes de uso comercial.
- Compatibilidad: requiere código personalizado (`kimi_k31`) en transformers y, para tool calling nativo, el parser `kimi_k3` de vLLM; otros motores de inferencia no están documentados.
- El recuento de parámetros no está verificado; planificar el hardware a partir de las 1.671,7 GB del repositorio sin validar la distribución real de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/penfever/Kimi-K3.1-Pro-REAP50
- Revisión anterior (v1): https://huggingface.co/penfever/Kimi-K3.1-Pro-REAP50/tree/5bab385893e7480668371cf8ac2e6b4b92fe4b9e
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Artículo REAP: https://arxiv.org/abs/2510.13999
