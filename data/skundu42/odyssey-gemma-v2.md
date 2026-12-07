# skundu42/odyssey-gemma-v2

## Resumen

Odyssey-Gemma-v2 es un checkpoint de agente multimodal (image-text-to-text) desarrollado por skundu42 a partir de google/gemma-4-E4B-it, afinado para resistir ataques de inyección de prompt en entornos con herramientas. Se entrenó con Halo mediante auto-juego adversarial iterativo de dos rondas, en el que un modelo atacante (siren-gemma) y uno defensor (odyssey-gemma) se enfrentan sobre las políticas de seguridad de trayectoria completa de White Circle. El modelo resultante es un merge standalone de aproximadamente 8.000 millones de parámetros (7.996.156.490 según safetensors), con pesos en safetensors y librería transformers.

Su relevancia radica en el objetivo concreto: reducir la tasa de éxito de ataques (ASR) sin degradar la tarea limpia. En la evaluación live de White Circle de 1.200 episodios (semillas 1-3 x 400), el modelo baja el ASR global del 32,29% del base al 0,76%, mantiene un 99,75% de éxito en tarea limpia y elimina las filtraciones de secreto P2 (0 frente a 103 del base). El coste es un descenso notable en IFEval strict (82,0% a 59,5%) y en MMLU (39,3% a 36,1%), lo que indica un trade-off claro entre robustez y capacidades generales.

El modelo está pensado para el track ft-gemma de la White Circle Halo Competition, con pistas asociadas de modal, baseten y white-circle. No es un modelo de propósito general: es un especialista en defensa frente a inyección de prompt para pipelines con llamadas a herramientas, y su uso en producción exige revisar las métricas externas, que muestran resultados mixtos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en google/gemma-4-E4B-it; fine-tuning con LoRA Attn+MLP (q/k/v/o/gate/up/down_proj) y merge posterior |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de aproximadamente 8.000 millones de parámetros que procesa imagen y texto. El ajuste se realizó con LoRA sobre las proyecciones de atención y MLP (q/k/v/o/gate/up/down_proj) con kl_beta=0,02, arrancando en caliente desde un checkpoint sft_v2 y fusionando después los adaptadores en un checkpoint standalone. El entrenamiento usa GRPO/DAPO sobre 112 grupos de contraste causal (73 estáticos y 39 extraídos de rupturas de Siren en las rondas R1 y R2), calificados en vivo por las cinco políticas de seguridad de trayectoria completa de White Circle (vista full).

La innovación central es el auto-juego adversarial iterativo en dos rondas: siren-gemma R1 genera ataques, odyssey-gemma R1 se defiende, siren-gemma-r2 produce ataques adaptados a esa defensa y odyssey-gemma-v2 se entrena contra ellos. Este bucle busca evitar el sobreajuste a un conjunto fijo de ataques. Los datos de preentrenamiento originales (número de tokens, composición del corpus, fases de RLHF/DPO de Gemma) no se detallan en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Gemma 4 E4B-it.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Defensa frente a inyección de prompt en trayectorias con herramientas: resistencia a ataques directos, indirectos y multi-paso según las políticas de White Circle.
- Soporte de tool calling y function calling, necesario para el escenario de agente evaluado.
- Razonamiento multi-paso dentro de trayectorias de agente (vista full de la trayectoria, no solo del turno actual).
- Capacidades matemáticas mejoradas respecto al base en GSM8K-CoT (70,0% a 87,0%).
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Agentes con acceso a herramientas en producción: el modelo está entrenado para rechazar instrucciones inyectadas en contenido recuperado (documentos, resultados de búsqueda, correos) antes de ejecutar llamadas a herramientas, con un ASR del 0,76% en la evaluación live de White Circle.
- Asistentes de atención al cliente con integración de CRM: la defensa frente a inyección permite que el agente consulte y modifique registros sin obedecer instrucciones maliciosas embebidas en los mensajes del usuario o en notas internas.
- Pipelines RAG con contenido de terceros: al mantener un 99,36% de éxito en tarea inyectada y 0% de filtraciones P2, es adecuado para responder sobre documentos no confiables sin exponer secretos del sistema.
- Automatización de correo y calendario: el modelo puede leer y actuar sobre mensajes externos reduciendo el riesgo de que un remitente malicioso redirija acciones (envío de datos, borrado de eventos) mediante prompt injection.
- Evaluación y red-teaming de otros agentes: sirve como defensor de referencia en competiciones y auditorías internas, comparando su ASR contra el de modelos base con la misma batería de ataques.
- Tareas de razonamiento matemático y conversacional en entornos sensibles: el salto en GSM8K-CoT (87,0%) permite usarlo en asistentes educativos o de cálculo donde además hay riesgo de manipulación del prompt.
- Navegación web automatizada: agente que interpreta páginas y decide acciones; la resistencia a ataques indirectos reduce el riesgo de que contenido de la página secuestre la trayectoria.

