# Yahya308/Mini-Intelligence

## Resumen

Mini Intelligence v2 es un enrutador de consultas (query router) de pequeno tamano desarrollado por Yahya308 como parte de un proyecto de fin de grado sobre enrutamiento de LLM. Dada una consulta en ingles, estima para cada uno de 20 modelos de lenguaje abiertos de aproximadamente 7-9B parametros la probabilidad de responderla correctamente, selecciona el de mayor puntuacion y devuelve las 20 probabilidades para que el llamante decida a que modelo enviar la consulta.

Tecnicamente es un fine-tune completo del encoder ingles Laya (ModernBERT-large, 28 capas, unos 395M parametros) al que se le anade una cabeza de prediccion de 20 salidas. El modelo no genera texto: es un clasificador multi-etiqueta que actua como componente de orquestacion dentro de sistemas multi-modelo. Se entreno sobre resultados registrados por LLMRouterBench y se publica bajo licencia Apache 2.0 con pesos completos en safetensors.

Su relevancia actual reside en que permite enrutar peticiones entre modelos de un pool heterogeneo sin invocar cada candidato, reduciendo coste y latencia en infraestructuras que sirven varios LLM. La version 2.0.0 supone un fine-tune completo frente al LoRA de rango 8 de la v1, con una mejora modesta pero consistente en las metricas oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con cabeza de clasificacion |
| Parametros totales | 394.781.696 (encoder 394.781.696; cabeza 135.828) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 423 tokens de consulta (211 primeros + 212 ultimos si excede) |
| Tipos de cuantizacion | No disponible (entrenado y publicado en float32; bfloat16 opcional en GPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModernBERT estandar + head.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya`, un encoder ModernBERT-large en ingles de 28 capas y unos 395M parametros. Sobre la representacion CLS tras la normalizacion final del encoder se aplica una cabeza secuencial: LayerNorm, capa lineal de 1024 a 128, GELU, dropout 0.1 y capa lineal de 128 a 20, seguida de una sigmoide que produce una probabilidad independiente por candidato (clasificacion multi-etiqueta). La entrada es unicamente el texto de la consulta, con el token de mascara del tokenizador sustituido por un espacio; si la consulta supera 423 tokens se toman los 211 primeros y los 212 ultimos.

El entrenamiento consistio en un fine-tune completo de todos los parametros del encoder (incluidos los embeddings) mas la cabeza, sobre resultados de exito/fracaso registrados por LLMRouterBench para 20 modelos candidatos de 7-9B parametros. En el registro experimental del proyecto esta version corresponde al experimento E07-A. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de una tarea de clasificacion supervisada, lo esperable es entrenamiento supervisado con etiquetas de resultado, pero este punto no se confirma.

## Capacidades

- Estimacion de probabilidad de exito por modelo: devuelve 20 puntuaciones (una por candidato del pool) ante una consulta en ingles.
- Seleccion de modelo: politicas `raw` (mayor probabilidad predicha) y `gated` (fallback a Qwen3-8B si el margen no se supera; en este checkpoint el margen es 0.0, por lo que `gated` equivale a `raw`).
- Clasificacion multi-etiqueta sobre representacion CLS de un encoder ModernBERT.
- Ejecucion ligera: inferencia en float32 sobre CPU o CUDA, con autocast bfloat16 opcional en GPU.
- Verificacion de integridad: el paquete oficial comprueba el SHA-256 de cada archivo descargado antes de cargarlo.
- Integracion via `transformers` puro (ModernBertModel + cabeza) o mediante el paquete `mini-intelligence`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un enrutador.

## Casos de uso

- Enrutamiento en infraestructuras multi-modelo: dado un pool de LLM de 7-9B, el router estima cual respondera mejor a cada consulta y evita invocar todos los candidatos, reduciendo coste y latencia agregada.
- Pasarela de inferencia (LLM gateway): integrado en un proxy que recibe peticiones de multiples aplicaciones y decide a que backend enviar cada una segun la prediccion de exito.
- Optimizacion de coste en produccion: dirigir consultas sencillas a modelos mas economicos del pool y reservar los mas capaces para las que el router puntua alto en ellos.
- Enrutamiento por dominio de tarea: el router aprende patrones de exito por tipo de consulta (codigo, matematicas, redaccion) y selecciona el modelo historicamente mas fiable para esa categoria.
- Investigacion en LLM routing: como checkpoint reproducible (E07-A) para comparar politicas de enrutamiento, estudiar calibracion de probabilidades y evaluar estrategias de fallback.
- Componente de sistemas de ensemble o cascada: usar las 20 probabilidades como senal para decidir si se consulta un segundo modelo o se acepta la respuesta del primero.
- Filtrado previo en pipelines de evaluacion: puntuar consultas antes de enviarlas a un banco de pruebas para dirigirlas al modelo mas adecuado y reducir ejecuciones innecesarias.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas internas del proyecto, comparando v1 y v2 sobre las 5 splits oficiales y sobre ARC-Challenge retenido:

| Metrica | v1.0.0 | v2.0.0 |
|---|---|---|
| Media sobre 5 splits oficiales, Sample-Avg | 70,10% | 70,78% |
| Media sobre 5 splits oficiales, Dataset-Avg | 71,35% | 72,40% |
| ARC-Challenge (retenido, checkpoint publicado) | 93,69% | 94,03% |

No se han publicado resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, lo cual es coherente con la naturaleza del modelo: no es un generador de texto sino un clasificador de enrutamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en float32 (394,8M parametros x 4 bytes) mas overhead de activaciones; en bfloat16, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; funciona en CPU sin problema por el reducido tamano.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU o CPU.
- Opciones de despliegue: `transformers` (ModernBertModel), paquete oficial `mini-intelligence`, y potencialmente Text Embeddings Inference (el tag `text-embeddings-inference` aparece en el repositorio, aunque no se detalla soporte oficial).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano y la ventana de 423 tokens se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de enrutamiento en la informacion proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Mini Intelligence v2 | 394,8M | 423 tokens | Enrutamiento multi-etiqueta | Apache 2.0 |
| Laya (base) | ~395M | No disponible | Encoder de texto | No disponible |
| v1.0.0 (version previa) | 165.012 entrenables (LoRA) | 423 tokens | Enrutamiento | Apache 2.0 |

No disponible para comparativas con otros routers publicos.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado exclusivamente en consultas en ingles; su uso con otros idiomas no esta validado.
- Pool fijo de 20 modelos de 7-9B: las predicciones solo son validas para los candidatos concretos con los que se entreno; no generaliza a otros modelos sin reentrenamiento.
- Ventana de 423 tokens con truncamiento head-and-tail: consultas muy largas pierden el contenido intermedio, lo que puede degradar la prediccion.
- Riesgo de calibracion imperfecta: las probabilidades son estimaciones de exito, no garantias; un modelo con mayor probabilidad predicha puede fallar en la practica.
- Politica `gated` inoperante en este checkpoint: el margen elegido es 0.0, por lo que no hay fallback efectivo a Qwen3-8B; se mantiene solo por compatibilidad con v1.
- Modelo de investigacion (proyecto de fin de grado): no hay evidencia de validacion en produccion a gran escala ni de mantenimiento a largo plazo.
- Sin capacidades generativas: no puede usarse como LLM, solo como componente de enrutamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Laya y de los 20 modelos del pool antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Yahya308/Mini-Intelligence
- Repositorio GitHub (codigo, CLI y herramientas de verificacion): https://github.com/yahya308/Mini-Intelligence
- Tag v2.0.0: https://github.com/yahya308/Mini-Intelligence/tree/v2.0.0
- Tag v1.0.0: https://github.com/yahya308/Mini-Intelligence/tree/v1.0.0
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- LLMRouterBench: https://github.com/ynulihao/LLMRouterBench
