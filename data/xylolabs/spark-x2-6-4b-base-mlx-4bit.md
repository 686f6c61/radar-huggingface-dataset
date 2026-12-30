# Xylolabs/Spark-X2.6-4B-Base-MLX-4bit

## Resumen

Spark-X2.6-4B-Base-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo base Spark-X2.6-4B-Base, publicado originalmente por XHToken y convertido por Xylolabs para ejecucion en Apple Silicon. El modelo resuelve el problema de desplegar un modelo de lenguaje de aproximadamente 4.000 millones de parametros en equipos Mac con memoria unificada limitada, reduciendo el peso del repositorio a 2,40 GB frente a los 4,37 GB de la variante de 8 bits.

La cuantizacion emplea una mezcla de precisiones (4, 6 y 8 bits) con escalas y sesgos en BF16 y un metodo denominado OBS (optimizacion de cuantizacion), que segun la model card mantiene una divergencia KL media de 0,03979 y una coincidencia top-1 del 89,26 % frente a la referencia BF16 en WikiText-2. El resultado es un checkpoint orientado a inferencia local en macOS mediante `mlx-lm`, con soporte declarado de hasta 32K tokens de contexto en configuraciones de 16 GB en adelante.

Su relevancia es practica: permite ejecutar generacion de texto conversacional en portatiles y equipos de escritorio Apple sin GPU dedicada, manteniendo una huella de memoria reducida y un formato nativo optimizado para el framework MLX de Apple. La licencia Apache-2.0 permite uso comercial sin las restricciones habituales de otros pesos de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (denominada spark2_5 en los tags); detalles internos no disponibles |
| Parametros totales | 4B segun el nombre del modelo; recuento de parametros no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8-bit affine, grupo 64) con normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card identifica el modelo como una cuantizacion de `XHToken/Spark-X2.6-4B-Base` (commit `ec7af5e1`), etiquetado como `spark2_5` en los tags de Hugging Face. El tag de arquitectura apunta a una familia de modelos propia del autor original, y el tag `custom_code` implica que la implementacion requiere codigo personalizado para cargarse. No se dispone de informacion publica en la documentacion proporcionada sobre el numero de capas, dimensiones de atencion, mecanismos de atencion alternativos, datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La parte especifica de esta publicacion es el proceso de cuantizacion: Xylolabs aplica una cuantizacion MLX mixta con precisiones de 4, 6 y 8 bits, agrupacion por bloques de 64 y un metodo etiquetado como OBS (posiblemente basado en reconstruccion de error, aunque no se detalla la implementacion). Las normas, escalas y sesgos se conservan en BF16 para minimizar la perdida de precision. Segun la model card, esta configuracion reduce la divergencia KL media en WikiText-2 a 0,03979 con un 89,26 % de coincidencia top-1 respecto al modelo BF16 de referencia, valores que se deterioran sustancialmente frente a la variante de 8 bits (KL de 0,00158 y 98,32 % top-1), lo que cuantifica el compromiso entre tamano y fidelidad.

## Capacidades

- Generacion de texto conversacional segun el pipeline declarado (`text-generation`, tag `conversational`).
- Inferencia local en Apple Silicon mediante MLX, con integracion directa con `mlx-lm`.
- Ventana de contexto de hasta 32K tokens en configuraciones de memoria compatibles.
- Es un modelo base (no instruct): no se documenta ajuste por instrucciones, modo de razonamiento explicito, tool calling ni soporte de agentes.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- **Asistentes conversacionales locales en macOS:** el modelo puede ejecutarse en MacBook Air o Mac mini con 16 GB de memoria unificada mediante `mlx-lm`, gestionando conversaciones multi-turno con hasta 32K tokens de contexto sin enviar datos a la nube.
- **Prototipado de aplicaciones de IA en entornos de desarrollo Apple:** ideal para integrar un modelo de 4B en herramientas nativas de macOS (apps Swift, scripts de productividad) usando el runtime MLX y la API de safetensors, reduciendo el coste frente a la variante 8-bit.
- **Generacion de texto offline:** redaccion, resumen y continuacion de documentos en entornos sin conectividad o con requisitos de privacidad, gracias a su huella de 2,40 GB de pesos.
- **Evaluacion de cuantizacion y estudios de calidad:** al ser una cuantizacion con metricas publicadas frente a 8-bit y BF16, sirve como referencia para analizar el impacto de la cuantizacion mixta 4/6/8-bit en modelos de 4B.
- **Fine-tuning o adaptacion posterior (LoRA) en entornos MLX:** al tratarse de un modelo base con peso reducido, puede servir como punto de partida para adaptaciones de bajo rango en dominios especificos, aunque no se documenta soporte oficial de entrenamiento para esta variante.
- **Ejecucion en CI/CD de proyectos macOS:** permite arrancar pruebas de generacion de texto en runners Apple Silicon con `mlx-lm` y verificar integraciones de API de forma reproducible.

