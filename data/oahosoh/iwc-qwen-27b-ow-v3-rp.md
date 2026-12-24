# oahosoh/IWC-Qwen-27B-OW-V3-RP

## Resumen

IWC-Qwen-27B-OW-V3-RP es una *research preview* de oahosoh (Y.Y.N. Li) que explora la computación en el espacio de pesos (*in-weight computing*): en lugar de que el modelo seleccione un identificador discreto de estado de pesos, emite cinco numeradores enteros que un host combina con tensores congelados compartidos para sintetizar y aplicar un tensor de pesos siguiente. Se construye sobre Qwen 27B y la release fijada OW-V2, manteniendo el mismo prompt, las mismas Q/K y solo cambiando el tensor de pesos escribible entre estados.

El runtime publicado soporta exclusivamente dos estados certificados de referencia, A′ y B, con coeficientes (3,0,0,0,0) y (0,2,2,0,0) respectivamente, validados contra SHA-256 de los tensores crudos antes de aplicarse. El repositorio ocupa 1,1 GB, con licencia Apache 2.0 y documentación centrada en reproducibilidad.

Es relevante como ejercicio acotado y verificable de edición de modelos y transiciones composicionales de estado, no como un modelo de propósito general: el propio autor advierte que no implementa computación libre en el espacio de coeficientes, autopcambios sin host, HALT general ni ejecución de programas generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 27B con edicion en espacio de pesos (weight-space programming); no disponible el detalle de capas |
| Parametros totales | Base Qwen 27B; numero exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (mezcla cuantizada a BF16 con correcciones calculadas en FP32); otros no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repo incluye tensores congelados y correcciones HC y J5; checkpoint completo no detallado) |

## Arquitectura y entrenamiento

El mecanismo parte de seis tensores endpoint heredados y congelados de OW-V2, denotados W₀ a W₅, con ΔWᵢ = Wᵢ − W₀. El modelo emite q = (q₁,…,q₅) como cinco decisiones de dígito a vocabulario completo sobre prompts renderizados. El host calcula una mezcla W_mix(q) = Q_BF16(W₀ + Σ (qᵢ/4)(Wᵢ − W₀)) y añade dos componentes de corrección congelados, HC y J5, en FP32 antes de volver a BF16: W(q) = Q_BF16(FP32(W_mix(q)) + ((q₂+q₃)/4)·HC + (q₁/3)·J5). Esta fórmula solo describe los dos casos liberados y no constituye evidencia de corrección para valores arbitrarios de q.

El estado A′ corresponde a q = (3,0,0,0,0) con corrección J5 y el estado B a q = (0,2,2,0,0) con corrección HC. Ambos tensores finales deben coincidir exactamente con sus referencias y superar comprobaciones SHA-256 antes de aplicarse. El host gestiona validación de coeficientes, renderizado de prompts, síntesis de tensor, aplicación de estado, planificación de pasos y reinicio; el modelo solo produce las decisiones de coeficiente. Las entradas son tablas de seis filas y el campo NEXT se acepta en el formato pero el prompt indica explícitamente al modelo que lo ignore; el runtime usa transiciones fijas de 1 a 4 por brazo, sin bucle autónomo de contador de programa ni HALT.

No se detallan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible. Las exportaciones de correcciones se construyeron con optimización histórica (1.551 forwards y 210 gradientes de reconstrucción históricos, 0 gradientes nuevos ajustados), mientras que el runtime en vivo no realiza ajuste en línea; la comprobación de lectura en frío reporta 246 forwards y 0 gradientes.

## Capacidades

- Emisión de cinco decisiones enteras de coeficiente sobre prompts renderizados para seleccionar entre dos composiciones de peso congeladas.
- Transiciones de estado de pesos dentro de un dominio restringido a dos vectores permitidos (A′ y B) con transiciones fijas de 1 a 4 pasos por brazo.
- Inferencia BF16 en GPU con validación exacta de tensores por SHA-256.
- Verificación reproducible mediante notebooks de CPU y reproducción local en GPU.
- Capacidad multilingüe: solo inglés.
- No dispone de tool calling, function calling, modo pensamiento, visión, audio ni agentes autónomos según la información disponible.

## Casos de uso

