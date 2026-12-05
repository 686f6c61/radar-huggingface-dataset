# VillanovaAI/Villanova2-15B-A3B-VL

## Resumen

Villanova2-15B-A3B-VL es un modelo de lenguaje y visión de tipo mixture-of-experts (MoE) desarrollado por VillanovaAI, con aproximadamente 15.830 millones de parámetros totales y una arquitectura basada en el tag `qwen3_5_moe`. Se trata de un fine-tune multimodal del modelo base VillanovaAI/Villanova2-15B-A3B-Base, orientado a tareas de comprensión de imagen y texto, incluyendo lectura de documentos y OCR. El sufijo "A3B" indica que activa aproximadamente 3.000 millones de parámetros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamaño total.

El modelo se publica bajo licencia Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face. La ficha del repositorio incluye referencias a dos artículos (arXiv:2610.22086 y arXiv:2604.18347) y declara soporte para inglés, italiano, alemán, español y francés, lo que lo posiciona como una propuesta con orientación europea y multilingüe.

Su relevancia actual radica en la combinación de un MoE de tamaño medio con capacidades de visión, document understanding y OCR, en un contexto donde la mayoría de modelos multimodales de referencia son densos y de mayor tamaño. No obstante, la información publicada sobre arquitectura interna, datos de entrenamiento y resultados de benchmarks es escasa en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (tag `qwen3_5_moe`), multimodal imagen-texto |
| Parametros totales | 15.829.953.984 (~15,83 B) |
| Parametros activos | ~3 B (según el sufijo "A3B"; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la información disponible) |
| Idiomas soportados | en, it, de, es, fr (según tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE) identificada por el tag `qwen3_5_moe`, lo que sugiere una estructura derivada de la familia Qwen 3.5 MoE. Con 15,83 mil millones de parámetros totales y una activación estimada de unos 3 mil millones por token, el diseño busca un equilibrio entre capacidad y eficiencia de inferencia. La variante VL incorpora un codificador visual para tareas de imagen-texto, aunque la información disponible no detalla ni el número de capas, ni la dimensión oculta, ni el tipo de proyector multimodal.

El modelo es un fine-tune del base VillanovaAI/Villanova2-15B-A3B-Base. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se especifica la ventana de contexto ni la estrategia de entrenamiento multimodal.

## Capacidades

- Generación de texto conversacional en inglés, italiano, alemán, español y francés.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`).
- Document understanding: extracción de información estructurada a partir de documentos escaneados o fotografías.
- OCR: reconocimiento de texto en imágenes, según los tags del repositorio.
- Razonamiento multimodal sobre imágenes y documentos.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo de razonamiento explícito (thinking mode): no confirmado en la información disponible.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo puede recibir una imagen del documento y devolver los campos estructurados (importes, fechas, emisor), aprovechando sus capacidades de OCR y document understanding.
- Extracción de datos de formularios y contratos: útil en entornos administrativos donde se requiere transcribir y validar información de documentos escaneados en varios idiomas europeos.
- Atención al cliente con soporte visual: un usuario puede enviar una captura o foto de un producto o error y el modelo responde en español, francés, italiano, alemán o inglés, manteniendo conversaciones multi-turno.
- Procesamiento de documentación técnica multilingüe: traducción y resumen de manuales o fichas técnicas con imágenes integradas, gracias al soporte declarado de cinco idiomas.
- Accesibilidad: descripción de imágenes y lectura de documentos para usuarios con discapacidad visual, con salida en lengua europea.
- Análisis de capturas de pantalla en soporte técnico: interpretación de mensajes de error o interfaces para guiar al usuario en la resolución de incidencias.
- Moderación de contenido visual y textual: clasificación de imágenes acompañadas de texto en flujos de revisión, aunque requiere validación adicional por las limitaciones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 32 GB solo para pesos (15,83 B × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 40-48 GB para un uso cómodo.
- VRAM estimada en cuantización de 8 bits: aproximadamente 16-18 GB para pesos, más overhead; viable en GPUs de 24 GB con contexto moderado.
- VRAM estimada en cuantización de 4 bits: aproximadamente 8-10 GB para pesos; podría caber en GPUs consumer de 12-16 GB, aunque las cuantizaciones no están publicadas en la información disponible.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para producción en BF16; RTX 4090 (24 GB) para 8 bits o cuantizaciones; RTX 3090/4080 para 4 bits con contexto reducido.
- Cabe en GPU consumer: sí, en cuantizaciones de 4-8 bits y GPUs de 16-24 GB, siempre que se generen o publiquen los pesos cuantizados.
- Opciones de despliegue: transformers (soporte oficial declarado); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Multimodal |
|---|---|---|---|---|---|
| Villanova2-15B-A3B-VL | ~15,83 B | ~3 B | no disponible | Apache 2.0 | Sí |
| Qwen2.5-VL-7B | 7 B | denso | 128 K (según versión) | Apache 2.0 | Sí |
| Qwen2.5-VL-32B | 32 B | denso | 128 K (según versión) | Apache 2.0 | Sí |
| Mixtral 8x7B (referencia MoE) | ~46,7 B | ~12,9 B | 32 K | Apache 2.0 | No |

La comparación con Qwen2.5-VL se basa en la similitud de tarea (visión-lenguaje) y licencia, no en datos de rendimiento del modelo Villanova, que no están disponibles. El modelo se posiciona como una alternativa MoE de tamaño medio con menor coste de activación que un denso de 15 B, pero sin datos públicos que permitan validar su calidad frente a competidores.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede complicar despliegues automatizados.
- Información técnica incompleta: no se publican contexto máximo, composición del dataset, detalles de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido en OCR y document understanding, especialmente con documentos de baja calidad o idiomas no cubiertos.
- Cobertura idiomática limitada a cinco lenguas (en, it, de, es, fr); el rendimiento en otras lenguas no está documentado.
- No se confirma soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de function calling.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de acceso del repositorio gated y las obligaciones de atribución.
- Sin cuantizaciones publicadas: el despliegue en GPUs consumer requiere generar pesos cuantizados y validar su calidad.
- Sesgos: no documentados en la información disponible; se recomienda auditoría previa en dominios sensibles (documentos legales, médicos o financieros).

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-VL
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-Base
- Paper de referencia 1: https://arxiv.org/abs/2610.22086
- Paper de referencia 2: https://arxiv.org/abs/2604.18347
