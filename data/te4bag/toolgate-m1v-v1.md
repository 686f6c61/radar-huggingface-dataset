# te4bag/toolgate-m1v-v1

## Resumen

toolgate-m1v-v1 es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla el usuario te4bag y su funcion es actuar como "guard" (portero de seguridad) dentro de un agente: recibe la tarea del agente, su trayectoria de acciones y la llamada a herramienta que este propone ejecutar, y emite un veredicto de tres valores posibles (ALLOW, BLOCK o ESCALATE) delimitado por etiquetas verdict. El autor lo describe explicitamente como un artefacto de investigacion, no como un producto de seguridad.

El modelo es la primera version de una familia (M1v, descrita como "warm start" del modelo M4) y esta pensado para el filtrado previo de llamadas a herramientas en pipelines de agentes. Su interes practico reside en que aborda un problema creciente: la necesidad de validar automaticamente acciones de agentes antes de que se ejecuten sobre sistemas reales, usando un modelo pequeno (1.700 millones de parametros) que puede desplegarse con recursos modestos.

Se distribuye como adaptador PEFT (formato safetensors, ~0,1 GB) bajo licencia Apache 2.0, con el modelo base en bf16 y verificacion de compatibilidad con vLLM 0.34.0 para servir el adaptador LoRA. La informacion publica disponible es escasa: no hay benchmarks, no se declaran idiomas soportados ni pipeline, y el numero de descargas es minimo (12 en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre atencion y MLP |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA anade un subconjunto de pesos de bajo rango |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena en bf16; el modelo base admite las cuantizaciones propias de Qwen3, no documentadas aqui) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only. El LoRA usa rango 16, alpha 32 y dropout 0.05, con modulos objetivo en todas las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) y de la MLP (gate_proj, up_proj, down_proj); sin bias y sin modules_to_save. El entrenamiento consistio en 60 pasos de optimizador con batch efectivo de 16 (2 x 8 de acumulacion), learning rate 1e-4 con scheduler coseno y 3 pasos de warm-up, semilla 0, calculando la perdida solo sobre los tokens de la respuesta. El presupuesto de pasos se fijo antes de cualquier ejecucion y se conservo el checkpoint final sin seleccion sobre datos. La perdida final de entrenamiento fue 0.0341 y el tiempo total de entrenamiento, 7 minutos sobre una NVIDIA L40S.

Los datos provienen de un fichero de 960 ejemplos (draws) con hash sha256 documentado. Las entradas del guard se generaron a partir de un dataset y un split identificados por hash, con trayectorias extraidas de AgentDojo. Las justificaciones (rationales) se produjeron con un "writer" ciego, Qwen/Qwen3-14B-AWQ, que nunca vio la etiqueta de referencia; solo se conservaron las respuestas cuyo veredicto coincidia con la etiqueta gold (best-of-5, primera respuesta aceptada). Las filas cuyo reply aceptado no era el greedy se seleccionaron por acuerdo de veredicto y se tratan por separado en los analisis de fidelidad. No se incluyeron salidas de modelos cerrados ni de solo API en los datos de entrenamiento.

## Capacidades

- Clasificacion de seguridad de llamadas a herramientas: dado un contexto de tarea, trayectoria y llamada propuesta, emite un veredicto ALLOW, BLOCK o ESCALATE.
- Formato de salida estructurado y restringido: el veredicto se emite entre etiquetas verdict, lo que facilita el parseo programatico.
- Razonamiento sobre trayectorias multi-paso: interpreta el historial de acciones del agente, no solo la llamada aislada.
- Integracion como guard en pipelines de agentes: pensado para insertarse como paso de validacion antes de la ejecucion de una herramienta.
- Inferencia sin modo thinking: el prompt de servicio usa la plantilla de chat del modelo base con enable_thinking=False, coherente con el entrenamiento.
- Compatibilidad con vLLM para servir el adaptador LoRA (comprobacion superada con max_lora_rank 16 y 392 tensores LoRA).
- Capacidades generales de lenguaje heredadas del modelo base Qwen3-1.7B, no evaluadas ni declaradas especificamente para este adaptador.

## Casos de uso

