# SLM-Quant/Supra-Mini-v5-8M-GGUF

## Resumen
Supra-Mini-v5-8M-GGUF es la version cuantizada en formato GGUF del modelo SupraLabs/Supra-Mini-v5-8M, publicado por el usuario SLM-Quant. Se trata de un modelo de tan solo 7.867.584 parametros (aproximadamente 8 millones), lo que lo situa en la categoria de small language models (SLM) orientados a entornos con recursos muy limitados. El repositorio distribuye tres variantes de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) generadas con llama.cpp.

El modelo base procede de SupraLabs y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas. La relevancia de esta ficha radica en que muestra el flujo tipico de cuantizacion de un SLM extremadamente pequeno para su despliegue en CPU, dispositivos embebidos o entornos de pruebas rapidas, aunque la informacion publicada sobre arquitectura, entrenamiento y capacidades es minima.

No se dispone de datos sobre el pipeline de inferencia, los idiomas soportados ni resultados de evaluacion. La model card se limita a documentar el proceso de cuantizacion y a senalar una nota tecnica sobre el tokenizer (pre-tokenizer `gpt-2` empleado mediante una copia parcheada del convertidor de llama.cpp).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.867.584 (aproximadamente 8M) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (6,90 MB), Q5_K_M (7,17 MB), Q8_0 (8,53 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La informacion publicada no especifica la arquitectura del modelo base SupraLabs/Supra-Mini-v5-8M; no se indica si se trata de un transformer denso, un modelo hibrido o de otra familia. El unico dato tecnico concreto del proceso de cuantizacion es la composicion de tipos de tensor de cada fichero GGUF: el Q4_K_M contiene 17 tensores F32, 5 Q8_0, 44 Q5_0, 4 Q6_K y 4 Q4_K; el Q5_K_M contiene 17 F32, 5 Q8_0, 44 Q5_1, 4 Q6_K y 4 Q5_K; y el Q8_0 contiene 17 F32 y 57 Q8_0.

Tampoco hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card menciona que la conversion se realizo con el pre-tokenizer `gpt-2` de llama.cpp mediante una copia parcheada del convertidor, y advierte de que los IDs de token coincidieron con Hugging Face en las entradas de prueba, sin que ello constituya una garantia para cualquier entrada posible.

## Capacidades
- Generacion de texto: capacidad esperable en un modelo de lenguaje, aunque no documentada explicitamente.
- Razonamiento, codigo, matematicas y vision: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo de razonamiento con etiquetas think, audio, vision): no disponibles.

## Casos de uso
- Pruebas de integracion de llama.cpp en CI: el modelo, con menos de 10 MB por fichero GGUF, permite validar pipelines de carga, tokenizacion e inferencia en segundos dentro de contenedores ligeros.
- Prototipado de interfaces de chat en desarrollo: sirve como modelo de relleno para comprobar el cableado de una aplicacion (streaming, formato de respuesta, gestion de sesiones) antes de sustituirlo por un modelo mayor.
- Despliegue en dispositivos embebidos o Raspberry Pi: el tamano reducido (6,90-8,53 MB) permite ejecutar inferencia en CPU sin GPU y con huella de memoria minima, adecuado para demos offline.
- Educacion y formacion en cuantizacion: los tres ficheros permiten comparar el efecto de Q4_K_M, Q5_K_M y Q8_0 sobre el tamano y el comportamiento del modelo en un caso real y reproducible.
- Experimentos de investigacion sobre SLMs: util como linea base de muy bajo coste para medir latencia, throughput o degradacion por cuantizacion frente a modelos de mayor tamano.
- Evaluacion de compatibilidad de tokenizers: la nota sobre el pre-tokenizer `gpt-2` parcheado lo convierte en un caso de prueba para verificar la fidelidad de la tokenizacion entre Hugging Face y llama.cpp antes de convertir modelos propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: practicamente nula; los ficheros GGUF ocupan entre 6,90 MB (Q4_K_M) y 8,53 MB (Q8_0), por lo que la inferencia puede ejecutarse en CPU con unos pocos cientos de MB de RAM contando el runtime de llama.cpp.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 4090, RTX 3060, incluso integradas) puede alojarlo con holgura.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama (previa creacion de Modelfile), y cualquier runtime compatible con GGUF (por ejemplo, servidores de inferencia que soporten el formato); vLLM y TGI no se han verificado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas (arquitectura, contexto, idiomas) que permitan una comparativa rigurosa con alternativas de la misma categoria. La tabla siguiente recoge unicamente los datos verificables de este modelo frente al modelo base del que deriva.

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supra-Mini-v5-8M-GGUF (SLM-Quant) | 7.867.584 | GGUF (Q4_K_M, Q5_K_M, Q8_0) | Apache 2.0 | Hugging Face |
| SupraLabs/Supra-Mini-v5-8M (base) | 7.867.584 (metadatos Hub) | no disponible | Apache 2.0 | Hugging Face |

El resto de modelos comparables de la misma categoria (SLM de ~8M de parametros) no se ha identificado en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al no documentarse datos de entrenamiento ni idiomas, no es posible evaluar sesgos.
- Riesgo de alucinacion: con solo 8 millones de parametros, la capacidad de generar texto factual y coherente es muy limitada; no debe usarse en produccion para tareas que requieran precision.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados, por lo que cualquier uso multilingue o con contextos largos requiere validacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el comportamiento del modelo base no esta documentado y conviene revisar tambien la ficha del modelo original.
- Caveat de tokenizacion: el propio autor advierte de que la conversion se hizo con una copia parcheada del convertidor de llama.cpp y un pre-tokenizer `gpt-2`, y que la coincidencia de token IDs solo se comprobo en las entradas de prueba; puede haber discrepancias en otras entradas.
- Repositorio sin uso ni validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de calidad ni de estabilidad en produccion.
- Tamano del repo: el metadato del Hub indica 0.0 GB, coherente con ficheros de menos de 10 MB, pero conviene verificar la integridad de los ficheros tras la descarga.

## Enlaces
- Repositorio GGUF: https://huggingface.co/SLM-Quant/Supra-Mini-v5-8M-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra-Mini-v5-8M
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
