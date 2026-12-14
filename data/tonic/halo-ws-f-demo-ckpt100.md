# Tonic/halo-ws-f-demo-ckpt100

## Resumen

halo-ws-f-demo-ckpt100 es un checkpoint experimental publicado por el usuario Tonic en Hugging Face, construido a partir del modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo entrenado de forma convencional, sino de un artefacto de demostración de un pipeline de ensamblaje de pesos: se sustituyen bloques retenidos del modelo original por "payloads" emitidos por un adaptador denominado F (checkpoint 100). El autor lo describe explicitamente como una demostración del proceso de ensamblaje, no como un modelo reducido utilizable.

El modelo conserva la arquitectura y el tamaño del base: aproximadamente 4.022 millones de parametros (4B), pesos en formato safetensors y licencia Apache-2.0. La model card indica que la tasa de payloads validos del adaptador es del 0,0 %, de modo que los bloques sustituidos caen en fallback y la perplejidad sobre una porcion de WikiText-2 con semilla se mantiene identica (2,2779 antes y despues). Es decir, el checkpoint es funcionalmente equivalente al Qwen3-4B-Instruct-2507 original.

Su relevancia es acotada y de caracter metodologico: documenta un intento de manipulacion directa del espacio de pesos (weight space) en el marco de la White Circle Halo Competition (pista ft-hf, fecha limite diciembre de 2026). Para desarrolladores e investigadores es interesante como ejemplo de infraestructura de evaluacion y de trazabilidad de artefactos, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con terminos del modelo base aplicables a los pesos originales) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Dataset de entrenamiento | Tonic/halo-ws-data-ws3 (generado proceduralmente) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4B parametros. Este checkpoint no introduce cambios estructurales: el proceso consiste en reemplazar bloques de pesos retenidos por payloads generados por el adaptador F (checkpoint 100) y volver a ensamblar el modelo completo. El autor no detalla en la model card ni el numero de tokens de entrenamiento ni la composicion exacta del dataset, salvo que los datos se generaron de forma procedural para la competicion y que no se emplearon conjuntos de terceros.

El resultado del ensamblaje es que la tasa de payloads validos es 0,0 (error relativo 0,0), por lo que todos los bloques sustituidos recurren al fallback y el comportamiento del modelo coincide con el del base. La perplejidad sobre una porcion de WikiText-2 con semilla pasa de 2,2779 a 2,2779. No se documentan fases de RLHF, DPO ni innovaciones de decodificacion propias; cualquier capacidad de razonamiento o tool calling proviene integramente del Qwen3-4B-Instruct-2507 subyacente.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas propias de un modelo instruct de 4B parametros.
- Generacion de codigo, sujeta a las capacidades del base (no verificadas en este checkpoint).
- Soporte de tool calling y function calling segun las capacidades del base (no documentado de forma especifica en esta model card).
- Capacidades de agente y razonamiento multi-paso segun el base (no verificadas aqui).
- Multilingue limitado: la model card declara unicamente ingles.
- No incorpora vision, audio ni modo de razonamiento extendido propio; cualquier capacidad de este tipo depende del base.
- Valor demostrativo: sirve como artefacto reproducible del pipeline de ensamblaje de pesos de la competicion.

## Casos de uso

- Investigacion sobre manipulacion del espacio de pesos: el checkpoint permite reproducir y auditar el pipeline de ensamblaje de bloques descrito por el autor, comparando los pesos resultantes con los del base.
- Docencia y divulgacion de tecnicas de weight space: sirve como ejemplo tangible de sustitucion de bloques con fallback y de como medir el impacto con perplejidad sobre WikiText-2.
- Infraestructura de evaluacion de competiciones: util para probar arneses de evaluacion automatizados (como el sistema de resultados en vivo de la Halo Competition) y verificar la trazabilidad de commits y artefactos.
- Baseline de referencia para Qwen3-4B-Instruct-2507: al ser funcionalmente equivalente al base, puede usarse para comprobar que un pipeline de evaluacion reproduce los mismos numeros (perplejidad 2,2779 en la porcion sembrada de WikiText-2).
- Pruebas de carga y despliegue con transformers: con 4B parametros y pesos safetensors de 8,1 GB, es adecuado para validar pipelines de `AutoModelForCausalLM.from_pretrained` y entornos de inferencia compatibles con text-generation-inference.
- Prototipado de chat en ingles: para aplicaciones conversacionales simples en ingles donde se acepte el comportamiento del base y se quiera partir de un checkpoint con licencia Apache-2.0 declarada.
- Auditoria de licencias y procedencia: caso practico para estudiar la interaccion entre la licencia del modelo base y la licencia declarada del checkpoint derivado.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplejidad sobre una porcion de WikiText-2 con semilla:

| Metrica | Antes del ensamblaje | Despues del ensamblaje |
|---|---|---|
| Perplejidad WikiText-2 (porcion sembrada) | 2,2779 | 2,2779 |
| Tasa de payloads validos del adaptador F | no aplica | 0,0 (error relativo 0,0) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 12-16 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para inferencia en fp16/bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo indicado por el autor), text-generation-inference (etiqueta endpoints_compatible), y herramientas compatibles con safetensors como vLLM; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| halo-ws-f-demo-ckpt100 | 4,02B | no disponible | apache-2.0 | Checkpoint de demostracion de ensamblaje; equivalente funcional al base |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | segun model card del base | Modelo base; capacidades instruct completas |
| Alternativas de ~4B de otros fabricantes | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparacion con otras alternativas de la misma categoria no puede completarse con datos verificados a partir de la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte que el artefacto demuestra el pipeline de ensamblaje y no constituye todavia un modelo reducido utilizable.
- La tasa de payloads validos es 0,0: no se ha producido ninguna sustitucion efectiva de bloques, por lo que no hay ganancia medible respecto al base.
- El checkpoint es funcionalmente identico a Qwen3-4B-Instruct-2507; no aporta mejoras de calidad, tamano ni eficiencia.
- Riesgo de alucinacion y sesgos: los inherentes al modelo base Qwen3-4B-Instruct-2507; no han sido evaluados de forma especifica para este checkpoint.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no documentada en esta model card; debe consultarse la del modelo base.
- Licencia: el checkpoint se distribuye como Apache-2.0, pero los terminos del modelo base siguen aplicandose a los pesos originales; conviene revisarlos antes de un uso comercial.
- Los resultados de la competicion estan marcados como "en progreso" en la model card; no hay metricas finales publicadas.
- El modelo no debe emplearse como base de produccion sin una evaluacion propia, dado su caracter demostrativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-demo-ckpt100
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset declarado: https://huggingface.co/datasets/Tonic/halo-ws-data-ws3
- Repositorio de resultados de la competicion: https://huggingface.co/Tonic/halo-demo-v1
- Repositorio del proyecto (referenciado en la model card): Josephrp/halo-1, rama `submission`
