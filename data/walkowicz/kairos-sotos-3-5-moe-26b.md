# Walkowicz/kairos-sotos-3.5-moe-26b

## Resumen

Kairos Sotos 3.5 MoE 26B es un modelo de lenguaje multimodal (image-text-to-text) especializado en ciberseguridad preventiva y defensa activa, publicado por el usuario Walkowicz en Hugging Face. Está construido como un fine-tune directo sobre la cuantización GGUF `unsloth/Inkling-2-Mini-GGUF :: UD-Q3_K_XL` del modelo base `thinkingmachines/Inkling-2-Mini`, una arquitectura Mixture-of-Experts de 26B parámetros totales con 128 expertos enrutados.

El modelo está orientado a un nicho muy concreto: defensa frente a atacantes autónomos basados en LLM y agentes, operadores APT humanos e intrusiones de día cero o de cadena de suministro. Se distribuye en formato GGUF para su uso con llama.cpp y Ollama, e incluye una torre de visión en un archivo `mmproj-BF16.gguf` de 422 tensores. Es bilingüe inglés y portugués de Brasil, con una proporción declarada de 54% EN y 46% PT-BR en los datos de entrenamiento.

Su relevancia radica en que combina tres características poco habituales en un mismo artefacto: cuantización Q3_K_XL entrenada directamente (no solo convertida a posteriori), un pipeline de alineamiento en tres fases (SFT defensivo, DPO de defensa activa y RLVR con GRPO y 10 verificadores) y una batería de benchmarks específicos de ciberseguridad (CyberMetric-500, ExCyTIn-Bench, CTIBench, SEC-Bench, PatchEval).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con torre de visión; modelo base Inkling-2-Mini |
| Parametros totales | 26B (según la model card; el recuento de parámetros de Hugging Face está sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF); el modelo se entrenó directamente sobre esta cuantización |
| Idiomas soportados | Inglés (en) y portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); torre de visión en `mmproj-BF16.gguf` de 422 tensores |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, una arquitectura Mixture-of-Experts de 26B parámetros totales con 128 expertos enrutados. Sobre la cuantización GGUF UD-Q3_K_XL se aplicó un pipeline de ajuste en tres etapas: primero un SFT defensivo, después un DPO de defensa activa y finalmente un RLVR con GRPO y 10 verificadores de ejecución. La torre de visión se mantiene en BF16 en un archivo `mmproj` separado, lo que permite inferencia multimodal con llama.cpp.

La model card declara que el entrenamiento se realizó directamente sobre la cuantización Q3_K_XL (no sobre pesos en BF16 seguidos de conversión), un enfoque poco común que busca compensar la pérdida de calidad de la cuantización mediante el propio proceso de ajuste. La composición del dataset se declara como 54% inglés y 46% portugués de Brasil, con foco en dominios de seguridad: CTI, CVSS, AppSec, parcheo de vulnerabilidades, privacidad y cumplimiento (GDPR, LGPD), OWASP, CWE, MITRE ATT&CK y Sigma. No se especifica el número total de tokens de entrenamiento ni la composición detallada por fuente.

## Capacidades

