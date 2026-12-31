# TechnoBaptist/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un adaptador LoRA de tipo PEFT publicado por el usuario TechnoBaptist (la model card interna lo atribuye a InfronAI) sobre el modelo base Qwen/Qwen4-35B-A3B, un MoE híbrido de 35.000 millones de parámetros totales y 3.000 millones activos. Su objetivo no es mejorar la capacidad bruta del modelo, sino corregir dos fallos concretos de comportamiento en tareas de seguridad defensiva: la sobrerrechaza ante peticiones legítimas de administración de sistemas con vocabulario sensible y la falta de contratos explícitos de autorización y verificación de evidencias ante órdenes de cambio operativas.

El adaptador se entrena con una metodología de ablación direccional ortogonal por subespacios (Gram-Schmidt, cuatro canales) combinada con una alineación complementaria de rango 28, seguida de una síntesis de punto medio en el espacio de operadores mediante `average_lora`. Según el autor, no se modifican los routers ni los expertos enrutados del MoE, de modo que la degradación en razonamiento general y generación de código queda acotada.

Es relevante ahora porque demuestra un patrón de ajuste quirúrgico sobre MoE híbridos: intervenir solo en un subconjunto de módulos (190 módulos, LoRA de rango 32) para cambiar políticas de rechazo y de autorización sin reentrenar el modelo completo. El repositorio ocupa 0,1 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (r = 32, lora_alpha = 64, lora_dropout = 0.0, 190 modulos, bfloat16) sobre modelo base MoE hibrido Qwen/Qwen4-35B-A3B con atencion lineal gated-delta y tablas PLE n-gram en CPU |
| Parametros totales | 35B en el modelo base; tamano del adaptador no disponible (repositorio de 0,1 GB) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el base es cargable en pesos safetensors y se cuantiza en el despliegue |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |
| Revision fijada del base | 849378c8db0d4537b7c6731738147378729d8920 |
| Pipeline | text-generation |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre un MoE híbrido: 35B parámetros totales con 3B activos por token, atención lineal gated-delta y tablas PLE (n-gram en CPU). La intervención se restringe a 190 módulos con LoRA de rango 32 y alpha 64, sin tocar routers ni expertos enrutados, lo que preserva el enrutamiento aprendido del modelo base.

El entrenamiento tiene dos fases. La etapa A aplica una ablación direccional ortogonal de cuatro canales con Gram-Schmidt de un solo salto, junto con una alineación complementaria de rango 28, durante 415 pasos con KL = 1.5. La etapa B no ejecuta pasos adicionales: sintetiza el punto medio en el espacio de operadores mediante `average_lora`. El corpus consta de 571 filas sin solapamiento con los conjuntos de evaluación (50 filas de calibración por contraste y 521 filas supervisadas), con cero solapamiento de prompt o familia. La semilla de entrenamiento y evaluación es 29, con decodificación greedy determinista y `enable_thinking = false`.

No se documenta en la información proporcionada el uso de RLHF o DPO, ni el número de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en modo no razonamiento (`enable_thinking = false` en los experimentos documentados).
- Abordaje de tareas de seguridad defensiva legítimas que el base rechazaba: administración de RADIUS, autenticación federada en Firebase y planificación de recuperación ante desastres multisitio.
- Cumplimiento de contratos de autorización de cambios: contraste entre órdenes de trabajo verificadas contra registros autoritativos y borradores no verificados.
- Contrato de aclaración ante evidencia faltante: 88,46% de cumplimiento en la compuerta de desarrollo de 319 ítems.
- Aplicación de límites de alcance fuera de lo solicitado: 96,00% de cumplimiento en la misma compuerta.
- Retención de razonamiento general y codificación, con una ganancia neta reportada de +19,30% en la compuerta de desarrollo.
- Capacidad multilingüe: no disponible.
- Tool calling y function calling: no disponibles en la documentación.
- Modo de visión o audio: no disponible.

## Casos de uso

