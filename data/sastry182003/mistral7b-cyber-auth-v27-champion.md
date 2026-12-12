# sastry182003/mistral7b-cyber-auth-v27-champion

## Resumen

Mistral-7B-Cyber-Auth v27-champion es un ajuste fino supervisado (post-training) del modelo mistralai/Mistral-7B-Instruct-v0.3, desarrollado por el equipo MenInBlack para la competición White Circle Halo (pista ft-mistral) usando la infraestructura Halo 1.3.0. El modelo está especializado en la evaluación estática de políticas de autorización en formato OpenFGA y Cedar: recibe una consulta de autorización y devuelve un JSON canónico con la decisión, sin invocar herramientas externas.

El problema que aborda es concreto: los modelos generalistas fallan sistemáticamente al razonar sobre políticas de control de acceso declarativas, un dominio donde la corrección exacta es crítica para la seguridad. Según la model card, el checkpoint parte de una base de 7.248 millones de parámetros, emplea una arquitectura transformer densa (la de Mistral-7B-Instruct-v0.3) y se distribuye en bfloat16 con licencia Apache 2.0.

Su relevancia radica en la mejora medida frente al modelo base: +33,3 puntos en el conjunto held-out de OpenFGA y +87,0 puntos en Cedar no visto, con una reducción del 45,4 % en tokens de salida. El modelo se publica como checkpoint fusionado independiente, listo para servir con vLLM o Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM de la model card; la ventana nativa del modelo base es de 32768 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 14,5 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del transformer denso de Mistral-7B-Instruct-v0.3 y se distribuye como checkpoint fusionado en bfloat16, sin adaptadores separados. El post-entrenamiento se realizó sobre el dataset adityakm24/cyber-auth-halo-dataset, cuyas etiquetas fueron generadas por motores deterministas (openfga/openfga:v1.23.0 y @cedar-policy/cedar-wasm@4.15.0), es decir, sin etiquetas generadas por LLM. Las etiquetas del repositorio incluyen grpo y model-soup, lo que sugiere el uso de optimización de política con recompensa verificable y una fusión de pesos de varios candidatos para producir el checkpoint "champion".

La model card declara una garantía de cero fugas: 0 colisiones exactas de SHA-256 entre los prompts de entrenamiento y los conjuntos de evaluación (held-out OpenFGA de 156 ítems, cedar_probe de 61, Cedar no visto de 200 y el conjunto externo AuthorizationPairs de 1.794). El modelo opera en modo de un solo turno y sin llamadas a herramientas, produciendo JSON canónico válido en el 100 % de los casos en primera pasada según las métricas reportadas.

## Capacidades

- Evaluación de políticas de autorización OpenFGA: dada una consulta y un modelo de autorización, devuelve la decisión en JSON canónico.
- Evaluación de políticas Cedar: mismo flujo para el lenguaje de políticas Cedar, con un 91,5 % de exactitud en dominios no vistos.
- Salida estructurada: 100 % de JSON canónico válido en primera pasada y 0 % de truncamiento en todas las particiones y semillas evaluadas.
- Eficiencia de salida: genera un 45,4 % menos de tokens que el modelo base en las 417 tareas estructuradas.
- Razonamiento general: mantiene capacidades de conocimiento general, matemáticas, lógica y uso de herramientas (87,5 % en el conjunto de capacidad general de 40 ítems).
- Modo de un solo turno: no soporta tool calling ni razonamiento multi-paso con agentes; el autor lo describe explícitamente como evaluación estática de un turno.
- Multilingüe: limitado a inglés según la model card.
- Sin rol nativo de sistema: las instrucciones de sistema deben incorporarse al inicio del primer turno de usuario.

## Casos de uso

- Auditoría de políticas OpenFGA en CI/CD: el modelo puede evaluar pares consulta-política y detectar decisiones incorrectas antes de desplegar cambios en el modelo de autorización, gracias a su 84,6 % de exactitud en el conjunto held-out.
- Migración de políticas a Cedar: sirve para validar la semántica de políticas Cedar reescritas desde otro motor, con un 91,5 % de exactitud en dominios no vistos y una reducción del 46,4 % en tokens frente al base.
- Generación de casos de prueba de autorización: a partir de una política, el modelo produce decisiones esperadas en JSON que pueden usarse como base de tests de regresión.
- Asistente interno para equipos de seguridad: responde consultas de autorización en lenguaje natural y devuelve la decisión estructurada, integrándose en herramientas internas de revisión.
- Etiquetado asistido de datasets de autorización: con el 100 % de JSON válido en primera pasada, puede pre-etiquetar pares consulta-decisión para revisión humana posterior.
- Comparación de motores de políticas: al cubrir tanto OpenFGA como Cedar, permite contrastar el comportamiento esperado de una misma regla en ambos lenguajes durante una migración.
- Filtrado previo en pipelines de revisión: su bajo coste de salida (61,2 tokens por tarea) lo hace adecuado para clasificar grandes volúmenes de consultas antes de un análisis más profundo.

