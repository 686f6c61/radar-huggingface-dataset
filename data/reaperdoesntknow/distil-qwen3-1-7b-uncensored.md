# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen

DiStil-Qwen3-1.7B-uncensored es un modelo de lenguaje de 2.031.739.904 parámetros (etiquetado como 1.7B efectivos) desarrollado por Convergent Intelligence LLC (Research Division) bajo el usuario de Hugging Face reaperdoesntknow. Se trata de un ajuste supervisado (SFT) sobre Qwen3-1.7B orientado a eliminar los comportamientos de rechazo impuestos por el alineamiento, manteniendo las capacidades de razonamiento y generación del modelo base. El autor lo describe como una intervención pura sobre la superficie de respuesta, sin modificaciones arquitectónicas.

El modelo se presenta como la base de una cadena de destilación que continúa en Disctil-Qwen3-1.7B, un refinamiento informado por el marco matemático que el autor denomina Discrepancy Calculus (DISC). La arquitectura es la de Qwen3ForCausalLM, con 28 capas, tamaño oculto de 2048, atención con GQA (16 cabezas de consulta y 8 de clave/valor), dimensión intermedia de 6144, vocabulario de 151.936 tokens y una longitud de contexto de 40.960 tokens.

Su relevancia radica en dos factores: por un lado, ofrece una ventana de contexto muy amplia (40.960 tokens) para un modelo de ~2B parámetros, lo que lo hace apto para despliegue en hardware modesto; por otro, su enfoque "uncensored" lo sitúa en un nicho concreto de investigación y uso técnico donde los filtros de seguridad interfieren con consultas legítimas. La licencia no está declarada en la información disponible, lo que constituye una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos según el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en esta ficha (existe una variante GGUF del modelo paralelo DistilQwen3-1.7B-uncensored) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano oculto | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension intermedia | 6144 |
| Vocabulario | 151.936 tokens |
| Tamano del repositorio | 8,1 GB |
| Modelo base | reaperdoesntknow/TopologicalQwen |
| Descargas / likes | 598 / 2 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura estándar de Qwen3 para modelos causales de lenguaje: un transformer decoder-only con 28 capas, tamaño oculto de 2048, atención con Grouped Query Attention (16 cabezas de consulta y 8 de clave/valor) y una dimensión intermedia de 6144 en las capas feed-forward. El vocabulario de 151.936 tokens y la ventana de contexto de 40.960 tokens coinciden con los del Qwen3-1.7B original, lo que confirma que no hubo cambios estructurales.

El entrenamiento consistió en un ajuste supervisado (SFT) con TRL sobre datos de instrucción "uncensored", según la model card. El objetivo declarado es desplazar la distribución de respuestas del modelo fuera de los patrones de rechazo sin alterar la arquitectura ni el tokenizador. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. La model card menciona que el modelo forma parte de una cadena de destilación construida sobre Discrepancy Calculus (DISC), un marco de teoría de la medida que descompone la distribución del profesor en componentes suaves (AC), de salto y de Cantor mediante la Mesh Fundamental Identity; sin embargo, no se detalla cómo se aplicó dicho marco al entrenamiento de esta variante concreta.

## Capacidades

