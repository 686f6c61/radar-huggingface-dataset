# RunningHubAI/rh-minimax-h3-fl2v-turbo-8step-v1.0-768p-feihouremix-v0.6-compat-v001-t8-lora

## Resumen

`rh-minimax-h3-fl2v-turbo-8step-v1.0-768p-feihouremix-v0.6-compat-v001-t8-lora` es un adaptador LoRA publicado por RunningHubAI para el modelo base minimax-h3, orientado a la generacion de video a partir de imagen y texto (fl2v, frame-to-video) en resolucion 768p. El nombre codifica su configuracion: variante turbo de 8 pasos de muestreo, version 1.0 del modelo base, remix FeiHouRemix v0.6, compatibilidad v001 y entrenamiento T8. Se distribuye como un unico fichero safetensors de 1866 MiB.

El artefacto esta pensado para cargarse en ComfyUI o en la plataforma RunningHub, no como modelo autonomo. No se trata de un modelo de lenguaje: es una capa de ajuste fino sobre un generador de video, por lo que las fichas habituales de LLM (parametros, contexto, benchmarks de razonamiento) no aplican directamente. La informacion publica disponible es minima: no hay model card tecnica, no hay licencia explicita y no se han publicado resultados de evaluacion.

Su relevancia practica reside en el ecosistema: permite a usuarios de ComfyUI obtener generacion de video imagen-a-video en pocos pasos (8) sin reentrenar, a costa de depender del modelo base minimax-h3 y de la infraestructura de RunningHub. La ausencia de descargas y likes en el momento de la consulta sugiere un artefacto recien publicado y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base minimax-h3 (generacion de video imagen-a-video); arquitectura interna del base no disponible |
| Parametros totales | no disponible (el adaptador pesa 1866 MiB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el fichero se distribuye en safetensors (presumiblemente fp16/bf16, no confirmado) |
| Idiomas soportados | no disponible (prompts de texto, idioma no declarado) |
| Licencia | no disponible; la model card remite a la licencia del proyecto original o upstream |
| Formato de pesos | safetensors (LoRA, 1866 MiB) |
| Modelo base | minimax-h3 |
| Resolucion de salida | 768p (segun nombre del artefacto) |
| Pasos de muestreo | 8 (variante turbo) |
| Plataformas | ComfyUI, RunningHub, Hugging Face |
| Fecha de creacion | 2026-09-29 |
| Fecha de actualizacion | 2026-10-02 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre el modelo minimax-h3. La model card no documenta la arquitectura del modelo base ni la del adaptador: no se especifica rango, modulos objetivo, alpha, ni si se entreno sobre atencion, MLP o ambos. Tampoco se detalla la composicion del dataset de entrenamiento, el numero de pasos, el regimen de precision ni si hubo tecnicas de destilacion para lograr la variante "turbo" de 8 pasos.

Por el nombre se infiere que el entrenamiento busca dos objetivos combinados: reducir el numero de pasos de muestreo necesarios (de los tipicos 20-50 de un modelo de difusion de video a 8) y adaptar el estilo o la estetica del remix FeiHouRemix v0.6. La etiqueta "compat v001" sugiere compatibilidad con una version concreta del pipeline o del modelo base. No hay informacion sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) ni sobre el proceso de entrenamiento.

## Capacidades

- Generacion de video a partir de imagen y texto (frame-to-video) sobre el modelo base minimax-h3.
- Muestreo acelerado en 8 pasos, orientado a inferencia rapida en ComfyUI.
- Resolucion de salida de 768p segun la nomenclatura del artefacto.
- Integracion como nodo LoRA en flujos de ComfyUI y en la plataforma RunningHub.
- Aplicacion de un estilo o ajuste concreto (FeiHouRemix v0.6) sobre las generaciones del base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision analitica ni audio; no es un modelo de lenguaje.

## Casos de uso

