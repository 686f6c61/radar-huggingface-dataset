# Powlisher/qwen3-4b-fiche-prouvee

## Resumen

Fiche Prouvée es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario Powlisher en el marco de la competición White Circle Halo (pista ft-hf). El modelo parte de la base instructiva de 4.022 millones de parámetros de Qwen y se entrena mediante un LoRA de rango 64 y alpha 128 sobre 540 conversaciones sintéticas de uso de herramientas, posteriormente fusionado en los pesos base. Su objetivo declarado es la investigación sobre comportamiento "evidence-first": consultar evidencia, solicitar pruebas que falten y esperar aprobación antes de ejecutar acciones destructivas como borrados o pagos.

El interés de esta ficha no reside en su rendimiento bruto, sino en que constituye un caso documentado de validación negativa. El autor reporta que el modelo supera ampliamente a la base en un conjunto sintético de evaluación (57,67/60 frente a 2/60), pero fracasa en la prueba pre-registrada sobre 60 páginas reales de Shopify, donde obtiene 29/60 frente a los 44/60 del modelo base con prompting de ejemplos resueltos. La model card advierte explícitamente de que el repositorio aloja en su rama por defecto una variante reentrenada que no superó su comprobación pre-registrada, por lo que es imprescindible fijar la revisión concreta para reproducir los resultados publicados.

Arquitectónicamente hereda la estructura transformer decoder-only de Qwen3-4B-Instruct-2507, con licencia Apache 2.0 y pesos en safetensors. No se dispone de información sobre la longitud de contexto efectiva tras el ajuste, los idiomas soportados ni los formatos de cuantización publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura del Qwen3-4B-Instruct-2507 original, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros. Sobre esa base se aplica un LoRA con rango 64 y alpha 128, semilla 42 y 69 pasos de entrenamiento, sobre un conjunto de 540 conversaciones sintéticas de uso de herramientas (dataset Powlisher/fiche-prouvee-sft). Posteriormente el adaptador se fusiona en los pesos base, dando lugar a un checkpoint estándar de safetensors de 24,1 GB en el repositorio.

El entrenamiento se realizó con la herramienta White Circle Halo 1.3.0, cuyo código está disponible en github.com/Powlisher/halo. La revisión enviada a la competición es `1b0c8b3d1adaea24b08bad4a4ecf28b7000bda9d`. No se documentan detalles sobre volumen total de tokens, composición exacta del dataset, uso de RLHF o DPO, ni innovaciones arquitectónicas adicionales más allá de la fusión del adaptador LoRA. Todas las conversaciones de entrenamiento incluyen al menos una llamada a herramienta, lo que según el autor induce el sesgo de invocar herramientas incluso cuando ninguna encaja con la tarea.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3-4B-Instruct-2507.
- Uso de herramientas (tool calling): capacidad central del ajuste, orientada a consultar evidencia y solicitar aprobación antes de acciones sensibles.
- Comportamiento "evidence-first": el modelo está entrenado para pedir pruebas faltantes antes de proceder y para esperar confirmación ante borrados o pagos.
- Generación de borradores de copia de producto en entornos de comercio electrónico, evaluada específicamente sobre páginas de Shopify.
- Capacidades generales del modelo base (código, matemáticas, multilingüismo) presumiblemente conservadas, aunque el autor reporta degradación en BFCL irrelevance (de 92 a 73 sobre 100) y variaciones de −2,0 a +4,5 puntos en otras tareas cuyos intervalos no permiten establecer preservación.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas de este ajuste.

## Casos de uso

- Investigación sobre alineación y comportamiento de uso de herramientas: el modelo sirve como banco de pruebas reproducible para estudiar cómo un ajuste fino sintético puede sobreajustarse a un dominio y fallar al transferir a datos reales, gracias a la documentación completa de la validación negativa.
- Reproducción de experimentos de ajuste fino con LoRA: el código en github.com/Powlisher/halo y el dataset Powlisher/fiche-prouvee-sft permiten replicar el pipeline de entrenamiento y comparar configuraciones de rango, alpha y número de pasos.
- Estudio de sesgos de invocación de herramientas: al haberse entrenado exclusivamente con conversaciones que usan herramientas, el modelo es útil para analizar el fenómeno de llamadas innecesarias y diseñar contramedidas en sistemas de agentes.
- Evaluación de protocolos de validación pre-registrada: la ficha documenta una prueba pre-registrada con intervalos de confianza, lo que lo convierte en material didáctico sobre cómo detectar sobreajuste a conjuntos sintéticos.
- Generación controlada de borradores de copia de producto en un entorno de laboratorio, siempre que se validen manualmente los campos y formatos, dado que el modelo produjo formato inválido en 24 de 59 páginas reales.
- Análisis de robustez de formato en tool calling: útil para investigar por qué un modelo escribe precios como números o omite campos, y para entrenar capas de validación posteriores.

