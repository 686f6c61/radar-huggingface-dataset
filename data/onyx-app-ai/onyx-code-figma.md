# ONYX-APP-AI/onyx-code-figma

## Resumen

ONYX-CODE-FIGMA es un modelo de lenguaje publicado por ONYX-APP-AI en Hugging Face, construido como un ajuste de Qwen2.5-Coder 1.5B-Instruct. Con 1.543.714.304 parámetros reales en safetensors, el modelo está orientado a la generación de definiciones estructuradas de interfaces de usuario a partir de descripciones en lenguaje natural, dentro de la plataforma Onyx Designer v6.1. No es un modelo de propósito general: funciona como el motor de IA de un entorno que convierte prompts en pantallas editables y posteriormente en código fuente para Flutter/Dart, Angular/TypeScript o HTML/CSS.

La relevancia del modelo radica en su enfoque práctico: en lugar de competir en benchmarks generalistas, se integra en un pipeline de diseño generativo que combina generación de UI, edición visual tipo Figma, edición de código y exportación multi-framework. El modelo base Qwen2.5-Coder 1.5B-Instruct aporta una arquitectura transformer decoder-only con GQA, RoPE, SwiGLU y RMSNorm, con una ventana de contexto de 32K tokens extensible a 128K mediante YaRN.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación. El repositorio ocupa 3.1 GB y las descargas registradas son 137, con 0 likes, lo que sugiere un proyecto reciente y de nicho. La model card está centrada en la aplicación (Onyx Designer) más que en detalles de entrenamiento del modelo en sí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder 1.5B-Instruct) |
| Parámetros totales | 1.543.714.304 (1,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (extensible a 128K con YaRN) |
| Tipos de cuantización | 8-bit (load_in_8bit=True) en el despliegue de referencia; no se detallan otras |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-Coder 1.5B-Instruct, un transformer decoder-only con 28 capas, hidden size de 1.536, 12 cabezas de atención Q y 2 cabezas KV (GQA), dimensión de cabeza 128, intermediate size de 8.960 y vocabulario de 151.646 tokens con embeddings atados. Emplea RoPE para codificación posicional, SwiGLU como activación, RMSNorm para normalización y atención agrupada (GQA) para reducir el uso de memoria en atención.

La model card describe la arquitectura del modelo base, pero no detalla el proceso de ajuste fino aplicado por ONYX-APP-AI: no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas propias más allá de la integración en el pipeline de generación de diseño, que transforma prompts en representaciones estructuradas de UI con frames y elementos, renderizadas posteriormente en el canvas de Onyx Designer.

## Capacidades

- Generación de texto y comprensión de instrucciones en lenguaje natural para describir interfaces.
- Generación de definiciones estructuradas de UI (frames, componentes, propiedades) a partir de prompts.
- Generación de código frontend en Flutter/Dart, Angular/TypeScript y HTML/CSS mediante los exportadores de la plataforma.
- Razonamiento sobre layout, jerarquía visual y componentes de interfaz.
- Capacidad de código heredada del modelo base Qwen2.5-Coder (generación y edición de código).
- Procesamiento de hasta 4 imágenes de referencia por petición (JPEG, PNG, WebP) como entrada al pipeline de generación de diseño.
- Integración con editor visual, inspector de propiedades y editor de código fuente dentro de Onyx Designer.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Prototipado rápido de interfaces: un equipo de producto describe una pantalla en lenguaje natural y obtiene una representación editable en el canvas, reduciendo el tiempo entre idea y maqueta funcional.
- Generación de código Flutter para apps móviles: a partir de un diseño generado, el exportador produce Dart listo para integrar en un proyecto Flutter, útil para equipos que necesitan arrancar pantallas sin escribir cada widget a mano.
- Migración de diseños a Angular/TypeScript: el modelo permite generar componentes Angular desde una descripción o diseño, lo que acelera la creación de frontends empresariales.
- Creación de landing pages en HTML/CSS: para marketing o prototipos web, el pipeline genera HTML5 y CSS exportable directamente.
- Edición visual asistida: el usuario modifica elementos en el canvas y el modelo puede regenerar o ajustar partes del diseño, combinando edición manual con generación automática.
- Docencia y aprendizaje de UI/UX: el entorno permite experimentar con prompts, ver el diseño resultante y el código generado, lo que sirve como herramienta educativa para entender la relación entre descripción, diseño y código.
- Exploración de variantes de diseño: con hasta 4 imágenes de referencia y prompts de hasta 12.000 caracteres, se pueden generar múltiples pantallas y comparar enfoques visuales antes de comprometer desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el despliegue de referencia usa cuantización de 8 bits (`load_in_8bit=True`), lo que sitúa el modelo en torno a 1,5-2 GB de pesos más overhead de activaciones y caché KV; con contexto largo la demanda de memoria crece.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que depende del hardware de hosting y de la compatibilidad de cuantización.
- Compatibilidad con GPU de consumo: un modelo de 1,5B en 8 bits es viable en GPUs de consumo con al menos 4-6 GB de VRAM, aunque no se confirma oficialmente.
- Opciones de despliegue: FastAPI + Uvicorn como backend de referencia, con `bitsandbytes` para carga en 8 bits; entornos documentados: Kaggle Notebooks, Jupyter, local y Hugging Face Spaces.
- Latencia y throughput: no disponibles; la model card indica que dependen del runtime, la memoria disponible y la aceleración hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ONYX-CODE-FIGMA | 1,5B | 32K (128K con YaRN) | Apache 2.0 | Hugging Face (137 descargas) |
| Qwen2.5-Coder 1.5B-Instruct | 1,5B | 32K (128K con YaRN) | Apache 2.0 | Hugging Face (ampliamente distribuido) |
| Modelos de generación de UI especializados | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas especializadas en generación de UI no está disponible en la información proporcionada. El modelo base Qwen2.5-Coder 1.5B-Instruct es el referente más cercano en arquitectura y tamaño, pero ONYX-CODE-FIGMA añade el pipeline de diseño y exportación multi-framework.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del ajuste fino; al heredar de Qwen2.5-Coder, pueden persistir sesgos del corpus de entrenamiento original.
- Riesgo de alucinación en la generación de estructuras de UI y código: el modelo puede producir componentes o APIs inexistentes, especialmente en frameworks con versiones cambiantes.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está garantizado.
- La ventana de contexto de 32K es amplia, pero la extensión a 128K con YaRN puede degradar la calidad si no se configura correctamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de Qwen2.5-Coder 1.5B-Instruct, cuya licencia también es Apache 2.0; conviene verificar la cadena de licencias en producción.
- El despliegue de referencia requiere `bitsandbytes` para carga en 8 bits; entornos sin soporte pueden necesitar otras estrategias de cuantización no documentadas.
- El proyecto tiene muy poca tracción (137 descargas, 0 likes) y la model card está más centrada en la aplicación que en el modelo; la documentación técnica del ajuste fino es escasa.
- Los límites del demo (12.000 caracteres de prompt, 4 imágenes, 5 MB por imagen) condicionan el uso en producción si se replica esa configuración.

## Enlaces

- Hugging Face: https://huggingface.co/ONYX-APP-AI/onyx-code-figma
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ONYX-APP/onyx_figma_code
- Paper Qwen2 (arxiv:2409.12186): https://arxiv.org/abs/2409.12186
- Paper Qwen2.5-Coder (arxiv:2407.10671): https://arxiv.org/abs/2407.10671
