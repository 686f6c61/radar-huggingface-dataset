# snupilab/Rep4Act-Asymmetric-MMDiT-4B-FM-Pretrained-100k-seed0

## Resumen

Rep4Act-Asymmetric-MMDiT-4B-FM-Pretrained-100k-seed0 es un modelo de difusion multimodal asimetrico (MMDiT) orientado a robotica, publicado por el laboratorio snupilab en Hugging Face bajo el pipeline `robotics`. Se trata de un checkpoint preentrenado con flujo de matching (FM, flow matching) sobre un conjunto de 100.000 muestras y con la semilla 0, dentro de la familia Rep4Act de modelos ActionDiT para representaciones y actuacion robotica. El modelo combina un backbone de difusion tipo transformer con condicionamiento multimodal, lo que permite generar trayectorias o acciones continuas a partir de observaciones.

El checkpoint tiene 5.840.181.793 parametros en sus pesos completos (aproximadamente 5,84 mil millones, aunque el nombre comercial indique 4B, lo que sugiere que el sufijo 4B puede referirse a una configuracion nominal y no al conteo exacto de parametros almacenados). El repositorio ocupa 19,7 GB y se distribuye en formato safetensors. Es relevante ahora porque los modelos de difusion para politica robotica (action diffusion / flow matching) estan desplazando a los enfoques de imitacion clasicos al ofrecer generacion multimodal de acciones con mejor cobertura de modos.

La ficha se elabora con la informacion disponible en la model card y los metadatos del Hub; no se han publicado detalles adicionales sobre datos de entrenamiento, licencia ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (multimodal diffusion transformer) asimetrico con flow matching, familia ActionDiT / Rep4Act |
| Parametros totales | 5.840.181.793 (segun metadatos del Hub; el nombre indica 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 19,7 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline | robotics |
| Semilla de entrenamiento | seed0 |
| Datos de preentrenamiento | 100k muestras (indicado en el nombre) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia ActionDiT, una arquitectura de difusion basada en transformer para generacion de acciones en robotica. El sufijo MMDiT indica un diseno multimodal de doble flujo o asimetrico, en el que las modalidades de observacion (posiblemente vision y estado propioceptivo) y las acciones se procesan con ramas o anchos distintos, compartiendo atencion. El sufijo FM corresponde a flow matching, una formulacion de difusion continua que aprende un campo vectorial entre distribuciones de ruido y datos, alternativa a la difusion DDPM clasica y habitual en politicas roboticas modernas por su simplicidad y estabilidad.

El checkpoint se presenta como "Pretrained" sobre 100k muestras y con semilla 0, lo que sugiere un entrenamiento de preentrenamiento a escala moderada, probablemente destinado a ser afinado posteriormente en tareas concretas de manipulacion o navegacion. No se dispone de informacion sobre el numero total de tokens, la composicion del dataset, el uso de RLHF/DPO ni innovaciones especificas como decodificacion especulativa o atencion linear. Tampoco se detalla el esquema exacto de condicionamiento multimodal ni la dimensionalidad del espacio de acciones.

## Capacidades

- Generacion de acciones continuas y trayectorias roboticas mediante flow matching.
- Condicionamiento multimodal asimetrico (observaciones y acciones procesadas con ramas de distinta capacidad).
- Preentrenamiento sobre 100k muestras, pensado como base para afinado en tareas de robotica.
- Compatible con el ecosistema de modelos ActionDiT / Rep4Act de snupilab.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, dado que no es un modelo de lenguaje.
- No se indica soporte de vision, audio ni modo de pensamiento (thinking) en la informacion disponible.

## Casos de uso

- Politica de manipulacion robotica: usar el checkpoint como inicializacion para afinar una politica de difusion que genere trayectorias de brazo a partir de observaciones de camara y estado propioceptivo, aprovechando el preentrenamiento sobre 100k muestras para reducir el coste de afinado.
- Control de robots moviles: generar comandos de velocidad o waypoints condicionados por observaciones, empleando el flujo de matching para producir acciones suaves y multimodales.
- Investigacion en imitacion con flow matching: servir como linea base reproducible (seed0) para comparar variantes de arquitectura ActionDiT o de esquemas de condicionamiento.
- Aprendizaje por demostracion en entornos simulados: preentrenar o afinar sobre datos de simuladores (por ejemplo, entornos de manipulacion) y transferir a hardware real tras validacion.
- Generacion de trayectorias para planificacion de movimiento: usar el modelo como generador de candidatos de trayectoria que luego se filtran con un planificador clasico.
- Benchmarking de modelos de difusion para robotica: comparar el rendimiento de este checkpoint frente a otras variantes Rep4Act o ActionDiT en tareas estandarizadas de manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 23-24 GB solo para pesos, mas activaciones y buffers de difusion; en bf16/fp16 se reduce a unos 12 GB de pesos.
- En cuantizacion de 8 bits: aproximadamente 6-7 GB de pesos; en 4 bits: unos 3-4 GB, aunque no se documentan tipos de cuantizacion soportados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bf16 con margen para activaciones; en consumer GPU de 24 GB (RTX 3090/4090) es viable en bf16 con cuidado en el batch y la longitud de la trayectoria.
- En consumer GPU de 16 GB o menos seria necesario cuantizar o reducir el batch; no se garantiza compatibilidad sin pruebas.
- Opciones de despliegue: no se documentan en la model card; al ser safetensors, es compatible con frameworks de difusion y transformers personalizados, pero no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion robotica).
- Latencia y throughput: no disponibles; dependen del numero de pasos de difusion y del hardware.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la misma categoria (politicas de difusion para robotica), podrian considerarse modelos de action diffusion como Diffusion Policy o variantes ActionDiT, pero no se aportan numeros comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rep4Act-Asymmetric-MMDiT-4B-FM-Pretrained-100k-seed0 | 5,84B (metadatos) | no disponible | no disponible | no disponible | gated en Hugging Face |
| Alternativas de action diffusion (Diffusion Policy, ActionDiT) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; no se puede confirmar el uso comercial sin consultar la model card o al autor.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre 100k muestras, su cobertura de escenarios y morfologias roboticas puede ser limitada.
- Riesgo de alucinacion en el sentido de generar acciones fisicamente invalidas o fuera de distribucion; se recomienda validacion en simulacion antes de desplegar en hardware real.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no es de lenguaje.
- El nombre indica 4B pero los metadatos reportan 5,84B parametros; conviene verificar la configuracion real antes de dimensionar hardware.
- No se documentan requisitos de seguridad ni protocolos de evaluacion; en produccion robotica es imprescindible anadir capas de seguridad y limites de actuacion.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/Rep4Act-Asymmetric-MMDiT-4B-FM-Pretrained-100k-seed0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
