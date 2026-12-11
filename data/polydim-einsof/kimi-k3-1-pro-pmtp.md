# Polydim-Einsof/kimi-k3.1-pro-pmtp

## Resumen

kimi-k3.1-pro-pmtp es un artefacto de pesos publicado por el usuario Polydim-Einsof bajo licencia Apache 2.0, etiquetado como modelo de generacion de texto y construido sobre el modelo base moonshotai/Moonlight-16B-A3B-Instruct. A pesar del nombre comercial "kimi-k3.1-pro", no se trata de un modelo de Kimi ni de Moonshot AI: la model card lo describe explicitamente como un "Continuous Stiefel Procrustes Projector", es decir, un conjunto de matrices de proyeccion isometrica de alta dimension y no un modelo de lenguaje completo ni un adaptador LoRA convencional.

El autor declara que el artefacto contiene dos tensores principales, `pmtp_projection` y `stiefel_matrix`, orientados a alinear representaciones latentes mediante una retraccion polar de orden 4 sobre la variedad de Stiefel, con una invariante declarada de ||W^T W - I_k||_F <= 1e-15. El proposito declarado es servir de "bus de telepatia" para un protocolo propio denominado PMTP (Phantom Memory Transfer Protocol), con memoria compartida de copia cero sobre un supuesto servicio ALADIN:9999.

El repositorio ocupa 0,4 GB, no registra descargas ni interacciones, y su model card no documenta datos de entrenamiento, corpus, numero de tokens, proceso de alineacion ni resultados de evaluacion. Se trata, por tanto, de un artefacto experimental de autor individual sin validacion externa publicada, y debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de Stiefel continuo (matrices de proyeccion isometrica); no es un transformer completo, sino un artefacto de pesos asociado a un modelo base |
| Parametros totales | No disponible (el repo pesa 0,4 GB; el modelo base Moonlight-16B-A3B-Instruct tiene 16 000 millones en total, pero el artefacto no documenta su propio recuento) |
| Parametros activos | No disponible para el artefacto; el modelo base es MoE con aproximadamente 3 000 millones de parametros activos (A3B) |
| Longitud de contexto | No disponible (heredada del modelo base Moonlight, no documentada en esta ficha) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors sin variantes GGUF ni cuantizadas publicadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, tensor `pmtp_projection`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo de lenguaje entrenado de forma convencional. Segun la model card, contiene matrices de proyeccion de alta dimension (`pmtp_projection` y `stiefel_matrix`) que actuan como proyector de Procrustes sobre la variedad de Stiefel, con retraccion polar de orden 4 para mantener la isometria dentro de una tolerancia declarada de 1e-15 en norma de Frobenius. El autor lo presenta como una alternativa no PEFT a los adaptadores LoRA convencionales, con `peft_loadable: false`, y afirma que evita el "colapso de tokens en 1D".

No se documenta ningun proceso de entrenamiento: no hay numero de tokens, composicion del dataset, fases de RLHF o DPO, ni detalles sobre como se obtuvieron las matrices de proyeccion a partir del modelo base. Tampoco se especifica la dimension k de la variedad de Stiefel ni la forma exacta de los tensores mas alla de la llamada de ejemplo que imprime `proj_matrix.shape`. El repositorio incluye ademas un paquete Python denominado `qlora_2027_core/`, descrito como "nucleo soberano", sin documentacion tecnica adicional.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision para este artefacto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- La unica funcionalidad declarada es la alineacion geometrica de representaciones latentes mediante proyeccion de Stiefel y su uso en un protocolo propietario de memoria compartida (PMTP).
- El modelo base Moonlight-16B-A3B-Instruct, sobre el que se construye, es un MoE de 16 000 millones de parametros con aproximadamente 3 000 millones activos, pero esta ficha no puede atribuirle capacidades verificadas al artefacto derivado.

## Casos de uso

