# stanfordnlp/stanza-ht

## Resumen

Stanza-ht es el paquete de modelos lingüísticos de Stanza para el criollo haitiano (código ISO `ht`), distribuido por el Stanford NLP Group bajo el identificador `stanfordnlp/stanza-ht`. Stanza es una suite de procesamiento del lenguaje natural que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio contiene los modelos entrenados específicamente para haitiano en su versión 1.16.0.

El repositorio está etiquetado en Hugging Face con el pipeline `token-classification`, lo que refleja que el componente principal expuesto es un modelo de etiquetado por token (tokenización, POS tagging, lematización y NER según los módulos incluidos en el paquete). No se trata de un modelo generativo ni de un LLM: es un conjunto de modelos discriminativos ligeros pensados para análisis lingüístico estructurado.

Su relevancia radica en que el haitiano es un idioma de bajos recursos con muy pocas herramientas de PLN disponibles. Stanza ofrece una pipeline unificada y mantenida activamente (la versión 1.16.0 se actualizó en diciembre de 2026) con licencia Apache 2.0, lo que facilita su integración en proyectos de investigación y producción sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de etiquetado por token de la suite Stanza; la arquitectura concreta de cada módulo no se detalla en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del módulo; Stanza procesa documentos por oraciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Haitiano (ht) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (checkpoints de PyTorch gestionados por la librería `stanza`); tamano del repo 0.4 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los módulos de Stanza para haitiano. Stanza es una colección de herramientas de análisis lingüístico que, en su versión moderna, emplea redes neuronales (habitualmente arquitecturas basadas en transformers o BiLSTM con embeddings contextuales) para tareas de tokenización, etiquetado morfosintáctico, lematización, análisis de dependencias y reconocimiento de entidades nombradas. Cada módulo se entrena de forma independiente sobre corpus anotados del idioma correspondiente.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco probable en modelos discriminativos de este tipo). El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, lo que indica que los pesos se empaquetan de forma estandarizada a partir de los modelos oficiales de Stanza.

## Capacidades

- Tokenización de texto en haitiano.
- Etiquetado morfosintáctico (POS tagging) y análisis morfológico.
- Lematización.
- Análisis sintáctico de dependencias (según los módulos incluidos en el paquete).
- Reconocimiento de entidades nombradas (NER), coherente con la etiqueta `token-classification`.
- Procesamiento por oraciones dentro de documentos completos mediante la pipeline de Stanza.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling, modo agente ni capacidades multimodales.
- Capacidad multilingüe limitada al haitiano en este repositorio concreto (Stanza cubre muchos idiomas mediante repositorios separados).

## Casos de uso

- Análisis lingüístico de corpus en haitiano: investigadores que estudian el criollo haitiano pueden aplicar la pipeline de Stanza para obtener tokenización, POS y dependencias sobre corpus textuales, algo poco habitual dado el escaso soporte de PLN para este idioma.
- Preprocesamiento para búsqueda y recuperación de información: extraer lemas y entidades de documentos en haitiano para indexar y normalizar consultas en motores de búsqueda o sistemas de recuperación.
- Sistemas de atención al ciudadano en Haití: etiquetar entidades (nombres, lugares, organizaciones) en mensajes o formularios para enrutar solicitudes o extraer datos estructurados.
- Anonimización y extracción de PII: el módulo de NER permite detectar nombres de personas y lugares en textos en haitiano antes de almacenarlos o publicarlos.
- Construcción de datasets anotados: usar la pipeline como etiquetador automático para preanotar corpus en haitiano y acelerar la creación de conjuntos de datos supervisados.
- Análisis de redes sociales y prensa: procesar textos en criollo haitiano para estudios de opinión, detección de temas o análisis sintáctico de titulares, aprovechando que Stanza gestiona documentos largos por oraciones.
- Integración en pipelines de PLN multilingües: incorporar el haitiano a un sistema que ya use Stanza para otros idiomas, manteniendo una interfaz común y evitando dependencias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la inferencia cabe holgadamente en GPU de consumo (por debajo de 2 GB de VRAM en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU moderna; para uso en producción con alto throughput, GPU de gama media como RTX 3060/4090 o T4 son suficientes. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM, e incluso puede ejecutarse en CPU para cargas moderadas.
- Opciones de despliegue: la librería oficial `stanza` (Python/PyTorch). No hay soporte documentado en la información proporcionada para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-ht | Haitiano (ht) | Pipeline de etiquetado por token (tokenización, POS, NER, dependencias) | Apache 2.0 | Hugging Face, librería `stanza` |
| spaCy (modelos para idiomas de bajos recursos) | Variable; haitiano sin modelo oficial | Pipeline de PLN | MIT (librería); modelos con licencias variables | No disponible para haitiano |
| UDPipe (modelos UD) | Haitiano si existe treebank UD | Tokenización, POS, dependencias | Variable según modelo | No disponible confirmado para haitiano |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa cuantitativa con alternativas concretas para haitiano. La principal ventaja diferencial de Stanza-ht es la existencia de una pipeline mantenida y con licencia permisiva para un idioma con escaso soporte.

## Limitaciones y advertencias

- El modelo está restringido al haitiano; no debe esperarse un rendimiento correcto en francés ni en otros idiomas criollos.
- Al ser modelos entrenados sobre corpus anotados, pueden heredar sesgos de las fuentes utilizadas (no se detalla la composición del dataset).
- Riesgo de errores en textos informales, con ortografía no estándar o mezcla de idiomas (frecuente en redes sociales en Haití).
- No es un modelo generativo: no puede responder preguntas ni producir texto; solo etiqueta y analiza.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus subyacentes si se redistribuyen datos derivados.
- El repositorio se actualiza automáticamente; fijar la versión (v1.16.0) en producción para evitar cambios inesperados en los pesos.
- No se han publicado métricas de evaluación en la información disponible, por lo que el rendimiento real en tareas concretas debe validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ht
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de empaquetado de modelos: https://github.com/stanfordnlp/huggingface-models
