# yunlishangu/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es una redistribucion en formato GGUF de un modelo de lenguaje de 9.197.093.888 parametros derivado de la familia Qwen 3.5 y etiquetado por sus autores como una destilacion de DeepSeek V4 Pro. El modelo original (xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic) ha sido modificado mediante tecnicas de "abliteration" o "decensoring" para eliminar las capas de rechazo del modelo base, de ahi los sufijos "UNCENSORED", "heretic" y "abliterated" en la nomenclatura.

La version que nos ocupa ha sido cuantizada por mradermacher y redistribuida por el usuario yunlishangu en el Hub de Hugging Face. El repositorio incluye 14 variantes de cuantizacion GGUF que van desde Q2_K (4,0 GB) hasta f16 (18,5 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que sugieren capacidad multimodal, orientados a despliegue local con llama.cpp y herramientas compatibles.

Es relevante ahora por dos motivos: primero, por su enfoque en razonamiento, matematicas, STEM y tool calling, capacidades que el autor declara explicitamente en los tags; segundo, porque las variantes sin censura atraen a desarrolladores que necesitan modelos sin rechazos sistematicos para investigacion, red teaming o aplicaciones donde las politicas restrictivas de marcas comerciales bloquean respuestas legitimas. La licencia declarada es Apache 2.0 y cubre seis idiomas (en, zh, ko, ja, es, ru).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen 3.5 (detalles especificos no disponibles) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La model card es muy escueta en cuanto a detalles tecnicos. Los tags indican que el modelo sigue un pipeline de entrenamiento que incluye SFT (supervised fine-tuning), RL (reinforcement learning) con GSPO, distilacion desde DeepSeek (probablemente DeepSeek V4 Pro como profesor), y el uso de MTP (multi-token prediction) como innovacion de entrenamiento o inferencia. Tambien aparece el tag "unsloth", lo que sugiere que el fine-tuning se realizo con herramientas de Unsloth.

El modelo base sobre el que se ha construido es Qwen 3.5 en configuracion de 9B, al que se han aplicado tecnicas de abliteration para reducir la probabilidad de rechazo ante peticiones sensibles. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO mas alla de los tags mencionados. La presencia de ficheros mmproj indica que el modelo conserva o ha incorporado un proyectador multimodal, aunque la model card no lo documenta.

## Capacidades

- Generacion de texto conversacional en seis idiomas (ingles, chino, coreano, japones, espanol y ruso).
- Razonamiento explicito mediante etiquetas think, tal como indica el tag "reasoning".
- Razonamiento matematico y resolucion de problemas STEM (tags math y stem).
- Tool calling y function calling, con soporte para integracion en agentes.
- Capacidad multimodal potencial, inferida de los ficheros mmproj incluidos (no confirmada en la model card).
- Inferencia de tipo multi-token prediction (tag mtp), aunque no se detalla si es un modo activable.
- Modo "decensored" o "abliterated": el modelo ha reducido sus filtros de rechazo, lo que permite respuestas sin las negativas habituales de los modelos alineados por defecto.
- Compatible con text-generation-inference y con la libreria transformers, segun los tags.

## Casos de uso

- Investigacion academica en alineacion y seguridad: el modelo sirve como objeto de estudio para medir como la abliteration afecta al comportamiento, util para papers sobre jailbreaks y robustez de filtros.
- Red teaming de sistemas de moderacion: permite generar prompts adversarios y respuestas extremas controladas para probar clasificadores de contenido en entornos aislados.
- Generacion de codigo asistida en entornos locales: la combinacion de tool calling y 9B de parametros lo hace viable en portatiles con 8-16 GB de VRAM, util para autocompletado y refactorizacion sin depender de la nube.
- Automatizacion de tareas STEM en el aula o laboratorio: el modelo puede resolver ejercicios de matematicas, quimica o fisica con razonamiento explicito, usando las etiquetas think para auditar el proceso.
- Agentes conversacionales multilingues en mercados asiaticos y europeos: el soporte de en, zh, ko, ja, es y ru permite asistentes de atencion al cliente en varias regiones con una sola instancia.
- Prototipado rapido de aplicaciones conversacionales en local: gracias a la amplia gama de cuantizaciones GGUF (desde Q2_K hasta Q8_0), se puede desplegar en una amplia variedad de hardware sin GPU dedicada.
- Analisis de contenido sensible en investigacion social: al no rechazar sistematicamente temas como violencia o sexualidad, resulta adecuado para transcribir y clasificar corpus que otros modelos se niegan a procesar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni otras metricas, ni comparativas con el modelo base Qwen 3.5 sin abliterar. Cualquier afirmacion sobre su rendimiento numerico requiere evaluacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con Q2_K, 5-6 GB con Q4_K_S/Q4_K_M (recomendadas), 7-8 GB con Q6_K, 10 GB con Q8_0 y 18-19 GB con f16.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 para cuantizaciones altas; A100/H100 solo si se necesita f16 o despliegue multi-instancia.
- Cabe en GPU consumer: si, practicamente cualquier GPU con al menos 6 GB de VRAM puede ejecutar Q4_K_S o Q4_K_M. Tambien funciona en CPU con llama.cpp para cuantizaciones Q2_K a Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en safetensors), transformers con cuantizacion integrada. Para GGUF, las opciones naturales son llama.cpp, Ollama y servidores compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran enormemente de la cuantizacion, el hardware y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF (este) | 9,2B | no disponible | no disponible | Apache 2.0 | GGUF y base en HF |
| Qwen 3.5 9B (modelo base sin modificar) | 9,2B aprox. | no disponible | no disponible | Apache 2.0 (segun Qwen) | safetensors y GGUF en HF |
| Llama 3.1 8B Instruct | 8B | 128k | publicados por Meta | Llama 3.1 Community | safetensors y GGUF |
| Mistral 7B Instruct v0.3 | 7,2B | 32k | publicados por Mistral | Apache 2.0 | safetensors y GGUF |

