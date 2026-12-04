# RJaat/qwen3-4b-web-extract-lora

## Resumen

qwen3-4b-web-extract-lora es un adaptador LoRA sobre el modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario RJaat para la competicion White Circle Halo Competition (pista `ft-hf`). Su proposito es convertir texto desestructurado de paginas web reales en JSON valido segun un esquema dado, cubriendo tres familias de extraccion: producto, oferta de empleo y receta. El adaptador se ejecuta localmente, sin llamadas a API por consulta, lo que lo hace adecuado para pipelines de extraccion a escala.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.000 millones de parametros con licencia Apache 2.0. El adaptador anade aproximadamente 0,3 GB de pesos LoRA (r=64, alpha=128 sobre todos los modulos de proyeccion) y se entrena mediante GRPO offline con una recompensa verificable que combina validez de esquema, F1 de campos y tasa de fabricacion. Segun la model card, mejora el F1 del modelo base de 0,639 a 0,838 en paginas reales y de 0,625 a 0,778 en un conjunto dificil con dominios no vistos.

La relevancia actual reside en que demuestra que el ajuste fino con recompensas verificables (GRPO) sobre un modelo pequeno puede alcanzar tasas de validez de esquema del 100% con una tasa de fabricacion inferior al 1% en una tarea de extraccion estructurada, manteniendo intacta la capacidad general del modelo base (0,925 en la comprobacion de habilidad general, identica antes y despues del ajuste).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (modelo base) + adaptador LoRA de ~0,3 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. La configuracion LoRA usa r=64 y alpha=128 sobre todos los modulos de proyeccion. El entrenamiento emplea GRPO (Group Relative Policy Optimization) offline con una recompensa verificable implementada en biblioteca estandar: `0.4·schema_valid + 0.5·field_F1 − 0.1·fabrication`. Se usaron 374 prompts con 8 completaciones muestreadas cada uno, 3 epocas y una tasa de aprendizaje de 2e-6 con schedule constante.

Los datos de entrenamiento combinan 115 paginas web reales (obtenidas con Firecrawl, de 7 sitios distintos) y 350 ejemplos sinteticos. Las etiquetas de referencia (gold labels) se generaron con gpt-oss-20b y gpt-oss-120b via OpenRouter, con validacion de esquema y verificacion de valores. Ademas, se puntuaron 4.488 completaciones con las politicas de honestidad de White Circle, de las cuales 173 fueron marcadas. El dataset asociado es RJaat/web-extract-v1. La innovacion principal es el uso de recompensas verificables y deterministas para una tarea de extraccion estructurada, lo que permite optimizar directamente la validez del esquema y penalizar la fabricacion de datos.

## Capacidades

- Extraccion estructurada de texto web a JSON valido segun un esquema proporcionado.
- Tres familias de esquema soportadas: producto, oferta de empleo y receta.
- Generacion de JSON con tasa de validez de esquema de 1,000 en todos los conjuntos de extraccion evaluados.
- Baja tasa de fabricacion (≤ 1%) gracias a la penalizacion explicita en la recompensa.
- Ejecucion local sin dependencia de API por consulta.
- Mantenimiento de la capacidad general del modelo base (0,925 en la comprobacion de 40 items, identica antes y despues del ajuste).
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (heredado potencialmente del modelo base, pero no confirmado para el adaptador).
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Extraccion de fichas de producto en comercio electronico: el adaptador recibe el texto de una pagina de producto y un esquema JSON y devuelve los campos estructurados (precio, nombre, especificaciones) con alta validez de esquema, lo que permite alimentar catalogos y motores de busqueda sin intervencion manual.
- Agregacion de ofertas de empleo: se puede procesar texto de portales de empleo para extraer titulo, empresa, ubicacion, salario y requisitos en JSON, facilitando la construccion de bases de datos de ofertas normalizadas.
- Digitalizacion de recetas culinarias: extrae ingredientes, cantidades, pasos y tiempos de cocina desde paginas web de recetas, util para aplicaciones de cocina o generacion de bases de datos nutricionales.
- Pipelines de scraping a escala: al ejecutarse localmente y sin coste por llamada, el adaptador puede integrarse en un pipeline de scraping que procese miles de paginas por hora en hardware modesto, reduciendo costes frente a APIs de modelos grandes.
- Enriquecimiento de datos para RAG: la salida JSON valida y verificada puede usarse como metadatos estructurados en sistemas de recuperacion aumentada, mejorando la precision de las busquedas sobre contenido web.
- Validacion de calidad de datos: la tasa de fabricacion inferior al 1% y la validez de esquema del 100% permiten usar el adaptador como paso de verificacion en pipelines de limpieza de datos, marcando registros que no cumplen el esquema.
- Prototipado rapido de extraccion en entornos con restricciones de privacidad: al no requerir llamadas externas, es adecuado para procesar documentos sensibles en infraestructura propia.