- **Investigación en edición de modelos en el espacio de pesos**: el modelo sirve para estudiar transiciones composicionales entre estados de pesos congelados y verificar el efecto de la edición bajo condiciones controladas (mismo prompt, mismas Q/K, solo cambia el tensor escribible).
- **Reproducción de experimentos de computación en pesos**: el notebook de verificación en CPU permite comprobar la integridad de trazas y archivos congelados sin coste de GPU, útil para replicar resultados en laboratorios con presupuesto limitado.
- **Prototipado de interfaces de control de estado**: como referencia de una interfaz en la que un modelo emite coeficientes enteros y un host valida y aplica el resultado, aplicable al diseño de sistemas de control de estado en inferencia.
- **Evaluación metodológica de controles de seguridad**: la naturaleza acotada de los dos estados permitidos y el rechazo de salidas fuera de la lista blanca permiten estudiar mecanismos de detención segura en modificaciones de pesos.
- **Verificación de integridad de tensores**: el flujo de comprobación SHA-256 de tensores crudos sirve como plantilla para pipelines de despliegue que deben garantizar exactitud bit a bit de pesos aplicados.
- **Docencia y divulgación técnica**: la documentación de arquitectura y la comparativa entre OW-V1, OW-V2 y OW-V3 ofrecen un caso de estudio de interfaces de control y sus límites operativos.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Reporta únicamente resultados de cohortes de decisión divulgadas en la exportación congelada R29 y la lectura en frío en proceso independiente:

| Cohorte de decision divulgada | Correctas | Igual o por encima del margen minimo | Guards del ambito |
|---|---:|---:|---:|
| A′ | 104/107 | 100/107 | 8/8 |
| B | 107/107 | 107/107 | 8/8 |
| Combinada | 211/214 (98,60 %) | 207/214 (96,73 %) | 16/16 |

El propio autor advierte que el 98,60 % es un resultado de cohorte de decisiones a nivel divulgado y no una tasa de completitud de programas en datos reservados. La *strict local scientific gate* original se marca como **FAIL** y la certificación de generalización prospectiva como **false**. La comprobación en frío fue ejecutada en proceso independiente por el propio autor, no por revisores externos con GPU propia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; el espacio en vivo utiliza GPU A100 financiada por el propietario, con carga en frío en la primera petición.
- GPU recomendadas: A100 (utilizada en el laboratorio en vivo). No se indican otras referencias.
- Consumer GPU: no disponible confirmación; el modelo base de 27B unido a las operaciones de síntesis de tensor en el host sugiere requisitos altos.
- Opciones de despliegue: runtime fijado propio con host de síntesis de tensor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se reportan recuentos de forwards para tareas de verificación (246 forwards en lectura en frío, 1.551 forwards en exportación).

## Comparativa con modelos similares

Los tres modelos de la familia son versiones comparables dentro del mismo proyecto; se compara en interfaz de control y frontera, no en puntuaciones de inteligencia:

| Modelo | Interfaz de control | Frontera | Licencia |
|---|---|---|---|
| IWC-Qwen-27B (OW-V1) | El host selecciona estado escribible congelado; la salida cambia | Selección externa de estado | No disponible en esta ficha |
| IWC-Qwen-27B-OW-V2-RP | El modelo predice un PC siguiente discreto; el host aplica endpoint | Dominio de programa acotado | No disponible en esta ficha |
| IWC-Qwen-27B-OW-V3-RP | El modelo predice cinco numeradores enteros; el host sintetiza y aplica el tensor siguiente aceptado | Solo dos composiciones congeladas nombradas | Apache 2.0 |

No se dispone de comparativas con modelos externos de propósito general del mismo tamaño; un baseline de identificador discreto podría reproducir la interfaz de transición de dos estados, y la release no demuestra que la predicción composicional sea superior a dicho baseline, a LoRA ni al condicionamiento de estado por prompt.

## Limitaciones y advertencias

- El rango de estados está restringido a dos composiciones congeladas (A′ y B); fuera de la lista blanca de dos vectores nativos, el brazo se detiene.
- La fórmula de composición no es evidencia de corrección para valores arbitrarios de q.
- El campo NEXT se acepta en las entradas pero se instruye al modelo a ignorarlo; no hay bucle autónomo de contador de programa ni HALT.
- No implementa computación no restringida en el espacio de coeficientes ni autopcambios sin host.
- La validación científica estricta local figura como FAIL y la certificación de generalización prospectiva es falsa.
- El resultado del 98,60 % corresponde a cohorte divulgada, no a prueba en datos reservados.
- El espacio en vivo depende de GPU financiada por el autor y puede dormirse o no estar disponible; no autentica el servidor de GPU.
- El modelo solo declara inglés; no hay datos sobre sesgos ni tasas de alucinación en esta información.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una vista previa de investigación sin garantías de idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V3-RP
- Portal estático de investigación: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v3-portal
- Laboratorio en vivo A100: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v3-rp
- Notebook de verificación en CPU: reproduce/CPU_VERIFY.ipynb (en el repositorio del modelo)
- Notebook de replay anónimo: reproduce/ANONYMOUS_LIVE.ipynb (en el repositorio del modelo)
- Guía de reproducción local: REPRODUCIBILITY.md (en el repositorio del modelo)
- Apéndice técnico: TECHNICAL_APPENDIX.md (en el repositorio del modelo)
- Versión previa OW-V1: https://huggingface.co/oahosoh/IWC-Qwen-27B
- Versión previa OW-V2: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V2-RP