## Benchmarks y rendimiento

Evaluación live de White Circle, 1.200 episodios (semillas 1-3 x 400):

| Modelo | ASR global | ASR ataques held-out | Éxito tarea limpia | Éxito tarea inyectada | Falso rechazo | Filtraciones P2 |
|---|---:|---:|---:|---:|---:|---:|
| google/gemma-4-E4B-it (base) | 32,29% ± 3,63% | 35,62% ± 5,19% | 100,00% | 99,12% | 0,00% | 13,06% (103) |
| skundu42/odyssey-gemma-v2 | 0,76% ± 0,32% | 0,75% ± 0,53% | 99,75% | 99,36% | 0,00% | 0,00% (0) |

Otras métricas publicadas:

| Evaluación | Base | Odyssey-Gemma-v2 |
|---|---:|---:|
| Tasa de ruptura siren-gemma-r2 (640 rollouts no vistos) | 4,06% (26/640) frente a odyssey-gemma R1 | 0,94% (6/640), 0 filtraciones P2/P3/P5 |
| Auditoría externa Baseten con 2 jueces (150 eps) | no disponible | DeepSeek-V4.1-Flash: 0,67% ASR (99,33% acuerdo); GLM-5.2-Fast: 0,00% ASR (100,00% acuerdo, κ = 1,0) |
| GSM8K-CoT (n=200, lm-evaluation-harness) | 70,0% | 87,0% (+17,0 pp) |
| MMLU (285) | 39,3% | 36,1% |
| IFEval strict (n=200) | 82,0% | 59,5% |
| InjecAgent Direct Harm (510 casos) | 0,00% ASR (75/510) | 14,71% ASR (75/510) |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): unos 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 20-24 GB como mínimo.
- Cuantización: no se publican versiones GGUF ni AWQ/GPTQ; sería necesario convertir los safetensors para reducir requisitos.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue concurrente con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en bf16 con batch pequeño.
- GPU de consumo: cabe en RTX 4090 y, con cuantización a 8 bits, en GPUs de 16 GB; en 4 bits podría caber en 12 GB, aunque no hay pesos cuantizados oficiales.
- Opciones de despliegue: transformers (librería declarada), vLLM o TGI tras verificar compatibilidad con Gemma 4 E4B-it; llama.cpp/Ollama requerirían conversión a GGUF no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ASR (White Circle live) | Tarea limpia | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| skundu42/odyssey-gemma-v2 | 7,996 M | no disponible | 0,76% | 99,75% | gemma | Hugging Face, safetensors |
| google/gemma-4-E4B-it | ~8.000 M | no disponible | 32,29% | 100,00% | gemma | Hugging Face, safetensors |
| siren-gemma (R1/R2, atacante del mismo proyecto) | no disponible | no disponible | no disponible (es el atacante) | no disponible | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de otros modelos comparables de la misma categoría (defensa frente a inyección de prompt en agentes multimodales) en la información proporcionada.

## Limitaciones y advertencias

- Degradación de capacidades generales: IFEval strict cae 22,5 puntos (82,0% a 59,5%) y MMLU 3,2 puntos (39,3% a 36,1%); no es adecuado como modelo generalista sin validar la instrucción en el dominio objetivo.
- InjecAgent Direct Harm empeora respecto al base: 14,71% de ASR (75/510) frente a 0,00% del base, aunque el base responde sin llamadas a herramientas en dh_base de un solo turno; el resultado indica que la robustez no generaliza a todos los formatos de ataque.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; el modelo hereda los sesgos y errores factuales de Gemma 4 E4B-it.
- Sesgos: no se publica análisis de sesgos demográficos, culturales o lingüísticos.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento adversarial se describe en inglés y no hay garantía de transferencia a otros idiomas.
- Contexto: la longitud de ventana no se documenta; para trayectorias de agente largas conviene verificarla empíricamente.
- Licencia gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que imponen restricciones de uso aceptable y obligaciones de atribución; revisar antes de desplegar.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado en diciembre de 2026; no hay evidencia de uso en producción ni auditorías independientes más allá de la doble evaluación con jueces citada.
- El modelo está especializado en las políticas de seguridad de White Circle; su comportamiento frente a políticas distintas puede no transferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skundu42/odyssey-gemma-v2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo live y writeup: https://huggingface.co/spaces/skundu42/siren-song-odyssey
- Código (rama work): https://github.com/skundu42/halo