Nota: los datos de Qwen 3.5 9B concreto y su rendimiento comparado con la version abliterada no aparecen en la informacion disponible, por lo que no se pueden dar cifras. La comparativa con Llama y Mistral se ofrece solo como referencia de categoria; no implica que el modelo evaluado iguale sus benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles formalmente; el proceso de abliteration puede introducir sesgos adicionales o eliminar la calibracion etica del modelo base de forma desigual entre temas.
- Riesgo de alucinacion: alto, como en cualquier modelo de 9B, agravado por la ausencia de datos sobre evaluaciones de fidelidad.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible, por lo que no debe asumirse mas alla de lo que admita el modelo base Qwen 3.5.
- La licencia Apache 2.0 cubre el modelo heredado, pero el modelo base original puede tener terminos adicionales de Qwen; conviene verificar la cadena de licencias antes de uso comercial.
- Restricciones eticas y legales: al tratarse de una variante "uncensored/abliterated", los autores han retirado las salvaguardas de contenido. Su uso en produccion expone a riesgos de generacion de contenido danino, legalmente sensible o inapropiado, y puede incumplir politicas de proveedores de nube (AWS, Azure, GCP).
- Modelo de autor desconocido y sin descargas ni "likes": el repo tiene 0 descargas y 0 likes en el momento del analisis, lo que reduce la confianza en su reproducibilidad y calidad.
- Tamano del repo: 85,1 GB en el Hub, lo que implica tiempos de descarga considerables si se quieren todas las cuantizaciones; conviene descargar solo una.
- No hay informacion sobre el proceso de abliteration (que capas se han modificado, con que datos), lo que impide evaluar su impacto real.
- La etiqueta "DeepSeek-V4-Pro" en el nombre del modelo no debe confundirse con el modelo oficial de DeepSeek; se trata de una destilacion de 9B y no de los pesos reales de DeepSeek V4.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yunlishangu/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base original: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Repositorio de cuantizaciones weighted/imatrix por mradermacher: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora: https://www.nethype.de/