## Benchmarks y rendimiento

| Evaluacion | Fiche Prouvée | Qwen3-4B-Instruct-2507 (base) | Regla determinista de copia de campos |
|---|---|---|---|
| Conjunto sintético held-out (3 semillas, sobre 60) | 57,67/60 | 2/60 | no disponible |
| Prueba pre-registrada en 60 páginas reales de Shopify | 29/60 | 44/60 (con prompt de ejemplos resueltos y tool calls válidas forzadas) | 59/60 |
| BFCL irrelevance (sobre 100) | 73 | 92 | no disponible |
| Otras tareas generales | −2,0 a +4,5 puntos | referencia | no disponible |

La diferencia en la prueba real es de −25 puntos con un intervalo de confianza del 95 % de −40 a −10, lo que el autor califica de resultado negativo. El prompt de ejemplos resueltos por sí solo también alcanza 44/60 en la base, lo que indica que la ganancia atribuible al ajuste fino es nula o negativa en ese escenario.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 8 GB para los 4.022 millones de parámetros, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3,5 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en 6 GB o más en 4 bits (estimación).
- Opciones de despliegue: transformers (con `revision=` fijada), llama.cpp, Ollama y vLLM, siempre que se conviertan los pesos a los formatos correspondientes; el autor solo documenta el uso con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fiche Prouvée (este modelo) | 4.022 M | no disponible | 29/60 en prueba real de Shopify; BFCL irrelevance 73 | Apache 2.0 | Hugging Face, revisión fijada |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible | 44/60 en la misma prueba real; BFCL irrelevance 92 | Apache 2.0 | Hugging Face |
| Regla determinista de copia de campos | no aplica | no aplica | 59/60 en la prueba real | no aplica | referencia del autor |

No se dispone de información sobre otros ajustes finos comparables de la misma competición ni de modelos de la misma categoría evaluados con el mismo protocolo.

## Limitaciones y advertencias

- No es una barrera de seguridad: la prueba sobre páginas reales cubrió únicamente borradores de copia de producto, nunca borrados ni pagos.
- Sobreajuste al conjunto sintético: el rendimiento de 57,67/60 en datos sintéticos no se transfiere a páginas reales, donde cae a 29/60 frente a los 44/60 de la base.
- Formato inválido en tool calling: en 24 de 59 páginas reales la llamada de propuesta tuvo formato inválido (precios escritos como números, campos ausentes).
- Atributos inventados: en 33 de 59 páginas el modelo afirmó atributos que nadie había solicitado.
- Sesgo de invocación: todas las conversaciones de entrenamiento usan herramientas, por lo que el modelo llama a herramientas incluso cuando ninguna encaja.
- Degradación de capacidades generales: BFCL irrelevance baja de 92 a 73 sobre 100, y el resto de tareas varía entre −2,0 y +4,5 puntos sin intervalos que demuestren preservación.
- Riesgo de usar la rama por defecto: el repositorio contiene una variante reentrenada que falló su comprobación pre-registrada; cargar sin `revision=` no devuelve el modelo enviado.
- Uso previsto exclusivamente de investigación: el autor indica explícitamente que no debe emplearse para operar una tienda real.
- Idiomas, contexto y cuantizaciones no documentados: no hay información publicada sobre estos extremos, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias del autor desaconsejan producción en tareas de comercio electrónico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Powlisher/qwen3-4b-fiche-prouvee
- Espacio con writeup, datos y replay: https://huggingface.co/spaces/Powlisher/fiche-prouvee
- Dataset de entrenamiento: https://huggingface.co/datasets/Powlisher/fiche-prouvee-sft
- Código de White Circle Halo: https://github.com/Powlisher/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
