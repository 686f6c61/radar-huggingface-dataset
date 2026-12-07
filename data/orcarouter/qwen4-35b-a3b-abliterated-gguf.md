# orcarouter/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario orcarouter. Se trata de una variante "abliterated", es decir, una versión en la que se ha aplicado una técnica de edición de pesos para eliminar o atenuar el direccionamiento de rechazo aprendido durante el alineamiento, con el objetivo de reducir las negativas del modelo ante peticiones que el modelo base rechazaría. El resultado es un modelo orientado a generación de texto, razonamiento, código y flujos agénticos, sin las restricciones de seguridad típicas del alineamiento original.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales según los pesos en safetensors, aunque la nomenclatura comercial lo denomina "35B-A3B", lo que sugiere aproximadamente 35 mil millones de parámetros y alrededor de 3 mil millones activos por token. Está diseñado para razonamiento, código y uso agéntico, y soporta únicamente inglés y chino según los metadatos del repositorio.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo MoE de gran tamaño, una ventana de contexto presumiblemente amplia (no confirmada en la información disponible) y una licencia Apache 2.0 que permite uso comercial. La publicación en GGUF con cuantización mediante imatrix facilita el despliegue local con llama.cpp, y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según nomenclatura del modelo base |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (según denominación "A3B"; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantización asistida por imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repositorio | 64.0 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |
| Descargas | 228.587 |
| Likes | 779 |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), según se deduce de la nomenclatura "A3B" y de los tags del repositorio (moe). Los parámetros totales ascienden a 56.376.690.560, mientras que la designación comercial indica aproximadamente 35B de parámetros con unos 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño total. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La variante "abliterated" se obtiene mediante edición de pesos orientada a suprimir la dirección de rechazo aprendida en el alineamiento, una técnica que no requiere reentrenamiento completo y que preserva en gran medida las capacidades del modelo original. La cuantización GGUF se ha realizado con asistencia de imatrix, un método que calibra los factores de cuantización a partir de estadísticas de activación para minimizar la pérdida de calidad en precisiones reducidas. No se dispone de información sobre innovaciones adicionales como decodificación especulativa o atención lineal en este repositorio.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y resolución de problemas, según los tags del modelo base (reasoning).
- Generación de código y asistencia a programación (coding).
- Flujos agénticos y razonamiento multi-paso (agentic).
- Compatibilidad con endpoints OpenAI (tag endpoints_compatible), lo que permite integrarlo en gateways como OrcaRouter.
- Ejecución local mediante llama.cpp, con pesos en formato GGUF.
- Ausencia (o atenuación) de rechazos ante peticiones que el modelo base alineado rechazaría, por la edición abliterated.
- No se dispone de información sobre soporte de tool calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Asistencia a programación local: el modelo puede generar y explicar código en inglés y chino dentro de un entorno de desarrollo, ejecutándose con llama.cpp sobre hardware de consumo, lo que permite integrarlo en editores o scripts sin depender de una API externa.
- Automatización de tareas agénticas: gracias a su orientación agentic y a la compatibilidad con endpoints OpenAI, puede conectarse a gateways como OrcaRouter para orquestar cadenas de llamadas a herramientas y modelos en pipelines multi-paso.
- Investigación sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin el direccionamiento de rechazo, comparando respuestas frente al modelo base en tareas de evaluación de sesgos y negativas.
- Generación de contenido en chino e inglés: útil para redacción, resumen y traducción entre ambos idiomas en entornos donde se requiere ejecución local por privacidad.
- Prototipado de asistentes conversacionales: el formato GGUF y la licencia Apache 2.0 facilitan desplegar un chatbot multi-turno en servidores propios sin coste de licencia.
- Evaluación comparativa de cuantizaciones: al estar publicado con imatrix, sirve como referencia para medir la degradación de calidad entre distintos niveles de cuantización GGUF sobre un MoE grande.
- Procesamiento por lotes en local: con 64 GB de repositorio y pesos GGUF, puede ejecutarse en estaciones de trabajo con GPU de gran memoria para tareas de generación masiva sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 64.0 GB, por lo que la cuantización de mayor tamaño requiere al menos esa cifra de memoria (o memoria unificada) para cargarse completa. Las cuantizaciones de menor nivel reducen el requisito, pero no se especifican los niveles publicados.
- GPU recomendadas: para la cuantización completa, GPU con 80 GB (A100, H100) o configuraciones multi-GPU; para cuantizaciones reducidas, GPU de 24 GB (RTX 4090) o 48 GB (RTX 6000 Ada) podrían ser suficientes, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: probablemente solo en cuantizaciones muy agresivas y con memoria unificada (por ejemplo, Apple Silicon con 64 GB o más); no confirmado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por compatibilidad de endpoints, gateways OpenAI como OrcaRouter. No se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Gated en Hugging Face |
| Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors | Público en Hugging Face |
| Otras variantes abliterated de Qwen | No disponible | No disponible | Apache 2.0 (presumible) | GGUF / Safetensors | Variable |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La edición abliterated elimina o atenúa los rechazos de seguridad, por lo que el modelo puede generar contenido dañino, sesgado o ilegal sin filtros; su uso en producción requiere moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no confirmada; no debe asumirse una ventana amplia sin verificarla en la model card del modelo base.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante sin alineamiento recae en el desplegador.
- El tamaño del repositorio (64 GB) y los 56,4B de parámetros totales implican requisitos de memoria considerables incluso con cuantización.
- No se dispone de información sobre tool calling, visión ni modo de razonamiento explícito, por lo que no deben asumirse en integraciones agénticas.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OrcaRouter: https://www.orcarouter.ai/
- Documentación de OrcaRouter: https://docs.orcarouter.ai/introduction
- OrcaRouter-Lite (GitHub): https://github.com/Continuum-AI-Corp/OrcaRouter-Lite
