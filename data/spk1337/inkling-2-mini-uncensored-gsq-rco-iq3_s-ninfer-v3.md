# SPK1337/Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3 es un artefacto cuantizado del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, empaquetado por el usuario SPK1337 para inferencia local en una única GPU NVIDIA RTX 4090 bajo Windows. No se trata de un modelo nuevo entrenado desde cero, sino de una combinación de pesos cuantizados en formato GSQ-RCO IQ3_S de precisión mixta (procedentes de ISTA-DASLab), un adaptador Rank-1 fijo de AtomicChat y dos drafters de decodificación especulativa alternativos (DFlash2 y DSpark), todo ello en un contenedor propietario `.ninfer` de 12,08 GiB.

El modelo base Inkling 2 Mini es multimodal (entrada de texto e imagen, salida de texto) y está orientado a tareas de código, contexto largo y tool calling. Este artefacto concreto mantiene las matrices cuantizadas originales sin recuantizar ni reentrenar, y aplica los factores Rank-1 en tiempo de ejecución sobre embeddings de tokens, proyecciones de salida de atención y proyecciones down de los expertos en cada visita de capa física. La variante se etiqueta como "uncensored" y experimental, y su soporte nativo de Rank-1 en el runtime NInfer sigue siendo experimental según el autor.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un artefacto de inferencia local altamente optimizado para hardware de consumo (RTX 4090, 24 GB), con métricas medidas por el propio autor (302,2 tok/s de decodificación con DFlash2 K7, 97,56% en un protocolo HumanEval adaptado a chat, y recuperación en 250.006 tokens de contexto). Es importante subrayar que estas cifras proceden de una metodología local no canónica y de una única ejecución por configuración, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen) con mezcla de expertos (MoE); detalles exactos del modelo base no disponibles |
| Parametros totales | No disponible (el artefacto pesa 12,08 GiB cuantizado en IQ3_S) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 tokens configurados; 250.006 tokens de prompt reales probados |
| Tipos de cuantizacion | GSQ-RCO IQ3_S de precisión mixta; caché KV RK8V4 en benchmarks |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer v3, tipo de modelo protegido `inkling2_rank1_v1`); no es GGUF, Transformers ni llama.cpp |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Adaptador | AtomicChat Rank-1, escala fija 1, factores FP32 |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Decodificación especulativa | DFlash2 K7 o DSpark K3 (alternativos, no simultáneos) |
| API | Chat completions compatible con OpenAI y llamadas a herramientas estructuradas |
| Hardware probado | NVIDIA GeForce RTX 4090 24 GB, Windows, CUDA 13.4 / SM89 |
| Tamaño del artefacto | 12.966.136.064 bytes (12,08 GiB); no es la VRAM total del runtime |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer multimodal con mezcla de expertos (MoE) según los indicios del artefacto (referencias a "expert down projections" y "device-resident experts"). No se dispone de información sobre el número total de parámetros, el número de parámetros activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación arquitectónica del modelo base más allá de su naturaleza multimodal y su ventana de contexto de hasta 262.144 tokens.

Lo que sí está documentado es el proceso de empaquetado: los pesos de texto se cuantizan a GSQ-RCO IQ3_S de precisión mixta (trabajo de ISTA-DASLab), se les superpone un adaptador Rank-1 fijo de AtomicChat con factores FP32 y escala 1, y se añade soporte de visión. El adaptador se aplica en tiempo de ejecución a embeddings de tokens, proyecciones de salida de atención y proyecciones down de expertos en cada visita de capa física, y forma parte de la identidad del artefacto, no es un conmutador por petición. No se realizó recuantización ni entrenamiento adicional sobre las matrices cuantizadas originales. La decodificación especulativa se implementa mediante dos drafters alternativos, DFlash2 con K7 y DSpark con K3, que aceleran la generación sin modificar la salida (el autor reporta coincidencia byte a byte en la prompt de prueba).

## Capacidades

- Generación de texto y razonamiento general en formato conversacional multimodal.
- Comprensión de imágenes como entrada (pipeline image-text-to-text), con salida exclusivamente textual.
- Generación de código: el autor reporta 160/164 tareas resueltas en un protocolo HumanEval adaptado a chat.
- Soporte de tool calling y function calling estructurado a través de una API local compatible con OpenAI.
- Razonamiento multi-paso y uso en agentes, implícito en el soporte de tool calling y contexto largo.
- Contexto largo: hasta 262.144 tokens configurados, con recuperación probada en 250.006 tokens.
- Modo "uncensored": el autor elimina o relaja restricciones de contenido, lo que afecta al comportamiento en dominios sensibles.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa opcional (DFlash2 K7 o DSpark K3) para acelerar la inferencia.
- No se documenta modo de razonamiento explícito (thinking mode) ni soporte de audio.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en un IDE o pipeline de CI/CD en una estación de trabajo con RTX 4090, generando parches y funciones con una tasa de acierto reportada del 97,56% en HumanEval adaptado a chat, sin depender de la nube.
- Análisis de documentos largos con imágenes: gracias a sus 262.144 tokens de contexto y a la entrada multimodal, puede procesar manuales técnicos, informes con figuras o capturas y responder preguntas sobre ellos en una sola pasada.
- Agentes autónomos con tool calling: la API compatible con OpenAI y las llamadas a herramientas estructuradas permiten construir agentes que consulten APIs, ejecuten comandos o recuperen datos en flujos multi-paso.
- Prototipado de investigación sin restricciones de contenido: la variante "uncensored" resulta útil para estudiar comportamientos del modelo en dominios donde las versiones alineadas rechazan peticiones, siempre con las cautelas legales y éticas correspondientes.
- Inferencia de bajas latencia en escritorio: con 302,2 tok/s medidos en decodificación y 12,08 GiB de artefacto, encaja en flujos interactivos de chat o autocompletado en una sola GPU de consumo.
- Evaluación de cuantización y decodificación especulativa: sirve como banco de pruebas para comparar GSQ-RCO IQ3_S frente a otras precisiones, y DFlash2 frente a DSpark, en hardware SM89.
- Despliegue aislado en Windows: al no requerir Linux ni clústeres, es adecuado para entornos corporativos con estaciones Windows y requisitos de confidencialidad que impiden enviar datos a la nube.

