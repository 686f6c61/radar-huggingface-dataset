# yjh5246/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de tipo texto, de 1,73 mil millones de parámetros, desarrollado por Liquid AI como parte de la familia LFM3. Se trata de un checkpoint post-entrenado sobre LiquidAI/LFM3-1.7B-Base, orientado a agentes locales y aplicaciones especializadas. Su rasgo más diferencial es la arquitectura tri-híbrida: de sus 24 capas, 13 son convoluciones cortas con compuerta (gated short convolutions), 5 son atención de ventana deslizante y 6 son atención global, lo que reduce el coste de la atención a largo plazo frente a un transformer denso convencional.

El modelo está diseñado para ejecutarse en el borde (edge): según la model card, en cuantización de 4 bits ocupa aproximadamente 1 GB de memoria, por lo que cabe en un teléfono o un portátil. Mantiene una ventana de contexto de 256K tokens (entrada más salida) y un vocabulario de 128.000 tokens, y ha sido post-entrenado para arneses de agentes como Hermes Agent, Pi y OpenClaw. Soporta 16 idiomas, entre ellos el español.

La relevancia actual radica en la combinación de contexto muy largo, tamaño reducido y entrenamiento orientado a agentes, lo que permite desplegar flujos multi-paso y tool calling en hardware de consumo. La ficha corresponde a la réplica publicada por el usuario yjh5246 en Hugging Face, derivada del modelo base de Liquid AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tri-híbrida: 24 capas (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global) |
| Parámetros totales | 1.728.801.536 (1,73B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantización | No disponible (la model card menciona 4 bits como referencia de memoria, sin listar formatos) |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Vocabulario | 128.000 tokens |
| Tipo de checkpoint | Post-entrenado, solo texto |
| Modelo base | LiquidAI/LFM3-1.7B-Base |
| Librería | transformers (requiere custom_code) |
| Tamaño del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

La arquitectura es una mezcla tri-híbrida de 24 capas que combina tres mecanismos: 13 capas de convolución corta con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Este diseño busca reducir el coste computacional y de memoria de la atención a contextos largos, manteniendo capacidad de recuperación global gracias a las capas de atención completa. El vocabulario es de 128.000 tokens y el contexto máximo declarado es de 256K tokens.

El checkpoint es un fine-tune post-entrenado sobre LFM3-1.7B-Base, orientado específicamente a arneses de agentes (Hermes Agent, Pi y OpenClaw) y a aplicaciones especializadas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa. El modelo requiere carga con código personalizado (custom_code) en transformers.

## Capacidades

- Generación de texto conversacional en 16 idiomas, incluido el español.
- Entrenamiento orientado a agentes: la model card indica post-entrenamiento para arneses como Hermes Agent, Pi y OpenClaw.
- Razonamiento multi-paso y flujos de agente dentro de una ventana de 256K tokens.
- Contexto largo de 256K tokens (entrada más salida), adecuado para documentos extensos y conversaciones prolongadas.
- Capacidad de especialización mediante fine-tuning rápido en una sola GPU, según la model card.
- Soporte multilingüe: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- El soporte de tool calling o function calling no se detalla explícitamente en la model card, aunque el entrenamiento para arneses de agentes sugiere compatibilidad; no disponible como dato confirmado.

## Casos de uso

- Agentes locales en dispositivos: el modelo cabe en aproximadamente 1 GB a 4 bits, por lo que puede ejecutar bucles de agente multi-paso en un portátil o teléfono sin depender de la nube.
- Asistentes conversacionales de contexto largo: con 256K tokens de ventana, puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos en una sola pasada.
- Procesamiento de documentos extensos en el borde: resumen, extracción y preguntas sobre contratos, informes o expedientes de gran longitud sin truncar el contexto.
- Atención al cliente multilingüe: cubre 16 idiomas, incluido el español, lo que permite atender usuarios en su idioma con un único modelo desplegado localmente.
- Automatización de flujos con herramientas: su post-entrenamiento para arneses de agentes (Hermes Agent, Pi, OpenClaw) lo hace adecuado para orquestar llamadas a herramientas en pipelines internos.
- Especialización por dominio: la model card destaca el fine-tuning rápido en una sola GPU para adaptar el modelo a formatos, dominios y herramientas concretas, por ejemplo clasificación de tickets o generación de informes con plantilla propia.
- Prototipado y evaluación en investigación: al ser un modelo de 1,73B con arquitectura híbrida y contexto de 256K, sirve para estudiar el comportamiento de convoluciones con compuerta frente a atención en tareas de recuperación a largo plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en cuantización de 4 bits según la model card; en precisión completa (bf16/fp16) los 1,73B parámetros ocupan del orden de 3,5 GB de pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no disponible como lista oficial; por tamaño, el modelo es viable en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, con holgura en cuantización de 4 bits y en bf16 en GPUs con 8 GB o más.
- Opciones de despliegue: transformers con custom_code (requisito del repositorio); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B (esta ficha) | 1,73B | 256K | lfm1.0 | Hugging Face (réplica de yjh5246) |
| LiquidAI/LFM3-1.7B-Base | 1,73B | 256K | lfm1.0 | Hugging Face (modelo base oficial) |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva este checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo multilingüe entrenado con datos web, es esperable un sesgo hacia el inglés y hacia dominios anglosajones.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad; debe validarse en producción.
- Limitaciones de contexto e idioma: el contexto máximo es de 256K tokens (entrada más salida); aunque se declaran 16 idiomas, no se detalla el nivel de calidad por idioma.
- Restricciones de licencia: la licencia es lfm1.0 (etiquetada como "other" en el Hub); es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que no se detallan aquí sus términos.
- Requiere custom_code en transformers, lo que implica dependencias específicas y posible fricción en despliegues estándar.
- El repositorio es una réplica de usuario (yjh5246) con 0 descargas y 0 likes en el momento de la consulta; para producción conviene verificar la procedencia frente al repositorio oficial de Liquid AI.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face (esta réplica): https://huggingface.co/yjh5246/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Colección LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Blog de lanzamiento: https://www.liquid.ai/blog/lfm3
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola API: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Paper referenciado en tags: arxiv:2612.00514