## Benchmarks y rendimiento

| Conjunto de evaluacion | F1 modelo base | F1 con adaptador |
|---|---|---|
| real v1 (26 paginas) | 0,639 | 0,838 |
| real v2 dificil (75 paginas, dominios no vistos) | 0,625 | 0,778 |
| generador sintetico (120 items) | 0,911 | 0,991 |
| items nuevos, semilla 4242 (120 items) | 0,910 | 0,991 |
| habilidad general (comprobacion de 40 items) | 0,925 | 0,925 |

Tasa de validez de esquema: 1,000 en todos los conjuntos de extraccion. Tasa de fabricacion: ≤ 1%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo denso de 4.000 millones de parametros en precision FP16 requiere aproximadamente 8 GB de VRAM solo para los pesos, mas el adaptador LoRA (~0,3 GB) y el espacio para el contexto.
- GPU recomendadas: no especificadas en la model card. Por tamano, cabria en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 (16 GB o mas), asi como en A100, H100 y L40S para despliegue en produccion.
- Cabe en GPU de consumo: probablemente si, en modelos con 12-16 GB de VRAM o mas, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: el adaptador se carga con la libreria PEFT y transformers. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador especifico; al ser un adaptador PEFT sobre un modelo transformers, seria compatible con servidores que soporten PEFT, pero no se confirma.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador es especifico para una competicion y una tarea concreta (extraccion estructurada web en tres familias de esquema), por lo que las alternativas directas serian otros adaptadores o modelos ajustados para extraccion de datos, de los cuales no se aportan datos.

| Modelo | Parametros | Contexto | F1 extraccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-web-extract-lora | 4.000 M + LoRA | no disponible | 0,838 (real v1) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | 0,639 (real v1) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para tres familias de esquema (producto, empleo, receta); su rendimiento en otros esquemas no esta documentado y probablemente sea inferior.
- El idioma soportado es unicamente el ingles; el rendimiento en paginas en castellano u otros idiomas no se ha evaluado.
- Aunque la tasa de fabricacion es baja (≤ 1%), no es cero; en produccion conviene validar las salidas con un verificador de esquema independiente.
- El modelo base Qwen3-4B-Instruct-2507 puede heredar sesgos de sus datos de entrenamiento; el adaptador no los corrige y puede amplificarlos en el dominio de extraccion.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador se distribuye sin garantias y con solo 5 descargas y 0 likes en el momento de la ficha, lo que indica poca validacion por parte de la comunidad.
- El enlace al writeup aparece como marcador de posicion (`<PLACEHOLDER_WRITEUP>`) en la model card, por lo que no hay documentacion adicional publicada.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta la planificacion de capacidad en produccion.
- El adaptador se entreno con etiquetas generadas por gpt-oss-20b/120b; si esos modelos cometieron errores sistematicos, el adaptador podria reproducirlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RJaat/qwen3-4b-web-extract-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/RJaat/web-extract-v1
- Repositorio de la competicion (referenciado en la model card, ruta `extraction/`): no disponible como URL directa en la informacion proporcionada
- Writeup: no disponible (marcador de posicion en la model card)
