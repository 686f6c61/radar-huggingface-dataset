# Rupert-Griffin12/Naidan-CourierFit-Men

## Resumen

Naidan-CourierFit-Men es un LoRA de difusión para generación de imagen texto-a-imagen, desarrollado por el usuario Rupert-Griffin12 dentro de la serie de personajes Naidan. Está entrenado sobre el modelo base Krea 2 y su cometido es representar hombres jóvenes (18-25 años) con fisonomía atlética vestidos con uniformes inspirados en empresas de reparto y mensajería (Meituan, Ele.me, SF Express, Grab, foodpanda, Amazon, UPS, USPS y reparto de pizza).

El modelo se distribuye como un único archivo safetensors de 228,6 MB (el repositorio ocupa 0,2 GB) y se activa mediante el disparador `courierfitman` seguido de una palabra clave de empresa. Es relevante porque cubre un nicho muy concreto —figuras de reparto con vestuario reconocible— dentro del ecosistema ComfyUI, donde los LoRA de personajes y uniformes se usan para composición de escenas y generación de material ilustrativo.

Se trata de una versión experimental temprana: el propio autor advierte de inestabilidad en logotipos, manos, vehículos y fondos complejos, y declara que los uniformes son ilustrativos y no réplicas oficiales de ninguna compañía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión (Krea 2), archivo único de difusión |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un LoRA de difusión) |
| Tipos de cuantizacion | no disponible; el peso se publica en safetensors sin cuantizar |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (campo `other` en la model card) |
| Formato de pesos | safetensors (archivo único, 228,6 MB) |

## Arquitectura y entrenamiento

El artefacto es un Low-Rank Adaptation (LoRA) pensado para el modelo base Krea 2, no un modelo autónomo. No depara atención ni capas propias: se inyecta como parche de bajo rango sobre el checkpoint base, denominado en la model card como `darkbeast_krea2_fp8` en las muestras publicadas. La etiqueta de pipeline es `text-to-image` y la librería `diffusion-single-file`, lo que indica que el autor distribuye una única pieza de pesos para uso en ComfyUI u otros frontends que carguen LoRA en formato difusión.

La model card no publica datos de entrenamiento: no se informa del volumen de imágenes, de la composición del dataset, de la resolución, del número de pasos, del optimizador, ni de si hubo RLHF o DPO (conceptos que, por otra parte, no se aplican al ajuste de un LoRA de difusión). Tampoco se detalla si el entrenamiento fue en precisión completa o fp16 o si se aplicó algún tipo de reclutamiento de captions con plantillas de texto, aunque sí se indica que Krea 2 responde mejor a captions en lenguaje natural que a pilas de etiquetas.

## Capacidades

- Generación de imagen texto-a-imagen de personas con uniforme de reparto, activada mediante el disparador `courierfitman`.
- Modulación de la estética del uniforme mediante nueve palabras clave de empresa: `meituan`, `eleme`, `shunfeng`, `grab`, `foodpanda`, `amazon`, `ups`, `usps`, `pizzaboy`.
- Control del color de uniforme, del equipamiento de reparto (casco, paquete) y del entorno laboral a través de la descripción textual.
- Integración con ComfyUI y, en general, con modelos de difusión que acepten LoRA en formato de archivo único.
- Estilo fotográfico realista orientado a planos de cuerpo entero.
- Prompts en inglés (inglés y chino son los idiomas declarados en la model card).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio: es un modelo estrictamente de generación de imagen.
- El autor permite combinar otros LoRA sobre el mismo checkpoint (las muestras se generaron con `darkbeast_krea2_fp8` más otros LoRA).

## Casos de uso

- **Prototipado de escenas de logística y reparto**: combinando `courierfitman` con una palabra clave y un entorno (urbanización, cochera, calle comercial) se generan ilustraciones de repartidores con fines de maquetación o storyboard.
- **Generación de material de comunicación interna para simulaciones**: el LoRA permite crear figuras de reparto para formación interna de una empresa o para escenarios de seguridad vial, siempre que no se usen logotipos oficiales reales.
- **Composición y parrillas editoriales en ComfyUI**: aprovechando su naturaleza de LoRA de archivo único, encaja en grafos de generación por lotes con otros LoRA de vestuario de la serie Naidan (Workwear, Helmet Focus) para mantener un estilo de personaje coherente.
- **Diseño de conceptos de uniforme**: la variación entre las nueve palabras clave permite comparar visualmente combinaciones de color, tipo de casco y accesorios antes de llevar un diseño a producción real.
- **Generación de imágenes para redes y contenido de nicho**: piezas fotográficas de repartidores jóvenes para publicaciones de estilo rápido, con prompts en lenguaje natural y CFG bajo.
- **Investigación sobre sesgos y representación en LoRA de personas**: la colección permite analizar cómo un LoRA modela estereotipos de uniforme y profesión a partir de prompts simples, así como la deriva entre checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas cuantitativas de calidad de imagen (FID, CLIP-Score, HPS, etc.) ni comparativas numéricas frente a otros LoRA.