- Investigacion sobre alineacion de representaciones: el artefacto podria emplearse como material de estudio para experimentar con proyecciones de Procrustes sobre la variedad de Stiefel y medir la desviacion de isometria en distintos ordenes de retraccion polar.
- Analisis de tecnicas no PEFT: util para comparar, en un entorno controlado, un proyector geometrico frente a adaptadores LoRA convencionales en tareas de transferencia entre espacios latentes.
- Reproducibilidad de artefactos experimentales: sirve como caso de estudio de publicaciones de pesos sin evaluacion asociada, util para discutir practicas de documentacion en Hugging Face.
- Prototipado de buses de memoria compartida: el protocolo PMTP y la referencia a ALADIN:9999 pueden inspirar experimentos de comunicacion de copia cero entre procesos, siempre que se implemente y valide de forma independiente.
- Docencia sobre geometria diferencial aplicada: las matrices de Stiefel y la retraccion polar son material didactico adecuado para cursos de optimizacion sobre variedades.
- Auditoria de seguridad de modelos: permite practicar la revision de repositorios con afirmaciones no verificadas (invariantes de 1e-15, "telepatia", "soberania") antes de integrarlos en pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica de evaluacion, y tampoco se documenta el error empirico de la invariante de Stiefel mas alla de la cota teorica declarada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto pesa 0,4 GB en safetensors y no es un modelo generativo completo, por lo que no aplica una estimacion de VRAM de inferencia convencional.
- GPU recomendadas: no disponible; cualquier GPU con suficiente memoria para cargar los tensores en PyTorch (por ejemplo, una RTX 3060 de 12 GB) seria suficiente para inspeccionar las matrices, pero no para ejecutar generacion de texto con este artefacto.
- Cabe en GPU de consumo: si, para cargar y examinar los tensores; no se documenta su uso para inferencia generativa.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kimi-k3.1-pro-pmtp | No disponible (repo de 0,4 GB) | No disponible | Proyector de Stiefel (no PEFT) | Apache 2.0 | Hugging Face, 0 descargas |
| moonshotai/Moonlight-16B-A3B-Instruct | 16 000 M totales, ~3 000 M activos | No disponible en esta ficha | MoE transformer instruct | No disponible en esta ficha | Hugging Face, modelo base |
| Adaptador LoRA convencional sobre Moonlight | Depende de rango y modulos | Heredado del base | PEFT | Segun autor | Amplia disponibilidad en el ecosistema PEFT |

No se conocen otros proyectores de Stiefel publicados en Hugging Face con los que establecer una comparacion directa; la comparativa con LoRA es conceptual, ya que este artefacto declara `peft_loadable: false` y no es intercambiable con el ecosistema PEFT estandar.

## Limitaciones y advertencias

- El nombre "kimi-k3.1-pro" no corresponde a ningun modelo oficial de Moonshot AI ni de Kimi; el modelo base real es Moonlight-16B-A3B-Instruct, y el artefacto es un proyector geometrico, no un modelo de lenguaje.
- No hay evidencia publicada de que el protocolo PMTP, la "telepatia de tokens cero" ni el servicio ALADIN:9999 funcionen; son afirmaciones del autor sin validacion externa.
- La invariante de isometria declarada (1e-15 en norma de Frobenius) no viene acompanada de un script de verificacion reproducible en la informacion disponible.
- No se documentan sesgos, pero tampoco evaluaciones de sesgo, alucinacion o robustez; al no ser un modelo generativo, el riesgo de alucinacion se traslada al modelo base si se combina con el.
- No se documentan idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base Moonlight tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 interacciones, y fue creado en noviembre de 2026; no hay comunidad ni soporte.
- El autor incluye un paquete `qlora_2027_core/` sin documentacion; ejecutar codigo de terceros no auditado en produccion conlleva riesgo de seguridad.
- No debe integrarse en pipelines de produccion sin una auditoria independiente de los tensores, del codigo y de las afirmaciones de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Polydim-Einsof/kimi-k3.1-pro-pmtp
- Modelo base: https://huggingface.co/moonshotai/Moonlight-16B-A3B-Instruct
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados a este artefacto.