- Prototipado rapido de video en ComfyUI: cargar el LoRA sobre minimax-h3 y generar clips de 768p en 8 pasos para validar ideas de guion o composicion antes de un render de mayor calidad.
- Animacion de imagenes fijas para redes sociales: convertir una fotografia o ilustracion en un clip corto con movimiento, usando el LoRA como capa de estilo sobre el base.
- Previsualizacion en produccion audiovisual: generar versiones animatic de planos para revisar ritmo y encuadre con un coste computacional bajo gracias al muestreo en 8 pasos.
- Creacion de contenido para marketing: producir variaciones de video a partir de una imagen de producto, aplicando el remix FeiHouRemix para mantener una estetica coherente de campana.
- Iteracion de estilo en pipelines de diseno: al ser un LoRA, se puede activar y desactivar o combinar con otros adaptadores para comparar acabados sin reentrenar el modelo base.
- Automatizacion via API de RunningHub: desplegar el flujo en la plataforma para generar video bajo demanda desde una aplicacion externa, sin gestionar la infraestructura de GPU.
- Experimentacion en investigacion de difusion de video: usar el adaptador como punto de partida para estudiar el efecto del muestreo en pocos pasos sobre la calidad temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de video (FVD, CLIP score, consistencia temporal) ni comparaciones cuantitativas con otros adaptadores o modelos base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El adaptador pesa 1866 MiB; a ello hay que sumar la memoria del modelo base minimax-h3, que no se documenta en esta ficha.
- GPU recomendadas: no disponibles. Para generacion de video en 768p se suele requerir GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090, RTX 5090), pero no hay confirmacion del autor.
- Cabe en consumer GPU: no confirmado; depende del modelo base y de la cuantizacion aplicada, datos no disponibles.
- Opciones de despliegue: ComfyUI (principal), plataforma RunningHub y API de RunningHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un generador de video.
- Latencia y throughput estimados: no disponibles. El diseno de 8 pasos sugiere una reduccion significativa frente a muestreos de 20-50 pasos, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores LoRA comparables para minimax-h3 ni alternativas equivalentes de generacion de video imagen-a-video con las que contrastar parametros, contexto, rendimiento o licencia. La comparacion con otros modelos de difusion de video (por ejemplo, familias tipo SVD, CogVideoX o Wan) requeriria datos del modelo base minimax-h3 que no se incluyen en esta model card.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base minimax-h3 y un entorno compatible (ComfyUI o RunningHub) para funcionar.
- Licencia no declarada: la model card remite a la licencia del proyecto original o upstream, lo que impide confirmar si el uso comercial esta permitido.
- Ausencia de documentacion tecnica: no se detallan rango del LoRA, modulos objetivo, dataset ni hiperparametros, lo que dificulta reproducir o auditar el ajuste.
- Sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia independiente de calidad.
- Riesgo de artefactos y alucinacion visual: como todo generador de video, puede producir inconsistencias temporales, deformaciones y contenido no fiel al prompt; no hay evaluaciones publicadas que lo cuantifiquen.
- Dependencia de la plataforma: parte de la documentacion y del flujo de uso apunta a RunningHub, lo que puede limitar la portabilidad a otros entornos.
- Idioma de los prompts no declarado: no se especifica que idiomas estan soportados ni su calidad relativa.
- Resolucion fija en la nomenclatura (768p): no se documenta si admite otras resoluciones o relaciones de aspecto.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-minimax-h3-fl2v-turbo-8step-v1.0-768p-feihouremix-v0.6-compat-v001-t8-lora
- Proyecto original en RunningHub: https://www.runninghub.cn/model/public/2093222933937352705
- Pagina del autor en RunningHub: https://www.runninghub.cn/user-center/1819214514410942465
- RunningHub (internacional): https://www.runninghub.ai
- RunningHub (China): https://www.runninghub.cn
- Documentacion de la API (ingles): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
- Detalle de API Seedance 2.5: https://www.runninghub.ai/call-api/api-detail/2133100000000700025
