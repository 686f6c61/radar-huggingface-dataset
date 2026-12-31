# sbdhkfl/cyber-defensive-tiny

## Resumen

Cyber Defensive Tiny es un adaptador LoRA sobre Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario sbdhkfl como parte del proyecto Laptop AI Suite. Su objetivo es actuar como asistente de ciberseguridad defensiva (hardening, detección, respuesta a incidentes, codigo seguro y recuperación) en hardware muy limitado: el autor lo entreno en un ultraportatil Intel i7-1260P con 16 GB de RAM y sin GPU CUDA.

El modelo no es un modelo base completo, sino un adaptador PEFT (rango LoRA 16, 8.798.208 parametros entrenables) que se carga junto al modelo base Qwen2.5-0.5B-Instruct, un transformer de 0.5B parametros con ventana de contexto de 32.768 tokens y licencia Apache 2.0. El adaptador conserva el comportamiento de rechazo ante usos ofensivos (no ha sido abliterated), lo que lo hace adecuado para despliegues educativos o internos donde se requiere un sesgo defensivo explicito.

Su relevancia radica en que demuestra un flujo de ajuste fino completo en CPU en menos de 6 minutos (339,4 segundos) con solo 33 ejemplos curados, lo que lo convierte en una referencia para prototipado rapido de asistentes especializados. Sin embargo, con 32 pasos de entrenamiento y una loss final de 3,685, es un modelo de escala demostrativa, no un oraculo de seguridad listo para producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen2.5-0.5B-Instruct); adaptador con 8.798.208 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base, no documentados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT; requiere el modelo base para inferencia) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre Qwen/Qwen2.5-0.5B-Instruct. El entrenamiento se realizo con PEFT y la libreria Transformers, con una tasa de aprendizaje de 0,0003, 32 pasos y 33 filas de datos de entrenamiento curados manualmente (pares pregunta-respuesta sobre seguridad defensiva). No se documenta el numero total de tokens vistos, la composicion del dataset ni el uso de RLHF o DPO; el procedimiento es supervisado puro (SFT) a escala minima.

Los resultados de entrenamiento registrados son una loss final de 3,685, una media de las ultimas 8 losses de 3.478 y un tiempo total de 339,4 segundos en CPU. El adaptador se diseno deliberadamente sin abliteration para mantener las negativas ante peticiones de hacking ofensivo, pivotando el comportamiento hacia contenido defensivo. Todos los datos, generadores y muestras de evaluacion estan en el repositorio github.com/sbdhkfl/laptop-ai-suite, pero no se ha publicado informacion sobre el dataset mas alla de esos 33 ejemplos.

## Capacidades

- Generacion de texto conversacional en formato chat (roles system, user, assistant) mediante la plantilla de Qwen2.5.
- Asistencia en ciberseguridad defensiva: hardening de servidores, triage de alertas, respuesta a incidentes, codigo seguro y planes de recuperación.
- Razonamiento basico multi-turno dentro del contexto del modelo base.
- Comportamiento de rechazo conservado para peticiones ofensivas (no abliterated).
- Capacidad de ejecutarse en CPU sin GPU CUDA (objetivo principal del proyecto).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni thinking mode; cualquier capacidad de ese tipo dependeria del modelo base y no esta verificada para el adaptador.
- Capacidades multilingues no disponibles en la documentacion (el modelo base Qwen2.5 es multilingue, pero el adaptador se ha ajustado sobre ejemplos en ingles).

## Casos de uso

