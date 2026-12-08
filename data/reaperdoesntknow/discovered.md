# reaperdoesntknow/Discovered

## Resumen

Discovered es un modelo de lenguaje publicado en Hugging Face por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se distribuye como un checkpoint de tipo transformers con pesos en safetensors y un total de 54.657.008 parámetros (aproximadamente 54,7 millones), lo que lo sitúa en la categoría de modelos pequeños. El repositorio ocupa 0,7 GB, coherente con un modelo de ese tamaño en precisión de 16 bits.

La model card es prácticamente una plantilla autogenerada por Hugging Face: la mayoría de los campos (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluación) figuran como "More Information Needed". Los únicos metadatos sustantivos son las etiquetas del Hub, que indican un entrenamiento mediante SFT con la librería TRL y la pertenencia a un marco teórico propio denominado Discrepancy Calculus (DISC), descrito en la propia model card con conceptos como operador de discrepancia, jump sets y ghost imprinting.

Por tanto, se trata de un artefacto de investigación con documentación mínima y sin pipeline declarado. Su relevancia práctica es limitada para producción: no hay benchmarks, no hay licencia declarada y no se especifican idiomas ni datos de entrenamiento. Resulta útil únicamente como objeto de estudio del marco DISC o como base para experimentación, no como modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de tipo transformers; no se detalla la familia) |
| Parametros totales | 54.657.008 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,7 GB |
| Etiquetas del Hub | transformers, safetensors, moa_metric, trl, sft, convergentintel, endpoints_compatible |
| Descargas / likes | 342 / 0 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La model card no especifica si se trata de un transformer decoder-only, un modelo MoE, una arquitectura híbrida o un SSM. El recuento de parámetros (54,7 M) es compatible con un transformer pequeño, pero no hay confirmación documental. Tampoco se indica la longitud de contexto nativa ni la tokenización empleada.

Las etiquetas del Hub apuntan a un entrenamiento mediante supervisión fina (SFT) con TRL, lo que sugiere un ajuste sobre una base previa no identificada. La model card menciona el marco Discrepancy Calculus (DISC) de Convergent Intelligence LLC, que describe un enfoque de teoría de la medida para modelar la brecha entre la salida esperada y la observada, con conceptos como el operador de discrepancia, los jump sets y el ghost imprinting. No se aportan datos sobre volumen de tokens, composición del dataset, uso de RLHF/DPO ni hiperparámetros de entrenamiento.

## Capacidades

- Generación de texto: capacidad esperable por el tipo de checkpoint, aunque no documentada ni verificada.
- Razonamiento, código y matemáticas: no disponible; no hay evaluación ni descripción que lo respalde.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Etiqueta endpoints_compatible: sugiere compatibilidad con la infraestructura de endpoints de Hugging Face, sin más detalle.

## Casos de uso

- Estudio del marco Discrepancy Calculus: el modelo puede emplearse como caso práctico para analizar los conceptos de operador de discrepancia y jump sets descritos en la documentación del autor, en un entorno de investigación controlado.
- Experimentación académica con SFT y TRL: al estar entrenado con TRL, sirve como ejemplo reproducible de un pipeline de ajuste supervisado para quienes estudian flujos de trabajo de la librería.
- Pruebas de integración con transformers: su tamaño reducido (0,7 GB) permite cargarlo en entornos de desarrollo para validar pipelines de carga, tokenización e inferencia sin requerir hardware especializado.
- Reproducción de experimentos del portafolio Convergent Intelligence: útil para quien quiera contrastar los resultados de la cadena de publicaciones citadas (Structure Over Scale, DualMind, entre otras).
- Docencia sobre limitaciones de model cards: sirve como ejemplo de documentación insuficiente para enseñar qué metadatos mínimos debe incluir una ficha de modelo antes de su uso.
- Evaluación comparativa de modelos pequeños: puede incluirse en un banco de pruebas de modelos de ~50 M de parámetros para medir comportamiento en tareas básicas, siempre que se documenten los resultados obtenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 54,7 M de parámetros, en fp16 ocupa aproximadamente 0,11 GB de pesos; en fp32, unos 0,22 GB. El repositorio completo son 0,7 GB, lo que sugiere posibles checkpoints adicionales o metadatos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también es viable la inferencia en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers de forma nativa; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión previa. vLLM y TGI son compatibles en teoría con checkpoints transformers, pero sin datos de arquitectura no se puede confirmar.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Discovered (reaperdoesntknow) | 54,7 M | no disponible | no disponible | Hugging Face | Documentación mínima, sin benchmarks |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face | Referencia clásica de modelos pequeños |
| DistilGPT-2 (Hugging Face) | 82 M | 1024 tokens | Apache 2.0 | Hugging Face | Destilado de GPT-2, ampliamente usado |
| TinyLlama 1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face | Escala superior, pero comparable en el segmento de modelos pequeños |

La comparación es aproximada: no hay datos de rendimiento de Discovered que permitan una confrontación cuantitativa, y su licencia no declarada impide evaluar su idoneidad comercial frente a alternativas con licencias permisivas.

## Limitaciones y advertencias

- Documentación insuficiente: la model card es una plantilla sin rellenar; no hay información sobre arquitectura, datos, evaluación ni uso previsto.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; en producción esto es un bloqueante.
- Idiomas no declarados: se desconoce si el modelo está entrenado en castellano o en otros idiomas, lo que impide evaluar su calidad lingüística.
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas, no hay evidencia de fiabilidad factual.
- Sesgos: no documentados; sin información sobre el dataset de entrenamiento no se pueden identificar sesgos conocidos.
- Contexto desconocido: se desconoce la ventana de contexto, lo que impide planificar casos de uso con entradas largas.
- Sin pipeline declarado: el Hub no asigna tarea, lo que puede dificultar la carga automática en algunas herramientas.
- Marco teórico no validado de forma independiente: los conceptos DISC y las publicaciones citadas provienen del propio autor, sin revisión externa conocida.
- Fecha de creación futura en los metadatos (2026): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento del marco DISC: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Publicación Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Publicación Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Me (enlace truncado en la model card)
- Calculadora de impacto ambiental citada: https://mlco2.github.io/impact#compute
- Paper de referencia sobre emisiones: https://arxiv.org/abs/1910.09700