## Benchmarks y rendimiento

Comparativa de divergencia KL media y coincidencia top-1 frente a la referencia BF16 del modelo, publicada en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, g=64, BF16 norms/scales/biases) | 2,40 GB | 0,03979 | 89,26 % | 0,02956 | 90,62 % |
| Xylolabs MLX 8-bit | 4,37 GB | 0,00158 | 98,32 % | 0,00067 | 98,87 % |

No se han publicado resultados de benchmarks de tareas genericas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores miden fidelidad de la cuantizacion frente a la referencia BF16, no rendimiento en tareas.

## Requisitos de hardware

- **VRAM/memoria unificada:** el checkpoint ocupa 2,40 GB en disco; con cache KV y overhead de runtime, la model card indica ajuste con 16 GB de memoria unificada en adelante, con contexto de 32K tokens.
- **Equipos certificados por la model card:** MacBook Air y Mac mini con 16 GB, MacBook Pro/Mac mini con 24-64 GB, Mac Studio y Mac Studio Ultra con 64-256 GB.
- **GPU dedicadas (A100, H100, RTX 4090):** no soportadas de forma nativa, ya que el formato MLX esta disenado para Apple Silicon; para GPUs NVIDIA/AMD seria necesario usar el modelo base `XHToken/Spark-X2.6-4B-Base` en otro runtime.
- **Opciones de despliegue:** `mlx-lm` (recomendado y documentado), con la alternativa `Xylolabs/Spark-X2.6-4B-Base-MLX-8bit` cuando se requiere mayor fidelidad.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Spark-X2.6-4B-Base-MLX-4bit | 4B (sin verificar) | 32K | KL 0,03979 / top-1 89,26 % en WikiText-2 frente a BF16 | Apache-2.0 | Hugging Face (MLX, safetensors) |
| Xylolabs Spark-X2.6-4B-Base-MLX-8bit | 4B (base) | 32K (segun hardware del autor original) | KL 0,00158 / top-1 98,32 % | Apache-2.0 | Hugging Face (MLX) |
| XHToken Spark-X2.6-4B-Base (BF16) | 4B | no disponible en la informacion | Referencia BF16 | no disponible en la informacion | Hugging Face |
| Otros modelos 4B en formato GGUF para Apple Silicon | 3-4B | variable | no disponible | variable | llama.cpp / Ollama |

No se dispone de datos para comparar frente a modelos de la misma categoria y tamano (Llama 3.2 3B, Qwen2.5 3B, Phi-3.5 mini, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- **Degradacion por cuantizacion:** la propia model card muestra una perdida notable respecto a 8-bit (top-1 del 89,26 % frente al 98,32 %; KL 0,03979 frente a 0,00158). Para aplicaciones sensibles a calidad exacta, la variante 8-bit es preferible.
- **Modelo base sin ajuste por instrucciones:** al ser un modelo base, no esta optimizado para seguir instrucciones, conversaciones estructuradas ni tool calling; el tag `conversational` no garantiza comportamiento instruct.
- **Idiomas:** no se documentan idiomas soportados; probablemente el entrenamiento sea predominantemente en ingles, pero esto no esta confirmado en la informacion disponible.
- **Dependencia de codigo personalizado:** el tag `custom_code` implica que puede requerir versiones especificas de `mlx-lm` o transformaciones de configuracion; conviene fijar versiones en produccion.
- **Exclusividad de plataforma:** al estar en formato MLX, solo es ejecutable en Apple Silicon con MLX; no funciona en GPU NVIDIA sin conversion a otro formato.
- **Licencia:** Apache-2.0 permite uso comercial, pero no cubre componentes de terceros no documentados mas alla del modelo base; revisar la licencia del modelo original `XHToken/Spark-X2.6-4B-Base` antes de uso comercial.
- **Riesgo de alucinacion:** no se han publicado evaluaciones de alucinacion, sesgos o seguridad en la informacion disponible.

## Enlaces

- [Repositorio en Hugging Face: Xylolabs/Spark-X2.6-4B-Base-MLX-4bit](https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit)
- [Modelo base original: XHToken/Spark-X2.6-4B-Base](https://huggingface.co/XHToken/Spark-X2.6-4B-Base)
- [Variante 8-bit: Xylolabs/Spark-X2.6-4B-Base-MLX-8bit](https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit)
- [Guia de ejecucion en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-mlx-4bit/)
- [Repositorio ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