- Generación de texto y razonamiento en el rango propio de un modelo de ~2B parámetros.
- Generación de código y resolución de problemas matemáticos (capacidades heredadas del Qwen3 base, aunque no se documentan resultados específicos).
- Conversaciones multi-turno con contexto de hasta 40.960 tokens.
- Capacidad de seguir instrucciones mediante plantilla de chat (apply_chat_template).
- Comportamiento "uncensored": ausencia deliberada de patrones de rechazo ante consultas técnicas, analíticas o de investigación.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; el Qwen3 base es multilingüe, pero no se confirma el mantenimiento tras el SFT.
- Modo thinking: no documentado en la información disponible.
- Visión o audio: no soportados (modelo de texto).

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo el SFT con datos sin censura afecta a la distribución de respuestas y a la preservación de capacidades, comparándolo con el Qwen3-1.7B original en experimentos controlados.
- Análisis técnico y de seguridad ofensiva/defensiva: en entornos de investigación autorizados, el modelo responde a consultas sobre vulnerabilidades, análisis de malware o ingeniería inversa sin los rechazos que interfieren en modelos alineados.
- Procesamiento de documentos largos: con 40.960 tokens de contexto, puede resumir, extraer información o responder preguntas sobre contratos, informes técnicos o código fuente extenso en una sola pasada.
- Generación de código en pipelines locales: al ser un modelo de ~2B parámetros, puede ejecutarse en GPU de consumo y usarse para autocompletado, generación de tests o refactorización en entornos de desarrollo con requisitos de privacidad.
- Asistente de análisis de datos y matemáticas: para tareas de razonamiento cuantitativo en las que se necesita una ventana de contexto amplia y ejecución local sin dependencia de API externas.
- Evaluación comparativa de cadenas de destilación: sirve como punto de partida para comparar con Disctil-Qwen3-1.7B y TopologicalQwen, midiendo el impacto del refinamiento DISC sobre el rendimiento.
- Despliegue en edge computing: su tamaño permite inferencia en dispositivos con 4-8 GB de VRAM (en cuantizaciones de 4 bits), útil para aplicaciones offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: ~4,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 5-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~2,1 GB de pesos; en 4 bits: ~1,1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4). Para cuantización 4 bits, cabe en GPUs de 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en BF16; en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (según el ejemplo de la model card), vLLM, llama.cpp y Ollama (requiere conversión a GGUF, no incluida en este repositorio; existe una variante GGUF del modelo paralelo DistilQwen3-1.7B-uncensored), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | ~2,03B | 40.960 | no disponible | Hugging Face (598 descargas) | SFT uncensored sobre Qwen3-1.7B |
| Disctil-Qwen3-1.7B | no disponible | no disponible | no disponible | Hugging Face (286 descargas) | Refinamiento DISC del modelo anterior |
| DistilQwen3-1.7B-uncensored | no disponible | no disponible | no disponible | Hugging Face (351 descargas) | Variante paralela de destilación |
| TopologicalQwen | no disponible | no disponible | no disponible | Hugging Face (622 descargas) | Modelo base declarado, destilación topológica (TKD) |
| Qwen3-1.7B (original) | ~2,03B | 40.960 | Apache 2.0 (según Qwen) | Hugging Face / Alibaba | Modelo base alineado del que deriva |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no se puede asumir uso comercial sin verificar con el autor.
- El modelo está explícitamente "uncensored": puede generar contenido que modelos alineados rechazarían, lo que implica riesgos legales y de seguridad en producción.
- Riesgo de alucinación propio de un modelo de ~2B parámetros; no se han publicado evaluaciones de fidelidad.
- No se documentan los idiomas soportados tras el SFT; el multilingüismo del Qwen3 base podría haberse degradado.
- No hay datos sobre el dataset de entrenamiento (composición, tamaño, filtrado), lo que dificulta evaluar sesgos introducidos.
- El marco DISC y las referencias metodológicas (DOI 10.57967/hf/8165) no han sido verificados de forma independiente en la información disponible.
- El repositorio ocupa 8,1 GB, muy por encima de lo esperado para un modelo de ~2B en BF16 (~4 GB), lo que sugiere la presencia de checkpoints intermedios u otros artefactos; conviene revisar el contenido antes de descargar.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.
- El modelo base declarado (TopologicalQwen) no es el Qwen3-1.7B oficial, sino una variante del mismo autor; la cadena de linaje puede afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo base declarado (TopologicalQwen): https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Refinamiento DISC (Disctil-Qwen3-1.7B): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela (DistilQwen3-1.7B-uncensored): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante GGUF (DistilQwen3-1.7B-uncensored-GGUF): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodología "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Perfil del autor: https://huggingface.co/reaperdoesntknow
