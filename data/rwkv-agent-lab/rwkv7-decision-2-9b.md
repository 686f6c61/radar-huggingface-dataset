# RWKV-Agent-Lab/RWKV7-Decision-2.9B

## Resumen

RWKV7-Decision-2.9B es un modelo de decisión construido sobre una columna vertebral recurrente RWKV-7, desarrollado por RWKV-Agent-Lab. No es un modelo generativo al uso: recibe un estado (texto o JSON) y una o varias preguntas tipadas, y devuelve en una sola pasada una probabilidad calibrada para cada opción, sin generar texto libre. Es un ajuste fino completo del modelo base RWKV7-G1l 2.9B, con 2.948.065.280 parámetros reales según los pesos safetensors.

El modelo resuelve el problema del enrutamiento y la clasificación determinista en pipelines de agentes: en lugar de pedir a un LLM que "elija" una opción mediante generación autoregresiva (con riesgo de formato, latencia y alucinación), devuelve directamente una distribución de probabilidad sobre opciones predefinidas. Soporta tres tipos de pregunta: elección entre N opciones nombradas (hasta 255 en una pasada), sí/no (probabilidad de que una afirmación sobre el estado sea cierta) y puntuación sobre 2 a 10 niveles ordenados.

Su relevancia radica en que es el primer modelo de la serie Jev-Style de decisión montado sobre RWKV-7, lo que aporta una ventaja estructural: el estado se lee una sola vez y el estado recurrente resultante es un vector de tamaño fijo por capa, de modo que múltiples preguntas sobre el mismo estado continúan desde una copia de ese vector sin reprocesar la entrada. El contexto de entrenamiento del modelo base es de 34.304 tokens. La licencia es Apache-2.0 y los pesos están en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, backbone del modelo base RWKV7-G1l 2.9B) |
| Parametros totales | 2.948.065.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 34.304 tokens (contexto con el que se entrenó el modelo base) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M (formato GGUF); bfloat16 en el runtime de referencia |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout oficial de Transformers con trust_remote_code); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo se apoya en RWKV-7, una arquitectura recurrente con estado de tamaño fijo por capa, en lugar de un transformer con atención cuadrática. Esta elección es central para su función: el estado de entrada (texto o JSON) se procesa una única vez y el vector recurrente resultante se reutiliza para cada pregunta, de forma que varias consultas sobre el mismo estado no requieren volver a leer la entrada. El modelo es un ajuste fino completo (full fine-tune) del checkpoint RWKV7-G1l 2.9B, entrenado con un contexto de 34.304 tokens.

La innovación clave no está en el entrenamiento generativo sino en la calibración: el modelo fue ajustado, calibrado y evaluado con un scorer específico que se distribuye sin modificar bajo `src/` (con hashes sha256 en `manifest.json`). Las temperaturas de calibración se ajustaron sobre filas de calibración propias, nunca sobre ítems de benchmark. La decisión se lee de los logits de códigos de opción de un solo token en una posición fija de un renderizado determinado, lo que exige usar el runtime propietario para obtener decisiones (aunque los pesos cargan también con `AutoModelForCausalLM`). El modelo se comercializa como "system-one", es decir, una decisión rápida de una sola pasada sin cadena de razonamiento.

## Capacidades

- Clasificación y decisión tipada: elección entre opciones nombradas (`choice`), probabilidad de verdad de una afirmación (`noul`, sí/no) y distribución sobre niveles ordenados (`score`).
- Elección de hasta 255 opciones en una sola pasada; más opciones requieren dos rondas.
- Múltiples preguntas sobre un mismo estado en una sola llamada, leyendo el estado una única vez.
- Salida calibrada como distribución de probabilidad, apta para umbrales y enrutamiento.
- Capacidad de contexto largo: estados de hasta 34.304 tokens.
- Soporte de estados en texto plano o JSON estructurado.
- Capacidades multilingües limitadas a inglés y chino.
- No genera texto libre: no puede responder fuera de las opciones proporcionadas.
- Casos de uso etiquetados por el autor: enrutamiento de LLM, guardarraíles, clasificación y calibración.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un estado con el texto del ticket, el plan del cliente y el historial, el modelo devuelve la probabilidad de cada equipo (facturación, técnico, ventas) en una sola pasada, lo que permite umbrales de derivación automática y revisión humana solo en casos de baja confianza.
- Guardarraíles en pipelines de agentes: preguntas de tipo sí/no sobre si una acción propuesta cumple una política, con probabilidad calibrada que permite fijar umbrales de bloqueo antes de ejecutar la acción.
- Enrutamiento de consultas a distintos LLM: clasificar cada petición entrante hacia el modelo más adecuado (barato o caro, generalista o especializado) usando la distribución de probabilidad como señal de confianza.
- Triaje de urgencia: puntuación sobre niveles ordenados (por ejemplo, no urgente, pronto, inmediato) para priorizar colas de atención, aprovechando la salida `score` sobre 2 a 10 niveles.
- Clasificación de documentos largos: estados de hasta 34.304 tokens permiten clasificar contratos, informes o hilos de conversación completos sin truncar, leyendo el estado una sola vez.
- Moderación y control de calidad: preguntas sí/no sobre afirmaciones concretas (por ejemplo, si un texto contiene una solicitud de reembolso o una queja) para filtrar y etiquetar contenido en lote.
- Extracción de señales en pipelines de datos: procesar estados JSON estructurados y devolver decisiones consistentes y reproducibles, adecuado para tareas de etiquetado a gran escala donde la generación libre introduciría variabilidad.