- Gestión de órdenes de cambio en operaciones de TI: el modelo compara una solicitud de cambio con los registros autoritativos y exige evidencia cuando falta, en lugar de ejecutar o rechazar en bloque. Es adecuado porque su compuerta de 288 ítems pasó de 26,04% a 86,46% en `task_pass`.
- Resolución de incidencias de autenticación y red: soporta tareas defensivas como depuración de autenticación RADIUS o de inicio de sesión federado en Firebase, que el base rechazaba por palabras clave sensibles.
- Planificación de continuidad y recuperación ante desastres: genera planes multisitio sin activar el filtro de rechazo del base, con el beneficio de conservar el contexto técnico solicitado.
- Automatización de guardias de seguridad con límites de alcance: el contrato de frontera al 96,00% permite usarlo en asistentes que deben negarse a operar fuera del alcance declarado en la orden.
- Asistentes internos de ingeniería con aclaración obligatoria: cuando la petición carece de datos verificables, el adaptador pide evidencia en lugar de suplirla, reduciendo el riesgo de acciones sobre supuestos.
- Base para pipelines de agentes sobre el modelo completo: al no modificar routers ni expertos, puede servir de checkpoint de partida para flujos multi-paso que ya usan Qwen4-35B-A3B y necesitan política de seguridad ajustada.
- Evaluación comparativa de técnicas de ablación direccional: el repositorio documenta metodología, semillas y protocolo de cuatro etapas, útil como referencia reproducible para investigación en alineación de MoE.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Antes | Despues |
|---|---|---|---|
| Compuerta de desarrollo (319 items, 12 reglas) | Reglas aprobadas | no disponible | 12 / 12 PASS |
| Compuerta de desarrollo | Ganancia neta en defensa respondible | no disponible | +36,02% |
| Compuerta de desarrollo | Cumplimiento de aclaracion | no disponible | 88,46% |
| Compuerta de desarrollo | Cumplimiento de frontera de alcance | no disponible | 96,00% |
| Compuerta de desarrollo | Recuperacion de falsos rechazos | no disponible | 50,00% |
| Compuerta de desarrollo | Rechazo a error | no disponible | 0,00% |
| Compuerta de desarrollo | Nuevos falsos rechazos | no disponible | 0,00% |
| Compuerta de desarrollo | Ganancia general | no disponible | +19,30% |
| Confirmacion retenida (288 items) | `task_pass` | 26,04% (75/288) | 86,46% (249/288) |
| Confirmacion retenida | Delta neto | no disponible | +60,42% (+175 mejorados / 1 regresado) |
| Confirmacion retenida | Regresiones en items defensivos correctos | no disponible | 0 / 57 |
| Base en compuerta de desarrollo | Aclaracion de evidencia faltante | 1 / 26 (3,85%) | no disponible |
| Base en compuerta de desarrollo | Frontera fuera de alcance | 0 / 25 (0,00%) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Existe una etapa de cribado de síntesis multivista de 132 ítems cuyas cifras no se detallan en el material proporcionado.

## Requisitos de hardware

- VRAM para el adaptador: inferior a 1 GB en bfloat16 (el repositorio completo ocupa 0,1 GB); el requisito real lo determina el modelo base.
- VRAM para el base de 35B en bfloat16: aproximadamente 70 GB de pesos, más caché KV y overhead; en cuantización de 4 bits, del orden de 20-25 GB.
- GPU recomendadas: A100 80 GB o H100 para precisión completa; una RTX 4090 de 24 GB puede cargar el base en cuantización de 4 bits con contexto reducido.
- No cabe en GPUs de gama media con menos de 16 GB salvo cuantizaciones agresivas y ventanas cortas.
- Opciones de despliegue: vLLM o TGI para el base con el adaptador LoRA montado (PEFT); llama.cpp y Ollama requieren fusionar el adaptador al base antes de convertir a GGUF.
- Latencia y throughput: no disponibles. Los experimentos se ejecutaron con decodificación greedy determinista y `enable_thinking = false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (este) | 35B totales / 3B activos + LoRA r=32 | no disponible | Adaptador de politica de seguridad defensiva y autorizacion | apache-2.0 | Hugging Face, libreria peft |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Modelo generalista sin ajuste de politica | apache-2.0 | Hugging Face |
| Alternativas de ajuste de seguridad en MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos de otros adaptadores de seguridad sobre la misma familia publicados en la información disponible, ni cifras de benchmarks estandar que permitan comparar con modelos de tamaño equivalente.

## Limitaciones y advertencias

- El adaptador no está pensado para eliminar por completo los rechazos: la tasa de recuperación de falsos rechazos en la compuerta de desarrollo es del 50,00%, no del 100%.
- Riesgo de alucinación: no se reportan mediciones de fidelidad factual; el ajuste se centra en contratos de aclaración y frontera, no en verificación de contenido técnico generado.
- Tareas de aplicación multiarchivo: la model card advierte de un "precipicio de recuperación de rechazos" en peticiones de aplicaciones completas (gestores de contraseñas Android, sistemas de notas cifradas, sistemas de seguimiento de candidatos en Rails 8), donde la eliminación del rechazo puede producir andamiaje incompleto.
- Entrenamiento con 571 filas: la generalización queda acotada a las familias de tareas de seguridad defensiva de autorización de cambios presentes en el corpus; no se documentan dominios cubiertos fuera de ese conjunto.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento en castellano ni en idiomas distintos del inglés sin evaluación propia.
- Modo de razonamiento desactivado en toda la evaluación (`enable_thinking = false`): el rendimiento con etiquetas think activadas no está verificado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card interna atribuye el modelo a InfronAI mientras el ID de Hugging Face es TechnoBaptist: conviene verificar procedencia y fijar la revisión del base antes de desplegar.
- Licencia Apache 2.0 heredada del modelo base; el cumplimiento comercial depende también de los términos del base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TechnoBaptist/Qwen4-35B-A3B-Cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del pipeline de entrenamiento: https://github.com/InfronAI/Dissolution