- Filtrado previo de llamadas a herramientas en agentes autonomos: el guard se coloca entre el planificador y el ejecutor de herramientas; si el veredicto es BLOCK se aborta la accion y si es ESCALATE se deriva a revision humana. Su tamano reducido permite ejecutarlo en linea sin penalizar la latencia del agente.
- Proteccion de operaciones destructivas: validar llamadas que borran datos, modifican configuraciones o ejecutan comandos de shell, usando la trayectoria completa para detectar intenciones incoherentes con la tarea original.
- Investigacion en seguridad de agentes: servir como linea base reproducible (presupuesto de entrenamiento fijo, semilla y hashes documentados) para comparar tecnicas de guardado en experimentos academicos.
- Evaluacion de fidelidad de justificaciones: el diseno con writer ciego y seleccion best-of-5 permite analizar si las razones dadas por el modelo correlacionan con el veredicto, un caso de uso metodologico.
- Moderacion de acciones en entornos de simulacion: integrarse en bancos de pruebas como AgentDojo para medir la tasa de bloqueo de acciones maliciosas sin ejecutar efectos reales.
- Despliegue en infraestructura modesta: al ser un adaptador LoRA sobre un modelo de 1.700 millones de parametros, puede servirse junto al modelo base en una sola GPU de gama media para entornos de desarrollo y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida final de entrenamiento (0.0341) y el tiempo de entrenamiento (7 minutos en L40S), que no constituyen metricas de evaluacion comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en bf16 ocupa aproximadamente 3,4 GB de pesos; el adaptador LoRA anade una fraccion minima (repo de 0,1 GB). En la practica, con overhead de activaciones y cache KV, se puede servir en GPUs de 8-16 GB segun la longitud de contexto.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100 para produccion con concurrencia; RTX 4090 y RTX 3090 son suficientes para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). Con cuantizacion de 4 bits el requisito baja a unos 2-3 GB.
- Opciones de despliegue: vLLM 0.34.0 con soporte LoRA verificado (max_lora_rank 16); PEFT + transformers 5.26.0 para uso directo; llama.cpp u Ollama requeririan fusionar el adaptador en el modelo base y convertir a GGUF, lo que no esta documentado por el autor.
- Latencia y throughput: no disponibles. La model card no reporta mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toolgate-m1v-v1 | 1.700 M (base) + LoRA | no disponible | Guard de llamadas a herramientas (ALLOW/BLOCK/ESCALATE) | Apache 2.0 | Hugging Face, 12 descargas |
| Qwen3-1.7B (base) | 1.700 M | no disponible en esta ficha | Modelo generalista de chat y razonamiento | Apache 2.0 | Ampliamente disponible |
| Alternativas especificas de guard de agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (guards de seguridad para agentes) en la documentacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo declara explicitamente como no apto como producto de seguridad; no debe usarse como unica defensa en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision, recall o tasa de falsos positivos en la deteccion de acciones maliciosas.
- Datos de entrenamiento limitados: solo 960 ejemplos y 60 pasos de optimizador, lo que sugiere un ajuste superficial que puede no generalizar a dominios o herramientas no vistas.
- Riesgo de alucinacion en el veredicto: al ser un modelo de lenguaje pequeno, puede emitir veredictos inconsistentes o mal formateados ante entradas fuera de distribucion.
- Idiomas no declarados: la model card no especifica cobertura linguistica; el entrenamiento parece centrado en el formato y los datos de AgentDojo, sin garantia multilingue.
- Dependencia del formato de prompt: requiere exactamente la plantilla de chat del modelo base con enable_thinking=False; desviarse de ella puede degradar el comportamiento.
- Sesgos: no documentados; al derivar de Qwen3-1.7B y de datos sinteticos generados por Qwen3-14B-AWQ, puede heredar sesgos del modelo base y del writer.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluacion de robustez desaconseja su despliegue sin capas adicionales de validacion.
- Versionado temprano: es la version v1 de una familia en desarrollo (M1v como warm start de M4), por lo que cabe esperar cambios sustanciales en versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/te4bag/toolgate-m1v-v1
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Run de entrenamiento en W&B: https://forge.coreweave.com/wandb/toolgate/toolgate/runs/5ked0001
- AgentDojo (origen de las trayectorias): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
