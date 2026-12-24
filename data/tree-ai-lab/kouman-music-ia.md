# Tree-AI-lab/kouman-music-IA

## Resumen

Kouman Music IA es un modelo de generación de audio musical (text-to-audio) desarrollado por Tree-AI-lab, obtenido mediante ajuste fino completo (full fine-tuning) del modelo base ACE-Music/acestep-v15-base de la familia ACE-Step. Su propósito es generar música con textos descriptivos en francés, con un enfoque específico en los géneros de Costa de Marfil como el coupé-décalé y el atalaku, según indican las etiquetas del repositorio.

El modelo se distribuye en formato safetensors con la librería `ace-step` y ocupa 68,4 GB en el repositorio, lo que refleja un ajuste fino completo sobre un modelo base de gran tamaño y no una adaptación ligera tipo LoRA. Está publicado bajo la licencia personalizada kouman-license-1.0 y el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargarlo.

Su relevancia radica en cubrir un nicho poco representado en los modelos generativos de música: la producción musical de géneros africanos occidentales con prompts en francés, un caso de uso escaso frente a los modelos generalistas entrenados principalmente con música occidental en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en ACE-Step (familia acestep-v15-base); arquitectura interna no disponible |
| Parametros totales | No disponible (repositorio de 68,4 GB en safetensors, sin desglose) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se indica GGUF) |
| Idiomas soportados | Francés (fr) |
| Licencia | kouman-license-1.0 (licencia personalizada, categoría "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ACE-Music/acestep-v15-base, un modelo de la familia ACE-Step orientado a generación de audio musical, tal y como indican la librería declarada (`ace-step`) y el pipeline `text-to-audio`. Sobre ese modelo base se ha realizado un ajuste fino completo (etiqueta `full-finetuning`), lo que explica tanto el volumen del repositorio (68,4 GB) como la especialización del resultado.

No se dispone de información sobre el número de tokens de audio utilizados, la composición del dataset de entrenamiento, el uso de técnicas de alineación como RLHF o DPO, ni innovaciones técnicas específicas más allá del propio ajuste fino. Tampoco se detalla si el ajuste afecta a todos los componentes del pipeline (codificador de texto, modelo de audio, vocoder o decodificador) o solo a una parte. Las etiquetas del repositorio sugieren que el dataset de ajuste está orientado a música de Costa de Marfil, en particular coupé-décalé y atalaku, con instrucciones en francés.

## Capacidades

- Generación de audio musical a partir de prompts de texto en francés (pipeline text-to-audio).
- Especialización declarada en géneros marfileños: coupé-décalé y atalaku.
- Ajuste fino completo sobre ACE-Step, con potencial de generar música completa a partir de descripción textual, aunque el detalle de las capacidades concretas (duración máxima, control de estructura, condicionamiento por letras) no está documentado en la información disponible.
- Idiomas: francés únicamente según los metadatos; no se declara soporte multilingüe.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni entrada de audio como condición.

## Casos de uso

- Producción de maquetas de coupé-décalé: generar borradores musicales a partir de descripciones en francés del estilo, instrumentación y energía deseada, útiles para compositores que trabajan en este género.
- Creación de bases para atalaku: generar patrones rítmicos o bases sobre las que después se graban las improvisaciones vocales características del atalaku.
- Contenido para redes sociales y eventos: producción rápida de fragmentos musicales para vídeos, promociones o eventos en contextos francófonos de África occidental.
- Bandas sonoras personalizadas para proyectos culturales marfileños: publicidad, documentales o piezas divulgativas que requieran música alineada con géneros locales.
- Investigación en modelos generativos de música no occidentales: el modelo sirve como caso de estudio de ajuste fino completo sobre ACE-Step para desplazar el dominio de generación hacia repertorios subrepresentados.
- Prototipado en estudios pequeños: sustituir librerías de recursos genéricas por generación a medida cuando el presupuesto no permite licenciar música de géneros específicos.
- Aplicaciones educativas: generar ejemplos auditivos de géneros como el coupé-décalé para materiales de formación musical o cultural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 68,4 GB en safetensors; si se infieren pesos en bf16/fp16, el modelo rondaría decenas de miles de millones de parámetros y requeriría, como mínimo, una GPU de 80 GB (A100/H100) para cargar los pesos completos en precisión nativa.
- GPU recomendadas: no disponibles en la información. Por el tamaño del repositorio, se espera uso en A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se confirma que quepa en GPU de consumo (RTX 4090 de 24 GB) sin cuantización, y no se publican versiones cuantizadas.
- Despliegue: la librería declarada es `ace-step`, por lo que se espera ejecución con el código de ACE-Step; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, opciones que, además, están orientadas a modelos de texto y no a text-to-audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tree-AI-lab/kouman-music-IA | Text-to-audio ajustado desde ACE-Step | No disponible (repo 68,4 GB) | Francés | kouman-license-1.0 | Gated en Hugging Face |
| ACE-Music/acestep-v15-base | Text-to-audio (modelo base) | No disponible en la información | No disponible | No disponible en la información | Hugging Face |
| Otros modelos text-to-audio de música | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la información proporcionada, por lo que la comparativa se limita a la relación base-derivado entre este modelo y ACE-Music/acestep-v15-base.

## Limitaciones y advertencias

- Licencia personalizada kouman-license-1.0: es necesario revisar sus términos antes de cualquier uso comercial o de redistribución de los pesos o de las obras generadas; la información disponible no detalla las cláusulas.
- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado en pipelines.
- Idioma: solo se declara francés; los prompts en otros idiomas pueden degradar la calidad de generación.
- Especialización estrecha: el ajuste se orienta a coupé-décalé y atalaku, por lo que la calidad fuera de esos géneros o de la música marfileña no está garantizada.
- Riesgo de alucinación sonora: como modelo generativo, puede producir fragmentos musicales incoherentes, artefactos o estructuras rítmicas inesperadas; no se documentan métricas de calidad.
- Sesgos: el dataset de entrenamiento y la composición demográfica de sus fuentes no se describen, por lo que no se puede evaluar sesgo de estilo o representación.
- Sin datos de benchmarks ni de latencia: no es posible evaluar objetivamente su rendimiento frente al modelo base.
- Modelo recién publicado (diciembre de 2026) con 0 descargas y 1 like en el momento de la consulta, sin validación de la comunidad.
- Tamaño del repositorio (68,4 GB): el despliegue en producción requiere infraestructura significativa; no hay versiones cuantizadas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Tree-AI-lab/kouman-music-IA
- Modelo base (ACE-Step): https://huggingface.co/ACE-Music/acestep-v15-base
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos).
