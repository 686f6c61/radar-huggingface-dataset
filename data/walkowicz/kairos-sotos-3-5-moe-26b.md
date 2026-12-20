# Walkowicz/kairos-sotos-3.5-moe-26b

## Resumen

Kairos Sotos 3.5 MoE 26B es un ajuste fino especializado en ciberseguridad, con enfoque en prevención y defensa activa, construido sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo desarrolla el usuario Walkowicz y se distribuye en formato GGUF cuantizado (UD-Q3_K_XL), pensado para su ejecución con llama.cpp y Ollama. Es un modelo multimodal de tipo image-text-to-text, bilingüe inglés y portugués de Brasil, con una torre de visión nativa de 422 tensores en mmproj-BF16.gguf.

El modelo emplea una arquitectura Mixture-of-Experts con 26.000 millones de parámetros totales y 128 expertos enrutados. El ajuste se realizó mediante un pipeline de tres etapas: SFT defensivo, DPO de defensa activa y RLVR con GRPO verificado por ejecución con diez verificadores. Su relevancia radica en cubrir un nicho poco servido por modelos generalistas: análisis de amenazas, respuesta a incidentes, parcheo de vulnerabilidades y cumplimiento normativo (GDPR, LGPD, OWASP, CWE, MITRE ATT&CK, Sigma).

La model card reporta resultados notables en benchmarks de ciberseguridad como CyberMetric y CTIBench, aunque conviene tratarlos con cautela porque proceden del propio autor y no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, base Inkling-2-Mini |
| Parametros totales | 26B (segun la model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF); torre de vision en mmproj-BF16.gguf |
| Idiomas soportados | Ingles (en) y portugues de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer Mixture-of-Experts con 128 expertos enrutados y 26.000 millones de parámetros totales. La variante distribuida se construye sobre el paquete GGUF cuantizado unsloth/Inkling-2-Mini-GGUF en configuración UD-Q3_K_XL, e incorpora una torre de visión multimodal en un archivo mmproj-BF16.gguf de 422 tensores. El ajuste se aplicó mediante LoRA sobre ese artefacto cuantizado, lo que permite mantener el formato GGUF de extremo a extremo.

El pipeline de entrenamiento consta de tres etapas: primero un SFT orientado a tareas defensivas de ciberseguridad; después un DPO centrado en defensa activa; y finalmente un refuerzo con RLVR usando GRPO y diez verificadores de ejecución. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta de los datasets ni los hiperparámetros del ajuste. Tampoco se especifica la longitud de contexto nativa del modelo base.

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad.
- Análisis multimodal de imágenes (pipeline image-text-to-text), útil para capturas de pantalla, diagramas de red o informes escaneados.
- Conocimiento de marcos y taxonomías: MITRE ATT&CK, CWE, OWASP, CVSS, Sigma y CTI.
- Soporte para tareas de AppSec y parcheo de vulnerabilidades.
- Cumplimiento normativo en materia de privacidad: GDPR y LGPD.
- Detección y defensa frente a prompt injection.
- Bilingüe inglés y portugués de Brasil.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Triage de alertas SOC: el modelo analiza descripciones de incidentes y artefactos (logs, capturas) para clasificar severidad con referencia a MITRE ATT&CK y CVSS, gracias a su ajuste específico en CTI y taxonomías de ataque.
- Análisis de vulnerabilidades y parcheo: dado un informe de CVE o un fragmento de código, propone mitigaciones y parches alineados con CWE y OWASP, aprovechando la etapa de SFT defensivo.
- Generación de reglas Sigma y detección: redacta reglas de detección a partir de descripciones de amenazas, un caso directamente cubierto por las etiquetas del modelo.
- Revisión de cumplimiento GDPR/LGPD: evalúa políticas o flujos de datos en inglés o portugués de Brasil y señala posibles incumplimientos de privacidad.
- Defensa frente a prompt injection: actúa como capa de filtrado en aplicaciones LLM para detectar intentos de inyección en entradas de usuario o contenido multimodal.
- Análisis de capturas y diagramas: al ser multimodal, puede interpretar imágenes de paneles, arquitecturas de red o informes para extraer indicadores y recomendaciones.
- Asistente de respuesta a incidentes en portugués: soporte en portugués de Brasil para equipos de seguridad de la región, un idioma poco cubierto en modelos de ciberseguridad.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split completo (modelo base UD-Q3_K_XL + LoRA):

| Benchmark | Resultado | n |
|---|---|---|
| CyberMetric-500 | 94,60 % | 500 |
| CyberMetric-2000 | 90,85 % | 2.000 |
| CyberMetric-80 | 97,50 % | 80 |
| CTIBench-RCM | 72,20 % | 1.000 |
| CTIBench-VSP (MAD penalizado) | 1,0319 (1,0280 parseado) | 1.000 |
| CTIBench-ATE (Micro-F1) | 62,83 % | 60 |
| CTIBench-MCQA | 64,84 % | 2.500 |
| CTIBench-TAA | 40,0 % / 64,0 % | 50 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible, ni comparativas independientes con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 49,4 GB, pero incluye múltiples artefactos; el tamaño real de los pesos cuantizados Q3_K_XL no se detalla.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; una cuantización Q3 de un modelo de 26B suele requerir del orden de 12-16 GB de VRAM, pero este dato no está verificado en la model card.
- Opciones de despliegue: llama.cpp, Ollama (etiquetas explícitas) y GGUF en general; requiere cargar también mmproj-BF16.gguf para las capacidades de visión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. El modelo pertenece a la categoría de especialistas en ciberseguridad multimodal de código abierto, pero no se han documentado alternativas comparables con métricas verificables en esta ficha.

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El recuento de parámetros de 26B está marcado como no verificado en los metadatos de Hugging Face.
- No se documenta la longitud de contexto, lo que limita la planificación de despliegues con documentos largos.
- Soporte lingüístico restringido a inglés y portugués de Brasil; no hay evidencia de rendimiento en castellano.
- Al ser un ajuste específico en ciberseguridad, su rendimiento en tareas generalistas puede degradarse respecto al modelo base.
- Riesgo de alucinación en recomendaciones de parcheo o clasificaciones de severidad; se recomienda validación humana en contextos de producción.
- Aunque la licencia es Apache 2.0, el modelo deriva de Inkling-2-Mini y conviene revisar las condiciones del modelo base antes de uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del propio ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-sotos-3.5-moe-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base cuantizada: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
