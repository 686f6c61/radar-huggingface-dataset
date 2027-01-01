# SLM-Quant/Supra-Mini-v4-2M-GGUF

## Resumen

Supra-Mini-v4-2M-GGUF es la version cuantizada en formato GGUF del modelo base SupraLabs/Supra-Mini-v4-2M, publicada por el perfil SLM-Quant. Se trata de un modelo de apenas 2,62 millones de parametros (2.623.104 pesos segun los metadatos del Hub), orientado a experimentacion con modelos de lenguaje de escala minima y a su ejecucion en entornos con recursos extremadamente limitados.

La ficha se centra en las cuantizaciones generadas mediante el pipeline slm-quant, que produce tres variantes (Q4_K_M, Q5_K_M y Q8_0) con tamanos de entre 2,36 MB y 2,93 MB. El modelo hereda la licencia Apache 2.0 del modelo base y se distribuye unicamente en formato GGUF, lo que facilita su carga en llama.cpp y derivados.

Su relevancia actual es acotada: por el numero de parametros (2,6 M) no compite en tareas generativas generales con modelos de miles de millones de parametros, pero resulta util como banco de pruebas para validar pipelines de cuantizacion, conversores de tokenizer y despliegues minimos. La model card advierte explicitamente de que la conversion del tokenizer se hizo con un conversor parcheado (pre-tokenizer gpt-2) y que la verificacion de IDs de token se limito a unas entradas de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.623.104 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base SupraLabs/Supra-Mini-v4-2M en la informacion proporcionada (tipo de transformer, atencion, capas, dimensiones ocultas, etc.). Tampoco se documentan datos de entrenamiento: numero de tokens, composicion del dataset, ni si hubo fases de RLHF, DPO u otras tecnicas de alineamiento.

La unica informacion tecnica disponible corresponde al proceso de cuantizacion realizado por SLM-Quant. Los archivos GGUF presentan la siguiente composicion de tipos de tensor:

- Supra-Mini-v4-2M-Q4_K_M.gguf (2,36 MB): 13 tensores F32, 3 Q8_0, 34 Q5_0, 4 Q4_K y 2 Q6_K.
- Supra-Mini-v4-2M-Q5_K_M.gguf (2,46 MB): 13 tensores F32, 3 Q8_0, 34 Q5_1, 4 Q5_K y 2 Q6_K.
- Supra-Mini-v4-2M-Q8_0.gguf (2,93 MB): 13 tensores F32 y 43 Q8_0.

La model card indica que la conversion del tokenizer se realizo con el pre-tokenizer gpt-2 de llama.cpp mediante una copia parcheada del conversor. El autor senala que los IDs de token coincidieron con la version de Hugging Face en las entradas de prueba, pero que esto no constituye una prueba para cualquier entrada posible, lo que supone una advertencia directa sobre posibles discrepancias de tokenizacion.

## Capacidades

- Generacion de texto basica, condicionada a un modelo de 2,6 M de parametros, por lo que la calidad de generacion sera muy limitada en comparacion con modelos de mayor escala.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub), lo que sugiere uso a traves de infraestructuras de inferencia compatibles con GGUF.
- Capacidades de razonamiento, codigo, matematicas, vision, audio o tool calling: no disponibles en la informacion proporcionada; no hay evidencia documentada de que el modelo las soporte.
- Capacidades multilingues: no disponibles; no se enumeran idiomas en los metadatos.
- Capacidad especial: ningun modo de pensamiento, vision o audio documentado.

## Casos de uso

- Pruebas de pipelines de cuantizacion: el modelo sirve como caso de prueba de tamano minimo (2,36-2,93 MB) para validar conversores GGUF y script de cuantizacion sin consumir tiempo ni recursos de GPU.
- Validacion de conversores de tokenizer: la model card documenta un caso real de conversion con pre-tokenizer parcheado, por lo que este modelo puede emplearse para verificar que un fork de llama.cpp reproduce los IDs de token de Hugging Face en un conjunto de entradas de control.
- Integracion continua en repos de inferencia: por su reducido tamano, es viable incluirlo en tests unitarios de aplicaciones que cargan GGUF, comprobando que el formato, la firma y la carga de metadatos funcionan en cada version de llama.cpp.
- Despliegue embebido y educativo: ejecucion en dispositivos de muy baja capacidad (microcontroladores con varios MB de RAM, entornos de demostracion en navegador con WASM) para ensenar el flujo completo de carga, tokenizacion y decodificacion.
- Aplicaciones de generacion de texto experimental con requisitos de latencia minimos: por su tamano, la inferencia es practicamente instantanea en CPU, lo que permite experimentar con decodificacion y muestreo sin coste de hardware.
- Comparacion de tipos de cuantizacion: las tres variantes (Q4_K_M, Q5_K_M y Q8_0) permiten medir el efecto de la cuantizacion sobre un mismo modelo base en calidad, tamano y velocidad, como referencia docente o de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula. Los ficheros ocupan entre 2,36 MB (Q4_K_M) y 2,93 MB (Q8_0), por lo que caben holgadamente en cualquier GPU, CPU o incluso RAM de sistemas embebidos.
- GPU recomendadas: no se requiere GPU; funciona en CPU. Cualquier GPU de generaciones recientes (RTX 4090, A100, H100) ejecutaria el modelo sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso integrada; el cuello de botella no sera la memoria sino la sobrecarga de lanzar kernels.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y otros runtime compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints gestionados. No hay constancia de soporte especifico en vLLM o TGI para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Supra-Mini-v4-2M-GGUF (SLM-Quant) | 2,62 M | no disponible | GGUF | apache-2.0 | Cuantizaciones Q4_K_M, Q5_K_M, Q8_0 |
| SupraLabs/Supra-Mini-v4-2M (base) | 2,62 M | no disponible | no disponible en esta ficha | apache-2.0 | Modelo original del que derivan las cuantizaciones |
| Otros modelos comparables del mismo rango (~2-3 M parametros) | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas concretas en la informacion proporcionada |

No se dispone de comparativas cuantitativas (benchmarks, contexto, idiomas) frente a alternativas de la misma categoria; los datos para comparar son insuficientes.

## Limitaciones y advertencias

- Escala muy reducida: con 2,62 millones de parametros, la calidad de generacion, el conocimiento factual y la coherencia seran muy inferiores a los de modelos de miles de millones de parametros. No es adecuado para produccion en tareas abiertas.
- Riesgo de alucinacion elevado: no hay fases de alineamiento documentadas ni benchmarks que permitan acotar el comportamiento, lo que aumenta la probabilidad de outputs incorrectos o inventados.
- Tokenizacion: el propio autor advierte de que la conversion se realizo con una copia parcheada del conversor y que la verificacion de IDs de token solo cubrio unas entradas de prueba. Existe riesgo de discrepancias en entradas fuera de ese conjunto.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto maxima; cualquier uso multilingue o de contexto largo deberia validarse de forma independiente.
- Licencia: apache-2.0, permisiva para uso comercial, pero deben respetarse las obligaciones de atribucion y aviso de licencia; conviene revisar tambien la licencia del modelo base SupraLabs/Supra-Mini-v4-2M.
- Cero traccion verificada: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas documentados. No se recomienda su uso en sistemas criticos sin evaluacion previa.
- Caveat de produccion: la ausencia de benchmarks publicados y de arquitectura documentada hace imposible estimar el rendimiento real del modelo sin una evaluacion manual.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SLM-Quant/Supra-Mini-v4-2M-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra-Mini-v4-2M
- Repositorio de llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (runtime alternativo): https://ollama.com
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
