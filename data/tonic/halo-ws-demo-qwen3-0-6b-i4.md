# Tonic/halo-ws-demo-qwen3-0.6b-i4

## Resumen

Tonic/halo-ws-demo-qwen3-0.6b-i4 es un checkpoint derivado de Qwen/Qwen3-0.6B publicado por el usuario Tonic en el contexto de la White Circle Halo Competition (Track 2, modalidad ft-hf). No se trata de un modelo entrenado desde cero ni de un ajuste fino convencional: es una demostración de codificación verificada en el espacio de pesos (weight-space encoding), en la que las matrices de pesos 2-D del modelo base se comprimen a int4 con bloques de 64 elementos y escalas en fp32, almacenadas junto a un fichero quant_meta.json para su descompresión. El modelo base es Qwen3-0.6B, un transformer denso de la familia Qwen3 con licencia Apache 2.0.

El interés de esta ficha es doble. Por un lado, documenta una técnica de cuantización post-entrenamiento con verificación de integridad (pin=true) que reduce el tamaño del checkpoint de 1503,3 MB a 997,6 MB (un 66,4 % del original) con una degradación de perplejidad de +0,2998 sobre una porción de WikiText-2 con semilla fija (de 3,6111 a 3,9108), dentro del margen de guarda de 0,5. Por otro, es un artefacto de competición con un alcance deliberadamente limitado: la propia model card reconoce que la capacidad de emisión (emit-skill) aún no ha sido demostrada por un modelo entrenado y que el checkpoint se construyó con el esquema de referencia verificado por el verificador.

Conviene subrayar que el número de parámetros reportado en safetensors (751.632.384) no coincide con el de Qwen3-0.6B nominal (0,6 mil millones), lo que refleja la estructura de almacenamiento cuantizado (códigos int8 más escalas fp32) en lugar de pesos en punto flotante de precisión completa. El repositorio ocupa 1,0 GB y acumula 406 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-0.6B); checkpoint cuantizado int4 con bloques de 64 y escalas fp32 |
| Parametros totales | 751.632.384 (según safetensors, incluye códigos y escalas del esquema cuantizado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-0.6B soporta contexto largo, pero el valor concreto no se detalla en la model card) |
| Tipos de cuantizacion | int4 con block=64 y pin=true; códigos int8 + escalas fp32 en model.safetensors + quant_meta.json; descompresión mediante q*scale por bloque |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con quant_meta.json asociado); librería transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer denso decoder-only de la familia Qwen3. Sobre esa base, este checkpoint no aplica un entrenamiento adicional en el sentido habitual, sino una codificación en el espacio de pesos: todas las matrices 2-D se cuantizan a 4 bits con bloques de 64 elementos, se fijan (pin=true) y se almacenan como códigos int8 acompañados de escalas fp32, más un fichero de metadatos que permite reconstruir los pesos originales multiplicando cada código por su escala de bloque. La model card indica que el checkpoint es un LoRA/adapter o un ajuste fino completo producido por Halo (herramienta del repositorio whitecircle/halo) dentro de la competición, sin copiar pesos de otras entregas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La evaluación se realizó sobre una porción de 256 muestras del test de WikiText-2 con semilla fija, y el comando de reproducción es `python -m competition.ws_demo`, que regenera las mediciones de tamaño y perplejidad. La innovación técnica destacable es el propio esquema de codificación verificada con control de deriva de perplejidad (guarda de 0,5), más que cualquier modificación arquitectónica del transformer.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-0.6B.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo (0,6 mil millones de parámetros).
- Generación de código y matemáticas a nivel introductorio, sin garantías de robustez en tareas complejas.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no confirmado; la model card señala que la emit-skill no ha sido demostrada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles; el checkpoint es exclusivamente de generación de texto.

## Casos de uso