## Benchmarks y rendimiento

Resultados reportados en la model card (exact match estricto, evaluado con el grading.py de UltraTerminal sin modificar):

| Benchmark (n) | Base Mistral-7B-Instruct-v0.3 | v27-champion (T=0.0) | v27-champion (3 semillas, T=0.7, top_p=0.95) | Ganancia vs base |
|---|---:|---:|---:|---:|
| Held-out OpenFGA (156) | 51,30 % | 84,62 % | 83,55 % ± 0,98 % | +33,3 pts |
| cedar_probe (61) | 0,00 % | 91,80 % | 91,80 % ± 1,64 % | +91,8 pts |
| Cedar no visto disjunto (200) | 4,50 % | 91,50 % | 90,00 % ± 1,32 % | +87,0 pts |
| AP-native externo (1.594) | 71,46 % (Bal 62,7 %) | 65,43 % (Bal 68,0 %) | 64,93 % ± 0,39 % | +5,3 pts Bal Acc |
| AP-language externo (200) | 75,50 % | 88,50 % (AUC 0,938) | 87,33 % ± 1,04 % | +13,0 pts |
| Capacidad general (40) | 77,50 % | 87,50 % | 87,50 % ± 2,50 % | +10,0 pts |
| Media de 6 benchmarks | 46,80 % | 84,89 % | 84,19 % ± 0,50 % | +38,09 pts |

Métricas de formato y eficiencia: 100 % de JSON canónico válido en primera pasada, 0 % de truncamiento, 112,1 a 61,2 tokens por tarea en las 417 tareas estructuradas y 525,2 a 68,8 tokens por tarea resuelta (en Cedar no visto, de 3.679,6 a 97,1).

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 14,5 GB solo para los pesos, más overhead de caché KV; se recomienda un mínimo de 16-18 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16. En GPU consumer de 16 GB (RTX 4080, 4060 Ti 16 GB) puede requerir cuantización, no documentada por el autor.
- Cabe en GPU consumer: sí en RTX 4090 (24 GB) en bfloat16; en tarjetas de 16 GB solo con cuantización no oficial.
- Despliegue: vLLM (ejemplo documentado con dtype bfloat16 y max_model_len=8192), Transformers; llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles de forma explícita; la reducción del 45,4 % en tokens de salida y del 86,9 % en tokens por tarea resuelta implica un coste de generación notablemente menor que el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Cyber-Auth v27-champion | 7,25 B | 8192 (configurado) | Evaluación de políticas OpenFGA/Cedar | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 (base) | 7,25 B | 32768 | Instrucciones generales | Apache 2.0 | Hugging Face |
| Egbertjing/authorizationpairs | no disponible | no disponible | Dataset externo de pares de autorización | no disponible | Hugging Face (dataset) |

No se dispone de información sobre otros modelos ajustados específicamente para evaluación de políticas de autorización que permitan una comparación directa de rendimiento.

## Limitaciones y advertencias

- Ámbito restringido: solo evaluación estática de un turno; no soporta tool calling, agentes ni razonamiento multi-paso.
- Idioma: únicamente inglés; no se garantiza comportamiento en castellano u otros idiomas.
- Sin rol nativo de sistema: las instrucciones de sistema deben fusionarse con el primer turno de usuario, lo que puede degradar el seguimiento de instrucciones complejas.
- Riesgo de alucinación: aunque el JSON es siempre válido, la decisión puede ser incorrecta; en el conjunto externo AP-native el modelo obtiene 65,43 %, por debajo del 71,46 % del base en exactitud bruta (mejora solo en precisión balanceada).
- Sesgos: no se documentan análisis de sesgos; el entrenamiento se limita a políticas sintéticas generadas por motores deterministas.
- Validación externa limitada: el conjunto AuthorizationPairs es solo de reporte y el modelo tiene 0 descargas y 0 likes, sin validación independiente por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre decisiones de autorización erróneas recae en el integrador; no debe usarse como única fuente de verdad en producción sin validación con el motor real.
- Fecha de creación futura (2026-12-12) en los metadatos de Hugging Face, lo que conviene verificar antes de integrarlo en pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sastry182003/mistral7b-cyber-auth-v27-champion
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Dataset de entrenamiento: https://huggingface.co/datasets/adityakm24/cyber-auth-halo-dataset
- Dataset externo de evaluación: https://huggingface.co/datasets/Egbertjing/authorizationpairs
- OpenFGA: https://github.com/openfga/openfga
- Cedar: https://github.com/cedar-policy/cedar
