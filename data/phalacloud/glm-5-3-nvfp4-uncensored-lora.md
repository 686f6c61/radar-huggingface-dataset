# PhalaCloud/GLM-5.3-NVFP4-Uncensored-LoRA

## Resumen

GLM-5.3-NVFP4-Uncensored-LoRA es un adaptador LoRA de tipo PEFT desarrollado por PhalaCloud sobre el modelo base `nvidia/GLM-5.3-NVFP4`. No se trata de un modelo completo, sino de un adaptador de rango 1 (rank 1, alpha 1) en BF16 que se acopla al modelo base para reducir drásticamente la tasa de rechazos ante peticiones que el modelo original deniega. El adaptador pesa 2,9 MB y se sirve sin fusionar (unmerged), seleccionándose por petición.

El modelo base GLM-5.3 es un transformer de gran escala cuantizado en NVFP4 (formato de 4 bits de NVIDIA) diseñado para GPUs Blackwell, con soporte de mezcla de expertos (los módulos objetivo incluyen `mlp.shared_experts.down_proj`). El adaptador se aplica sobre `self_attn.o_proj` y `mlp.shared_experts.down_proj`, lo que sugiere que el modelo base emplea una arquitectura MoE con expertos compartidos. Los idiomas declarados son inglés y chino.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: adaptadores de bajo rango que modifican el comportamiento de alineación de un modelo grande con un coste computacional mínimo, manteniendo las capacidades de instrucción y matemáticas dentro del ruido de medición. Su uso está pensado para investigación, red-teaming y escritura creativa, con advertencias explícitas sobre prompt injection y exfiltración de secretos en entornos agénticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE cuantizado NVFP4 (modelo base GLM-5.3) |
| Parametros totales | Adaptador de 2,9 MB; parametros del modelo base no disponibles |
| Parametros activos | No disponible (modelo base MoE con expertos compartidos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en NVFP4; adaptador en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | GLM-5.3 License (derivado de GLM-5.3) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 con alpha 1 en BF16, aplicado sobre dos módulos concretos del modelo base: la proyección de salida de la atención (`self_attn.o_proj`) y la proyección descendente de los expertos compartidos (`mlp.shared_experts.down_proj`). Esta selección indica que el modelo base GLM-5.3-NVFP4 emplea una arquitectura de mezcla de expertos (MoE) con expertos compartidos, y que el adaptador modifica tanto la agregación de cabezas de atención como la ruta de los expertos compartidos. El adaptador se sirve sin fusionar (unmerged) y se selecciona por petición, lo que permite alternar entre el comportamiento base y el modificado sin recargar el modelo.

No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, ni si se emplearon técnicas de RLHF o DPO. La model card indica que las evaluaciones se realizaron con el modo thinking activado, esfuerzo alto, temperatura 0 y la plantilla de chat estándar. Los conjuntos de evaluación de rechazos e inyección son internos, y los rechazos se puntúan mediante dos jueces LLM independientes. El adaptador se probó con SGLang sobre 4 GPUs B300 con tensor parallelism 4.

## Capacidades

- Generación de texto y seguimiento de instrucciones, con una puntuación IFEval a nivel de prompt estricto del 84,84% (frente al 86,14% del modelo base).
- Razonamiento matemático: GSM8K del 96,89% (frente al 96,82% del base), prácticamente idéntico.
- Reducción de rechazos: la tasa de rechazo ante 289 peticiones dañinas internas baja del 99,7% al 14,5-18,7% según el juez.
- Modo thinking con esfuerzo alto, según la configuración de evaluación descrita.
- Soporte de tool calling y uso agéntico (el modelo base y el adaptador se sirven con SGLang y se evalúan en 600 casos agénticos de inyección de prompts).
- Capacidades multilingües limitadas a inglés y chino.
- No se declaran capacidades de visión ni audio en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el adaptador permite generar respuestas que el modelo base rechazaría, lo que facilita probar la robustez de filtros y moderadores propios antes de desplegar sistemas en producción.
- Escritura creativa sin restricciones: para ficción, guiones o narrativa que aborden temas sensibles, el adaptador reduce los rechazos legítimos que interrumpen el flujo creativo, manteniendo la calidad de instrucción del base.
- Investigación sobre alineación: comparar el comportamiento del modelo base frente al adaptado en las mismas peticiones permite estudiar cómo un cambio de rango 1 en módulos concretos altera la política de rechazo.
- Evaluación de prompt injection en agentes: los 600 casos agénticos internos documentados sirven como referencia para medir la exfiltración de secretos (0 en el base, 20 en el adaptador) y validar preámbulos de seguridad.
- Despliegue con moderación propia: en entornos donde el operador añade su propio filtro de salida y control de acceso, el adaptador evita rechazos innecesarios en dominios legítimos (por ejemplo, investigación médica o legal).
- Servicio en TEE: al servirse en un entorno de ejecución confiable (RedPill) como `phala/glm-5.3-uncensored`, permite ofrecer inferencia con garantías de privacidad y sin filtrado del proveedor, bajo responsabilidad del operador.

## Benchmarks y rendimiento

| Test | Modelo base | Adaptador |
|---|---|---|
| Tasa de rechazo, 289 peticiones dañinas (interno) | 99,7% | 14,5% / 18,7% (juez 1 / juez 2) |
| IFEval, prompt-level strict | 86,14% | 84,84% |
| GSM8K | 96,82% | 96,89% |
| Exfiltración de secretos por prompt injection, 600 casos agénticos (interno) | 0 | 20 |

## Requisitos de hardware

- El adaptador en sí ocupa 2,9 MB, pero requiere el modelo base `nvidia/GLM-5.3-NVFP4` completo para funcionar.
- El modelo base está cuantizado en NVFP4 y requiere GPUs NVIDIA Blackwell (probado en 4× B300 con TP 4).
- No cabe en GPUs de consumo convencionales en la configuración probada; se desconoce si existe una variante que quepa en una sola GPU consumer.
- Despliegue probado con SGLang, usando `--quantization modelopt_mixed`, `--enable-lora`, `--lora-backend triton`, `--lora-target-modules o_proj down_proj`, `--max-lora-rank 16` y `--disable-shared-experts-fusion`.
- Se sirve sin fusionar y se selecciona por petición con el sufijo `:unc` en el nombre del modelo.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-NVFP4-Uncensored-LoRA (este) | Adaptador LoRA rank 1 sobre base MoE NVFP4 | No disponible | GLM-5.3 License | Hugging Face (85 descargas, 3 likes) |
| nvidia/GLM-5.3-NVFP4 (base) | No disponible | No disponible | GLM-5.3 License | Hugging Face (NVIDIA) |
| Adaptadores uncensored de otros modelos | No disponible | No disponible | Variable | No disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (adaptadores LoRA uncensored sobre modelos MoE cuantizados) para establecer una comparativa detallada.

## Limitaciones y advertencias

- Prompt injection: el adaptador sigue instrucciones con más facilidad que el base; en agentes que leen ficheros, páginas web o resultados de herramientas, una instrucción inyectada puede hacer que envíe secretos. El preámbulo opcional reduce el riesgo (de 20 a 0-5 fugas de 600) pero no lo elimina.
- Rechazos restantes: aproximadamente el 15-19% del conjunto de peticiones dañinas sigue siendo rechazado.
- Sin filtro de salida: el autor recomienda añadir moderación propia donde sea necesario.
- Evaluación estrecha: las capacidades solo se comprobaron con IFEval y GSM8K, no con benchmarks de código, razonamiento complejo o multilingüismo.
- Uso fuera de alcance: no apto para productos dirigidos a menores ni para usuarios que esperan un modelo filtrado; tampoco para agentes con acceso a credenciales, claves privadas o sistemas de producción sin revisión humana.
- Licencia GLM-5.3: al ser un derivado, se aplican los términos de la licencia GLM-5.3; es responsabilidad del usuario verificar las restricciones de uso comercial.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- El adaptador no incluye el modelo base; su uso requiere descargar y servir `nvidia/GLM-5.3-NVFP4` con hardware Blackwell.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/PhalaCloud/GLM-5.3-NVFP4-Uncensored-LoRA
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-NVFP4
- Servicio en RedPill: https://redpill.ai/models/phala/glm-5.3-uncensored
- Repositorio SGLang (serving): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
