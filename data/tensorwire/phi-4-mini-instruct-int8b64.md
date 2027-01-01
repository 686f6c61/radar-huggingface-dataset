# tensorwire/Phi-4-mini-instruct-int8b64

## Resumen
Phi-4-mini-instruct-int8b64 es una cuantización a 8 bits del modelo microsoft/Phi-4-mini-instruct realizada por Tensorwire. El modelo original es un transformer denso de aproximadamente 3.800 millones de parámetros (dato no confirmado en la model card de esta ficha) orientado a generación de texto y diálogo, con contexto de 128.000 tokens según la documentación del modelo base. Esta versión cambia el formato numérico de los pesos a int8b64 (bloques de 64 pesos con una escala FP16 por bloque) y reorganiza los archivos en un safetensors por capa.

La relevancia de esta variante es doble: reduce el tamaño de los pesos a 5,48 GB en total (3,96 GB en int8b64 y 1,23 GB en FP16) y expone un formato de pesos específico del motor Tensorwire. No es un GGUF y no se puede cargar con transformers ni con vLLM en este layout, por lo que su utilidad está restringida a quien use el runtime de Tensorwire. La licencia se mantiene en MIT, igual que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4-mini); 32 capas según los archivos L00000-L00031 |
| Parametros totales | No disponible (el recuento de parámetros de la model card no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en esta ficha; el modelo base declara 128.000 tokens |
| Tipos de cuantizacion | int8b64 (225 tensores, 3,96 GB) y FP16 (66 tensores, 1,23 GB) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors por capa (L00000.safetensors-L00031.safetensors) más skeleton.safetensors; layout exclusivo del motor Tensorwire |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de la familia Phi-4-mini de Microsoft, con 32 capas según la organización de los archivos de esta cuantización. Tensorwire no ha reentrenado el modelo: ha descompuesto las matrices fusionadas de cada capa (`qkv_proj` en `q_proj`, `k_proj` y `v_proj`; `gate_up_proj` en `gate_proj` y `up_proj`), ha cuantizado las capas lineales y la cabeza de salida a int8b64, ha recortado los tensores BF16 a FP16 y ha separado la matriz compartida de embedding y cabeza de salida en dos tensores (embedding en FP16, cabeza cuantizada).

El esquema int8b64 divide cada fila de una matriz de pesos en bloques de 64 pesos; cada peso es un entero con signo de 8 bits y cada bloque tiene una única escala FP16, de modo que el valor real es el entero multiplicado por la escala. En cada fila se almacenan primero los enteros y después las escalas. Las capas lineales y la cabeza de salida usan este formato; el embedding y las normalizaciones permanecen en FP16. No se documentan en esta ficha datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO).

## Capacidades
- Generación de texto conversacional y completado de texto, con soporte de plantilla de chat (tokenizer y generation_config del autor original incluidos sin cambios).
- Razonamiento, matemáticas y generación de código: capacidades heredadas del modelo base Phi-4-mini-instruct, aunque los resultados pueden diferir respecto a los pesos originales.
- Soporte multilingüe: no disponible en la información de esta ficha.
- Tool calling y uso en agentes: no disponible en la información de esta ficha.
- Capacidades multimodales (visión o audio): no disponibles; el pipeline declarado es text-generation.
- No se documentan modos especiales de razonamiento ni etiquetas think en esta variante.

## Casos de uso
- Inferencia local con el motor Tensorwire: despliegue del modelo en entornos donde ya se use este runtime, aprovechando los 5,48 GB totales del repositorio frente a los pesos BF16 del original.
- Experimentación con cuantización por bloques: análisis comparativo de la pérdida de calidad de int8b64 con bloques de 64 y escalas FP16 frente al modelo original en BF16.
- Generación de texto conversacional en servidores con VRAM moderada: el formato int8 reduce la huella de memoria de las capas lineales, lo que permite servir el modelo en GPUs de gama media si el motor Tensorwire está disponible.
- Integración en pipelines internos de procesamiento de texto (resúmenes, clasificación, reescritura) donde el equipo controle el runtime y no dependa de transformers o vLLM.
- Evaluación de reproducibilidad de pesos: el repositorio incluye MANIFEST.md5 y chain-freeze.json con formato, origen y forma de cada tensor, lo que facilita auditorías de integridad en entornos de investigación.
- Base para comparativas de cuantización: al mantener los archivos del autor original sin cambios (tokenizer, config), sirve como referencia para medir el impacto de int8b64 frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que las puntuaciones del modelo original corresponden a los pesos originales en el software del autor y no a esta variante.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos ocupan 5,48 GB en disco (3,96 GB int8b64 + 1,23 GB FP16); a ello hay que sumar el espacio de la caché KV, que crece con la longitud de contexto. Para contexto corto, una GPU con 8 GB de VRAM es el mínimo razonable; para contextos largos se necesitan 16 GB o más.
- GPU recomendadas: no hay datos específicos del motor Tensorwire; por tamaño, encaja en RTX 4070/4080/4090, L4, A10G, L40S y A100/H100 para contextos extensos o lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o más con contexto moderado, siempre que el motor Tensorwire soporte la GPU.
- Opciones de despliegue: exclusivamente el motor Tensorwire; no es compatible con llama.cpp (no es GGUF), ni con transformers ni con vLLM en este layout. Para esos programas hay que usar el repositorio original microsoft/Phi-4-mini-instruct.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| tensorwire/Phi-4-mini-instruct-int8b64 | No disponible (base ~3,8B) | No disponible (base 128k) | safetensors int8b64 + FP16 | MIT | Solo motor Tensorwire |
| microsoft/Phi-4-mini-instruct | ~3,8B (no verificado aquí) | 128.000 tokens | safetensors BF16 | MIT | transformers, vLLM y otros |
| Cuantizaciones GGUF de Phi-4-mini (Q8_0, Q4_K_M) | ~3,8B | 128.000 tokens | GGUF | MIT | llama.cpp, Ollama |
| Phi-3.5-mini-instruct | ~3,8B | 128.000 tokens | safetensors | MIT | transformers, vLLM, GGUF |

## Limitaciones y advertencias
- Los pesos de 8 bits son cercanos a los originales pero no idénticos; las respuestas pueden diferir de las del modelo base.
- El recorte de BF16 a FP16 en los tensores FP16 (embedding y normalizaciones) hace que los valores muy pequeños pierdan precisión.
- Incompatibilidad de formato: transformers y vLLM no pueden cargar este layout como modelo; no es un GGUF para llama.cpp.
- Dependencia de un runtime propietario de Tensorwire, con solo 25 descargas y 1 like en el momento de la ficha; madurez y soporte no verificables.
- La cuantización no ha sido revisada por Microsoft; es trabajo de Tensorwire.
- Riesgo de alucinación y sesgos: los del modelo base, no documentados en esta ficha.
- Idiomas soportados no disponibles en esta ficha.
- Licencia MIT: uso comercial permitido, manteniendo LICENSE y NOTICE.md del autor original.

## Enlaces
- Hugging Face (esta cuantización): https://huggingface.co/tensorwire/Phi-4-mini-instruct-int8b64
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Revisión del modelo base citada: cfbefacb99257ffa30c83adab238a50856ac3083
