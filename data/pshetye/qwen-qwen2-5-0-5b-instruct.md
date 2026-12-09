# pshetye/Qwen-Qwen2.5-0.5B-Instruct

## Resumen

Este repositorio es un espejo no modificado de Qwen/Qwen2.5-0.5B-Instruct, el modelo instructivo de 0,5 mil millones de parametros desarrollado por Alibaba Qwen. El autor del repositorio (pshetye) lo replica byte a byte para que la plataforma TinyBench.Tools pueda descargar los ficheros de forma fiable, verificando cada uno con SHA-256. No introduce ningun cambio en pesos, tokenizador ni configuracion.

El modelo original pertenece a la familia Qwen2.5, una serie de transformers decoder-only densos entrenados por Alibaba Cloud. La variante de 0,5B esta pensada para entornos con recursos muy limitados: inferencia en CPU, dispositivos edge, prototipado rapido y tareas de generacion de texto o clasificacion donde el coste computacional es critico. Su ventana de contexto nativa es de 32.768 tokens, ampliable mediante configuracion, y soporta instrucciones conversacionales con plantilla ChatML.

La relevancia de este repositorio concreto es logistica mas que tecnica: actua como copia de referencia para benchmarks y pipelines de evaluacion que necesitan una fuente estable y verificable del modelo. Para cualquier uso real conviene acudir al repositorio oficial de Qwen, que incluye la model card completa, los pesos en safetensors y las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 0,5 mil millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (nativo en Qwen2.5; no confirmado en esta copia) |
| Tipos de cuantizacion | no disponible en este repositorio; el original ofrece safetensors y variantes GGUF/AWQ en repositorios separados |
| Idiomas soportados | no disponible en esta ficha; Qwen2.5 declara soporte multilingue amplio en su model card oficial |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (tag `onnx` en el repositorio) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la generacion Qwen2.5, con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens compartidos con la cabeza de salida. La variante de 0,5B emplea 24 capas, 14 cabezas de atencion y 2 cabezas KV (GQA), con una dimension oculta de 896 y un vocabulario de aproximadamente 151.000 tokens. Estos datos corresponden a la arquitectura publica de Qwen2.5-0.5B; esta copia no los modifica.

El entrenamiento original combina preentrenamiento sobre un corpus multilingue de billones de tokens con un pipeline posterior de ajuste supervisado (SFT) y optimizacion por preferencias (DPO) para alinear el comportamiento instructivo. Qwen2.5 introduce mejoras en la calidad de los datos, mayor cobertura de codigo y matematicas, y un formato de chat ChatML con soporte para system prompt. Esta copia no aporta informacion adicional sobre el dataset ni sobre hiperparametros.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento basico y respuesta a instrucciones directas.
- Generacion de codigo en lenguajes populares, limitada por el tamano del modelo.
- Aritmetica y problemas matematicos sencillos.
- Soporte de system prompt para definir rol y restricciones.
- Capacidad multilingue heredada de Qwen2.5 (no verificada en esta copia).
- No se ha confirmado soporte de tool calling, function calling ni modo thinking en esta variante de 0,5B.
- No dispone de vision ni audio.

## Casos de uso

- Clasificacion y etiquetado de texto a gran escala: el modelo cabe en CPU y permite procesar lotes de documentos con latencia aceptable, útil para moderacion o enrutamiento de tickets.
- Prototipado de asistentes conversacionales: sirve para validar flujos de chat multi-turno antes de migrar a modelos mayores, gracias a su plantilla ChatML y su bajo coste.
- Generacion de respuestas cortas en entornos edge: puede desplegarse en dispositivos con poca memoria para autocompletar formularios o generar mensajes plantilla.
- Extraccion de informacion estructurada: con prompts adecuados puede transformar texto libre en JSON simple, aunque requiere validacion posterior por su tasa de error.
- Evaluacion y benchmarking: este repositorio existe precisamente para alimentar suites de evaluacion (TinyBench) con una copia verificable del modelo.
- Filtrado previo en pipelines RAG: puede puntuar o resumir fragmentos recuperados antes de pasarlos a un modelo mayor, reduciendo coste.
- Educacion y experimentacion: modelo ligero para ensenar fundamentos de inferencia, cuantizacion y despliegue sin necesidad de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta copia no incluye metricas; para datos oficiales de MMLU, HumanEval, GSM8K u otros, consultese la model card del repositorio original de Qwen.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 1 GB para pesos mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 4 bits: por debajo de 0,5 GB, apta para GPUs integradas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) funciona con holgura; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU consumer y en CPU: es viable en Raspberry Pi 4/5 y en portatiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, ONNX Runtime (tag `onnx` presente) y Transformers con PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada; en CPU se espera un throughput bajo (decenas de tokens por segundo como maximo) y en GPU consumer cientos de tokens por segundo, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este) | 0,5B | 32.768 (segun original) | Apache-2.0 | HF oficial y espejos |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache-2.0 | HF oficial |
| SmolLM2-360M-Instruct | 0,36B | 8.192 | Apache-2.0 | HF oficial |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community License | HF oficial |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos: al ser una copia del modelo original, hereda los sesgos de sus datos de entrenamiento, no documentados en esta ficha.
- Alucinacion: con solo 0,5B de parametros, la tasa de respuestas factualmente incorrectas es alta; no debe usarse sin verificacion en dominios sensibles.
- Contexto: aunque el original declara 32.768 tokens, en la practica el modelo pequeno degrada la coherencia en ventanas largas.
- Idiomas: el soporte multilingue no esta verificado en esta copia; el rendimiento en castellano sera limitado.
- Licencia: Apache-2.0 permite uso comercial, pero el autor de esta copia no ofrece garantias; consultese la licencia del repositorio original.
- Produccion: no recomendado para tareas que requieran razonamiento complejo, tool calling fiable o precision matematica.
- Este repositorio tiene 0 descargas y 0 likes; su unico proposito es servir de espejo para TinyBench, no de distribucion principal.

## Enlaces

- Repositorio espejo: https://huggingface.co/pshetye/Qwen-Qwen2.5-0.5B-Instruct
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775
- TinyBench.Tools: https://tinybench.tools
