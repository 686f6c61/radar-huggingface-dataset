# thousandml/Llama-3.1-8B-Instruct-CQ-4bit

## Resumen

Llama-3.1-8B-Instruct-CQ-4bit es una version cuantizada a 4 bits del modelo Llama 3.1 8B Instruct de Meta, publicada por ThousandML. La cuantizacion empleada es CQ (una tecnica propia de ThousandML que no requiere datos de calibracion), aplicada exclusivamente a las capas lineales, mientras que los embeddings, las normas y la capa de salida se mantienen en 16 bits. El modelo base es un transformer denso de 8 mil millones de parametros, ajustado por instrucciones, con una ventana de contexto nativa de 128 000 tokens.

El interes de esta publicacion no reside en el modelo en si (cuyas capacidades son las del Llama 3.1 8B Instruct original), sino en el ecosistema de despliegue y ajuste que lo acompana: el plugin de cuantizacion CQ para vLLM, los adaptadores GCMP (alternativa a LoRA que entrena menos parametros sobre la base congelada en 4 bits) y la herramienta Training Factory. Esto permite servir el modelo con una huella de memoria notablemente reducida y ajustarlo sin desplegar los pesos completos en precision alta.

Es relevante para desarrolladores que quieran ejecutar un Llama 3.1 8B en hardware mas modesto manteniendo un pipeline compatible con OpenAI, y para quienes necesiten multiples adaptadores servidos simultaneamente desde una sola instancia de vLLM. Conviene senalar que el conteo de parametros que muestra el Hub (1 101 271 040) no refleja el tamano real del modelo, sino los tensores empaquetados en 4 bits, tal y como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos lineales cuantizados con CQ 4-bit |
| Parametros totales | 8 mil millones (modelo base); 1 101 271 040 segun el conteo de tensores empaquetados del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | CQ 4-bit en capas lineales; embeddings, normas y capa de salida en 16-bit; matrices con error superior a -22 dB (NMSE) se mantienen en 16-bit |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License (con politica de uso aceptable de Meta) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Llama 3.1 8B Instruct original de Meta, un transformer decoder-only denso con atencion por grupos (GQA), ajustado por instrucciones mediante un proceso de post-entrenamiento que Meta no detalla en esta ficha. ThousandML no ha reentrenado el modelo: aplica su esquema de cuantizacion CQ sobre los pesos existentes. La innovacion tecnica principal es que CQ no necesita datos de calibracion, a diferencia de tecnicas como GPTQ o AWQ, y que incorpora una verificacion por matriz: si el error cuadratico medio normalizado supera el umbral de -22 dB, esa matriz se conserva en 16 bits y se carga automaticamente.

El ecosistema de ajuste se apoya en GCMP, un sustituto de LoRA que entrena muchos menos parametros y mantiene la base congelada en CQ 4-bit, permitiendo servir varios adaptadores desde un unico servidor vLLM seleccionandolos por nombre en cada peticion. Las herramientas de entrenamiento (Training Factory) y los kernels nativos de CQ y GCMP requieren una comprobacion de licencia de ThousandML, gratuita durante el acceso anticipado.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Llama 3.1 8B Instruct.
- Generacion y asistencia en codigo, con soporte para lenguajes habituales.
- Razonamiento matematico basico y de varios pasos.
- Soporte de tool calling / function calling (capacidad del modelo base).
- Conversaciones multi-turno con contexto largo (hasta 128 000 tokens).
- Capacidades multilingues del modelo base (el detalle de idiomas no esta disponible en esta ficha).
- Despliegue mediante API compatible con OpenAI a traves de vLLM con el plugin CQ.
- Ajuste fino mediante adaptadores GCMP sobre la base cuantizada, con multiples adaptadores servidos simultaneamente.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historiales largos gracias a su ventana de 128 000 tokens, y servirse con vLLM detras de una API compatible con OpenAI para integrarse en un backend existente.
- Generacion de codigo en produccion: admite tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE; la cuantizacion 4-bit reduce el coste de servir una instancia dedicada.
- Despliegue en hardware limitado: al ocupar menos memoria que los pesos en 16 bits, permite ejecutar un 8B en GPUs de gama media o en entornos con presupuesto de VRAM ajustado.
- Multiples variantes por cliente con un solo servidor: gracias a los adaptadores GCMP, una unica instancia de vLLM puede atender varios adaptadores especializados (por dominio o por cliente) seleccionandolos por nombre en cada peticion.
- Ajuste fino economico sobre base congelada: equipos que quieran especializar el modelo en un dominio concreto pueden entrenar adaptadores GCMP sin necesidad de reentrenar ni desplegar los pesos completos en precision alta.
- Prototipado y evaluacion rapida: el despliegue con la imagen Docker de ThousandML y el endpoint compatible con OpenAI permite montar un entorno de pruebas en minutos para comparar respuestas frente al modelo original.
- Procesamiento de documentos largos: resumen, extraccion y preguntas sobre contratos, informes o transcripciones que quepan en la ventana de contexto extendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad frente al modelo original en 16 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,4 GB, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos, mas el espacio para la cache KV (que crece con la longitud de contexto). Con contexto corto, una GPU de 16 GB es suficiente; para contextos largos conviene 24 GB o mas.
- GPU recomendadas: A100, H100 o L40S para produccion con contextos largos y concurrencia alta; RTX 4090 (24 GB) para despliegues de un solo usuario o pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, A4000 de 16 GB), siempre que se limite la longitud de contexto y el numero de peticiones concurrentes.
- Opciones de despliegue: vLLM con el plugin CQ (via imagen Docker `thousandml/cq:4bit-main` o con Training Factory instalado). No se mencionan soporte para llama.cpp, Ollama ni TGI.
- En Windows con WSL2 se debe anadir `-e VLLM_WSL2_ENABLE_PIN_MEMORY=1` al arrancar el contenedor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-CQ-4bit | 8B (dense) | 128 000 | CQ 4-bit (lineales) | Llama 3.1 Community | Hugging Face, requiere plugin CQ |
| meta-llama/Llama-3.1-8B-Instruct | 8B (dense) | 128 000 | 16-bit (original) | Llama 3.1 Community | Hugging Face |
| Cuantizaciones GPTQ/AWQ de Llama 3.1 8B | 8B (dense) | 128 000 | 4-bit con calibracion | Llama 3.1 Community | Hugging Face, soporte amplio en vLLM/llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de precision respecto al modelo original en 16 bits; el autor mitiga el caso peor manteniendo en 16-bit las matrices con error superior a -22 dB, pero no publica una evaluacion global de la degradacion.
- El conteo de parametros del Hub es enganoso (1,1 B frente a los 8 B reales) porque cuenta tensores empaquetados; no debe usarse para dimensionar el despliegue.
- El despliegue requiere el plugin CQ de ThousandML; no es compatible de forma nativa con llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Los kernels nativos de CQ y GCMP requieren una comprobacion de licencia de ThousandML (gratuita en acceso anticipado, pero sujeta a cambios futuros).
- Uso comercial sujeto a la Llama 3.1 Community License y a la politica de uso aceptable de Meta.
- Riesgo de alucinacion y sesgos heredados del modelo base; no se han publicado evaluaciones especificas de sesgo para esta version cuantizada.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Proyecto con muy poca traccion (46 descargas, 1 like en el momento de la consulta): menor comunidad, menos validacion independiente y mayor riesgo de abandono.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Llama-3.1-8B-Instruct-CQ-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Incidencias y soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
