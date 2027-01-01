# sorprop/Bocian-35B-A3B-Halogen

## Resumen

Bocian-35B-A3B-Halogen es un modelo de lenguaje publicado en Hugging Face por el usuario sorprop bajo licencia Apache 2.0. El identificador sugiere un modelo de tipo Mixture of Experts (MoE) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones de parametros activos por token, siguiendo la convencion de nomenclatura habitual (`35B-A3B`) en modelos como Qwen3-30B-A3B o similares.

La model card publicada no contiene mas informacion que la linea de licencia: no se documentan arquitectura detallada, datos de entrenamiento, contexto, capacidades ni resultados de benchmarks. El repositorio registra cero descargas y cero likes en el momento de la consulta, y no declara idiomas soportados ni pipeline asociado.

Por todo ello, esta ficha recoge los datos disponibles y marca explicitamente como "no disponible" cualquier especificacion no documentada. Cualquier afirmacion sobre arquitectura, entrenamiento o rendimiento mas alla del nombre del modelo debe considerarse una inferencia del identificador y no un dato verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE) |
| Parametros totales | no disponible (el nombre sugiere ~35B) |
| Parametros activos | no disponible (el nombre sugiere ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura, los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Todo este apartado queda sin documentar por parte del autor.

El unico indicio es el propio identificador del repositorio, `Bocian-35B-A3B-Halogen`, cuya convencion `35B-A3B` sugiere una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Se trata, no obstante, de una inferencia a partir del nombre y no de un dato confirmado en la documentacion. El sufijo `Halogen` no cuenta con explicacion publicada.

## Capacidades

- No se documentan capacidades en la model card.
- No hay informacion sobre generacion de texto, razonamiento, codigo o matematicas.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre capacidades de agente o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre modalidades adicionales (vision, audio) ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion experimental en pipelines de investigacion: al no haber documentacion de capacidades, el modelo solo es utilizable como objeto de estudio y comparacion tras realizar evaluaciones propias.
- Pruebas de despliegue de modelos MoE: si se confirma la naturaleza MoE sugerida por el nombre, puede servir para validar infraestructura de inferencia de expertos dispersos en entornos controlados.
- Experimentos academicos con licencia permisiva: la licencia Apache 2.0 permite modificar y redistribuir el modelo en proyectos de investigacion sin restricciones copyleft.
- Fine-tuning interno como base experimental: la licencia permite adaptacion y uso comercial, aunque la falta de documentacion obliga a validar el punto de partida antes de invertir en entrenamiento.
- Integracion en bancos de pruebas internos de seguridad y robustez: adecuado para pruebas de estres y evaluacion de sesgos, dado que no existen informes publicados.
- Uso como caso de estudio de modelos sin ficha tecnica: util para ilustrar en formacion o auditoria de repositorios la importancia de documentar artefactos antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Si se confirma la hipotesis de 35B totales en formato BF16, el peso completo rondaria los 70 GB, lo que exigiria hardware de centro de datos o cuantizacion intensiva.
- GPU recomendadas: no disponible. Ninguna GPU se menciona en la documentacion.
- Viabilidad en GPU de consumo: no confirmada. Dependera del formato de pesos y de la cuantizacion, ninguno de los cuales esta documentado.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama, TGI ni ningun otro motor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bocian-35B-A3B-Halogen | no disponible (nombre sugiere ~35B totales, ~3B activos) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-30B-A3B | 30,5B totales / 3,3B activos | 32K nativos, ampliable | Apache 2.0 | Ampliamente desplegado y documentado |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | Ampliamente desplegado y documentado |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 16K | Licencia propia DeepSeek | Documentado y con benchmarks publicados |

La comparativa con modelos consolidados de la misma categoria (MoE de tamano medio) no puede realizarse en terminos de rendimiento porque Bocian-35B-A3B-Halogen carece de benchmarks y especificaciones publicadas. Los modelos de referencia se incluyen unicamente por categoria y licencia, no como comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card solo contiene la declaracion de licencia.
- Sesgos desconocidos: no se han publicado evaluaciones de sesgo ni descripcion de los datos de entrenamiento.
- Riesgo de alucinacion: no evaluado y, por tanto, no cuantificable.
- Idioma: no se declaran idiomas soportados; no puede asumirse el castellano ni ningun otro sin evaluacion previa.
- Contexto: la longitud de ventana es desconocida, lo que impide planificar aplicaciones conversacionales o de documentos largos.
- Formato de pesos: no se especifica si existen pesos en safetensors, GGUF o cuantizaciones; esto bloquea la planificacion de despliegue.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero la falta de documentacion impide saber si existen obligaciones adicionales ligadas a componentes de terceros.
- Repositorio sin adopcion: cero descargas y cero likes; no hay evidencia de que el modelo haya sido probado de forma independiente.
- Apto solo para evaluacion controlada: no se recomienda su uso en produccion sin una validacion exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/sorprop/Bocian-35B-A3B-Halogen
