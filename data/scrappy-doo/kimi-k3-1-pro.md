# Scrappy-Doo/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de pesos abiertos, nativamente multimodal y orientado a agentes, desarrollado por Moonshot AI. Se presenta como el modelo mas capaz de la clase 3T de la compania hasta la fecha y como el primer miembro de la serie K3.1. Deriva de Kimi K3 mediante un post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios de aplicacion, lo que se traduce en mejoras sustanciales en programacion, creacion 3D, investigacion financiera, exactitud factual y capacidades agenticas.

Tecnicamente es un transformer de tipo Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104.000 millones de parametros activos por token. La pila tiene 93 capas, con una capa densa y una composicion de atencion hibrida formada por 69 capas KDA (Kimi Delta Attention) y 24 capas Gated DSA (DeepSeek Sparse Attention, segun la nomenclatura habitual del campo). El modelo ofrece una ventana de contexto de un millon de tokens y un vocabulario de 160.000 entradas.

Su relevancia actual reside en la combinacion de escala masiva con un contexto de 1M tokens y capacidades multimodales (entrada de imagen y texto) en un unico modelo de pesos abiertos, lo que lo situa en la liga de los grandes modelos frontera accesibles para despliegue propio o via API. El repositorio de Hugging Face ocupa 1,56 TB y los pesos se distribuyen en formato safetensors con compresion de tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida KDA + Gated DSA |
| Parametros totales | 2,8 billones (2.780.110.363.392 segun safetensors) |
| Parametros activos | 104.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (compressed-tensors); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (licencia propia, etiquetada como "other") |
| Formato de pesos | safetensors (con compressed-tensors) |
| Capas totales | 93 (1 densa) |
| Composicion de atencion | 69 KDA + 24 Gated DSA |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza de indice DSA | 128 |
| Cabezas de indice DSA | 32 |
| Top-K de indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 1561,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 93 capas con una unica capa densa y una atencion hibrida que combina 69 capas KDA con 24 capas Gated DSA. La atencion DSA emplea 32 cabezas de indice de dimension 128 y un top-K de 2048, lo que sugiere un mecanismo de atencion dispersa sobre el contexto largo. La capa MoE usa 896 expertos con 16 seleccionados por token mas 2 expertos compartidos, sobre una dimension latente de 3584 y una dimension oculta por experto de 3072. La dimension oculta de atencion es 7168 con 96 cabezas.

El entrenamiento parte de Kimi K3 y aplica un post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream, segun la model card. No se detalla en la informacion disponible el numero de tokens de preentrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas como RLHF o DPO de forma separada. La model card menciona mejoras en exactitud factual y capacidades agenticas, lo que es coherente con un post-entrenamiento orientado a refuerzo. Tampoco se especifican innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento general en conversaciones multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), lo que permite tareas de comprension de imagenes combinadas con lenguaje.
- Programacion y generacion de codigo, con mejoras declaradas en el post-entrenamiento.
- Creacion 3D, segun la model card.
- Investigacion financiera y analisis de dominios especializados.
- Capacidades agenticas: razonamiento multi-paso y ejecucion de tareas encadenadas.
- Soporte de tool calling / function calling, coherente con su orientacion agentica (no se detalla el formato exacto en la informacion disponible).
- Contexto de 1M tokens para documentos y conversaciones muy largas.
- Exactitud factual mejorada respecto a Kimi K3, segun el autor.
- Soporte multilingue: no disponible el desglose de idiomas.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes anuales, expedientes o bases de codigo completas y responder preguntas sobre ellos sin fragmentacion.
- Agentes autonomos de software: su soporte de tool calling y razonamiento multi-paso permite integrarlo en pipelines que planifican, ejecutan comandos y verifican resultados en entornos de CI/CD.
- Generacion y revision de codigo en produccion: puede asistir en la escritura de parches, revision de pull requests y generacion de pruebas, aprovechando su capacidad de contexto largo para considerar el repositorio completo.
- Investigacion financiera asistida: extraccion de metricas, comparacion de estados financieros y resumen de informes con exactitud factual mejorada, adecuado para equipos de analisis.
- Atencion al cliente compleja: gestion de conversaciones multi-turno con historial largo y acceso a herramientas internas mediante function calling.
- Creacion 3D y modelado asistido: generacion de descripciones, estructuras y flujos de trabajo para herramientas de modelado 3D, segun la capacidad declarada por el autor.
- Analisis de imagenes con contexto textual: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones en lenguaje natural.
- Despliegue via API compatible con endpoints: la etiqueta endpoints_compatible facilita su integracion en plataformas que ya consumen APIs de tipo OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2,8 billones de parametros totales y pesos en 8-bit, el peso del modelo ronda los 2,8 TB, por lo que la inferencia requiere agregacion de memoria en multiples nodos.
- GPU recomendadas: no se especifican en la informacion disponible. Por el volumen de pesos, se necesitarian clusters con GPUs de alta capacidad (H100/H200 o equivalentes) y parallelism tensor/pipeline.
- Cabe en consumer GPU: no. El tamano del repositorio (1561,4 GB) y los parametros totales lo impiden en GPUs de consumo.
- Opciones de despliegue: transformers (libreria declarada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible; llama.cpp y Ollama no son viables por el tamano.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8 T | 104 B | 1M | kimi-k3.1-pro (other) | Pesos abiertos en HF, API |
| Kimi K3 (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma clase, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; como modelo entrenado a gran escala, es previsible que herede sesgos de sus datos, pero no hay datos concretos.
- Riesgo de alucinacion: la model card declara mejoras en exactitud factual, pero no se aportan tasas ni evaluaciones que lo cuantifiquen; debe verificarse en produccion.
- Limitaciones de contexto o idioma: el contexto es de 1M tokens, pero no se detalla el rendimiento en esa longitud ni los idiomas soportados.
- Restricciones de licencia: la licencia es propia ("kimi-k3.1-pro", etiquetada como "other"); es imprescindible revisar el texto de la licencia antes de un uso comercial, ya que no es una licencia estandar de codigo abierto.
- Requisitos de infraestructura: el tamano de 1,56 TB y los 2,8 T de parametros hacen inviable el despliegue en hardware de consumo; el coste de inferencia es muy elevado.
- Formato de pesos: solo se declara safetensors con compressed-tensors en 8-bit; no hay confirmacion de variantes GGUF u otras para entornos ligeros.
- Trazabilidad: el repositorio aparece publicado por el usuario "Scrappy-Doo" y no por la organizacion oficial de Moonshot AI, con 0 descargas y 0 likes; conviene verificar la procedencia y la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scrappy-Doo/Kimi-K3.1-Pro
- Organizacion oficial en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Web de Kimi: https://www.kimi.ai
- Web de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