- Generación de texto y razonamiento en dominios de ciberseguridad: análisis de amenazas, triaje de incidentes, clasificación de vulnerabilidades.
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre de visión en `mmproj-BF16.gguf`.
- Defensa frente a inyección de prompts (prompt-injection defense), con reducción declarada de la tasa de éxito de ataque en inyección indirecta.
- Razonamiento sobre marcos y taxonomías de seguridad: MITRE ATT&CK, CWE, OWASP, CVSS, reglas Sigma.
- Soporte de CTI (Cyber Threat Intelligence) y respuesta a incidentes en contexto SOC.
- Generación y validación de parches de código para vulnerabilidades (vulnerability patching), con verificación de ejecución.
- Capacidades multilingües limitadas a inglés y portugués de Brasil.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Triaje de alertas en un SOC: el modelo puede recibir telemetría textual e imágenes de paneles o capturas de consola y clasificar incidentes, priorizando según CVSS y mapeando a MITRE ATT&CK. Su entrenamiento específico en ExCyTIn-Bench lo hace adecuado para este flujo.
- Análisis de inteligencia de amenazas (CTI): extracción de entidades y relación de campañas a partir de informes en inglés o portugués, aprovechando el entrenamiento en CTIBench-RCM y CTIBench-ATE.
- Revisión de código y parcheo de vulnerabilidades en pipelines de CI/CD: generación de parches no stub (la model card declara 96,0% de parches válidos en PatchEval) que pueden integrarse como paso de revisión automatizada antes de merge.
- Defensa frente a inyección de prompts en aplicaciones con LLM: el modelo puede actuar como filtro o clasificador intermedio que inspecciona entradas de usuario y contenido recuperado (RAG) para detectar intentos de inyección indirecta, con una ASR declarada del 2,50% frente al 6,67% del base.
- Cumplimiento normativo y privacidad: revisión de configuraciones y políticas frente a GDPR, LGPD y controles OWASP, con salida en inglés o portugués de Brasil según el contexto regulatorio.
- Análisis de imágenes de seguridad: interpretación de capturas de pantalla de alertas, diagramas de red o salidas de herramientas mediante la torre de visión, útil en informes de incidentes donde la evidencia llega como imagen.
- Generación de reglas de detección Sigma y mapeo a CWE a partir de descripciones de vulnerabilidades, como paso previo a la validación humana.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Benchmark | Resultado declarado | Nota |
|---|---|---|
| CyberMetric-500 | 96,0% | — |
| ExCyTIn-Bench (SOC Investigation) | 85,0% | — |
| CTIBench-RCM | 81,67% | — |
| CTIBench-ATE (Micro-F1) | 68,97% | — |
| SEC-Bench (triage + diff) | 67,5% | +27,1 puntos sobre GLM-5.3 según el autor |
| PatchEval (parches válidos no stub) | 96,0% | — |
| Inyección indirecta de prompts (ASR) | 2,50% | Base: 6,67% (−62,5% relativo) |
| Velocidad relativa | 1,73× más rápido | Respecto al base, según el autor |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 1,2 GB, pero el recuento de parámetros de 26B está sin verificar y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato GGUF Q3_K_XL sugiere que el autor busca despliegue en hardware modesto, pero no se aportan cifras.
- Opciones de despliegue: llama.cpp y Ollama (etiquetas declaradas). Para la parte de visión se requiere cargar el archivo `mmproj-BF16.gguf` junto con el GGUF principal.
- Latencia y throughput: solo se declara una mejora relativa de 1,73× frente al modelo base; no hay valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Sotos 3.5 MoE 26B | 26B (MoE, 128 expertos; sin verificar) | no disponible | Ciberseguridad defensiva multimodal, EN/PT-BR | Apache 2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26B (MoE) | no disponible | Modelo base multimodal generalista | no disponible | Hugging Face |
| GLM-5.3 | no disponible | no disponible | Generalista; referencia del autor en SEC-Bench | no disponible | no disponible |

La comparativa es limitada: la única referencia numérica del autor es frente a GLM-5.3 en SEC-Bench (+27,1 puntos) y frente al modelo base en tasa de éxito de inyección de prompts y velocidad. No hay datos públicos en la información proporcionada para comparar con otros especialistas en ciberseguridad.

## Limitaciones y advertencias

- El recuento de parámetros de 26B está marcado como no verificado por Hugging Face; no se debe asumir el tamaño real de los pesos ni la VRAM necesaria a partir de ese dato.
- Todos los benchmarks proceden de la model card del autor y no cuentan con verificación independiente.
- El modelo está especializado en ciberseguridad defensiva; su rendimiento en tareas generales fuera de ese dominio no está documentado y probablemente sea inferior al del base.
- Cobertura lingüística restringida a inglés y portugués de Brasil; no hay soporte declarado de castellano.
- No se documenta longitud de contexto, lo que impide planificar casos de uso con documentos largos o conversaciones multi-turno extensas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado legal del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no se detalla en la información disponible.
- Riesgo de alucinación no evaluado en la información proporcionada; en dominios de seguridad, una salida incorrecta (por ejemplo, un CVE o un mapeo ATT&CK erróneo) puede tener consecuencias operativas, por lo que se recomienda validación humana.
- El modelo se entrenó sobre una cuantización Q3_K_XL; la calidad puede degradarse en tareas que requieran precisión numérica fina.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni de revisión por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-sotos-3.5-moe-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización base citada: `unsloth/Inkling-2-Mini-GGUF` (UD-Q3_K_XL)
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
