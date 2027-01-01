# ReadyArt/The-Omega-Collective-30B-LoRA

## Resumen
The-Omega-Collective-30B-LoRA es un adaptador LoRA publicado por el usuario ReadyArt sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. La model card lo etiqueta como un adaptador orientado a generación de texto conversacional e instructivo con contenido para adultos (roleplay, ERP, horror, violencia y material explícito), así como "unaligned", es decir, sin el alineamiento de seguridad habitual de los modelos comerciales. Su propósito declarado es servir como fine-tune para conversaciones de rol y narrativa madura en inglés.

El repositorio ocupa aproximadamente 3,4 GB, lo que es coherente con un adaptador LoRA de rango bajo sobre un modelo de 30B de parámetros, aunque no se especifica el rango, el número de módulos adaptados ni el régimen de entrenamiento. No se publican datos sobre arquitectura del modelo base, contexto, dataset de entrenamiento, hiperparámetros o evaluaciones. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es fundamentalmente práctica para quien evalúe modelos de rol sin filtros: conviene saber que se trata de un adaptador (no un modelo completo), que requiere cargar el base de 30B, que solo declara inglés y que no hay evidencia publicada de rendimiento más allá de las etiquetas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer de 30B (arquitectura del base no disponible) |
| Parametros totales | No disponible para el adaptador; el base declara 30B en su nombre |
| Parametros activos | No aplica (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador; no se publican GGUF ni cuantizaciones del base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, ~3,4 GB) |

## Arquitectura y entrenamiento
El artefacto es un adaptador de tipo LoRA con `base_model_relation: adapter` sobre `meta-models/Muse-Glimmer-1.5-30B`. No se detalla en la información disponible el rango del LoRA, los módulos objetivo (q_proj, k_proj, v_proj, etc.), el learning rate, el número de pasos ni el tamaño del dataset de ajuste. Tampoco se indica si se aplicó RLHF, DPO u otra etapa de alineamiento posterior; de hecho, la etiqueta "unaligned" sugiere lo contrario, pero no hay documentación técnica que lo confirme.

La model card está dominada por CSS y elementos visuales (tema rosa, cajas animadas, rejillas de especificaciones en HTML) en lugar de documentación técnica. Los únicos metadatos técnicos explícitos son el pipeline `text-generation`, el idioma `en`, la licencia Apache 2.0, las etiquetas de contenido y la referencia al modelo base. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento.

## Capacidades
- Generación de texto conversacional en inglés, con sesgo hacia estilo instructivo y de rol.
- Roleplay y narrativa interactiva, incluyendo temáticas de horror, violencia y contenido erótico explícito (según etiquetas del autor).
- Diálogo multi-turno (asumido por el pipeline de text-generation y las etiquetas "conversational" e "instruct", aunque sin contexto declarado).
- Contenido para adultos sin las restricciones de seguridad típicas de modelos alineados ("unaligned").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (visión, audio, modo de pensamiento con etiquetas think): no disponible.

## Casos de uso
- Roleplay conversacional de larga duración: el adaptador está orientado a mantener personajes y narrativa en inglés; se usaría cargando el base de 30B más el LoRA en un servidor de inferencia y gestionando el historial en el prompt.
- Ficción interactiva para adultos: generación de escenas narrativas con contenido explícito o de terror, aprovechando las etiquetas "Erotic", "Horror" y "Violence" que el autor declara como objetivo del fine-tune.
- Prototipado de chatbots sin filtros de contenido: útil en investigación sobre comportamiento de modelos no alineados, siempre que se cumplan requisitos legales y de edad.
- Evaluación comparativa de fine-tunes LoRA sobre modelos de 30B: el adaptador sirve como caso de estudio de hasta qué punto un LoRA de ~3,4 GB modifica el estilo y el contenido del base.
- Generación de guiones y diálogos para proyectos creativos independientes en inglés, con control de tono mediante prompting.
- Investigación sobre seguridad y jailbreaking: analizar qué tipos de contenido produce un modelo etiquetado como "unaligned" para diseñar filtros y políticas de moderación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador pesa ~3,4 GB, pero hay que cargar el base de 30B. En FP16 el base rondaría los 60 GB de VRAM; en cuantización de 4 bits, en torno a 18-20 GB (estimación habitual para 30B, no confirmada por el autor).
- GPU recomendadas: A100 80GB o H100 para FP16; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 con cuantización de 4 bits, siempre que el adaptador sea compatible con el runtime de cuantización elegido (no verificado).
- Opciones de despliegue: vLLM, TGI o llama.cpp con soporte de LoRA; Ollama si se convierte el adaptador a GGUF (no se proporciona GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The-Omega-Collective-30B-LoRA | Adaptador sobre base 30B | No disponible | Sin benchmarks | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | No disponible | No disponible en la info | Referenciado como base |
| Alternativas de rol sin filtros de 30B | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias
- Contenido para adultos, explícito, violento y de terror: no apto para todos los públicos (`not-for-all-audiences`). Requiere control de edad y cumplimiento legal en la jurisdicción de uso.
- Modelo "unaligned": no incorpora las salvaguardas de seguridad habituales, por lo que puede producir contenido dañino o inapropiado sin filtros.
- Riesgo de alucinación: no evaluado; en modelos de rol sin benchmarks publicados el riesgo es alto y desconocido.
- Solo inglés declarado; el rendimiento en castellano no está documentado.
- Longitud de contexto desconocida: limita el diseño de conversaciones largas.
- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y cargar el base `meta-models/Muse-Glimmer-1.5-30B`, cuyos términos y disponibilidad no se detallan.
- Licencia Apache 2.0 declarada, pero el uso comercial de contenido explícito puede estar restringido por legislación ajena a la licencia.
- Repositorio sin descargas ni likes y con documentación técnica mínima: la fiabilidad y reproducibilidad del fine-tune no están verificadas.

## Enlaces
- Hugging Face: https://huggingface.co/ReadyArt/The-Omega-Collective-30B-LoRA
- Modelo base referenciado: meta-models/Muse-Glimmer-1.5-30B (sin URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