## Benchmarks y rendimiento

Datos medidos por el autor en RTX 4090, Windows, CUDA 13.4, una ejecución por configuración:

| Prueba | Configuración | Resultado |
|---|---|---|
| Throughput de decodificación | Sin drafter | 108,3 tok/s |
| Throughput de decodificación | DSpark K3 | 240,7 tok/s (2,22x) |
| Throughput de decodificación | DFlash2 K7 | 302,2 tok/s (2,79x) |
| HumanEval pass@1 (protocolo chat local) | GSQ-RCO original | 160/164 (97,56%) |
| HumanEval pass@1 (protocolo chat local) | GSQ-RCO + Rank-1 | 160/164 (97,56%) |
| Decodificación media por petición (HumanEval) | GSQ-RCO original | 303,61 tok/s |
| Decodificación media por petición (HumanEval) | GSQ-RCO + Rank-1 | 288,30 tok/s (-5,04%) |
| Completado normal (HumanEval) | Ambos | 164/164 |
| Recuperación en contexto largo | 3 claves plantadas | 250.006 tokens de prompt probados |
| Ruta de activación (cribado separado) | BF16 adapter | 75,4 tok/s |
| Ruta de activación (cribado separado) | Q8 sin graphs | 86,3 tok/s |
| Ruta de activación (cribado separado) | Q8 con graphs | 116,6 tok/s |
| Ruta de activación (cribado separado) | Modelo original con graphs | 144,1 tok/s |

Advertencias metodológicas del propio autor: el HumanEval es un protocolo adaptado a chat, no la métrica canónica de formato de completado; los resultados de throughput son específicos de la carga de trabajo y no garantizan rendimiento sostenido; las cifras de recuperación en contexto largo provienen de una prompt sintética con tres claves plantadas. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 12,08 GiB; la VRAM total del runtime es superior y no está cuantificada en la información disponible. Una RTX 4090 de 24 GB se confirma como suficiente.
- GPU recomendadas: NVIDIA RTX 4090 24 GB (hardware probado). No se documenta compatibilidad con A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 4090. No se confirma en GPU con menos de 24 GB.
- Restricción de despliegue: solo expertos residentes en una única GPU; no se soporta reparto multi-GPU.
- Opciones de despliegue: exclusivamente el runtime NInfer RTX 4090 v0.1.8 o posterior (Windows, CUDA 13.4, SM89). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 302,2 tok/s de decodificación con DFlash2 K7 en la prueba del autor; 108,3 tok/s sin drafter. Cifras específicas de una única prompt de código de 30 tokens y 512 tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3 | No disponible (12,08 GiB en IQ3_S) | 262.144 tokens | 302,2 tok/s (DFlash2 K7); 97,56% HumanEval chat local | Apache 2.0 | Solo runtime NInfer, RTX 4090, Windows |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otras variantes cuantizadas de Inkling 2 Mini | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada, por lo que la comparativa con alternativas externas se considera no disponible.

## Limitaciones y advertencias

- Artefacto experimental: el propio autor califica el soporte nativo de Rank-1 como experimental y el modelo como "EXPERIMENTAL".
- Compatibilidad muy restringida: solo funciona con el runtime NInfer RTX 4090 v0.1.8 o posterior en Windows, CUDA 13.4 y SM89; no es portable a otros motores de inferencia.
- Sin soporte multi-GPU: solo expertos residentes en una única GPU, lo que limita el escalado.
- Métricas no canónicas: el 97,56% de HumanEval procede de un protocolo adaptado a chat, no del formato de completado estándar, y no es directamente comparable con puntuaciones publicadas de otros modelos.
- Benchmarks de una sola ejecución: los datos de throughput y calidad provienen de una ejecución por configuración, sin intervalos de confianza ni repeticiones.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos generativos y no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no documentados. La variante "uncensored" puede ampliar la exposición a contenido sesgado, ofensivo o inseguro.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base, el adaptador de AtomicChat y los pesos cuantizados de ISTA-DASLab pueden tener condiciones adicionales no detalladas; conviene verificar cada componente antes de producción.
- Caveat de producción: la naturaleza "uncensored" y experimental, junto con la dependencia de un runtime propietario y de un único mantenedor, desaconseja su uso en entornos regulados sin auditoría previa.
- Sin datos de MMLU, GSM8K ni evaluaciones de seguridad publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio NInfer RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Release del runtime v0.1.8: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.8
- Portal del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Catálogo de modelos: https://spk-c.github.io/ninfer-all-rtx4090/models.html
- Benchmarks: https://spk-c.github.io/ninfer-all-rtx4090/benchmarks.html
- Guía de instalación en Windows: https://spk-c.github.io/ninfer-all-rtx4090/windows.html#inkling2-start
- Descarga directa del artefacto: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3/resolve/main/Inkling-2-Mini-GSQ-RCO-IQ3S-Rank1-v1-EXPERIMENTAL.ninfer
