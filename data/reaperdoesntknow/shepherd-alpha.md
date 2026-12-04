# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un modelo de razonamiento táctico obtenido mediante ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division). Su propósito es generar análisis estructurados de doble perspectiva —razonamiento de ataque y de defensa— ante escenarios tácticos descritos en lenguaje natural. Se presenta como el primer modelo público de razonamiento orientado a defensa en Hugging Face y primera entrega del programa Shepherd.

El modelo emplea una metodología propietaria denominada BiCell Depth Dispersal, que divide las 28 capas del transformer en dos zonas (capas 0-13 y 14-27) y las entrena de forma asimétrica en tres fases con acumulación de gradientes antes de cada paso del optimizador. La hipótesis del autor es que las capas inferiores (codificación de representación) son el cuello de botella en la adaptación de dominio, mientras que las superiores ya aportan capacidad de razonamiento suficiente desde el preentrenamiento.

Con 1.720.040.448 parámetros (1,7 mil millones), licencia Apache 2.0 y un conjunto de entrenamiento de solo 150 escenarios, Shepherd-Alpha es un checkpoint de investigación orientado a formato y dominio, no un sistema listo para producción. Su relevancia actual radica en la metodología de entrenamiento propuesta y en la publicación abierta de un modelo de razonamiento táctico, un nicho poco representado en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas, atención completa en todas las capas |
| Parametros totales | 1.720.040.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 28 capas con atención completa en todas ellas. Sobre esa base se aplica SFT con la metodología BiCell Depth Dispersal, que divide la red en Zone Lo (capas 0-13) y Zone Hi (capas 14-27) y la entrena en tres fases: primero se congelan las capas superiores y se entrenan las inferiores; después se congelan las inferiores y se entrenan las superiores sobre representaciones ya fijadas; finalmente se entrenan todas las capas conjuntamente. Los tres pases hacia atrás acumulan gradientes antes de un único paso del optimizador, de modo que cada zona desarrolla especialización antes de la integración.

Los datos de entrenamiento provienen del dataset ZennyKenny/tactical-military-reasoning-v.1.0 (licencia MIT), compuesto por 150 escenarios tácticos con cadenas de razonamiento de ataque y defensa. El ajuste se realizó en NVIDIA A100, con 3 épocas, batch size 2, learning rate 2e-5 (AdamW, weight decay 0.01) y precisión bfloat16. La máscara de etiquetas limita la pérdida a los tokens del asistente (razonamiento), excluyendo los prompts de escenario. El autor reporta que durante la adaptación de dominio las capas inferiores producen aproximadamente 1,7 veces la magnitud de gradiente de las superiores, lo que interpreta como evidencia de que las capas de representación son el principal punto de adaptación.

## Capacidades

- Generación de texto y razonamiento estructurado en formato de doble perspectiva (ataque y defensa) ante escenarios tácticos.
- Razonamiento de tipo chain-of-thought orientado a análisis de amenazas, contra-medidas y supervivencia.
- Análisis de escenarios con restricciones físicas y operativas descritas en lenguaje natural (terreno urbano, capacidades limitadas, presencia de civiles, etc.).
- Conversación multi-turno mediante plantilla de chat de Qwen3.
- Capacidad multilingüe limitada al inglés declarado en la model card.
- Modo de pensamiento heredado del modelo base (etiquetas think), desactivable con `enable_thinking=False` para obtener una salida más limpia y ajustada al formato estructurado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Análisis de escenarios tácticos con doble perspectiva: dado un escenario descrito en texto, el modelo genera razonamiento de ataque (cómo explotaría un adversario la situación) y de defensa (cómo contrarrestar y mitigar), útil en simulaciones y formación.
- Formación y docencia en análisis de amenazas: el modelo puede emplearse como generador de ejemplos de razonamiento ofensivo y defensivo para instructores que preparan material didáctico.
- Prototipado de asistentes de análisis de riesgos: su formato estructurado permite integrarlo en pipelines que necesitan descomponer una situación en hipótesis de ataque y respuesta defensiva.
- Investigación en metodologías de ajuste fino: el checkpoint y la descripción de BiCell Depth Dispersal sirven como caso de estudio reproducible sobre especialización por profundidad en modelos pequeños.
- Evaluación de robustez de modelos de dominio sensible: útil para estudiar cómo un modelo de 1,7B responde a contenido táctico y qué salvaguardas serían necesarias antes de cualquier despliegue.
- Generación de escenarios sintéticos para pruebas de sistemas de planificación: el modelo puede producir variantes de análisis que alimenten simuladores o suites de evaluación, siempre con revisión humana.
- Experimentación en hardware de consumo: con 1,7B parámetros cabe en GPU consumer y permite probar la metodología en entornos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB de pesos, más overhead de activaciones y KV cache (del orden de 5-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: NVIDIA A100 (la usada en entrenamiento), H100 para mayor throughput; RTX 4090, RTX 3090, RTX 4080 y GPUs con 8 GB o más para inferencia en precisión completa.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bfloat16 y en GPUs con 4-6 GB usando cuantización.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no están documentados explícitamente para este checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | 1,72 B | no disponible | Razonamiento táctico de doble perspectiva (SFT sobre Qwen3-1.7B) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible en la informacion proporcionada | Modelo base generalista con modo de pensamiento | Apache 2.0 | Hugging Face |
| ZennyKenny/tactical-military-reasoning-v.1.0 (dataset) | no aplica | no aplica | Conjunto de datos de referencia usado en el ajuste | MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Shepherd-Alpha frente a alternativas de la misma categoría. La comparación con Qwen3-1.7B es estructural (mismo base y mismo número de parámetros), no de rendimiento.

## Limitaciones y advertencias

- Versión alpha: es un checkpoint de investigación, no un sistema de producción.
- Conjunto de entrenamiento muy pequeño (150 escenarios): aporta formato y anclaje de dominio, pero profundidad táctica limitada; el propio autor anticipa versiones con datasets aumentados.
- El patrón de generación de etiquetas think del modelo base puede imponerse al formato estructurado; se recomienda `enable_thinking=False` para salidas más limpias.
- Solo inglés declarado; no hay evidencia de calidad en otros idiomas.
- Riesgo de alucinación inherente a un modelo de 1,7B ajustado con pocos datos: puede inventar capacidades, tácticas o detalles del escenario.
- Sesgos potenciales derivados del dataset de escenarios militares y de la perspectiva de sus autores; no se documentan evaluaciones de sesgo.
- Contenido sensible: el modelo genera razonamiento ofensivo y defensivo de índole militar; su uso debe enmarcarse en investigación, formación o análisis, con revisión humana.
- El autor declara explícitamente que no es un sistema de armas: no controla, apunta ni acciona nada.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza del dominio exige verificar requisitos regulatorios y éticos antes de cualquier despliegue.
- No se documentan capacidades de tool calling, agentes o multimodalidad; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Dataset de entrenamiento: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio del desarrollador: https://convergentintel.com
- Structure Over Scale (paper fundacional): https://doi.org/10.57967/hf/5165
- DualMind Methodology: https://doi.org/10.57967/hf/5184
- Discrepancy Calculus: https://doi.org/10.57967/hf/5194