## Benchmarks y rendimiento

Resultados autoejecutados por el autor con protocolos fijados antes de la ejecución. La suite pública Decision Index 0.3 se ejecutó completa (140.178 peticiones puntuables, 0 errores) en una A100 80GB en bfloat16.

| Metrica | RWKV7-Decision-2.9B | Modelo base sin ajustar |
|---|---:|---:|
| Decision Index 0.3 (índice público) | 47,04 | 15,4 (en muestra de 6.406 peticiones; este modelo en esa muestra: 45,4) |
| Índice bruto | 59,84 | no disponible |
| Knowledge & Reasoning | 26,0 | no disponible |
| Language | 47,7 | no disponible |
| Retrieval & Classification | 63,3 | no disponible |
| Tools & Automation | 63,5 | no disponible |
| Arts & Taste | 37,2 | no disponible |
| Tareas no vistas (precisión sobre tareas, held-out propio) | 71,5 % | 56,5 % |
| Estados largos (precisión sobre tareas, held-out propio) | 66,5 % | 23,6 % |

Nota del autor: el índice público no forma parte de la puntuación oficial del board (Decision Index 0.4, solo con tests privados) y no es una entrada oficial hasta revisión de los mantenedores. Las columnas de área son habilidades corregidas por azar multiplicadas por 100.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 5,9 GB de pesos más overhead de runtime; en GGUF Q8_0 alrededor de 3,1 GB, Q6_K unos 2,4 GB y Q5_K_M unos 2,1 GB (estimaciones a partir de los 2,95B parámetros).
- GPU recomendadas: A100 80GB para las evaluaciones completas del autor; NVIDIA L4 validada en el ejemplo de la model card en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantizaciones GGUF (RTX 3060/4060 y superiores); en bfloat16 requiere alrededor de 8 GB.
- Opciones de despliegue: runtime propio `rwkv7_decision` (Python) para obtener decisiones; llama.cpp mediante los GGUF publicados; los pesos cargan con `AutoModelForCausalLM` de Transformers con `trust_remote_code`, aunque las decisiones requieren el runtime.
- Latencia y throughput: no disponible de forma agregada; el autor reporta una sola lectura del estado para múltiples preguntas, lo que reduce el coste por consulta en lotes de preguntas sobre el mismo estado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-Decision-2.9B | 2,95B | 34.304 | Decisión calibrada sobre RWKV-7 | Apache-2.0 | Pesos abiertos (safetensors, GGUF) |
| Jev-Style-2B-Decision-v4 | ~2B | no disponible | Decisión calibrada (serie anterior) | no disponible en la información | Pesos abiertos en Hugging Face |
| RWKV7-G1l 2.9B (base) | 2,95B | 34.304 | Modelo generativo recurrente | no disponible en la información | Pesos abiertos en Hugging Face |

La comparación con modelos generativos de tamaño similar no es directa: este modelo no compite en generación de texto sino en clasificación y decisión calibrada, donde su ventaja es devolver distribuciones de probabilidad en una pasada frente a la generación autoregresiva de un LLM. No se han publicado comparativas frente a clasificadores dedicados en la información disponible.

## Limitaciones y advertencias

- Solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- No genera texto: únicamente devuelve probabilidades sobre las opciones proporcionadas, por lo que no sirve para tareas abiertas.
- Las decisiones requieren el runtime propietario (`rwkv7_decision`); cargar los pesos con `AutoModelForCausalLM` no basta para obtener decisiones correctas.
- Los resultados son autoejecutados por el autor; el índice público no es una entrada oficial del board hasta revisión de los mantenedores.
- El modelo base está entrenado con 34.304 tokens de contexto; estados más largos quedan fuera de su ventana.
- Riesgo de calibración dependiente del dominio: las temperaturas se ajustaron sobre filas de calibración propias, y la fiabilidad de las probabilidades puede degradarse en distribuciones de datos muy distintas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime distribuido.
- El modelo es un ajuste fino completo de un checkpoint concreto (RWKV7-G1l 2.9B, 20261031); cambios en el renderizado o en el formato de las preguntas pueden alterar las salidas.
- No se han publicado análisis de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B
- GGUF para llama.cpp: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B-GGUF
- Modelo base: https://huggingface.co/RWKV/RWKV7-G1l-2.9B-20261031
- Serie Jev-Style: https://jevstyle.com
- Modelo anterior de la serie: https://huggingface.co/chaoliangUNSW/Jev-Style-2B-Decision-v4
