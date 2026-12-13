# ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA

## Resumen

Qwen3.5-4B-Wazuh-Triage-LoRA es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Mehdi Challakh (RAGraph.ai) para una tarea muy concreta: el triaje de alertas de Wazuh en un SOC (Security Operations Center). No es un chatbot ni un modelo generativo de uso general, sino un clasificador que lee las alertas que un host ha generado en una ventana de 10 minutos y devuelve, en una única pasada forward y sin generar texto, una puntuacion log-odds por cada linea de alerta y una puntuacion agregada para la ventana completa.

El modelo se distribuye como un ensemble de tres adaptadores LoRA (semillas 1234, 2 y 3), cada uno con rango 16, alpha 32 y dropout 0.05, aplicados sobre todas las proyecciones de atencion, Gated DeltaNet y MLP del modelo base. Cada adaptador entrena 32,5 millones de parametros y pesa 124 MB. La lectura se hace mediante "label-token readout": se evalua la probabilidad relativa de los tokens `A` (malicioso) y `B` (benigno) en marcadores ` ?` insertados al final de cada linea y en la posicion de respuesta final.

Su relevancia radica en la especializacion: el modelo aprende cual es la actividad administrativa rutinaria de un sitio concreto y usa ese conocimiento para filtrar falsos positivos, lo que lo hace muy util en ese entorno pero limita su portabilidad directa a otras instalaciones. El repositorio incluye el codigo de renderizado, los prompts exactos, los umbrales elegidos en validacion y las puntuaciones por ventana de todos los baselines, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B con atencion y Gated DeltaNet; lectura por label-token |
| Parametros totales | 32,5 M entrenables por adaptador (3 adaptadores); modelo base Qwen3.5-4B no incluido en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; las ventanas renderizadas ocupan aproximadamente 2,8-3,5k tokens |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json por adaptador) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, licencia Apache-2.0), usado unicamente como modelo de lenguaje. Sobre el se aplican tres adaptadores LoRA independientes con rango 16, alpha 32 y dropout 0.05, cubriendo todas las proyecciones de atencion, Gated DeltaNet y MLP. Cada adaptador se entrena durante 1 epoca sobre 4.610 ventanas, con un coste de 1,2 horas por semilla en una RTX 4090 y un pico de 13 GB de VRAM. El stack fijado es Wazuh 4.14.9, torch 2.13.0, transformers 5.18.0 y peft 0.21.2.

La innovacion principal es el modo de inferencia: en lugar de generar texto, el modelo evalua en una sola pasada forward la probabilidad relativa de los tokens `A` y `B` en cada marcador ` ?` que cierra una linea de alerta, y en la posicion de respuesta final. La puntuacion de ventana que mejor funciono es la mayor de las puntuaciones por linea. El ensemble promedia las log-odds de los tres adaptadores. La entrada se renderiza con una cabecera que incluye el rol del host, la disponibilidad de historial, una leyenda de lineas y una ficha por cada regla que ha disparado (nivel, descripcion, grupos, tecnica ATT&CK), seguida de una linea por alerta distinta. No se menciona uso de RLHF ni DPO; el entrenamiento es supervisado sobre etiquetas de linea estrictas y laxas.

## Capacidades

- Clasificacion binaria de lineas de alerta Wazuh como maliciosas o benignas mediante log-odds.
- Puntuacion agregada de ventana (10 minutos por host) para priorizar alertas.
- Deteccion de actividad administrativa rutinaria del sitio para reducir falsos positivos.
- Procesamiento de alertas de Windows Event Logs y Sysmon renderizadas como texto.
- Uso de fichas de reglas Wazuh con nivel, descripcion, grupos y tecnica ATT&CK como contexto.
- Lectura sin generacion de texto: una sola pasada forward, sin decodificacion autoregresiva.
- Ensemble de tres semillas para estabilizar las puntuaciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo conversacional.
- Capacidad multilingue limitada al ingles.
- No dispone de vision ni audio.

## Casos de uso

- Triaje automatizado de alertas en un SOC: el modelo puntua cada linea de alerta de un host en una ventana de 10 minutos y permite ordenar la cola del analista por riesgo, reduciendo el volumen de alertas que requieren revision manual.
- Filtrado de falsos positivos en una instalacion concreta: al haberse ajustado sobre la actividad benigna del sitio, reconoce tareas administrativas rutinarias y les asigna baja probabilidad de malicia, lo que disminuye el ruido diario.
- Priorizacion de ventanas en turnos nocturnos: con un throughput de aproximadamente 0,35 s por ventana y adaptador en una RTX 4090, puede procesar el flujo completo de alertas de la noche y marcar solo las ventanas con mayor puntuacion.
- Enriquecimiento de pipelines SIEM/SOAR: las puntuaciones por linea y por ventana pueden alimentar reglas de escalado o playbooks de respuesta automatica, usando los umbrales de validacion incluidos en `thresholds.json`.
- Analisis forense posterior a incidentes: dado un conjunto de alertas historicas, el modelo permite reordenar las ventanas por probabilidad de actividad maliciosa y localizar las lineas concretas que concentran la senal.
- Evaluacion y ajuste de reglas Wazuh: comparando las puntuaciones del modelo con las reglas que dispararon, un equipo puede identificar reglas demasiado ruidosas o detectar actividad que paso desapercibida.
- Despliegue en hardware de gama media: al ser un adaptador de 124 MB sobre un modelo de 4B, puede ejecutarse en una unica GPU consumer, lo que facilita prototipos y despliegues en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Ventanas | Ventanas de ataque | F1 de ventana | Average precision |
|---|---|---|---|---|
| GOAD-shaped lab, dia de test w6 | 434 | 28 | 0,79 | 0,83 |
| GOAD-shaped lab, dia de test w4 | 96 | 17 | 0,92 | 1,00 |
| DEDALE semanas 3-4 (APT real) | 41.895 | 24 | 0,52 | 0,89 |

