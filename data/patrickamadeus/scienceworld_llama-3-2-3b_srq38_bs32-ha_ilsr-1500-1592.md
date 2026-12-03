# patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1500.1592

## Resumen

`patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1500.1592` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo original ni de un lanzamiento oficial, sino de un punto intermedio de un entrenamiento reproducible: concretamente, los pesos correspondientes al paso 1.500 de un schedule de 1.592 pasos. El nombre codifica parte de la configuracion experimental (arm `SRreal`, batch size 32, identificador de run), y el repositorio incluye una carpeta `resume/` con la configuracion exacta, hashes del dataset y el commit de git del proyecto `imagined-experience`.

El modelo hereda toda la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only denso de aproximadamente 3.600 millones de parametros, con licencia Llama 3.2 y pesos en formato safetensors. El ajuste fino parece orientado a tareas del entorno ScienceWorld (razonamiento cientifico interactivo, tipico de benchmarks de agentes), aunque la model card no detalla el dataset ni el objetivo de entrenamiento mas alla de la referencia al repositorio.

Su relevancia practica es limitada: se trata de un artefacto de investigacion con cero descargas y cero likes, sin pipeline declarado ni idiomas especificados, y publicado sin documentacion de capacidades. Resulta util como checkpoint reproducible para quien quiera auditar el proceso de entrenamiento del autor, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.2 3B soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm y activacion SwiGLU, con un vocabulario de 128.256 tokens y capacidad de contexto de 128.000 tokens segun la especificacion original de Meta. El checkpoint publicado no modifica la arquitectura; solo contiene pesos ajustados.

Respecto al entrenamiento, la model card indica que se trata del paso 1.500 de un schedule de 1.592 pasos, ejecutado en la run `NR_RUN=srrswAsrs`, brazo `SRreal`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El batch size es 32 (segun el identificador `bs32`). No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT mas alla del ajuste supervisado implicito en partir de una variante Instruct. La carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero esa informacion no se detalla en la model card.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Llama 3.2 3B Instruct, aunque no se documenta ninguna evaluacion especifica tras el ajuste fino.
- Codigo y matematicas: capacidades propias del modelo base, sin validacion publicada en este checkpoint.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Llama 3.2 Instruct incluye plantillas para ello, pero se desconoce si el ajuste fino las preserva.
- Razonamiento multi-paso y agentes: el nombre del modelo y la referencia a ScienceWorld sugieren un entrenamiento orientado a entornos interactivos de agentes, pero no hay evidencia publicada de su rendimiento.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reanudar o auditar el entrenamiento descrito en el repositorio `imagined-experience`, usando la carpeta `resume/` para verificar configuracion, hashes y commit.
- Evaluacion de agentes en entornos simulados: dado el nombre ScienceWorld, puede emplearse como punto de partida para probar politicas de agentes en tareas cientificas interactivas, comparando el paso 1.500 con el modelo base.
- Analisis de estabilidad del entrenamiento: al ser un checkpoint intermedio (paso 1.500 de 1.592), sirve para estudiar la evolucion de los pesos y la perdida en las ultimas fases del schedule.
- Fine-tuning posterior: al estar en safetensors y con licencia Llama 3.2, puede reutilizarse como inicializacion para nuevos ajustes, aunque su utilidad frente al modelo base original es dudosa sin metricas que lo respalden.
- Docencia y divulgacion: util como ejemplo de artefacto de investigacion reproducible con trazabilidad de git y hashes de dataset.
- Pruebas de infraestructura de despliegue: sirve para validar pipelines de carga de safetensors de ~7,2 GB en entornos de investigacion, sin expectativas de calidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 a 3 GB (requiere convertir los safetensors a GGUF, ya que el repo no incluye cuantizaciones).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4); A100 o H100 no son necesarias para este tamano, salvo para entrenamiento o contextos muy largos.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF; transformers con `AutoModelForCausalLM` para carga directa de safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluaciones publicadas por Meta |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento multilingue |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia permisiva |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 1.592) sin evaluacion publicada; no hay garantia de que haya convergido ni de que supere al modelo base.
- Cero descargas y cero likes: no existe validacion por parte de la comunidad.
- La model card no documenta dataset, idiomas, capacidades ni limitaciones; el uso en produccion carece de base tecnica.
- Riesgo de alucinacion y sesgos: heredados del modelo base Llama 3.2 3B Instruct, sin mitigaciones adicionales documentadas.
- Licencia Llama 3.2: impone restricciones de uso comercial y requiere aceptar los terminos de Meta; no es una licencia permisiva tipo Apache o MIT.
- El repositorio no incluye cuantizaciones GGUF ni scripts de inferencia; habria que generarlos.
- El estado del optimizador no se publica, por lo que la reanudacion exacta del entrenamiento requiere la configuracion de `resume/` y el entorno original.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1500.1592
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
