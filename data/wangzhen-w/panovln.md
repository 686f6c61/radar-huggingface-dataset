# wangzhen-w/PanoVLN

## Resumen

PanoVLN es una política de navegación visión-lenguaje (Vision-and-Language Navigation, VLN) desarrollada por el autor wangzhen-w, que sigue instrucciones en lenguaje natural a partir de observaciones RGB de 360 grados. El modelo combina un backbone de lenguaje Qwen3.5-4B con características geométricas extraídas por PanoVGGT y predice secuencias de 18 acciones, aplicando una ejecución guiada por confianza que decide cuánto avanzar antes de volver a observar y planificar.

El modelo resuelve el problema de la navegación en entornos panorámicos, donde un agente debe interpretar una instrucción textual y desplazarse por un espacio real usando únicamente imágenes equirectangulares. Frente a políticas VLN basadas en vistas limitadas, PanoVLN aprovecha la cobertura completa de 360 grados y añade información geométrica explícita, lo que resulta relevante para robótica móvil, agentes embodied y simulación de interiores.

Con 5.977.992.192 parámetros totales (según los pesos en safetensors) y un repositorio de 12 GB, se distribuye en formato safetensors bajo licencia Matterport Academic Use, lo que restringe su uso a fines académicos. La model card remite al repositorio de GitHub para instrucciones de uso, entrenamiento, evaluación y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-4B + extractor de geometria PanoVGGT) para image-text-to-text |
| Parametros totales | 5.977.992.192 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | matterport-academic-use (Other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PanoVLN es un modelo multimodal de tipo image-text-to-text construido sobre un backbone de lenguaje Qwen3.5-4B al que se incorporan características geométricas de PanoVGGT, un extractor orientado a reconstrucción y geometría a partir de observaciones panorámicas. La salida del modelo es una secuencia de 18 acciones de navegación, y la ejecución se controla mediante un mecanismo de confianza que determina la distancia a recorrer antes de una nueva observación y replanificación.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. La model card únicamente remite al paper y al repositorio de código para los detalles de entrenamiento y evaluación.

## Capacidades

- Seguimiento de instrucciones de navegación en lenguaje natural a partir de observaciones RGB de 360 grados.
- Predicción de secuencias de 18 acciones de movimiento.
- Ejecución guiada por confianza: el modelo decide cuánto desplazarse antes de observar y replanificar.
- Procesamiento de entrada image-text-to-text (imagen panorámica más instrucción textual).
- Integración de características geométricas mediante PanoVGGT.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido más allá de la navegación.
- Capacidades multilingües: no disponible.

## Casos de uso

- Navegación de robots móviles en interiores: el modelo recibe una instrucción como "ve a la cocina y gira a la derecha en el pasillo" junto con la imagen panorámica actual y devuelve una secuencia de acciones, adecuado por su entrenamiento específico en VLN panorámico.
- Agentes embodied en simulación: integración en entornos tipo Habitat o simuladores 3D para evaluar políticas de navegación con observaciones equirectangulares, aprovechando la predicción de 18 acciones por paso.
- Asistencia a personas con discapacidad visual: un sistema podría interpretar instrucciones y planificar trayectorias en espacios interiores usando una cámara 360, aunque requeriría validación adicional de seguridad.
- Reconstrucción y comprensión de interiores: el uso de PanoVGGT permite explotar geometría de la escena para tareas de mapeo asistido durante la navegación.
- Investigación académica en VLN: reproducción de experimentos del paper y comparación de políticas de navegación panorámica, dado que la licencia es académica.
- Planificación de rutas en visitas virtuales: generación de trayectorias guiadas por instrucciones en recorridos turísticos o inmobiliarios con capturas 360.
- Evaluación de modelos de lenguaje multimodal en tareas de grounding espacial: el modelo sirve como referencia para estudiar la fusión de features geométricas con un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.977.992.192 parámetros, en FP16 se requieren aproximadamente 12 GB solo para pesos, más overhead de activaciones y del extractor PanoVGGT; en cuantización de 8 bits rondaría 6-7 GB y en 4 bits unos 3-4 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 o H100 para evaluación a escala; una RTX 4090 (24 GB) podría alojar el modelo en FP16 con margen limitado.
- Cabe en GPU de consumo: sí, potencialmente en RTX 4090 o GPUs con 16 GB o más si se aplica cuantización, aunque no hay soporte documentado de GGUF.
- Opciones de despliegue: transformers como librería principal; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PanoVLN | 5.977.992.192 | no disponible | VLN panoramico (image-text-to-text) | matterport-academic-use | Hugging Face |
| Alternativas VLN comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia matterport-academic-use: restringe el uso a fines académicos, por lo que no está permitido el uso comercial sin autorización expresa.
- No se documentan sesgos conocidos ni evaluación de robustez frente a instrucciones ambiguas.
- Riesgo de alucinación en la interpretación de instrucciones y en la planificación de trayectorias, con posibles colisiones en entornos reales.
- Dependencia de observaciones RGB de 360 grados; el rendimiento con cámaras de campo de visión limitado no está documentado.
- Idiomas soportados no disponibles, lo que impide garantizar un comportamiento correcto fuera del idioma de entrenamiento.
- Longitud de contexto no disponible, lo que limita la planificación de tareas de largo horizonte.
- Sin cuantizaciones oficiales ni soporte documentado de motores de inferencia de alto rendimiento.
- Uso en producción no recomendado sin validación adicional y sin revisión de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/wangzhen-w/PanoVLN
- Paper: https://huggingface.co/papers/2609.34759
- Project page: https://wangzhen-w.github.io/PanoVLN/
- Código: https://github.com/wangzhen-w/PanoVLN
- Licencia: https://matterport.com/legal/matterport-end-user-license-agreement-academic-use-model-data
