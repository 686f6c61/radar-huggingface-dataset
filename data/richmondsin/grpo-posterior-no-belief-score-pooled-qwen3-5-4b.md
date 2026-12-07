# richmondsin/grpo-posterior-no-belief-score-pooled-qwen3.5-4b

## Resumen

grpo-posterior-no-belief-score-pooled-qwen3.5-4b es un modelo multimodal (image-text-to-text) publicado por richmondsin como parte del trabajo de investigacion RLVB (Reinforcement Learning with Verifiable Beliefs), desarrollado con el grupo de Soujanya Poria en Declare Lab. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B mediante un adaptador LoRA que posteriormente se fusiono en los pesos del modelo base, dando como resultado un checkpoint completo de aproximadamente 4.660 millones de parametros.

El modelo pertenece a una ablacion concreta del estudio: la variante GRPO (Group Relative Policy Optimization) con linea de creencia pero sin puntuacion de creencia (line_score none, es decir, sin recompensa de creencia) y con pooling sobre las fases 1200 y 800. El objetivo de la investigacion es ensenar a agentes "perezosos" a actuar segun sus propias creencias verificables en lugar de responder en contra de ellas, un problema relevante en el entrenamiento de agentes con RL.

Su relevancia es principalmente academica: sirve como artefacto reproducible de una ablacion dentro de un paper sobre aprendizaje por refuerzo con creencias verificables. Al heredar la arquitectura y capacidades de Qwen3.5-4B, conserva el soporte de entrada de imagen y texto, pero su proposito no es el despliegue generalista sino el analisis comparativo de variantes de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Qwen3.5-4B |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal que acepta imagenes y texto como entrada. Sobre esa base se entreno un adaptador LoRA con rango 16 y lora_alpha 32, que posteriormente se fusiono en los pesos mediante la regla W <- W + (lora_alpha / r) * B @ A con escala 2.0, calculada en fp32 y almacenada en bf16. Se fusionaron 200 modulos LoRA; el resto de tensores son identicos byte a byte al modelo base, y el total de bytes de tensores coincide con el del base (9.319.737.856).

El entrenamiento corresponde a una ablacion de RLVB con GRPO: se usa una linea de creencia pero sin recompensa de creencia (line_score none), con pooling sobre las fases 1200 y 800 (set_keep 800) y 50 actualizaciones. El paper asociado propone aprendizaje por refuerzo con creencias verificables para que los agentes actuen conforme a lo que creen. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de DPO o RLHF mas alla del GRPO descrito.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de entrada de imagen junto con texto (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones propias de un modelo de 4B ajustado con RL.
- Comportamiento de agente orientado a actuar segun creencias verificables, segun el objetivo del paper RLVB.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio especial: no disponible mas alla de la entrada de imagen declarada.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: sirve como checkpoint de referencia para reproducir y comparar la ablacion "sin recompensa de creencia" frente a otras variantes del paper RLVB.
- Analisis de agentes que actuan segun sus creencias: permite estudiar si el modelo mantiene coherencia entre lo que declara creer y la accion que ejecuta en tareas de agente.
- Evaluacion de tecnicas de merge de LoRA: al publicarse con un informe de merge (MERGE-REPORT.json), es util para validar pipelines de fusion de adaptadores en fp32/bf16.
- Experimentos multimodales controlados: al aceptar imagen y texto, puede emplearse en pruebas de razonamiento sobre imagenes dentro de entornos de investigacion.
- Docencia y divulgacion: ejemplo practico de como un ajuste GRPO sobre un modelo de 4B se materializa en un checkpoint reproducible.
- Base para ajustes posteriores: al ser un modelo completo fusionado, puede servir de punto de partida para nuevos LoRA o experimentos de RL en lugar de partir del Qwen3.5-4B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16-24 GB para comodidad.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, aunque no se confirman cuantizaciones oficiales publicadas.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) para bf16 con margen.
- GPU de consumo: cabe en GPUs de 16 GB o mas con cuantizacion; en 8 GB solo con cuantizaciones agresivas de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, TGI o llama.cpp si se generan los formatos correspondientes (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-posterior-no-belief-score-pooled-qwen3.5-4b | 4.660 M | no disponible | Si (imagen + texto) | no disponible | Hugging Face (57 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4.000 M | no disponible | Si | no disponible | Hugging Face |
| Otras variantes RLVB del mismo autor | no disponible | no disponible | Si | no disponible | Hugging Face (segun paper) |

La comparacion principal es con su modelo base Qwen3.5-4B: comparten arquitectura y la mayoria de tensores, diferenciandose unicamente en los 200 modulos LoRA fusionados. Frente a otras variantes del paper RLVB, la diferencia radica en la configuracion de recompensa (esta carece de recompensa de creencia). No se dispone de datos de rendimiento para comparar cuantitativamente.

## Limitaciones y advertencias

- Es una ablacion de investigacion: no esta pensada como modelo de produccion ni se han publicado evaluaciones de calidad general.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue.
- Idiomas soportados no declarados: el comportamiento multilingue no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 4B; no se han publicado tasas de error.
- Sesgos: no se documentan sesgos conocidos, pero al heredar el modelo base puede reproducir los sesgos de este.
- La fusion en bf16 puede producir diferencias numericas menores frente a la ejecucion base + adaptador en tiempo de inferencia.
- No se confirma soporte de tool calling, agentes multi-paso ni cuantizaciones oficiales; conviene validarlo empiricamente.
- Descargas y likes muy bajos (57 y 2), lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-no-belief-score-pooled-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
