# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Xylolabs el 18 de diciembre de 2026. Se trata de una variante "uncensored" y "abliterated" del modelo original, es decir, con las capas de rechazo modificadas para reducir las negativas a peticiones sensibles, orientada a su uso con llama.cpp y otros runners compatibles con GGUF.

El modelo base es un Mixture of Experts (MoE) de 95.192.439.439 parametros totales con aproximadamente 7.000 millones de parametros activos por token (A7B), lo que lo situa en la categoria de modelos de razonamiento de gran capacidad pero coste de inferencia reducido. La cuantizacion emplea un fichero de importancia (imatrix) para minimizar la perdida de calidad, y el repo incluye pesos en formatos derivados de MXFP4.

Su relevancia actual radica en que permite ejecutar un MoE de casi 100.000 millones de parametros en hardware de consumo o semiprofesional mediante cuantizacion agresiva, con lo que se democratiza el acceso a modelos de esta escala. El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga, y la licencia aplicable es la mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, segun tags del repo (mistral) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7.000 millones (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (derivada de MXFP4), con fichero imatrix |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (acceso restringido/gated) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un Mixture of Experts de tipo transformer, con 95.192.439.439 parametros totales y aproximadamente 7.000 millones activos por token. El tag "mistral" y el nombre "NemoChonk" indican que se trata de un modelo de la familia Mistral, probablemente con una configuracion de expertos dispersos que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. Los tags del repositorio incluyen "mxfp4", lo que sugiere que el modelo original o su entrenamiento involucra formatos de precision de 4 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La variante "abliterated" implica que se han modificado los pesos para anular direcciones de activacion asociadas al rechazo, aunque no se detalla la metodologia ni el impacto en capacidades. La cuantizacion GGUF se ha realizado con imatrix, una tecnica que calibra los errores de cuantizacion por capa usando un dataset de calibracion.

## Capacidades

- Generacion de texto generica y conversacional (pipeline text-generation, tag "conversational").
- Razonamiento multi-paso y cadenas de pensamiento, inherentes a un modelo de ~95.000 millones de parametros totales.
- Generacion de codigo y tareas de programacion, esperable en modelos Mistral de esta familia, aunque no confirmado en la informacion disponible.
- Capacidades matematicas y de resolucion de problemas, no confirmadas explicitamente.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo "uncensored/abliterated": responde a solicitudes que un modelo alineado rechazaria, con las implicaciones eticas y legales que ello conlleva.
- Integracion con llama.cpp y otros runners GGUF (por el formato de pesos).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no confirmado explicitamente, aunque probable por el tamano y la arquitectura MoE.

## Casos de uso

- Inferencia local en hardware de consumo: el modelo, al ser MoE con ~7.000 millones de parametros activos, permite generar tokens a velocidad similar a un modelo de 7B incluso con cuantizacion de 4 bits, por lo que se puede desplegar en una RTX 4090 o incluso en una workstation con 24-48 GB de VRAM para tareas de chat y generacion de texto.
- Investigacion sobre seguridad y alineamiento: la variante abliterated permite comparar el comportamiento del modelo base frente a la version modificada, estudiando que capacidades se ven afectadas y como se distribuyen los rechazos.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o dialogos que requieran libertad expresiva, donde otros modelos alineados rechazan solicitudes.
- Asistente de programacion local: con 7.000 millones de parametros activos y arquitectura Mistral, puede integrarse en entornos IDE mediante llama.cpp y generar autocompletado y refactorizacion de codigo sin salir del equipo.
- Analisis de texto y resumen de documentos largos: aunque se desconoce la longitud de contexto, la escala del modelo lo hace adecuado para tareas de comprension y sintesis.
- Despliegue en pipelines de inferencia propios con llama.cpp o servidores compatibles GGUF, reduciendo la dependencia de APIs de terceros y los costes por token.
- Experimentacion con cuantizacion y calibracion imatrix: el repo sirve como referencia para estudiar la perdida de calidad al comprimir un MoE de 95B a formatos GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 246,4 GB, lo que corresponde a todas las cuantizaciones publicadas o al conjunto completo; una cuantizacion Q4_K_M individual de un MoE de 95B ronda los 55-65 GB. Con cuantizaciones MXFP4/4-bit es posible bajar a ~50-60 GB, y con Q2/Q3 a ~35-45 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090/A6000 en configuracion multi-GPU para cuantizaciones de 4 bits.
- Cabe en consumer GPU: si, en una RTX 4090 (24 GB) solo con cuantizaciones muy agresivas (Q2/Q3) o mediante offload parcial; para cuantizaciones de calidad se recomienda 48-80 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio y servidores compatibles GGUF; vLLM y TGI solo con conversion previa a safetensors, no incluida en el repo.
- Latencia y throughput estimados: no disponibles; dependen del numero de parametros activos (~7B), por lo que se espera un throughput alto para un modelo de este tamano, del orden de decenas de tokens por segundo en GPU de gama alta.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF | 95,2B | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | gated, GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | base, safetensors |
| Mixtral 8x7B (referencia de la familia Mistral) | 46,7B | ~12,9B | 32k tokens | Apache 2.0 | publica |

La comparativa con otras variantes abliterated de la misma familia no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es la anulacion de rechazos mediante abliteration y el formato GGUF para inferencia local.

## Limitaciones y advertencias

- Sesgos: al ser una variante uncensored/abliterated, se eliminan o reducen las barreras de rechazo, lo que aumenta el riesgo de generar contenido ofensivo, ilegal o peligroso; el sesgo del dataset original permanece.
- Riesgo de alucinacion: presente como en cualquier LLM de este tamano; no hay datos de evaluacion que lo cuantifiquen.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Licencia: la mistral-5-ecosystem-open-weight-license puede imponer restricciones al uso comercial y a la redistribucion; es necesario revisar los terminos antes de usar el modelo en produccion.
- Acceso gated: requiere aceptar condiciones en Hugging Face; no es de descarga libre sin registro.
- Calidad de cuantizacion: las cuantizaciones GGUF de 4 bits o menos pueden degradar el rendimiento del modelo, especialmente en tareas de razonamiento; no se publican evaluaciones de la perdida de calidad.
- Uso responsable: el despliegue de una variante abliterated exige controles adicionales de moderacion en produccion, dado que el modelo no aplicara sus propios filtros.
- No se proporciona informacion sobre tool calling, agentes ni context window, por lo que estas capacidades no deben asumirse sin pruebas.

## Enlaces

- [Repositorio Hugging Face (gated)](https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
