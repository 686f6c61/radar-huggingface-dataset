# pragmaticcs/MiMo-HERO-UIUX-Designer-9B

## Resumen

MiMo-HERO-UIUX-Designer-9B es un modelo de fusión (merge) publicado por el usuario pragmaticcs en Hugging Face, construido combinando tres modelos base de 9B parámetros: Qwen/Qwen3.5-9B, XLearning-SCU/HERO-9B y XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. El objetivo declarado, a partir de los tags de la model card, es especializar el modelo resultante en tareas de diseño UI/UX, generación de frontend (TailwindCSS), uso de navegador (browser-use), razonamiento, tool calling y flujos agénticos.

La arquitectura subyacente es la de Qwen3.5, un transformer causal con atención lineal (DeltaNet, según los tags y las referencias arXiv incluidas), lo que permite manejar contextos largos con coste computacional reducido. El modelo es multimodal de entrada (image-text-to-text), por lo que acepta imágenes junto a texto, algo relevante para tareas de diseño a partir de capturas o mockups.

La relevancia de esta ficha es doble: por un lado, ilustra el ecosistema de merges comunitarios que combinan modelos especializados para obtener capacidades híbridas; por otro, conviene tratar sus cifras con cautela, ya que no hay benchmarks publicados ni documentación técnica detallada más allá de los metadatos. El acceso está restringido (gated) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención lineal (DeltaNet), multimodal image-text-to-text |
| Parametros totales | 9B (según nombre del modelo y modelos base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); tamaño del repo 18,8 GB |
| Técnica de fusión | Merge con métodos DARE y TIES-like (tag "dare") |
| Modalidad de entrada | Texto e imagen (image-text-to-text) |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos, no de un entrenamiento desde cero. Según los metadatos, se combinan Qwen/Qwen3.5-9B (modelo base generalista con arquitectura Qwen3.5 y atención lineal DeltaNet), XLearning-SCU/HERO-9B (orientado a tareas de agente y razonamiento) y XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (destilado de MiMo V2.6 sobre Qwen). La técnica de merge declarada es DARE (Drop And REscale), que poda y reescala deltas de parámetros antes de combinarlos para reducir interferencias entre modelos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO posteriores al merge. Las referencias arXiv incluidas (2311.03099 y 2412.06464) apuntan a trabajos sobre fusión de modelos y atención lineal, respectivamente, pero no se detalla su aplicación concreta en esta ficha. La innovación principal es la combinación de capacidades de diseño UI/UX y tool calling sobre una base multimodal con atención eficiente.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredado de los modelos base.
- Generación de código frontend, con énfasis en TailwindCSS y diseño UI/UX (según tags).
- Capacidad multimodal de entrada: interpretación de imágenes (image-text-to-text), útil para convertir mockups o capturas en código.
- Tool calling y function calling, orientado a flujos agénticos.
- Uso de navegador (browser-use) para tareas de automatización web.
- Razonamiento con etiquetas think (heredado de la familia Qwen3.5), aunque no se confirma su activación explícita.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints y despliegue en vLLM y SGLang (según tags).

## Casos de uso

- Generación de componentes frontend: el modelo puede recibir una descripción o una imagen de referencia y producir código HTML/TailwindCSS listo para integrar en un proyecto, gracias a su especialización declarada en UI/UX y frontend.
- Conversión de mockups a código: al ser image-text-to-text, permite subir una captura de diseño y obtener la maquetación correspondiente, reduciendo el trabajo manual de traducción visual a código.
- Automatización de pruebas de interfaz con browser-use: el modelo puede integrarse en agentes que navegan, inspeccionan y validan interfaces web, usando tool calling para interactuar con el navegador.
- Asistente de diseño en entornos de desarrollo: integrado en un IDE o pipeline, puede sugerir mejoras de accesibilidad, estructura y estilos a partir de fragmentos de código existentes.
- Agente de soporte técnico para frontend: con contexto suficiente (no confirmado), podría gestionar conversaciones multi-turno sobre errores de maquetación y proponer parches concretos.
- Prototipado rápido de landing pages: generación de secciones completas con TailwindCSS a partir de requisitos textuales, adecuado para equipos que necesitan iterar rápido sobre bocetos.
- Extracción de información de capturas de UI: análisis de imágenes de interfaces para documentar componentes, estados y flujos, aprovechando la entrada multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de UI/UX o tool calling para este merge.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18-20 GB para los 9B parámetros, más overhead de contexto y visión.
- VRAM estimada en cuantización 8-bit: en torno a 10-12 GB; en 4-bit, alrededor de 6-8 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S para producción; RTX 4090 (24 GB) para FP16 ajustado o 8-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización, y potencialmente en RTX 3090/4080 con 4-bit, siempre que se genere la cuantización correspondiente.
- Opciones de despliegue: vLLM y SGLang (según tags), transformers nativo; llama.cpp/Ollama no confirmados al no haber GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| MiMo-HERO-UIUX-Designer-9B | 9B | No disponible | Texto + imagen | Apache 2.0 | Gated |
| Qwen/Qwen3.5-9B | 9B | No disponible | Texto (base) | Apache 2.0 | Público |
| XLearning-SCU/HERO-9B | 9B | No disponible | Texto | No disponible | Público |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | No disponible | Texto | No disponible | Público |

La comparativa se limita a los modelos base, ya que no hay datos de rendimiento del merge. El valor diferencial del modelo es la combinación de capacidades (UI/UX, browser-use, tool calling) sobre una base multimodal, a costa de una trazabilidad y documentación mucho menores que las de los modelos originales.

## Limitaciones y advertencias

- Modelo de fusión comunitaria sin benchmarks ni evaluación independiente publicada; el rendimiento real es incierto.
- Riesgo elevado de alucinación en código y en descripciones de interfaces, especialmente sin validación automática.
- Idiomas limitados a inglés y chino; el castellano no está declarado como soportado.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con contextos largos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización en CI/CD.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de modelos base conviene verificar las condiciones de cada uno de ellos.
- No hay cuantizaciones oficiales publicadas; el soporte en llama.cpp/Ollama no está garantizado.
- La especialización en UI/UX proviene de los tags y del nombre, no de una evaluación cuantitativa; conviene validar con pruebas propias antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pragmaticcs/MiMo-HERO-UIUX-Designer-9B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base HERO: https://huggingface.co/XLearning-SCU/HERO-9B
- Modelo base MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Paper referenciado (fusión de modelos): https://arxiv.org/abs/2311.03099
- Paper referenciado (atención lineal): https://arxiv.org/abs/2412.06464
