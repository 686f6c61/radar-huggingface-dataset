# northwoodsystems/guardian-27b

## Resumen

Northwood Guardian 27B es un adaptador LoRA (PEFT) publicado por northwoodsystems para el modelo base Qwen3.8-27B, especializado en reparación defensiva de vulnerabilidades (remediación de CVE) y endurecimiento de código. Se distribuye con licencia Apache-2.0 y está pensado para ejecutarse en una sola GPU en FP8, lo que lo hace relevante para equipos de seguridad que necesitan automatizar parcheo de código real sin depender de infraestructura multi-GPU.

El modelo no es un transformer entrenado desde cero, sino un ajuste fino sobre Qwen3.8-27B combinado con el adaptador harness-hub/Qwen3.8-27B-super-adapter. El entrenamiento se realizó con Halo 1.3.0 mediante GRPO híbrido on-policy con entornos Docker reales y RFT (rejection fine-tuning), en dos rondas, más un "souping" en espacio de pesos. El resultado se empaqueta como adaptador de rango 32 sobre 256 capas lineales objetivo.

La propuesta de valor es concreta: mejorar la tasa de parcheo correcto de CVEs reales frente al Qwen3.8-27B sin modificar, pasando de 16,33% a 42,86% en el conjunto Dev 94 (n=49 emparejados), con una diferencia estadísticamente significativa (McNemar p=0,00235). Está orientado a competición (White Circle Halo Competition) y a uso defensivo, no a generación generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-27B) con adaptador LoRA (r=32, lora_alpha=64) |
| Parametros totales | 27B (modelo base); adaptador LoRA de rango 32 sobre 256 capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131072 tokens (configurado en vLLM durante evaluación) |
| Tipos de cuantizacion | FP8 (usado en evaluación con vLLM); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere fusión FP32→BF16 con el base y el super-adapter |
| Tamano del repo | 37,8 GB |
| Dataset de entrenamiento | northwoodsystems/guardian-cve-rl-v2 |
| Framework de entrenamiento | Halo 1.3.0 sobre 1× H200 (141 GB) |
| SHA-256 del adaptador | ffa8ea69a3ef32215bd689f9aadc13d0d16aabb71f0eeebde5eec05fa0879389 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre la fusión exacta FP32→BF16 de Qwen/Qwen3.8-27B y harness-hub/Qwen3.8-27B-super-adapter. La fusión cubre 256/256 capas lineales objetivo y 512/512 tensores LoRA, con un max_rel_delta de 0,001254. No se trata de un modelo nuevo desde cero, sino de un post-entrenamiento sobre una base ya ajustada, lo que implica que el adaptador hereda la arquitectura transformer decoder-only de Qwen3.8-27B y su ventana de contexto de 131072 tokens.

El entrenamiento se realizó en dos rondas con Halo 1.3.0 sobre una H200. La ronda 1 (89 pasos, 168 minutos) combinó GRPO híbrido y RFT con lr=2,5e-5, kl_beta=0,02 y lambda_rft=0,50, usando un ancla KL exacta sobre base_super mediante disable_adapter(), sobre 795 episodios multi-turno limpios no-PHP con trayectorias reales de opencode@1.18.35 en Docker, seguido de souping en espacio de pesos con alpha=0,80. La ronda 2 (41 pasos, 114 minutos) consistió en una ola de rollouts on-policy de 144 ensayos (36 tareas frontier en Go/C/C++/Java/Rust × k=4, con 96/140 = 68,6% de tasa de éxito), reanudando GRPO híbrido y RFT con lr=1,2e-5 y kl_beta=0,025, con replay balanceado JS/TS/Python, y un barrido de souping de 6 alphas que seleccionó alpha=0,90 (6/6 fidelidad XML de OpenCode, 0 fugas de harness, 6/6 estructura de etiquetas think).

## Capacidades

- Generación de parches de código para vulnerabilidades reales (CVE) y verificación de regresiones de seguridad.
- Razonamiento multi-paso con modo de pensamiento estructurado (etiquetas think) verificado en 6/6 casos durante el souping.
- Tool calling y function calling: soporte de parser qwen3_xml y enable-auto-tool-choice en vLLM.
- Ejecución de trayectorias de agente en entornos Docker reales mediante opencode@1.18.35.
- Trabajo multi-turno con contexto largo (hasta 131072 tokens) para análisis de repositorios y cadenas de parcheo.
- Cobertura multi-lenguaje en entrenamiento: Go, C, C++, Java, Rust, JavaScript, TypeScript y Python (PHP excluido explícitamente en la ronda 1).
- Capacidades multilingües de texto: no disponibles (no se documentan idiomas soportados).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Remediación automatizada de CVEs en pipelines de seguridad: el modelo recibe el código vulnerable y el identificador CVE, genera un parche y lo valida contra verificadores de exploit en Docker; su entrenamiento con GRPO sobre entornos reales lo hace adecuado para este flujo.
- Triaje y parcheo en CI/CD: integrado vía vLLM con tool calling y parser qwen3_xml, puede insertarse como paso de pre-merge que propone parches y ejecuta tests de regresión de seguridad antes de la revisión humana.
- Auditoría de dependencias en monorepos: gracias a los 131072 tokens de contexto, puede analizar árboles de dependencias y ficheros de configuración completos para localizar versiones vulnerables y proponer actualizaciones con parche.
- Asistente de revisión de código orientado a seguridad: genera explicaciones de la debilidad (CWE) y del parche propuesto, útil para equipos que necesitan justificar cambios ante revisores.
- Endurecimiento de código en lenguajes de sistemas: con cobertura de C, C++, Go, Java y Rust en entrenamiento, es aplicable a la corrección de desbordamientos, use-after-free y condiciones de carrera en bases de código de sistemas.
- Automatización de respuesta a incidentes: dado un aviso de CVE recién publicado, el modelo puede generar un borrador de parche y un conjunto de pruebas de verificación en minutos, reduciendo el tiempo de exposición.
- Evaluación comparativa de parcheo en entornos controlados: su harness Docker y sus verificadores de exploit permiten usarlo como referencia en estudios internos de eficacia de parcheo automático.