El F1 se calcula con el umbral elegido en validacion. En DEDALE el desequilibrio extremo (24 ventanas de ataque sobre 41.895) explica la diferencia entre una average precision alta (0,89) y un F1 bajo (0,52). El autor indica que las puntuaciones por ventana de todos los baselines estan disponibles en el repositorio para su recalculo sin GPU mediante `scores/recompute.py`.

## Requisitos de hardware

- VRAM estimada: el entrenamiento de cada adaptador alcanzo un pico de 13 GB en una RTX 4090; la inferencia en bf16 con el modelo base de 4B requiere aproximadamente 8-10 GB, mas el espacio de activaciones para ventanas de 2,8-3,5k tokens.
- GPU recomendadas: RTX 4090 para el rendimiento declarado (aproximadamente 8,7k tokens/s, 0,35 s por ventana y adaptador); A100 o H100 para mayor throughput o procesamiento por lotes.
- Cabe en GPU consumer: si, en tarjetas con al menos 12-16 GB de VRAM; con cuantizacion del modelo base podria reducirse el requisito, aunque el autor no documenta configuraciones cuantizadas.
- Opciones de despliegue: al ser adaptadores PEFT, se cargan con transformers y peft sobre el modelo base; el repositorio incluye `example.py` como script ejecutable. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la lectura por label-token requeriria acceso a las log-odds, lo que complica su uso en servidores de inferencia genericos.
- Latencia y throughput: aproximadamente 0,35 s por ventana y adaptador en una RTX 4090 en bf16; el ensemble de tres adaptadores triplica ese coste por ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Wazuh-Triage-LoRA | 32,5 M por adaptador sobre base de 4B | Ventanas de 2,8-3,5k tokens | Clasificacion de alertas Wazuh por label-token | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo de lenguaje generativo de uso general | Apache-2.0 | Hugging Face |
| Clasificadores de seguridad supervisados clasicos (p. ej. gradient boosting sobre features de alertas) | Variable | No aplica | Clasificacion tabular de alertas | Variable | Multiples |

No se dispone de datos publicados de otros adaptadores especializados en triaje de Wazuh que permitan una comparacion directa de rendimiento. La comparacion con el modelo base no es equivalente en tarea, ya que Qwen3.5-4B no esta ajustado para clasificacion de alertas.

## Limitaciones y advertencias

- El modelo esta ajustado a un sitio concreto: su principal fortaleza (conocer la actividad rutinaria del sitio) es tambien la razon por la que no se traslada sin cambios a una instalacion nueva.
- No es un detector de uso general; el autor lo describe explicitamente como una herramienta para ordenar y filtrar alertas en el sitio donde fue ajustado.
- El rendimiento cae en datos reales de APT: F1 de 0,52 en DEDALE frente a 0,79-0,92 en el laboratorio GOAD, lo que refleja el fuerte desequilibrio de clases y la diferencia de dominio.
- Los resultados de los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Solo soporta ingles.
- No dispone de capacidades de generacion de texto, tool calling ni razonamiento multi-paso, por lo que no debe emplearse como asistente conversacional.
- El repositorio no incluye los logs del laboratorio, las ventanas de entrenamiento ni el texto renderizado de ninguna ventana, lo que limita la auditoria completa del dataset.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe obtenerse por separado y cumple su propia licencia.
- El uso en produccion requiere fijar el stack (Wazuh 4.14.9, torch 2.13.0, transformers 5.18.0, peft 0.21.2) para reproducir el comportamiento descrito.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero las puntuaciones calibradas pueden desviarse si cambia la distribucion de alertas o el formato de renderizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo en video: https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA/blob/main/assets/slm-soc-demo.mp4
- Script de ejemplo: https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA/blob/main/example.py
- Codigo de renderizado: https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA/tree/main/render
- Paper: *Fine-Tuning a 4B Language Model for Site-Specific Wazuh Alert Triage* (v2, 26 de octubre de 2026); el identificador de arXiv esta pendiente de publicacion segun el autor.