## Requisitos de hardware

- El LoRA ocupa 228,6 MB; la VRAM necesaria depende del checkpoint base Krea 2, no del LoRA en sí. No se publica la cifra de VRAM de Krea 2 en esta información, por lo que no está disponible.
- Las muestras publicadas se generaron con `darkbeast_krea2_fp8` (variante en fp8), lo que sugiere que el autor trabaja en un checkpoint cuantizado a fp8 para reducir requisitos de memoria.
- No se indica si cabe en GPU de consumo; por el uso de fp8 y las 22 iteraciones reportadas, es plausible en GPU de gama alta con 24 GB, pero no hay dato confirmado en la ficha.
- Opciones de despliegue: ComfyUI (uso principal declarado), y cualquier frontend que cargue LoRA de difusión en archivo único compatible con Krea 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-CourierFit-Men | LoRA de difusión (uniforme de reparto) | Krea 2 | 228,6 MB de pesos LoRA | mitnc-1.0 | Hugging Face y Civitai |
| Naidan-Young-Male-Workwear-Occupations | LoRA de difusión (uniforme de trabajo) | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| Naidan-American-Armed-Forces-Male | LoRA de difusión (uniforme militar) | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| Naidan-Helmet-Focus | LoRA de difusión (cascos) | no disponible en esta ficha | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- **Versión experimental temprana**: los logotipos de empresa pueden deformarse o ser inexactos, y los elementos de distintos uniformes se mezclan ocasionalmente.
- **Inestabilidad morfológica**: manos, paquetes, vehículos y fondos complejos pueden presentar artefactos.
- **Confusión entre empresas**: el autor recomienda usar una sola palabra clave por prompt para evitar contaminación de colores y marcas.
- **Variación entre checkpoints**: el mismo prompt puede comportarse de forma distinta según el checkpoint de Krea 2 cargado.
- **Riesgo de marca y derechos de terceros**: los uniformes son ilustrativos; la licencia no concede derechos de marca ni autoriza suplantar a empresas o personal. El propio autor se compromete a retirar materiales a petición de los titulares.
- **Riesgo de alucinación visual**: aunque no es texto generado, el LoRA puede inventar logotipos y colores plausibles que no corresponden a empresas reales, lo que desaconseja su uso en contextos donde se exija precisión documental.
- **Licencia**: `mitnc-1.0` (no MIT convencional), con términos adicionales en el archivo LICENSE del repositorio; conviene revisarla antes de uso comercial. La model card indica además que no se garantiza conformidad con uniformes reales.
- **Cobertura de idiomas**: solo chino e inglés; los prompts en español no están contemplados en la documentación.
- **Sesgos**: el modelo está sesgado a hombres jóvenes atléticos de 18-25 años; no hay variedad de edades ni corporales publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-CourierFit-Men
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-CourierFit-Men/resolve/main/CourierFit_Men_Young_Athletic_Couriers_Delivery_Uniforms_Collection_Krea_2_epoch_1--v3209012.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-CourierFit-Men/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-CourierFit-Men/blob/main/SHA256SUMS.txt
- Portafolio Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de personas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/people
- Serie de uniformes: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/people/people-uniform
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2842545
- Ficha en Civitai: https://civitai.com/models/2842545?modelVersionId=3209012
- Ejemplo publicado: https://civitai.com/images/139764510
- Modelo relacionado (Workwear): https://huggingface.co/Rupert-Griffin12/Naidan-Young-Male-Workwear-Occupations
- Modelo relacionado (Armed Forces): https://huggingface.co/Rupert-Griffin12/Naidan-American-Armed-Forces-Male
- Modelo relacionado (Helmet Focus): https://huggingface.co/Rupert-Griffin12/Naidan-Helmet-Focus
