# philipjohnbasile/wisp-coder-110m

## Resumen

wisp-coder-110m es un modelo de lenguaje especializado en autocompletado de codigo mediante fill-in-the-middle (FIM), desarrollado por Philip John Basile en el marco de Wisp Science Lab. Se trata de un modelo pequeno entrenado desde cero, con 100,7 millones de parametros en el tronco y 108,2 millones al incluir el modulo de prediccion multi-token (MTP), disenado para ejecutarse localmente en CPU y Apple Silicon. Su proposito es cubrir el hueco entre lineas de codigo: dado un prefijo y un sufijo, predice el fragmento intermedio.

El modelo emplea una arquitectura transformer tipo Llama con un contexto de 2.048 tokens y un cabezal adicional de prediccion multi-token orientado a decodificacion especulativa. Se distribuye bajo licencia Apache-2.0 en formato safetensors, con soporte para Transformers y MLX-LM. Es relevante para quienes investigan tecnicas de FIM y MTP en modelos de muy bajo coste computacional, no como sustituto de asistentes de codigo de gran escala.

La model card es explicita sobre el alcance: se trata de un artefacto de investigacion, sin ajuste conversacional, con calidad de completado limitada y sin reclamacion de superioridad frente a alternativas en comparaciones de agujeros cortos. La edicion mas reciente de la familia (Wisp-2.1-1.5B-Pro) se presenta como sucesora con mejores metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con cabezal de prediccion multi-token (MTP) |
| Parametros totales | 100.682.496 (tronco); 108,2 M con MTP |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; FP32 como alternativa) |
| Idiomas soportados | Codigo (sin soporte de lenguaje natural declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); runtime de referencia empaquetado para MLX |

## Arquitectura y entrenamiento

El tronco es un transformer denso de tipo Llama con 100,7 M de parametros, entrenado desde cero por el autor. Sobre el tronco se anade un modulo de prediccion multi-token (MTP) que eleva el total a 108,2 M y que esta pensado para decodificacion especulativa: predecir varios tokens por paso para reducir el numero de evaluaciones del modelo. El modulo MTP no se activa con cargadores genericos de Transformers; requiere el runtime de referencia empaquetado en MLX.

El modelo usa tokens especiales de FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`) y admite orden de prompt PSM. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las comprobaciones funcionales citadas (PyTorch 2.13.0 y Transformers 5.14.1 sobre CPU en float32) son pruebas de humo, no evaluaciones de calidad ni de latencia.

## Capacidades

- Autocompletado de codigo mediante fill-in-the-middle: predice el fragmento intermedio a partir de prefijo y sufijo.
- Prediccion multi-token nativa a traves del cabezal MTP, orientada a decodificacion especulativa.
- Generacion de texto condicionada a contexto de codigo (pipeline text-generation).
- Ejecucion local en CPU y en Apple Silicon mediante MLX-LM.
- Sin ajuste conversacional: no esta disenado para dialogo multi-turno.
- Sin soporte declarado de tool calling ni function calling.
- Sin capacidades de agente o razonamiento multi-paso declaradas.
- Soporte multilingue limitado al codigo; no se declaran idiomas naturales.
- Sin modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Autocompletado en editores ligeros: integrado como servidor local de completado, el modelo rellena huecos entre lineas usando prefijo y sufijo con una ventana de 2.048 tokens, adecuado para entornos con recursos limitados.
- Investigacion sobre FIM: banco de pruebas de bajo coste para estudiar tecnicas de relleno de huecos y orden de prompt PSM sin necesidad de GPU.
- Experimentacion con prediccion multi-token: el cabezal MTP y el runtime MLX permiten medir el comportamiento de la decodificacion especulativa en un modelo de 108 M de parametros.
- Prototipado en Apple Silicon: despliegue en portatiles Mac mediante MLX-LM para validar flujos de completado antes de migrar a modelos mayores de la familia.
- Docencia y demostraciones: modelo de 201 MB en BF16 que cabe en cualquier equipo y permite explicar arquitecturas transformer y FIM en clase.
- Pruebas de integracion en pipelines de CI: verificacion de que un servicio de completado responde correctamente con pesos fijados por revision, sin coste de infraestructura GPU.
- Evaluacion comparativa de modelos pequenos: referencia para contrastar latencia y calidad frente a modelos de tamano similar en tareas de completado de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas son pruebas funcionales y que la comparacion registrada de agujeros cortos no establecio superioridad alguna. Tampoco se reclama una aceleracion de produccion atribuible al modulo MTP.

## Requisitos de hardware

- Pesos del tronco: aproximadamente 201 MB en BF16 o 403 MB como tensores FP32; a esto se suma la sobrecarga del runtime y la cache KV.
- VRAM estimada: no disponible de forma oficial; por tamano, la inferencia cabe holgadamente en cualquier GPU consumer con mas de 1 GB libre, aunque no se publican cifras medidas.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU y Apple Silicon.
- Cabe en GPU consumer: si, por tamano de pesos, en cualquier GPU con al menos 1-2 GB de memoria libre.
- Despliegue: Transformers (tronco), MLX-LM (tronco en Apple Silicon), runtime de referencia empaquetado en MLX para el modulo MTP; llama.cpp, Ollama, vLLM y TGI no se mencionan como soportados.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wisp-coder-110m | 100,7 M (108,2 M con MTP) | 2.048 | FIM + MTP, local | Apache-2.0 | Hugging Face, MLX |
| Wisp-2.1-1.5B-Pro (misma familia) | 1,5 B | No disponible | Completado local, MLX/BF16 | No disponible en la informacion | Hugging Face |
| Alternativas de completado FIM de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card cita como sucesora a Wisp-2.1-1.5B-Pro (Fieldbook No. 003), con 30,4 ms por pulsacion en caliente, 37,99 % de exactitud ciega en Tier-1 y 90,0 % ejecutable en Tier-2A en 1,64 GB. No se dispone de datos comparativos con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Contexto limitado a 2.048 tokens, insuficiente para ficheros grandes o conversaciones largas.
- Calidad de completado limitada segun la propia model card; no apta para produccion sin revision humana.
- Sin ajuste conversacional: no responde a instrucciones en lenguaje natural.
- La comparacion registrada de agujeros cortos no establecio superioridad frente a alternativas.
- No se reclama aceleracion de produccion por el modulo MTP; el sidecar solo se activa con el runtime MLX empaquetado.
- Riesgo de alucinacion en codigo generado: las sugerencias deben revisarse antes de su uso.
- Sesgos no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se presenta como artefacto de investigacion y sin garantias de calidad.
- Las pruebas funcionales citadas no constituyen una evaluacion de calidad ni de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/wisp-coder-110m
- Playground: https://huggingface.co/spaces/philipjohnbasile/wisp-coder-demo
- Coleccion de la familia Wisp: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Wisp Science Lab: https://wisp.science/
- Pagina de modelos de Wisp Science: https://wisp.science/models/
- Sucesor Wisp-2.1-1.5B-Pro MLX: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Sucesor Wisp-2.1-1.5B-Pro BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Playground del sucesor: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