- Formacion y concienciacion en seguridad: el modelo puede generar explicaciones introductorias sobre hardening y triage en un portatil sin GPU, util para talleres o entornos de formacion con recursos limitados.
- Asistente local de consulta en estaciones de trabajo aisladas: al cargarse con PEFT en CPU, se puede integrar en scripts de terminal para consultar procedimientos defensivos sin conexion externa ni requisitos de GPU.
- Prototipado rapido de asistentes especializados: sirve como plantilla reproducible para experimentar con LoRA en 32 pasos y menos de 6 minutos, antes de escalar a datasets mayores o modelos mas grandes.
- Checklists de respuesta a incidentes: con prompts estructurados como los del ejemplo de la model card (alertas de login sospechoso, hardening de servidores Linux), puede generar borradores de planes de actuacion que un analista revisa.
- Generacion de documentacion interna de politicas defensivas: util para redactar primers borradores de guias de configuracion segura que luego se revisan humanamente.
- Evaluacion comparativa de estrategias de fine-tuning en CPU: al publicar sus metricas y script, permite comparar configuraciones LoRA (rango, lr, pasos) en entornos sin GPU.
- Filtrado de consultas por sesgo defensivo: en un pipeline mixto, podria actuar como primera capa que reinterpreta peticiones dudosas hacia respuestas de mitigacion, aunque su fiabilidad es baja a la escala entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye dos muestras cualitativas de evaluacion (triage de login sospechoso y hardening de servidor Linux) y las metricas de entrenamiento (loss final 3,685; media de ultimas 8 losses 3.478; 32 pasos; 339,4 segundos; 33 filas). No hay cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad especificas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,5B parametros. En precision completa (FP32) ocuparia aproximadamente 2 GB; en FP16/BF16 unos 1 GB; con cuantizacion de 4 bits (GGUF Q4_K_M) alrededor de 0,4 GB. El adaptador LoRA añade unos 35 MB (8,8 M parametros en FP32).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, GTX 1660 Ti) puede ejecutar el modelo en FP16; en GPU de datacenter (A100, H100, L40S) sobra capacidad pero no es el objetivo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en iGPU y CPU.
- CPU: el autor lo entreno en un Intel i7-1260P con 16 GB de RAM y sin CUDA; la inferencia en CPU es viable con llama.cpp, Ollama o transformers en modo float32/GGUF.
- Opciones de despliegue: Transformers con PEFT (AutoPeftModelForCausalLM, metodo documentado por el autor), vLLM (soporte de adaptadores LoRA, aunque no verificado para este repo), llama.cpp u Ollama requieren fusionar el adaptador con el modelo base antes de convertir a GGUF; TGI no esta documentado para este caso.
- Latencia y throughput: no disponible como dato medido. El entrenamiento de 32 pasos en CPU tardo 339,4 segundos, lo que da una referencia orientativa del orden de magnitud en i7-1260P, pero no se han publicado cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber Defensive Tiny (este) | 0,5B base + adaptador LoRA de 8,8 M entrenables | No especificado (base: 32.768) | Seguridad defensiva, ajuste en CPU con 33 ejemplos | Apache 2.0 | Repo HF con 0 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Asistente general multilingue | Apache 2.0 | Amplia adopcion en HF |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Asistente general con mejor rendimiento | Apache 2.0 | Amplia adopcion en HF |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 | Asistente general multilingue | Llama 3.2 Community License | Amplia adopcion en HF |

La comparativa con modelos especificos de ciberseguridad defensiva de tamano comparable no esta disponible en la informacion proporcionada. En terminos de tamano, este adaptador hereda las capacidades del Qwen2.5-0.5B-Instruct y añade un sesgo defensivo entrenado con datos minimos; otros modelos de 1B-1,5B tienen mas capacidad bruta pero no estan especializados en seguridad.

## Limitaciones y advertencias

- Escala demostrativa: 33 ejemplos de entrenamiento y 32 pasos LoRA; no es un oraculo de seguridad ni debe usarse para decisiones de seguridad en produccion.
- Alto riesgo de alucinacion: la loss final de 3,685 es elevada para una tarea de dominio; las respuestas pueden contener recomendaciones tecnicas incorrectas o imprecisas (se observan en las muestras de evaluacion frases como "use cloud-based log analysis tools" sin concretar, o confundir RDP/SSH/Telnet).
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base Qwen2.5-0.5B-Instruct.
- Idiomas: el adaptador se entreno con ejemplos en ingles; el comportamiento en castellano u otros idiomas no esta verificado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe cumplirse al redistribuir el adaptador.
- Carga requerida: no es un modelo autonomo; sin el modelo base no funciona, y el README del repo indica 0,0 GB de tamano (solo adaptador).
- Etiquetas think: la model card no menciona ninguna; no hay thinking mode documentado.
- Mantenimiento: 0 descargas y 0 likes en el momento de la consulta; el proyecto es un experimento personal sin garantias de soporte.
- Seguridad: el rechazo de usos ofensivos se conserva, pero a esta escala de ajuste no puede garantizarse robustez frente a prompts adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbdhkfl/cyber-defensive-tiny
- Repositorio del proyecto (Laptop AI Suite): https://github.com/sbdhkfl/laptop-ai-suite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