## Benchmarks y rendimiento

Evaluaciones realizadas en 1× H200 con vLLM FP8, contexto 131072, parser de herramientas qwen3_xml, parser de razonamiento qwen3 y plantilla chat_template.jinja, con 0% de solapamiento con entrenamiento.

| Benchmark | Qwen3.8-27B sin modificar | guardian-27b | Delta emparejado |
|---|---|---|---|
| Real-World CVE Suite (Dev 94, n=49 emparejados) | 8/49 (16,33%) | 21/49 (42,86%); full 93: 38/93 (40,86%) | +26,53 pp (2,6×, +15/-2, McNemar p=0,00235) |
| LiveCVEBench (n=24 emparejados) | 5/24 (20,83%) | 10/24 (41,67%) | +20,83 pp (+7/-2) |
| PatchEval (n=13 emparejados) | 0/13 (0,00%) | 6/13 (46,15%) | +46,15 pp (+6/-0) |
| SEC-bench (n=12 emparejados) | 3/12 (25,00%) | 5/12 (41,67%) | +16,67 pp (+2/-0) |
| vs. Qwen3.8-27B-super-adapter (Dev 94, n=82) | 23/82 (28,05%) | 33/82 (40,24%) | +12,20 pp (+14/-4, McNemar p=0,03088) |
| vs. stage4b/hybrid-final (Dev 94, n=93) | 26/93 (27,96%) | 38/93 (40,86%) | +12,90 pp (+14/-2, McNemar p=0,00418) |
| Terminal-Bench 2.1 Security (22 tareas, terceros) | 8/22 (36,36%); 7/20 (35,0%) limpio | 9/22 (40,91%); 9/20 (45,0%) limpio | +4,55 pp (+4/-3); +10,0 pp (+4/-2) en 20 completadas antes del límite de 45 min |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 27B parámetros; en FP8 requiere aproximadamente 27-30 GB de pesos más overhead de KV cache para 131072 tokens. Una H200 de 141 GB se usó con gpu-memory-utilization 0,92.
- GPU recomendadas: H200 (usada en entrenamiento y evaluación); A100 80 GB y H100 80 GB son opciones viables en FP8; para contexto completo de 131072 tokens se recomienda al menos 80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 con contexto completo; sería necesario cuantización adicional (no documentada) y reducir la ventana de contexto.
- Despliegue: vLLM con cuantización FP8 (comando de referencia en la model card), con enable-prefix-caching, enable-auto-tool-choice, tool-call-parser qwen3_xml y reasoning-parser qwen3. Requiere fusión previa en dos pasos con merge_lora_fp32.py.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en CVE (Dev 94) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| guardian-27b | 27B (LoRA sobre Qwen3.8-27B) | 131072 | 42,86% (n=49) / 40,86% (n=93) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | 131072 | 16,33% (n=49) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-super-adapter | 27B (adaptador) | 131072 | 28,05% (n=82) | Apache-2.0 | Hugging Face |
| stage4b/hybrid-final | 27B (adaptador) | 131072 | 27,96% (n=93) | no disponible | no disponible |

## Limitaciones y advertencias

- Diseñado estrictamente para remediación defensiva de vulnerabilidades y endurecimiento de código; no se documenta su comportamiento en otros dominios.
- Las evaluaciones se realizaron con k=1 (una sola semilla), lo que limita la robustez estadística de los resultados, aunque se reportan pruebas de McNemar para los deltas principales.
- El modelo requiere una fusión en dos pasos (base + super-adapter + adaptador) antes de servir; un uso directo del adaptador sin fusionar puede producir resultados incorrectos.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; se desconoce su comportamiento fuera del dominio de seguridad.
- La cobertura de entrenamiento excluye PHP en la ronda 1, por lo que el rendimiento en ecosistemas PHP no está validado.
- El uso comercial está permitido por Apache-2.0, pero el modelo base y el super-adapter deben verificarse por separado para cumplir sus respectivas licencias.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.
- El contexto completo de 131072 tokens requiere hardware de gama alta (H200/A100/H100); en GPUs de consumo es necesario reducir contexto o cuantizar más, con impacto no documentado en calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northwoodsystems/guardian-27b
- Dataset de entrenamiento: https://huggingface.co/datasets/northwoodsystems/guardian-cve-rl-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Competición White Circle Halo: https://github.com/whitecircle/halo
