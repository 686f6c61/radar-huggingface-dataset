# ScAGI/falcon3-mamba-7b-lora-pilot-20261210-public

## Resumen

Falcon3-mamba-7b-lora-pilot-20261210-public es un adaptador LoRA experimental publicado por ScAGI sobre el modelo base tiiuae/Falcon3-Mamba-7B-Instruct. El adaptador se entrenó con el objetivo declarado de corregir hechos, gestionar evidencias, realizar aritmética verificable y simular llamadas a herramientas en modo de solo lectura. El propio autor lo etiqueta como un piloto fallido: según la model card, se completaron 0 de 24 actualizaciones del adaptador, por lo que no existe un adaptador validado.

La relevancia de esta ficha es limitada y fundamentalmente negativa: se trata de un artefacto de investigación con estado fallido, sin ranking emparejado completado y con cero descargas. No obstante, documenta un intento de ajuste fino sobre una arquitectura híbrida Mamba-transformer de 7B, lo que resulta de interés para quienes evalúan la viabilidad de LoRA en modelos con capas de espacio de estados.

No se dispone de información sobre arquitectura interna del adaptador, datos de entrenamiento detallados ni resultados desagregados. Toda la información técnica disponible proviene de la model card y de los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Falcon3-Mamba-7B-Instruct (modelo base híbrido Mamba/transformer) |
| Parámetros totales | No disponible (el adaptador LoRA no reporta recuento; el base es de 7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el benchmark usó BF16) |
| Idiomas soportados | No disponible |
| Licencia | falcon-llm-license (license: other) |
| Formato de pesos | Pesos PEFT (librería peft); pesos base deben cargarse por separado |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT/LoRA sobre la revisión fijada `79268d5c8e650ec0ec24aad2729bfc906f569580` de tiiuae/Falcon3-Mamba-7B-Instruct. El modelo base emplea una arquitectura híbrida que combina capas Mamba (espacio de estados) con capas de atención transformer, aunque la model card no detalla la proporción ni la configuración exacta. El adaptador en sí es un conjunto de matrices de bajo rango inyectadas en capas del base.

El entrenamiento se orientó a cuatro objetivos declarados: correcciones factuales, manejo de evidencias, aritmética verificable y simulación de llamadas a herramientas de solo lectura (sin ejecución real). El conjunto de evaluación emparejado consta de 31 prompts sintéticos retenidos, generación greedy con límite de 48 tokens de salida y el mismo runtime BF16 antes y después del ajuste. El resultado reportado es un fallo: 0 de 24 actualizaciones del adaptador completadas y ningún ranking emparejado final. No se especifican hiperparámetros LoRA (rango, alpha, capas objetivo), volumen de datos ni composición del dataset de entrenamiento.

## Capacidades

- El adaptador no completó ninguna actualización, por lo que no se le puede atribuir ninguna capacidad funcional verificada.
- Objetivos declarados (no alcanzados): corrección factual, manejo de evidencias contradictorias o ausentes, aritmética con cálculo mostrado y respuesta final correcta.
- Simulación de llamadas a herramientas de solo lectura en el benchmark; ninguna herramienta real se ejecuta.
- Razonamiento multi-paso: reportado de forma separada en la evaluación (aritmética, evidencia conflictiva, hechos ausentes), sin resultados publicados.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de ajuste LoRA sobre Falcon3-Mamba-7B: el artefacto sirve como referencia de un pipeline PEFT fallido, útil para depurar configuraciones de entrenamiento en arquitecturas híbridas Mamba.
- Auditoría de checkpoints públicos: permite estudiar cómo se publican adaptadores con estado fallido y qué metadatos acompañan al artefacto.
- Evaluación de robustez de benchmarks sintéticos: los 31 prompts retenidos y el protocolo greedy con tope de 48 tokens pueden reutilizarse como plantilla de evaluación emparejada.
- Investigación sobre aritmética verificable: el criterio de exigir respuesta final y cálculo mostrado correctos es un diseño de evaluación reutilizable en otros modelos.
- Estudio de simulación de tool calling sin ejecución: el enfoque de herramientas de solo lectura simuladas puede adaptarse para pruebas de seguridad en agentes.
- Docencia sobre licencias de modelos: el caso ilustra la obligación de cargar los pesos base bajo falcon-llm-license por separado del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay ranking emparejado completado y que las evaluaciones incompletas nunca reciben ranking global emparejado.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base de 7B en BF16 requiere aproximadamente 14-16 GB de VRAM para inferencia, y en cuantización de 4 bits alrededor de 4-6 GB (estimación general para modelos de 7B, no confirmada en la información).
- GPU recomendadas: no disponible en la información; para el base de 7B en BF16 se suele emplear A100, H100, L40S o RTX 4090.
- GPU de consumo: un base de 7B cuantizado a 4 bits puede caber en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; no confirmado para este adaptador.
- Despliegue: el adaptador es PEFT, por lo que requiere cargar el base con transformers + peft; compatible potencialmente con vLLM y TGI si soportan adaptadores LoRA, aunque no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScAGI/falcon3-mamba-7b-lora-pilot-20261210-public | Adaptador LoRA sobre 7B | No disponible | Fallido, sin ranking | falcon-llm-license | Público, 0 descargas |
| tiiuae/Falcon3-Mamba-7B-Instruct | 7B | No disponible en esta ficha | No disponible | falcon-llm-license | Público |
| Adaptadores LoRA comunitarios sobre Falcon3 | Variable | Heredado del base | No disponible | falcon-llm-license | Público |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Estado fallido declarado: 0 de 24 actualizaciones del adaptador completadas; el artefacto no debe usarse en producción.
- Sin ranking emparejado: no existe evidencia de mejora sobre el modelo base.
- Resultados de un único piloto pequeño (31 prompts) que, según el autor, no establecen capacidad general.
- Sesgos conocidos: no disponible; hereda los del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado; el adaptador no completó el entrenamiento previsto para mitigarlo.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: falcon-llm-license; los pesos base deben cargarse por separado bajo su propia licencia, lo que condiciona el uso comercial según los términos del modelo base.
- El checkpoint se guarda públicamente durante el entrenamiento y antes de la salida del worker, incluso ante errores gestionados, lo que implica que pueden existir estados intermedios no validados.
- Solo se publican resultados agregados y un adaptador validado; al no haber adaptador validado, no hay resultados agregados utilizables.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/falcon3-mamba-7b-lora-pilot-20261210-public
- Modelo base: https://huggingface.co/tiiuae/Falcon3-Mamba-7B-Instruct
- Licencia: https://huggingface.co/tiiuae/Falcon3-Mamba-7B-Instruct/blob/79268d5c8e650ec0ec24aad2729bfc906f569580/LICENSE
