# ranadebsaha/career-agent-gemma4-stage1-7

## Resumen

Career Agent Gemma 4 Stage 1.7 es un ajuste fino (fine-tuning) del modelo base `google/gemma-4-26B-A4B` de Google DeepMind, desarrollado por el usuario ranadebsaha para la competición White Circle Halo (pista `ft-gemma`). El modelo se ha entrenado con Halo, el framework de post-entrenamiento de código abierto de White Circle, sobre el conjunto de datos `ranadebsaha/career-opportunity-agent-data`, y está orientado a tareas de agente conversacional con entrada de imagen y texto (pipeline `image-text-to-text`).

El modelo hereda la arquitectura Mixture-of-Experts (MoE) de Gemma 4 26B A4B: 25,2B parámetros totales con 3,8B parámetros activos, 30 capas, ventana deslizante de 1024 tokens y una longitud de contexto de hasta 256K tokens. Al estar construido sobre la familia Gemma 4, incorpora soporte multilingüe en más de 140 idiomas, modos de razonamiento configurables y capacidades multimodales de texto e imagen.

Su relevancia radica en que demuestra un flujo de post-entrenamiento reproducible y abierto sobre un modelo MoE de tamaño medio, aplicado a un dominio concreto (agente de oportunidades laborales), con pesos publicados en formato safetensors y compatibles con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) derivado de Gemma 4 26B A4B |
| Parametros totales | 25,2B |
| Parametros activos | 3,8B |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | Más de 140 idiomas (heredado de Gemma 4) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (librería transformers) |
| Capas | 30 |
| Ventana deslizante | 1024 tokens |
| Modalidades | Texto e imagen (entrada), texto (salida) |
| Tamaño del repositorio | 51,7 GB |
| Pipeline | image-text-to-text |
| Descargas / likes | 146 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B`, un modelo MoE de la familia Gemma 4 con 25,2B parámetros totales y 3,8B activos por token, distribuidos en 30 capas. Gemma 4 emplea una atención híbrida que intercala atención local de ventana deslizante (1024 tokens en los modelos medios) con atención global completa, garantizando que la capa final sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos.

El ajuste fino se realizó con Halo, el framework de post-entrenamiento de código abierto de White Circle, sobre el dataset `ranadebsaha/career-opportunity-agent-data`. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en esta fase. El modelo está etiquetado con los tags `halo`, `whitecircle-halo-competition`, `conversational` y `endpoints_compatible`.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (heredados de Gemma 4).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con soporte de relación de aspecto y resolución variables en el modelo base.
- Capacidades de programación y flujos agénticos, con soporte nativo de function calling en la familia Gemma 4.
- Conversación multi-turno con soporte nativo del rol `system`.
- Multilingüe en más de 140 idiomas.
- Orientado a dominio de agente de oportunidades laborales por el dataset de ajuste fino.
- No se especifican capacidades de audio para esta variante (el modelo base 26B A4B no incluye audio según la documentación de Gemma 4).

## Casos de uso

- Agente de búsqueda de empleo: el modelo puede mantener conversaciones multi-turno para perfilar al usuario, recomendar oportunidades y hacer seguimiento gracias a su ventana de contexto de hasta 256K tokens y al ajuste fino sobre datos de oportunidades laborales.
- Asistente de candidatura con imágenes: al aceptar entrada de imagen, puede procesar capturas de ofertas de empleo, currículums escaneados o anuncios y extraer información estructurada para el usuario.
- Automatización de atención al candidato: integrado vía API compatible con endpoints, puede gestionar consultas frecuentes sobre procesos de selección con el rol `system` para controlar el tono y las reglas de negocio.
- Generación asistida de documentos de candidatura: puede redactar cartas de presentación y resúmenes de perfil a partir del contexto conversacional y de imágenes aportadas.
- Enrutamiento y clasificación de ofertas: con function calling nativo, puede invocar herramientas para filtrar, etiquetar o almacenar ofertas laborales en un pipeline de datos.
- Prototipado de agentes multi-paso: su naturaleza MoE con 3,8B parámetros activos permite desplegar flujos agénticos con coste de cómputo por token reducido en comparación con modelos densos de tamaño similar.
- Evaluación comparativa en competiciones de post-entrenamiento: sirve como referencia reproducible para investigar técnicas de fine-tuning con Halo sobre modelos Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 25,2B parámetros totales en safetensors (repo de 51,7 GB), la inferencia en precisión completa requiere del orden de 50 GB o más de VRAM; con cuantización a 8 bits o 4 bits el requisito se reduce sustancialmente, pero no se publican cifras oficiales para esta variante.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del modelo base (MoE de 25,2B), cabría esperar despliegues en GPU de centro de datos (A100, H100) o configuraciones multi-GPU consumer, pero no se confirma en la ficha del autor.
- Cabe en GPU consumer: no disponible; depende de la cuantización elegida y no se especifica.
- Opciones de despliegue: compatible con transformers y con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Career Agent Gemma 4 Stage 1.7 (este modelo) | 25,2B totales / 3,8B activos (MoE) | Hasta 256K | Texto, imagen | Gemma Terms of Use | Hugging Face (safetensors) |
| Gemma 4 26B A4B (base) | 25,2B totales / 3,8B activos (MoE) | Hasta 256K | Texto, imagen | Gemma Terms of Use | Hugging Face |
| Gemma 4 31B Dense | 30,7B | Hasta 256K | Texto, imagen | Gemma Terms of Use | Hugging Face |
| Gemma 4 12B Unified | 11,95B | Hasta 256K | Texto, imagen, audio | Gemma Terms of Use | Hugging Face |

La comparativa se limita a variantes de la misma familia Gemma 4, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base Gemma 4, arrastra los sesgos del preentrenamiento de Google DeepMind, no detallados aquí.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad para esta variante; el ajuste fino sobre un dataset de dominio concreto puede aumentar el riesgo de respuestas incorrectas fuera de ese dominio.
- Limitaciones de contexto o idioma: aunque el modelo base soporta más de 140 idiomas, el ajuste fino se ha realizado sobre un dataset específico de oportunidades laborales, por lo que el rendimiento fuera de ese dominio y en idiomas distintos del inglés no está verificado.
- Restricciones de licencia: la licencia Gemma Terms of Use impone condiciones de uso comercial y de redistribución que deben revisarse antes de desplegar el modelo en producción.
- Caveats para producción: el modelo se publicó en el contexto de una competición (White Circle Halo), con solo 146 descargas y 1 like; no hay evidencia de validación en producción ni de benchmarks publicados. El tamaño del repositorio (51,7 GB) implica requisitos de almacenamiento y descarga considerables.
- No se especifican cuantizaciones publicadas, lo que dificulta el despliegue en hardware limitado sin trabajo adicional de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ranadebsaha/career-agent-gemma4-stage1-7
- Writeup del autor: https://huggingface.co/spaces/ranadebsaha/rds-career-atlas
- Dataset de entrenamiento: https://huggingface.co/datasets/ranadebsaha/career-opportunity-agent-data
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
