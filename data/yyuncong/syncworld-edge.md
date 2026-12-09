# yyuncong/SyncWorld-Edge

## Resumen

SyncWorld-Edge es un modelo del mundo (world model) condicionado por acciones, desarrollado por el grupo UMass-Embodied-AGI en colaboración con investigadores del MIT CSAIL. Su propósito es actuar como simulador zero-shot de entornos robóticos no vistos, sin necesidad de entrenamiento adicional: a partir de un episodio de calibración visual (pares de fotogramas y acciones que exponen los grados de libertad controlables), el modelo aprende en contexto el mapeo acción-visual específico de cada montaje y predice la evolución del entorno.

El modelo se distribuye como un checkpoint de 3.369.657.024 parámetros (aproximadamente 3,37 mil millones) en formato safetensors, con un tamaño de repositorio de 6,7 GB, lo que sugiere pesos en precisión reducida. Está etiquetado con la arquitectura `cosmos3_omni` y la tarea `image-to-video`, lo que lo sitúa en la familia de modelos generativos de vídeo derivados de Cosmos de NVIDIA, adaptados aquí a dinámica directa (forward dynamics) para robótica.

Su relevancia actual radica en la promesa de generalización a entornos nuevos sin reentrenamiento, un cuello de botella clásico en la simulación para aprendizaje por refuerzo y planificación robótica. La licencia es OpenMDW-1.1 (NVIDIA Cosmos), lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `cosmos3_omni` (modelo generativo de vídeo condicionado por acciones; detalles internos no disponibles) |
| Parámetros totales | 3.369.657.024 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de vídeo/imagen, no lingüístico) |
| Licencia | OpenMDW-1.1 (`license: other`, enlace a NVIDIA/Cosmos) |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `cosmos3_omni`, que apunta a un transformer generativo de vídeo de la familia Cosmos de NVIDIA, adaptado para dinámica directa condicionada por acciones. El modelo requiere `custom_code`, es decir, código propio del repositorio para cargar y ejecutar los pesos, y se distribuye con la pipeline `image-to-video`: recibe una imagen (o fotograma inicial) y una secuencia de acciones, y genera los fotogramas siguientes.

El mecanismo central descrito en la model card es la calibración visual en contexto: un episodio de calibración con pares de fotogramas y acciones especifica el mapeo acción-visual propio de cada entorno, y el modelo interpreta las acciones a través de la evidencia visual. Cuando no hay calibración explícita, recurre al historial de interacción. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Simulación zero-shot de entornos robóticos no vistos mediante calibración visual en contexto.
- Modelado de dinámica directa: predicción del siguiente estado visual a partir de acciones.
- Generación de vídeo condicionada por imagen y acciones (image-to-video).
- Adaptación en contexto del mapeo acción-visual específico de cada montaje.
- Uso del historial de interacción como respaldo cuando falta calibración explícita.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad lingüística; el uso previsto es como componente de simulación.
- Capacidades multilingües: no aplicable (modelo visual).
- Capacidades especiales: calibración visual, simulación de forward dynamics.

## Casos de uso

- Simulación para planificación robótica: dado un fotograma inicial y una secuencia de acciones candidatas, el modelo predice el resultado visual de cada una, permitiendo evaluar planes antes de ejecutarlos en el robot real.
- Aprendizaje por refuerzo en simulación: el modelo puede actuar como entorno sustituto para generar transiciones y reducir la necesidad de interacción física costosa.
- Evaluación de políticas en entornos nuevos: con un episodio de calibración del montaje objetivo, se puede probar una política entrenada en otro entorno sin reentrenar el simulador.
- Validación de controladores antes del despliegue: predicción de la evolución visual ante comandos de un controlador para detectar comportamientos inseguros.
- Generación de datos sintéticos de vídeo robótico: producción de trayectorias visuales condicionadas por acciones para aumentar datasets de entrenamiento.
- Investigación en world models: banco de pruebas para estudiar generalización zero-shot y calibración en contexto, con conjuntos de evaluación publicados en `yyuncong/SyncWorld-Evaluation`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,37 mil millones de parámetros en safetensors y un repositorio de 6,7 GB, los pesos ocupan aproximadamente 6,7 GB; en fp16 se necesita del orden de 7 GB solo para pesos, más memoria para activaciones y el pipeline de vídeo.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar GPUs con al menos 16-24 GB de VRAM para inferencia en fp16, pero no se confirma.
- ¿Cabe en GPU de consumo? Probablemente en modelos con 16 GB o más (por ejemplo, RTX 4080/4090), aunque no está confirmado y depende de la resolución y longitud del vídeo generado.
- Opciones de despliegue: requiere `custom_code` del repositorio de GitHub; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia OpenMDW-1.1 remite a los términos de NVIDIA Cosmos; es necesario revisar las restricciones de uso comercial antes de desplegar el modelo en producción.
- El modelo requiere `custom_code`, lo que implica dependencia del repositorio oficial para cargar y ejecutar los pesos.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo generativo de vídeo, las predicciones pueden divergir del entorno real, especialmente fuera del régimen de calibración.
- La calidad de la simulación depende críticamente del episodio de calibración; sin él, el modelo recurre al historial y la fidelidad puede degradarse.
- No hay información sobre longitud de contexto, resolución soportada ni límites de longitud de vídeo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.
- No se especifican idiomas ni capacidades lingüísticas; no debe emplearse como modelo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyuncong/SyncWorld-Edge
- Paper (arXiv): https://arxiv.org/abs/2609.09155
- Página del proyecto: https://umass-embodied-agi.github.io/SyncWorld/
- Repositorio de código: https://github.com/UMass-Embodied-AGI/SyncWorld
- Conjunto de evaluación: https://huggingface.co/datasets/yyuncong/SyncWorld-Evaluation
- Licencia OpenMDW-1.1 (NVIDIA Cosmos): https://github.com/NVIDIA/Cosmos/blob/main/LICENSE
