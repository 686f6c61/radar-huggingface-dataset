# RentedNoodle/Qwen4-35B-A3B-Uncensored-GSQ-RCO-Down6

## Resumen

RentedNoodle/Qwen4-35B-A3B-Uncensored-GSQ-RCO-Down6 es una cuantizacion GGUF de un modelo derivado de la familia Qwen4, en concreto una variante MoE de 35B de parametros totales con aproximadamente 3B activos (denominacion A3B). El modelo ha sido sometido a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) y a una cuantizacion de precision mixta etiquetada como GSQ-RCO, con un ajuste adicional "Down6" aplicado por el autor RentedNoodle sobre el modelo base de tanarchy.

La relevancia de esta ficha radica en que combina tres tendencias actuales del ecosistema open source: arquitecturas MoE eficientes en inferencia, modelos sin censura orientados a casos de uso sin filtros de contenido, y tecnicas de cuantizacion de precision mixta (imatrix) para reducir el peso en disco manteniendo calidad. El repositorio ocupa 38,8 GB y esta pensado para su uso con llama.cpp y entornos compatibles con GGUF.

El acceso esta restringido (gated) en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargar los pesos. El modelo declara licencia Apache 2.0 y soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo transformer, con Multi-Token Prediction (MTP) segun tags |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible (tag "long-context" sin cifra concreta) |
| Tipos de cuantizacion | GGUF con precision mixta GSQ-RCO e imatrix; niveles concretos no disponibles |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 35,9B de parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a almacenar el peso completo de 35B. Los tags indican soporte de Multi-Token Prediction (MTP), una tecnica de decodificacion especulativa integrada que puede acelerar la generacion al predecir varios tokens por paso.

El proceso de entrenamiento original del modelo Qwen4 subyacente no esta documentado en la informacion disponible. Lo que si consta es la cadena de transformaciones aplicadas: abliteration para eliminar los mecanismos de rechazo del modelo alineado, cuantizacion GGUF de precision mixta con imatrix (GSQ-RCO) y un ajuste adicional "Down6" realizado por el autor de esta ficha. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas de la familia Qwen4, sin datos especificos verificados en esta ficha).
- Modo sin censura: el proceso de abliteration elimina los rechazos del modelo alineado, permitiendo respuestas a peticiones que el modelo original declinaria.
- Soporte de contexto largo (tag "long-context"), aunque sin cifra concreta disponible.
- Multi-Token Prediction (MTP) para acelerar la decodificacion.
- Compatible con endpoints (tag "endpoints_compatible") y con el ecosistema llama.cpp.
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen4 original, util para analizar que comportamientos se eliminan y cuales persisten.
- Generacion creativa sin filtros editoriales: escritura de ficcion, guiones o contenido narrativo que aborde tematicas sensibles sin las restricciones tipicas de los modelos alineados, aprovechando la ventana de contexto larga.
- Inferencia en hardware limitado: gracias a su naturaleza MoE con ~3B activos, puede desplegarse en GPUs de consumo con cuantizaciones agresivas, manteniendo una calidad superior a la de un modelo denso de 3B.
- Despliegue local con llama.cpp u Ollama: el formato GGUF y la cuantizacion de precision mixta permiten ejecutarlo en estaciones de trabajo sin GPU de datacenter, con MTP para mejorar el throughput.
- Procesamiento de documentos largos en ingles y chino: el tag de contexto largo y el soporte bilingue lo hacen adecuado para resumen o extraccion de informacion en corpus extensos de ambos idiomas.
- Evaluacion de cuantizaciones: el ajuste "Down6" y la precision mixta GSQ-RCO lo convierten en un caso de estudio para medir el impacto de distintas estrategias de cuantizacion sobre un mismo modelo base.
- Chat conversacional sin restricciones tematicas en entornos de investigacion controlados, donde el operador asume la responsabilidad del contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 38,8 GB, por lo que la cuantizacion incluida requiere del orden de 39-40 GB de VRAM para cargarse completa en GPU; con cuantizaciones mas agresivas (Q4/Q5, no listadas explicitamente) podria bajar a ~20-24 GB.
- GPU recomendadas: A100 40GB/80GB, H100, o dos RTX 4090 en configuracion multi-GPU para la cuantizacion de mayor tamano.
- GPU de consumo: probable en RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con cuantizaciones muy agresivas y posible offload a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos y MTP, se espera un throughput notablemente superior al de un denso de 35B, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GSQ-RCO-Down6 (este) | ~35,9B | ~3B | no disponible (long-context) | Apache 2.0 | GGUF, acceso restringido |
| tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF (base) | ~35,9B | ~3B | no disponible | no disponible | GGUF, Hugging Face |
| Qwen4-35B-A3B (original, sin abliteration) | ~35,9B | ~3B | no disponible | no disponible | no disponible en esta busqueda |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos verificados de alternativas externas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad del modelo original: puede generar contenido danino, ilegal o eticamente problematico sin advertencia. No es apto para produccion orientada a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar su fiabilidad factual.
- Sesgos conocidos: no disponibles, pero hereda los del modelo Qwen4 base, no documentados aqui.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta verificado.
- La longitud de contexto concreta no esta documentada, solo el tag "long-context".
- Licencia Apache 2.0 declarada, pero el acceso gated implica condiciones adicionales que deben revisarse antes de uso comercial.
- El ajuste "Down6" y la cuantizacion GSQ-RCO son transformaciones del autor sin evaluacion independiente publicada; la calidad resultante frente al modelo base no esta verificada.
- Modelo con muy pocas descargas (45) y cero likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RentedNoodle/Qwen4-35B-A3B-Uncensored-GSQ-RCO-Down6
- Modelo base: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