- Evaluación de técnicas de cuantización: sirve como referencia reproducible para medir la degradación de perplejidad de un esquema int4 con bloques de 64 frente al modelo base, gracias al comando de reproducción incluido y a la porción de WikiText-2 con semilla fija.
- Investigación en compresión de pesos: útil para estudiar el equilibrio entre tamaño de checkpoint (997,6 MB frente a 1503,3 MB) y calidad, y para comparar esquemas de codificación verificada con pin.
- Despliegue en entornos con memoria muy limitada: al ocupar menos de 1 GB, puede cargarse en GPUs de gama baja o incluso en CPU para prototipos de generación de texto sin requisitos de alta calidad.
- Docencia y demostraciones: modelo pequeño y ligero para ilustrar el funcionamiento de un transformer cuantizado y el proceso de descompresión q*scale por bloque.
- Pruebas de integración con transformers y text-generation-inference: el checkpoint declara compatibilidad con endpoints, lo que permite validar pipelines de servicio antes de escalar a modelos mayores.
- Generación de texto auxiliar en aplicaciones de bajo riesgo: borradores, resúmenes cortos o respuestas plantilla donde la latencia y el coste importan más que la precisión factual.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las mediciones de tamaño y perplejidad del propio esquema de cuantización:

| Metrica | Modelo base (referencia) | Checkpoint cuantizado | Delta |
|---|---|---|---|
| Tamano del checkpoint | 1503,3 MB | 997,6 MB (66,4 %) | -505,7 MB |
| Perplejidad en WikiText-2 (256 muestras, semilla fija) | 3,6111 | 3,9108 | +0,2998 (dentro de la guarda de 0,5) |
| Emit-skill check | No superado (rel=None) | No demostrado | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el formato cuantizado actual (repo de 1,0 GB); en fp16 el modelo base de 0,6 mil millones de parámetros requeriría aproximadamente 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o RTX 4090 pueden ejecutarlo con holgura. Para servicio en producción, una A100 o H100 estarían sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible); la compatibilidad con llama.cpp, Ollama o vLLM no está confirmada en la información disponible, dado el esquema de cuantización propietario con quant_meta.json.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tonic/halo-ws-demo-qwen3-0.6b-i4 | 751.632.384 (formato cuantizado) | No disponible | Apache 2.0 | Hugging Face (406 descargas) | Checkpoint de competición con cuantización int4 verificada |
| Qwen/Qwen3-0.6B | ~0,6 mil millones | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; referencia de calidad |
| Otros derivados cuantizados de Qwen3-0.6B (GPTQ, AWQ, GGUF) | ~0,6 mil millones | Según variante | Apache 2.0 | Hugging Face | Esquemas de cuantización estándar ampliamente soportados por llama.cpp y vLLM |

La comparativa con alternativas de la misma categoría se limita al modelo base y a otras variantes cuantizadas de Qwen3-0.6B; no se dispone de datos de rendimiento comparativo en benchmarks estándar para este checkpoint.

## Limitaciones y advertencias

- La model card reconoce explícitamente que la emit-skill no ha sido demostrada por un modelo entrenado; el artefacto se construyó con el esquema de referencia verificado por el verificador.
- El modelo base no superó la comprobación de emit-skill (rel=None), lo que limita la confianza en sus capacidades generativas más allá de la perplejidad medida.
- Riesgo de alucinación elevado por el tamaño reducido del modelo (0,6 mil millones de parámetros) y por la cuantización a 4 bits, que añade una degradación de perplejidad de +0,2998.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Qwen3-0.6B.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de competición conviene verificar las condiciones de la White Circle Halo Competition antes de reutilizarlo en producción.
- El esquema de cuantización propietario (códigos int8 + escalas fp32 + quant_meta.json) puede no ser compatible con herramientas estándar de inferencia como llama.cpp u Ollama, lo que limita su portabilidad.
- El número de parámetros reportado en safetensors no coincide con el nominal del modelo base, lo que puede confundir a herramientas de estimación de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-demo-qwen3-0.6b-i4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio Halo: https://github.com/whitecircle/halo
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos (Tonic App, eau tonique, ToNIC, tonic water) no guardan relación con este checkpoint.
